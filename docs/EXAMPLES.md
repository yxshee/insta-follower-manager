# Instagram Follower Manager - Examples

This file contains various usage examples for the Instagram Follower Manager tool.

## Basic Examples

### 1. View Help
```bash
python main.py --help
```

### 2. Interactive Mode
```bash
python main.py
```
Follow the prompts to perform actions interactively.

### 3. Preview Actions (Dry Run)
```bash
# Preview removing followers
python main.py --remove-followers --dry-run

# Preview unfollowing accounts
python main.py --unfollow-all --dry-run

# Preview both actions
python main.py --remove-followers --unfollow-all --dry-run
```

## Remove Followers Examples

### 4. Remove All Followers
```bash
python main.py --remove-followers
```

### 5. Remove Limited Number of Followers
```bash
# Remove only 10 followers
python main.py --remove-followers --limit 10

# Remove 50 followers
python main.py --remove-followers --limit 50
```

### 6. Remove Followers with Whitelist
```bash
python main.py --remove-followers --use-whitelist
```

### 7. Safe Test Run
```bash
# Test with 5 followers first
python main.py --remove-followers --limit 5 --dry-run

# After verification, execute for real
python main.py --remove-followers --limit 5
```

## Unfollow Examples

### 8. Unfollow All Accounts
```bash
python main.py --unfollow-all
```

### 9. Unfollow Limited Number
```bash
# Unfollow only 20 accounts
python main.py --unfollow-all --limit 20
```

### 10. Unfollow with Whitelist
```bash
python main.py --unfollow-all --use-whitelist
```

## Combined Examples

### 11. Remove Followers and Unfollow All
```bash
python main.py --remove-followers --unfollow-all
```

### 12. Complete Cleanup with Limits
```bash
python main.py --remove-followers --unfollow-all --limit 30
```

### 13. Safe Complete Cleanup
```bash
# With whitelist and limit
python main.py --remove-followers --unfollow-all --use-whitelist --limit 25
```

## Advanced Examples

### 14. Custom Config File
```bash
python main.py --config my_config.json --remove-followers
```

### 15. Silent Mode (No Banner)
```bash
python main.py --no-banner --remove-followers
```

## Testing Workflow

### 16. Recommended First-Time Workflow
```bash
# Step 1: Dry run to preview
python main.py --remove-followers --limit 5 --dry-run

# Step 2: Execute small batch
python main.py --remove-followers --limit 5

# Step 3: Check logs and verify
cat logs/instagram_manager_*.log

# Step 4: If successful, increase limit
python main.py --remove-followers --limit 20

# Step 5: Eventually remove all (if desired)
python main.py --remove-followers
```

## Configuration Examples

### 17. Conservative Rate Limits
Edit `config.json`:
```json
{
  "username": "your_username",
  "password": "your_password",
  "rate_limit": {
    "min_delay": 5,
    "max_delay": 10,
    "batch_size": 5,
    "batch_delay": 60
  }
}
```

Then run:
```bash
python main.py --remove-followers
```

### 18. Using Whitelist
Edit `config.json`:
```json
{
  "username": "your_username",
  "password": "your_password",
  "whitelist": [
    "best_friend",
    "family_member",
    "important_contact"
  ]
}
```

Then run:
```bash
python main.py --remove-followers --use-whitelist
```

## Troubleshooting Examples

### 19. If Login Fails
```bash
# Delete session file
rm session.json

# Try logging in again
python main.py --remove-followers --dry-run
```

### 20. If Rate Limited
1. Stop the script (Ctrl+C)
2. Wait 24 hours
3. Edit `config.json` to increase delays:
```json
{
  "rate_limit": {
    "min_delay": 10,
    "max_delay": 20,
    "batch_size": 3,
    "batch_delay": 120
  }
}
```
4. Try again with smaller limit:
```bash
python main.py --remove-followers --limit 10
```

## Real-World Scenarios

### 21. Clean Account Gradually
```bash
# Day 1: Remove 50 followers
python main.py --remove-followers --limit 50

# Wait 24 hours

# Day 2: Remove 50 more
python main.py --remove-followers --limit 50

# Continue until complete
```

### 22. Protect Important Accounts
```bash
# First, add to whitelist in config.json
# Then run with whitelist enabled
python main.py --remove-followers --unfollow-all --use-whitelist
```

### 23. Fresh Start
```bash
# Remove all followers and unfollow everyone
# but protect important accounts
python main.py --remove-followers --unfollow-all --use-whitelist --dry-run

# After review, execute
python main.py --remove-followers --unfollow-all --use-whitelist
```

## Logging Examples

### 24. Check Logs
```bash
# View latest log
tail -f logs/instagram_manager_*.log

# View all logs
ls -la logs/

# Search for errors
grep -i error logs/instagram_manager_*.log
```

## Automation Examples

### 25. Schedule Daily Cleanup (Unix/Linux/Mac)
Create a cron job:
```bash
# Edit crontab
crontab -e

# Add this line to run daily at 2 AM
0 2 * * * cd /path/to/instagram && python3 main.py --remove-followers --limit 50
```

### 26. Windows Task Scheduler
Create a batch file `daily_cleanup.bat`:
```batch
@echo off
cd C:\path\to\instagram
python main.py --remove-followers --limit 50
```

Then schedule it using Windows Task Scheduler.

## Safety Examples

### 27. Always Start Safe
```bash
# 1. Dry run first
python main.py --remove-followers --dry-run

# 2. Small batch
python main.py --remove-followers --limit 5

# 3. Review logs
cat logs/instagram_manager_*.log

# 4. Gradually increase
python main.py --remove-followers --limit 20
```

### 28. Emergency Stop
If you need to stop the script:
- Press `Ctrl+C` (or `Cmd+C` on Mac)
- The script will safely stop
- Check logs for what was completed

## Notes

- Always test with `--dry-run` first
- Start with small `--limit` values
- Use `--use-whitelist` to protect important accounts
- Check logs after each run
- Be patient and don't rush
- Respect Instagram's rate limits
