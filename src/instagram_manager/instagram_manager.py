"""
Instagram Manager - Core functionality for managing followers and following
"""

import os
import json
from typing import List, Dict, Optional, Any
from instagrapi import Client
from instagrapi.exceptions import (
    LoginRequired, 
    PleaseWaitFewMinutes,
    ChallengeRequired,
    ClientError
)
from tqdm import tqdm
import logging

from .utils.rate_limiter import RateLimiter
from .utils.logger import get_logger


class InstagramManager:
    """Main class for managing Instagram followers and following"""
    
    def __init__(
        self,
        username: str,
        password: str,
        rate_limiter: RateLimiter,
        session_file: Optional[str] = "session.json"
    ):
        """
        Initialize Instagram Manager
        
        Args:
            username: Instagram username
            password: Instagram password
            rate_limiter: RateLimiter instance
            session_file: Path to session file for persistence
        """
        self.username = username
        self.password = password
        self.rate_limiter = rate_limiter
        self.session_file = session_file
        self.client = Client()
        self.logger = get_logger()
        self.user_id = None
        
    def login(self) -> bool:
        """
        Login to Instagram with session persistence
        
        Returns:
            True if login successful, False otherwise
        """
        try:
            # Try to load existing session
            if self.session_file and os.path.exists(self.session_file):
                self.logger.info("Loading existing session...")
                try:
                    self.client.load_settings(self.session_file)
                    self.client.login(self.username, self.password)
                    
                    # Verify session is valid
                    self.client.get_timeline_feed()
                    self.logger.info("Session loaded successfully")
                    self.user_id = self.client.user_id
                    return True
                except Exception as e:
                    self.logger.warning(f"Failed to load session: {e}")
                    self.logger.info("Creating new session...")
            
            # Create new session
            self.logger.info(f"Logging in as {self.username}...")
            self.client.login(self.username, self.password)
            self.user_id = self.client.user_id
            
            # Save session
            if self.session_file:
                self.client.dump_settings(self.session_file)
                self.logger.info(f"Session saved to {self.session_file}")
            
            self.logger.info("Login successful")
            return True
            
        except ChallengeRequired as e:
            self.logger.error(
                "Challenge required. Instagram may require verification. "
                "Please login manually and try again."
            )
            return False
        except LoginRequired as e:
            self.logger.error(f"Login failed: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error during login: {e}")
            return False
    
    def get_followers(self) -> List[Dict[str, Any]]:
        """
        Get list of all followers
        
        Returns:
            List of follower dictionaries with user info
        """
        try:
            self.logger.info("Fetching followers list...")
            followers = self.client.user_followers(self.user_id)
            
            followers_list = []
            for user_id, user_info in followers.items():
                followers_list.append({
                    'user_id': user_id,
                    'username': user_info.username,
                    'full_name': user_info.full_name
                })
            
            self.logger.info(f"Found {len(followers_list)} followers")
            return followers_list
            
        except Exception as e:
            self.logger.error(f"Error fetching followers: {e}")
            return []
    
    def get_following(self) -> List[Dict[str, Any]]:
        """
        Get list of all accounts being followed
        
        Returns:
            List of following dictionaries with user info
        """
        try:
            self.logger.info("Fetching following list...")
            following = self.client.user_following(self.user_id)
            
            following_list = []
            for user_id, user_info in following.items():
                following_list.append({
                    'user_id': user_id,
                    'username': user_info.username,
                    'full_name': user_info.full_name
                })
            
            self.logger.info(f"Found {len(following_list)} following")
            return following_list
            
        except Exception as e:
            self.logger.error(f"Error fetching following: {e}")
            return []
    
    def remove_follower(self, user_id: int, username: str) -> bool:
        """
        Remove a follower
        
        Args:
            user_id: Instagram user ID
            username: Username for logging
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.client.user_remove_follower(user_id)
            self.logger.info(f"Removed follower: {username}")
            return True
        except PleaseWaitFewMinutes:
            self.logger.warning("Rate limit hit. Waiting before continuing...")
            import time
            time.sleep(300)  # Wait 5 minutes
            return False
        except Exception as e:
            self.logger.error(f"Error removing follower {username}: {e}")
            return False
    
    def unfollow_user(self, user_id: int, username: str) -> bool:
        """
        Unfollow a user
        
        Args:
            user_id: Instagram user ID
            username: Username for logging
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.client.user_unfollow(user_id)
            self.logger.info(f"Unfollowed: {username}")
            return True
        except PleaseWaitFewMinutes:
            self.logger.warning("Rate limit hit. Waiting before continuing...")
            import time
            time.sleep(300)  # Wait 5 minutes
            return False
        except Exception as e:
            self.logger.error(f"Error unfollowing {username}: {e}")
            return False
    
    def remove_all_followers(
        self,
        whitelist: Optional[List[str]] = None,
        limit: Optional[int] = None,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Remove all followers with optional whitelist
        
        Args:
            whitelist: List of usernames to skip
            limit: Maximum number of followers to remove
            dry_run: If True, only simulate actions
            
        Returns:
            Dictionary with operation results
        """
        whitelist = whitelist or []
        followers = self.get_followers()
        
        if not followers:
            self.logger.warning("No followers found")
            return {'total': 0, 'removed': 0, 'skipped': 0, 'failed': 0}
        
        # Filter whitelist
        to_remove = [
            f for f in followers 
            if f['username'] not in whitelist
        ]
        
        if limit:
            to_remove = to_remove[:limit]
        
        self.logger.info(
            f"{'[DRY RUN] ' if dry_run else ''}"
            f"Removing {len(to_remove)} followers "
            f"(skipping {len(followers) - len(to_remove)} whitelisted)"
        )
        
        results = {
            'total': len(followers),
            'removed': 0,
            'skipped': len(followers) - len(to_remove),
            'failed': 0
        }
        
        if dry_run:
            self.logger.info("Dry run - no actions will be taken")
            for follower in to_remove:
                self.logger.info(f"Would remove: {follower['username']}")
            return results
        
        # Remove followers with progress bar
        with tqdm(total=len(to_remove), desc="Removing followers") as pbar:
            for follower in to_remove:
                if self.remove_follower(follower['user_id'], follower['username']):
                    results['removed'] += 1
                else:
                    results['failed'] += 1
                
                self.rate_limiter.wait()
                pbar.update(1)
        
        self.logger.info(
            f"Completed: {results['removed']} removed, "
            f"{results['failed']} failed, "
            f"{results['skipped']} skipped"
        )
        
        return results
    
    def unfollow_all(
        self,
        whitelist: Optional[List[str]] = None,
        limit: Optional[int] = None,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Unfollow all accounts with optional whitelist
        
        Args:
            whitelist: List of usernames to skip
            limit: Maximum number of accounts to unfollow
            dry_run: If True, only simulate actions
            
        Returns:
            Dictionary with operation results
        """
        whitelist = whitelist or []
        following = self.get_following()
        
        if not following:
            self.logger.warning("No following found")
            return {'total': 0, 'unfollowed': 0, 'skipped': 0, 'failed': 0}
        
        # Filter whitelist
        to_unfollow = [
            f for f in following 
            if f['username'] not in whitelist
        ]
        
        if limit:
            to_unfollow = to_unfollow[:limit]
        
        self.logger.info(
            f"{'[DRY RUN] ' if dry_run else ''}"
            f"Unfollowing {len(to_unfollow)} accounts "
            f"(skipping {len(following) - len(to_unfollow)} whitelisted)"
        )
        
        results = {
            'total': len(following),
            'unfollowed': 0,
            'skipped': len(following) - len(to_unfollow),
            'failed': 0
        }
        
        if dry_run:
            self.logger.info("Dry run - no actions will be taken")
            for user in to_unfollow:
                self.logger.info(f"Would unfollow: {user['username']}")
            return results
        
        # Unfollow with progress bar
        with tqdm(total=len(to_unfollow), desc="Unfollowing accounts") as pbar:
            for user in to_unfollow:
                if self.unfollow_user(user['user_id'], user['username']):
                    results['unfollowed'] += 1
                else:
                    results['failed'] += 1
                
                self.rate_limiter.wait()
                pbar.update(1)
        
        self.logger.info(
            f"Completed: {results['unfollowed']} unfollowed, "
            f"{results['failed']} failed, "
            f"{results['skipped']} skipped"
        )
        
        return results
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information
        
        Returns:
            Dictionary with account info
        """
        try:
            user_info = self.client.user_info(self.user_id)
            return {
                'username': user_info.username,
                'full_name': user_info.full_name,
                'follower_count': user_info.follower_count,
                'following_count': user_info.following_count,
                'media_count': user_info.media_count,
                'is_private': user_info.is_private
            }
        except Exception as e:
            self.logger.error(f"Error fetching account info: {e}")
            return {}
