# Security Best Practices

## Protecting Your Credentials

### 1. Never Share Your Config File
- `config.json` contains your password
- It's already in `.gitignore` - don't remove it
- Never commit it to version control
- Never share screenshots containing credentials

### 2. Use Strong Passwords
- Use a unique password for Instagram
- Consider using a password manager
- Change your password periodically

### 3. Session Files
- `session.json` contains authentication tokens
- Keep it private and secure
- Delete it if you suspect compromise
- It's also in `.gitignore`

## Instagram Account Safety

### 1. Rate Limiting
The tool includes rate limiting to avoid detection:
- **Min delay**: 2-5 seconds between actions
- **Batch delay**: 30 seconds after every 10 actions
- **Don't disable** these safety features

### 2. Avoid Detection
- Don't run the tool too frequently (max once per day)
- Use realistic rate limits
- Don't remove thousands of followers at once
- Start with small batches (--limit 50)

### 3. Account Risks
Using automation tools may result in:
- ⚠️ Temporary action blocks
- ⚠️ Account restrictions
- ⚠️ Permanent account suspension
- ⚠️ Loss of access

**Use at your own risk!**

## Recommended Settings

### Conservative (Safest)
```json
{
  "rate_limit": {
    "min_delay": 5,
    "max_delay": 10,
    "batch_size": 5,
    "batch_delay": 60
  }
}
```

### Moderate (Balanced)
```json
{
  "rate_limit": {
    "min_delay": 3,
    "max_delay": 7,
    "batch_size": 10,
    "batch_delay": 45
  }
}
```

### Aggressive (Higher Risk)
```json
{
  "rate_limit": {
    "min_delay": 2,
    "max_delay": 4,
    "batch_size": 15,
    "batch_delay": 30
  }
}
```

## What to Do If Blocked

1. **Stop immediately** - Don't try again
2. **Wait 24-48 hours** before any action
3. **Increase delays** in your config
4. **Reduce batch size**
5. **Use the tool less frequently**

## Privacy Considerations

### What This Tool Does NOT Do
- ❌ Store your data on any server
- ❌ Send your credentials anywhere
- ❌ Share your activity
- ❌ Track your usage

### What This Tool DOES
- ✅ Runs entirely on your computer
- ✅ Stores credentials locally only
- ✅ Logs actions locally
- ✅ Connects directly to Instagram's API

## Two-Factor Authentication (2FA)

**Important**: This tool currently does NOT support 2FA.

If you have 2FA enabled:
1. You may need to disable it temporarily
2. Or use an app-specific password (if Instagram supports it)
3. Re-enable 2FA after using the tool

## Backup Your Account

Before using this tool:
1. **Download your Instagram data**
   - Settings → Security → Download Data
2. **Document important followers**
   - Screenshot or export your follower list
3. **Save important content**
   - Backup photos, videos, messages

## Legal Compliance

- Read and understand Instagram's Terms of Service
- This tool may violate ToS
- Use only on accounts you own
- Don't use for spam or harassment
- Respect privacy of other users

## Reporting Issues

If you find a security issue:
1. **Do NOT** open a public issue
2. Contact the maintainers directly
3. Provide details privately
4. Allow time for a fix before disclosure

## Disclaimer

**This tool is provided as-is for educational purposes only.**

The authors and contributors:
- ❌ Are NOT responsible for account bans
- ❌ Are NOT responsible for data loss
- ❌ Do NOT encourage ToS violations
- ❌ Do NOT provide account recovery assistance

**Use responsibly and at your own risk.**
