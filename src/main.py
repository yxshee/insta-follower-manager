#!/usr/bin/env python3
"""
Instagram Follower Manager - Main Script

This script allows you to manage Instagram followers and following lists
with built-in safety features and rate limiting.

Usage:
    python main.py [options]

Examples:
    python main.py --remove-followers
    python main.py --unfollow-all
    python main.py --remove-followers --unfollow-all --dry-run
    python main.py --limit 50 --use-whitelist
"""

import argparse
import sys
from typing import Optional

from instagram_manager import InstagramManager, ConfigManager, setup_logger, RateLimiter


def print_banner():
    """Print application banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║        Instagram Follower Manager v1.0                ║
    ║        Manage followers and following lists           ║
    ║                                                       ║
    ║        ⚠️  Use responsibly and at your own risk       ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    """
    print(banner)


def print_account_info(manager: InstagramManager):
    """
    Print account information
    
    Args:
        manager: InstagramManager instance
    """
    info = manager.get_account_info()
    if info:
        print("\n📊 Account Information:")
        print(f"   Username: {info.get('username')}")
        print(f"   Full Name: {info.get('full_name')}")
        print(f"   Followers: {info.get('follower_count')}")
        print(f"   Following: {info.get('following_count')}")
        print(f"   Posts: {info.get('media_count')}")
        print(f"   Private: {'Yes' if info.get('is_private') else 'No'}")
        print()


def confirm_action(action: str, count: int, dry_run: bool = False) -> bool:
    """
    Ask user to confirm action
    
    Args:
        action: Description of action
        count: Number of items affected
        dry_run: Whether this is a dry run
        
    Returns:
        True if user confirms, False otherwise
    """
    if dry_run:
        print(f"\n🔍 DRY RUN MODE: This will preview {action} for {count} accounts")
        return True
    
    print(f"\n⚠️  WARNING: This will {action} for {count} accounts")
    print("This action cannot be undone!")
    
    response = input("\nAre you sure you want to continue? (yes/no): ").strip().lower()
    return response in ['yes', 'y']


def interactive_mode(manager: InstagramManager, config: ConfigManager):
    """
    Run in interactive mode
    
    Args:
        manager: InstagramManager instance
        config: ConfigManager instance
    """
    print("\n🎯 Interactive Mode")
    print("\nWhat would you like to do?")
    print("1. Remove all followers")
    print("2. Unfollow all accounts")
    print("3. Both (remove followers and unfollow all)")
    print("4. View account information")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == '4':
        print_account_info(manager)
        return
    elif choice == '5':
        print("\n👋 Goodbye!")
        sys.exit(0)
    
    # Get options
    print("\n⚙️  Options:")
    use_whitelist = input("Use whitelist? (yes/no) [no]: ").strip().lower() in ['yes', 'y']
    dry_run = input("Dry run (preview only)? (yes/no) [no]: ").strip().lower() in ['yes', 'y']
    
    limit_input = input("Limit number of actions? (Enter number or press Enter for no limit): ").strip()
    limit = int(limit_input) if limit_input.isdigit() else None
    
    whitelist = config.get_whitelist() if use_whitelist else []
    
    if choice == '1':
        followers = manager.get_followers()
        if followers and confirm_action("remove followers", len(followers), dry_run):
            manager.remove_all_followers(whitelist, limit, dry_run)
    elif choice == '2':
        following = manager.get_following()
        if following and confirm_action("unfollow accounts", len(following), dry_run):
            manager.unfollow_all(whitelist, limit, dry_run)
    elif choice == '3':
        followers = manager.get_followers()
        following = manager.get_following()
        total = len(followers) + len(following)
        if confirm_action("remove followers and unfollow accounts", total, dry_run):
            manager.remove_all_followers(whitelist, limit, dry_run)
            manager.unfollow_all(whitelist, limit, dry_run)
    else:
        print("❌ Invalid choice")


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Instagram Follower Manager - Manage followers and following lists',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --remove-followers
  %(prog)s --unfollow-all --dry-run
  %(prog)s --remove-followers --unfollow-all --limit 50
  %(prog)s --use-whitelist --dry-run
        """
    )
    
    parser.add_argument(
        '--remove-followers',
        action='store_true',
        help='Remove all followers'
    )
    
    parser.add_argument(
        '--unfollow-all',
        action='store_true',
        help='Unfollow all accounts'
    )
    
    parser.add_argument(
        '--use-whitelist',
        action='store_true',
        help='Use whitelist from config.json'
    )
    
    parser.add_argument(
        '--limit',
        type=int,
        help='Limit number of actions to perform'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview actions without executing them'
    )
    
    parser.add_argument(
        '--config',
        default='config.json',
        help='Path to config file (default: config.json)'
    )
    
    parser.add_argument(
        '--no-banner',
        action='store_true',
        help='Suppress banner output'
    )
    
    args = parser.parse_args()
    
    # Print banner
    if not args.no_banner:
        print_banner()
    
    try:
        # Load configuration
        print("📋 Loading configuration...")
        config = ConfigManager(args.config)
        
        # Setup logging
        logger = setup_logger(
            log_level=config.get_log_level()
        )
        
        # Create rate limiter
        rate_limiter = RateLimiter(config.get_rate_limit_config())
        
        # Create Instagram manager
        manager = InstagramManager(
            username=config.get_username(),
            password=config.get_password(),
            rate_limiter=rate_limiter,
            session_file=config.get_session_file()
        )
        
        # Login
        print("🔐 Logging in to Instagram...")
        if not manager.login():
            print("❌ Login failed. Please check your credentials and try again.")
            sys.exit(1)
        
        print("✅ Login successful!\n")
        
        # Get whitelist if requested
        whitelist = config.get_whitelist() if args.use_whitelist else []
        if whitelist:
            print(f"🛡️  Using whitelist with {len(whitelist)} protected accounts")
        
        # Check if any action specified
        if not args.remove_followers and not args.unfollow_all:
            # Run interactive mode
            interactive_mode(manager, config)
            return
        
        # Show account info
        print_account_info(manager)
        
        # Remove followers
        if args.remove_followers:
            followers = manager.get_followers()
            if followers:
                action = "remove followers"
                count = len(followers)
                if args.limit:
                    count = min(count, args.limit)
                
                if confirm_action(action, count, args.dry_run):
                    print("\n🗑️  Removing followers...")
                    results = manager.remove_all_followers(
                        whitelist=whitelist,
                        limit=args.limit,
                        dry_run=args.dry_run
                    )
                    print(f"\n✅ Results:")
                    print(f"   Removed: {results['removed']}")
                    print(f"   Failed: {results['failed']}")
                    print(f"   Skipped: {results['skipped']}")
                else:
                    print("❌ Action cancelled by user")
        
        # Unfollow all
        if args.unfollow_all:
            following = manager.get_following()
            if following:
                action = "unfollow accounts"
                count = len(following)
                if args.limit:
                    count = min(count, args.limit)
                
                if confirm_action(action, count, args.dry_run):
                    print("\n👋 Unfollowing accounts...")
                    results = manager.unfollow_all(
                        whitelist=whitelist,
                        limit=args.limit,
                        dry_run=args.dry_run
                    )
                    print(f"\n✅ Results:")
                    print(f"   Unfollowed: {results['unfollowed']}")
                    print(f"   Failed: {results['failed']}")
                    print(f"   Skipped: {results['skipped']}")
                else:
                    print("❌ Action cancelled by user")
        
        print("\n🎉 All operations completed!")
        print(f"📊 Total actions performed: {rate_limiter.get_stats()['total_actions']}")
        print(f"📁 Check the logs folder for detailed information")
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"\n❌ Configuration error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import logging
        logging.exception("Unexpected error occurred")
        sys.exit(1)


if __name__ == "__main__":
    main()
