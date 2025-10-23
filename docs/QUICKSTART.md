# Quick Start Guide

## Installation

1. **Install Python**: Make sure you have Python 3.7+ installed
   ```bash
   python3 --version
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the tool**:
   ```bash
   cp config.example.json config.json
   ```
   
   Edit `config.json` with your credentials:
   ```json
   {
     "username": "your_actual_username",
     "password": "your_actual_password"
   }
   ```

## Basic Usage

### Test with Dry Run (Recommended First Step)
```bash
python main.py --remove-followers --dry-run
```

### Remove All Followers
```bash
python main.py --remove-followers
```

### Unfollow All Accounts
```bash
python main.py --unfollow-all
```

### Remove Followers and Unfollow (Both)
```bash
python main.py --remove-followers --unfollow-all
```

## Safety Tips

1. **Always start with `--dry-run`** to preview actions
2. **Test with `--limit 10`** first to verify it works
3. **Use whitelist** for important accounts
4. **Don't rush** - slower is safer
5. **Check logs** in the `logs/` folder

## Common Commands

| Command | Description |
|---------|-------------|
| `python main.py` | Interactive mode |
| `python main.py --remove-followers --dry-run` | Preview removing followers |
| `python main.py --unfollow-all --limit 20` | Unfollow 20 accounts |
| `python main.py --use-whitelist` | Use whitelist from config |

## Whitelist Setup

Add usernames to protect in `config.json`:
```json
{
  "whitelist": [
    "important_friend",
    "family_member",
    "business_partner"
  ]
}
```

Then use:
```bash
python main.py --remove-followers --use-whitelist
```

## Troubleshooting

### Login Failed
- Verify credentials in `config.json`
- Check if 2FA is enabled (not currently supported)
- Try logging in manually first

### Rate Limited
- Increase delays in config
- Reduce batch size
- Wait 24 hours and try again

### Dependencies Error
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

## Need Help?

1. Check the main README.md
2. Look at log files in `logs/` folder
3. Run with `--dry-run` to test safely
4. Start with small limits like `--limit 5`
