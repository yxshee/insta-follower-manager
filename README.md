# 🌟 Instagram Follower Manager: Your Digital Detox Companion 🌟

> **🚀 Digital Detox Revolution**: Transform your Instagram into a sanctuary of serenity! Safely remove unwanted followers, unfollow clutter, and reclaim your social media peace. Say goodbye to digital noise and hello to mindful connections. ✨

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Instagram Detox](https://img.shields.io/badge/Digital%20Detox-Enabled-green.svg)]()

---

## ⚠️ **Important Disclaimer**

**🛡️ Use this tool responsibly and at your own risk.** Automated actions on Instagram may violate their Terms of Service and could result in account restrictions or bans. This tool is for educational purposes only. Remember, digital detox is about mindful choices – not reckless automation!

---

## 🌈 **Why Choose Instagram Follower Manager for Your Digital Detox?**

Imagine your Instagram feed as a cluttered room. Followers you don't know, accounts you followed impulsively – they're the digital dust bunnies stealing your peace. Our tool is your virtual Marie Kondo, helping you declutter and keep only what sparks joy (or value) in your social life!

### ✨ **Key Features for a Serene Social Experience**

- 🔄 **Follower Cleanup**: Remove all unwanted followers in one sweep – perfect for that post-viral detox!
- 👥 **Unfollow Blitz**: Unfollow accounts you're following to streamline your feed and reduce FOMO.
- 🛡️ **Rate Limiting Shield**: Built-in delays mimic human behavior, keeping you safe from Instagram's watchful eye.
- 📊 **Progress Tracker**: Watch your detox unfold with beautiful progress bars and detailed logs.
- ⚙️ **Customizable Settings**: Tailor your detox journey with configurable options.
- 🔒 **Secure & Private**: Your credentials stay local – we never peek or share.
- 💾 **Session Magic**: Persistent sessions mean less login hassle, more detox focus.
- 🎯 **Whitelist Protection**: Protect your VIP connections during the purge.

---

## 🛠️ **Quick Requirements Check**

- 🐍 **Python 3.7+** (your detox engine)
- 📱 **Instagram Account** (the canvas for your cleanse)
- 🌐 **Stable Internet** (for smooth digital decluttering)

---

## 🚀 **Installation: Your Detox Setup in Minutes**

### ⚡ **One-Click Install (Recommended)**

```bash
# 🌟 Mac/Linux Users: Unleash the Magic!
./scripts/install.sh

# 💻 Windows Warriors: Activate!
scripts\install.bat
```

### 🔧 **Manual Setup (For the DIY Detoxers)**

1. **Clone & Enter**: `cd instagram-follower-manager`
2. **Fuel Up**: `pip install -r requirements.txt`
3. **Configure**: `cp examples/config.example.json config.json`
4. **Personalize**: Edit `config.json` with your deets:

```json
{
  "username": "your_serenity_username",
  "password": "your_secure_password",
  "rate_limit": {
    "min_delay": 2,
    "max_delay": 5,
    "batch_size": 10,
    "batch_delay": 30
  },
  "whitelist": ["bestie_forever", "family_love"]
}
```

---

## 🎨 **Usage: Craft Your Digital Detox Masterpiece**

### 🌟 **Basic Detox Commands**

**Remove Followers (The Big Purge)**:
```bash
python run.py --remove-followers
```

**Unfollow All (Feed Freedom)**:
```bash
python run.py --unfollow-all
```

**Ultimate Detox (Both Worlds)**:
```bash
python run.py --remove-followers --unfollow-all
```

### 🎭 **Advanced Detox Modes**

**Preview Mode (Safe Scouting)**:
```bash
python run.py --remove-followers --dry-run
```

**Limited Detox (Baby Steps)**:
```bash
python run.py --remove-followers --limit 50
```

**Protected Purge (Whitelist Wisdom)**:
```bash
python run.py --unfollow-all --use-whitelist
```

### 🎪 **Interactive Mode: Guided Detox Journey**

Run without arguments for a magical, menu-driven experience:
```bash
python run.py
```

---

## ⚙️ **Configuration: Tune Your Detox Symphony**

Dive into `config.json` to customize your cleanse:

| 🎛️ Setting | 🌟 Purpose | 🔄 Default |
|------------|------------|------------|
| `username` | Your Instagram identity | **Required** |
| `password` | Secure access key | **Required** |
| `rate_limit.min_delay` | Chill time between actions (seconds) | 2 |
| `rate_limit.max_delay` | Max relaxation pause | 5 |
| `rate_limit.batch_size` | Actions before a long break | 10 |
| `rate_limit.batch_delay` | Extended detox timeout | 30 |
| `whitelist` | Sacred accounts to spare | [] |

**💡 Pro Tip**: Adjust rate limits for a gentle detox – slower means safer and more mindful!

---

## 🛡️ **Safety Features: Your Detox Guardian Angels**

- **Rate Limiting**: Prevents spam detection – think zen meditation for your API calls.
- **Whitelist Sanctuary**: Protect cherished connections from the cleanse.
- **Dry Run Preview**: See the detox plan before committing.
- **Session Serenity**: Reuse logins to minimize stress.
- **Error Empathy**: Handles hiccups gracefully, keeping your detox on track.
- **Log Chronicles**: Detailed records of your digital journey.

---

## 📁 **File Structure: Your Detox Blueprint**

```
instagram-follower-manager/
├── 🌟 README.md                 # Your guide to serenity
├── 📜 LICENSE                   # Freedom license
├── 📦 requirements.txt          # Detox ingredients
├── 🚫 .gitignore               # Privacy protectors
├── 🎯 run.py                   # Launchpad to peace
├── 🔧 config.json              # Your personal settings
├── 📂 src/                     # Core detox engine
│   ├── 🎪 main.py              # Command center
│   └── 📱 instagram_manager/   # Magic modules
│       ├── 🏠 __init__.py       # Welcome mat
│       ├── ⚡ instagram_manager.py # Heart of the cleanse
│       └── 🛠️ utils/           # Helper wizards
│           ├── 🏠 __init__.py
│           ├── ⚙️ config.py     # Settings sorcerer
│           ├── 📝 logger.py     # Storyteller
│           └── ⏱️ rate_limiter.py # Pace keeper
├── 📚 docs/                    # Wisdom scrolls
│   ├── 🚀 START_HERE.md        # Beginner blessings
│   ├── ⚡ QUICKSTART.md         # Speed guide
│   ├── 🔒 SECURITY.md          # Safety scriptures
│   ├── 💡 EXAMPLES.md          # Inspiration gallery
│   ├── 📝 CHANGELOG.md         # Evolution tale
│   └── 🏗️ ARCHITECTURE.md      # Blueprint vision
├── 🔨 scripts/                 # Setup spells
│   ├── 🐧 install.sh           # Unix/Mac ritual
│   ├── 🪟 install.bat          # Windows ceremony
│   └── 🧪 test_installation.py # Validation charm
├── 🎨 examples/                # Template treasures
│   └── 📋 config.example.json  # Sample sanctuary
└── 📊 logs/                    # Detox diaries (auto-created)
```

---

## 📊 **Logging: Chronicle Your Detox Adventure**

Your detox journey is logged in `logs/` with timestamps. Each session creates a new tale:
- `instagram_manager_YYYYMMDD_HHMMSS.log`

Captures:
- ✅ Actions taken
- ❌ Errors encountered
- ⏱️ Rate limit pauses
- 🔐 Session secrets

---

## 🛠️ **Troubleshooting: Smooth Your Detox Path**

### 🔐 **Login Labyrinths**
- Delete `session.json`: `rm session.json`
- Verify credentials in config
- Manual login check
- 2FA? Temporarily disable (not yet supported)

### ⏱️ **Rate Limit Roadblocks**
- Boost delays in config
- Shrink batch size
- Wait 24 hours
- Detox less frequently

### 📦 **Dependency Dilemmas**
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

---

## 🌱 **Best Practices: Mindful Detox Mastery**

1. **🐢 Start Small**: `--limit 10` for gentle beginnings
2. **👀 Preview First**: `--dry-run` to scout ahead
3. **🧘 Be Patient**: Slow detox = safe detox
4. **📖 Monitor Logs**: Your detox diary
5. **💾 Backup Bliss**: Save important data
6. **⚖️ Respect Limits**: Don't tweak rate settings recklessly

---

## 🔒 **Security Notes: Protect Your Digital Sanctuary**

- 🚫 Never share `config.json`
- 🚫 Never commit secrets
- 🔐 Strong, unique passwords
- 🧪 Test on secondary accounts
- 💡 Session files hold auth tokens – guard them!

---

## ⚖️ **Legal Notice: Ethical Detox Reminder**

This tool is provided as-is for educational purposes. We're not liable for:
- 🚫 Account suspensions
- 🚫 Data loss
- 🚫 ToS violations
- 🚫 Any detox side effects

**Use mindfully and at your own risk. Digital detox is about balance!**

---

## 🤝 **Contributing: Join the Detox Community**

Contributions welcome! Fork, branch, change, test, PR. Let's build better detox tools together!

---

## 📜 **License**

MIT License - See LICENSE for freedom details.

---

## 💬 **Support**

Issues? Questions? Ideas? Create a repo issue. Let's detox together! 🌿

---

**🧘 Remember**: This tool empowers your digital detox journey. Use it to curate meaningful connections, reduce overwhelm, and reclaim your social serenity. Happy detoxing! ✨📱🚫