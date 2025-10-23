# Instagram Follower Manager

A Python-based automation tool for managing Instagram followers and following lists. This tool allows you to safely remove followers and unfollow accounts with built-in rate limiting and safety features.

> 📁 **New Repository Structure**: This repository has been reorganized with a professional structure. See [RESTRUCTURE_SUMMARY.md](RESTRUCTURE_SUMMARY.md) for details on the improvements.

## ⚠️ Disclaimer

**Use this tool responsibly and at your own risk.** Automated actions on Instagram may violate their Terms of Service and could result in account restrictions or bans. This tool is for educational purposes only.

## Features

- 🔄 Remove all followers from your account
- 👥 Unfollow all accounts you're following
- 🛡️ Built-in rate limiting to avoid detection
- 📊 Progress tracking and logging
- ⚙️ Configurable settings
- 🔒 Secure credential management
- 💾 Session persistence to reduce login frequency
- 🎯 Selective removal with whitelist support

## Requirements

- Python 3.7 or higher
- Instagram account credentials
- Stable internet connection

## Installation

### Quick Install (Recommended)

```bash
# Unix/Linux/Mac
./scripts/install.sh

# Windows
scripts\install.bat
```

### Manual Installation

1. Clone or download this repository:
```bash
cd instagram
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Create a configuration file:
```bash
cp examples/config.example.json config.json
```

4. Edit `config.json` with your settings:
```json
{
  "username": "your_username",
  "password": "your_password",
  "rate_limit": {
    "min_delay": 2,
    "max_delay": 5,
    "batch_size": 10,
    "batch_delay": 30
  },
  "whitelist": []
}
```

## Usage

### Basic Usage

Remove all followers:
```bash
python run.py --remove-followers
```

Unfollow all accounts:
```bash
python run.py --unfollow-all
```

Do both:
```bash
python run.py --remove-followers --unfollow-all
```

### Advanced Options

Dry run (preview without making changes):
```bash
python run.py --remove-followers --dry-run
```

Limit the number of actions:
```bash
python run.py --remove-followers --limit 50
```

Use whitelist to protect certain accounts:
```bash
python run.py --unfollow-all --use-whitelist
```

### Interactive Mode

Run without arguments for interactive mode:
```bash
python run.py
```

## Configuration

### config.json

| Field | Description | Default |
|-------|-------------|---------|
| `username` | Your Instagram username | Required |
| `password` | Your Instagram password | Required |
| `rate_limit.min_delay` | Minimum delay between actions (seconds) | 2 |
| `rate_limit.max_delay` | Maximum delay between actions (seconds) | 5 |
| `rate_limit.batch_size` | Actions per batch before long pause | 10 |
| `rate_limit.batch_delay` | Delay after each batch (seconds) | 30 |
| `whitelist` | List of usernames to never remove/unfollow | [] |

### Rate Limiting

The tool implements intelligent rate limiting to mimic human behavior:
- Random delays between actions
- Batch processing with longer pauses
- Configurable parameters to adjust speed

## Safety Features

- **Rate Limiting**: Prevents rapid-fire requests that could trigger Instagram's spam detection
- **Whitelist Support**: Protect important accounts from removal
- **Dry Run Mode**: Preview actions before executing
- **Session Management**: Reduces login frequency to avoid suspicion
- **Error Handling**: Gracefully handles network issues and API errors
- **Logging**: Detailed logs for monitoring and debugging

## File Structure

```
instagram/
├── README.md                    # This file
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── run.py                       # Main entry point
├── config.json                  # Your configuration (not tracked)
├── src/                         # Source code
│   ├── main.py                  # Main script
│   └── instagram_manager/       # Core package
│       ├── __init__.py          # Package initialization
│       ├── instagram_manager.py # Core functionality
│       └── utils/               # Utility modules
│           ├── __init__.py
│           ├── config.py        # Configuration handler
│           ├── logger.py        # Logging setup
│           └── rate_limiter.py  # Rate limiting logic
├── docs/                        # Documentation
│   ├── START_HERE.md            # Getting started guide
│   ├── QUICKSTART.md            # Quick reference
│   ├── SECURITY.md              # Security best practices
│   ├── EXAMPLES.md              # Usage examples
│   ├── CHANGELOG.md             # Version history
│   └── ARCHITECTURE.md          # System architecture
├── scripts/                     # Utility scripts
│   ├── install.sh               # Unix/Mac installer
│   ├── install.bat              # Windows installer
│   └── test_installation.py     # Installation test
├── examples/                    # Example files
│   └── config.example.json      # Example configuration
└── logs/                        # Log files (created automatically)
```

## Logging

Logs are stored in the `logs/` directory with timestamps. Each run creates a new log file:
- `instagram_manager_YYYYMMDD_HHMMSS.log`

Logs include:
- Actions performed
- Errors encountered
- Rate limiting delays
- Session information

## Troubleshooting

### Login Issues

If you encounter login problems:
1. Delete the session file: `rm session.json`
2. Ensure your credentials are correct
3. Try logging in manually to verify account status
4. Check if 2FA is enabled (currently not supported)

### Rate Limiting Errors

If Instagram blocks your requests:
1. Increase delay values in config
2. Reduce batch size
3. Wait 24 hours before trying again
4. Use the tool less frequently

### Dependencies Issues

If installation fails:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

## Best Practices

1. **Start Small**: Test with `--limit 10` first
2. **Use Dry Run**: Always preview with `--dry-run` first
3. **Be Patient**: Don't rush - slower is safer
4. **Monitor Logs**: Check logs for any issues
5. **Backup Account**: Consider backing up important data
6. **Respect Rate Limits**: Don't modify rate limiting too aggressively

## Security Notes

- Never share your `config.json` file
- Never commit credentials to version control
- Use a strong, unique password
- Consider using a secondary account for testing
- Be aware that session files contain authentication tokens

## Legal Notice

This tool is provided as-is for educational purposes. The authors and contributors are not responsible for:
- Account suspensions or bans
- Data loss
- Violation of Instagram's Terms of Service
- Any other consequences of using this tool

Use responsibly and at your own risk.

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues, questions, or contributions, please create an issue in the repository.

---

**Remember**: This tool should be used responsibly and ethically. Always respect Instagram's Terms of Service and the privacy of other users.
