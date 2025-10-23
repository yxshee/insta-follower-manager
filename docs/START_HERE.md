# 🚀 START HERE - First Time User Guide

**Welcome to Instagram Follower Manager!**

This guide will help you get started in just a few minutes.

---

## ⚡ Super Quick Start (5 Minutes)

### Step 1: Install (1 minute)
```bash
# Mac/Linux users:
./install.sh

# Windows users:
install.bat
```

### Step 2: Configure (2 minutes)
Open `config.json` in any text editor and update:
```json
{
  "username": "your_instagram_username",
  "password": "your_instagram_password"
}
```

### Step 3: Test (2 minutes)
```bash
# Preview what would happen (no actual changes)
python main.py --remove-followers --dry-run --limit 5
```

**That's it!** You're ready to go! 🎉

---

## 📚 Which Documentation Should I Read?

Choose based on your needs:

| If you want to... | Read this file |
|-------------------|----------------|
| **Get started quickly** | `QUICKSTART.md` ⚡ |
| **See all features** | `README.md` 📖 |
| **Learn by examples** | `EXAMPLES.md` 💡 |
| **Understand security** | `SECURITY.md` 🔒 |
| **See all files** | `FILE_LISTING.md` 📋 |
| **Understand design** | `ARCHITECTURE.md` 🏗️ |
| **Get complete overview** | `PROJECT_SUMMARY.md` 📊 |

**Recommended order for beginners:**
1. `START_HERE.md` (you are here!)
2. `QUICKSTART.md`
3. `EXAMPLES.md`

---

## ⚠️ IMPORTANT: Read This First!

### 🚨 Legal Warning
This tool may violate Instagram's Terms of Service. Use at your own risk!

**Possible consequences:**
- Temporary action blocks
- Account restrictions
- Permanent account ban

### 🛡️ Safety Rules
1. ✅ **Always use `--dry-run` first** to preview
2. ✅ **Start with small limits** (`--limit 10`)
3. ✅ **Don't rush** - slower is safer
4. ✅ **Use whitelist** for important accounts
5. ✅ **Check logs** after each run

---

## 🎯 What Does This Tool Do?

### Two Main Features:

1. **Remove Followers** 🗑️
   - Removes people who follow you
   - They won't see your posts anymore
   - You can control who follows you

2. **Unfollow Accounts** 👋
   - Unfollow accounts you're following
   - Clean up your following list
   - Reduce clutter in your feed

---

## 🔧 Installation Checklist

Run through this checklist:

- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `config.json` created from `config.example.json`
- [ ] Real credentials added to `config.json`
- [ ] Logs directory exists (created automatically)

**Test your installation:**
```bash
python test_installation.py
```

---

## 📋 Your First Commands

### 1. Test Installation
```bash
python test_installation.py
```

### 2. Get Help
```bash
python main.py --help
```

### 3. Interactive Mode (Easiest)
```bash
python main.py
```
Follow the prompts!

### 4. Preview Actions (Safe)
```bash
# See what would happen without doing anything
python main.py --remove-followers --dry-run
```

### 5. Small Test Run
```bash
# Remove just 5 followers to test
python main.py --remove-followers --limit 5
```

### 6. Check Logs
```bash
# On Mac/Linux:
ls -la logs/
tail -f logs/instagram_manager_*.log

# On Windows:
dir logs\
type logs\instagram_manager_*.log
```

---

## 🎓 Learning Path

### Beginner (Start Here)
1. Read this file
2. Run installation
3. Try interactive mode: `python main.py`
4. Use `--dry-run` mode
5. Test with `--limit 5`

### Intermediate
1. Read `EXAMPLES.md`
2. Set up whitelist in `config.json`
3. Adjust rate limits
4. Try batch operations

### Advanced
1. Read `ARCHITECTURE.md`
2. Customize rate limiting
3. Schedule automated runs
4. Integrate with other tools

---

## 🆘 Common Issues

### "No module named 'instagrapi'"
**Solution:**
```bash
pip install -r requirements.txt
```

### "config.json not found"
**Solution:**
```bash
cp config.example.json config.json
# Then edit config.json with your credentials
```

### "Login failed"
**Solutions:**
1. Check username and password in `config.json`
2. Delete `session.json` if it exists
3. Make sure 2FA is disabled (not supported yet)
4. Try logging in manually to verify account

### "Rate limited by Instagram"
**Solutions:**
1. Stop the script immediately
2. Wait 24 hours
3. Increase delays in `config.json`:
   ```json
   {
     "rate_limit": {
       "min_delay": 10,
       "max_delay": 20
     }
   }
   ```

---

## 💡 Pro Tips

### Tip 1: Always Preview First
```bash
python main.py --remove-followers --dry-run
```

### Tip 2: Use Whitelist for VIPs
Edit `config.json`:
```json
{
  "whitelist": ["best_friend", "family_member"]
}
```
Then run:
```bash
python main.py --remove-followers --use-whitelist
```

### Tip 3: Start Small, Go Slow
```bash
# Day 1: Test with 10
python main.py --remove-followers --limit 10

# Day 2: Increase to 50
python main.py --remove-followers --limit 50

# Day 3: Go unlimited (if comfortable)
python main.py --remove-followers
```

### Tip 4: Monitor Your Logs
Logs tell you everything that happened:
```bash
tail -f logs/instagram_manager_*.log
```

---

## 🎯 Quick Reference

### All Command Options

| Option | What it does | Example |
|--------|--------------|---------|
| `--remove-followers` | Remove followers | `python main.py --remove-followers` |
| `--unfollow-all` | Unfollow everyone | `python main.py --unfollow-all` |
| `--dry-run` | Preview only | `python main.py --dry-run` |
| `--limit N` | Limit to N actions | `python main.py --limit 50` |
| `--use-whitelist` | Protect whitelist | `python main.py --use-whitelist` |
| `--help` | Show help | `python main.py --help` |

### Combine Options
```bash
# Remove 30 followers, protect whitelist, preview first
python main.py --remove-followers --limit 30 --use-whitelist --dry-run
```

---

## 📞 Need Help?

1. **Check documentation** (you're in the right place!)
2. **Run test script**: `python test_installation.py`
3. **Check logs**: Look in `logs/` directory
4. **Read troubleshooting**: See `README.md` or `QUICKSTART.md`
5. **Create an issue**: If you found a bug

---

## ✅ Success Checklist

Before your first real run:

- [ ] Installed dependencies
- [ ] Configured `config.json` with real credentials
- [ ] Ran `python test_installation.py` - all checks passed
- [ ] Tried `--dry-run` mode and it worked
- [ ] Tested with `--limit 5` successfully
- [ ] Checked logs and they look good
- [ ] Read security warnings and understand risks
- [ ] Set up whitelist for important accounts

**If all checked, you're ready!** ✨

---

## 🚀 Ready to Go?

Now that you're set up, here's a recommended workflow:

```bash
# 1. Preview (safe)
python main.py --remove-followers --dry-run --limit 5

# 2. Small test (5 followers)
python main.py --remove-followers --limit 5

# 3. Check logs
tail logs/instagram_manager_*.log

# 4. If successful, increase limit
python main.py --remove-followers --limit 20

# 5. Monitor and adjust as needed
```

---

## 📖 Next Steps

After completing this guide:

1. ✅ Read `QUICKSTART.md` for more details
2. ✅ Browse `EXAMPLES.md` for usage scenarios
3. ✅ Review `SECURITY.md` for safety tips
4. ✅ Keep `README.md` as reference

---

## 🎉 You're All Set!

You now have everything you need to:
- Remove followers from your Instagram account
- Unfollow accounts you're following
- Do it safely with rate limiting
- Protect important accounts with whitelist
- Monitor everything with detailed logs

**Remember**: Be patient, start small, and always prioritize account safety!

---

**Questions?** Check the documentation files listed at the top!

**Good luck!** 🍀
