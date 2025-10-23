#!/usr/bin/env python3
"""
Quick test script to verify installation
Run this after installation to check if everything is set up correctly
"""

import sys
import os

# Add parent directory to path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def check_python_version():
    """Check if Python version is sufficient"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.7+)")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\n📦 Checking dependencies...")
    required = {
        'instagrapi': 'Instagram API client',
        'colorama': 'Colored output',
        'tqdm': 'Progress bars',
        'dotenv': 'Environment variables'
    }
    
    all_ok = True
    for package, description in required.items():
        try:
            __import__(package)
            print(f"   ✅ {package:15} - {description}")
        except ImportError:
            print(f"   ❌ {package:15} - {description} (MISSING)")
            all_ok = False
    
    return all_ok

def check_config_file():
    """Check if config file exists"""
    print("\n⚙️  Checking configuration...")
    if os.path.exists('config.json'):
        print("   ✅ config.json exists")
        
        # Try to load it
        try:
            import json
            with open('config.json', 'r') as f:
                config = json.load(f)
            
            # Check for example values
            if 'your_' in config.get('username', '').lower():
                print("   ⚠️  WARNING: Still using example username")
                print("      Please edit config.json with your real credentials")
                return False
            
            if 'your_' in config.get('password', '').lower():
                print("   ⚠️  WARNING: Still using example password")
                print("      Please edit config.json with your real credentials")
                return False
            
            print("   ✅ config.json appears to be configured")
            return True
            
        except Exception as e:
            print(f"   ❌ Error reading config.json: {e}")
            return False
    else:
        print("   ❌ config.json not found")
        print("      Run: cp examples/config.example.json config.json")
        print("      Then edit config.json with your credentials")
        return False

def check_utils_module():
    """Check if utils module is properly set up"""
    print("\n🔧 Checking source modules...")
    try:
        sys.path.insert(0, 'src')
        from instagram_manager import ConfigManager, setup_logger, RateLimiter
        print("   ✅ Modules loaded successfully")
        return True
    except ImportError as e:
        print(f"   ❌ Failed to import modules: {e}")
        return False

def check_main_module():
    """Check if main module exists"""
    print("\n📄 Checking main script...")
    if os.path.exists('src/main.py'):
        print("   ✅ src/main.py exists")
        return True
    else:
        print("   ❌ src/main.py not found")
        return False

def check_instagram_manager():
    """Check if instagram_manager module exists"""
    print("\n🔐 Checking Instagram manager...")
    if os.path.exists('src/instagram_manager/instagram_manager.py'):
        print("   ✅ instagram_manager.py exists")
        return True
    else:
        print("   ❌ instagram_manager.py not found")
        return False

def check_logs_directory():
    """Check if logs directory exists or can be created"""
    print("\n📝 Checking logs directory...")
    if os.path.exists('logs'):
        print("   ✅ logs/ directory exists")
        return True
    else:
        print("   ℹ️  logs/ directory will be created on first run")
        return True

def main():
    """Run all checks"""
    print("=" * 60)
    print("  Instagram Follower Manager - Installation Test")
    print("=" * 60)
    print()
    
    checks = [
        check_python_version(),
        check_dependencies(),
        check_config_file(),
        check_utils_module(),
        check_main_module(),
        check_instagram_manager(),
        check_logs_directory()
    ]
    
    print("\n" + "=" * 60)
    
    if all(checks):
        print("✅ ALL CHECKS PASSED!")
        print("\n🎉 Installation is complete and ready to use!")
        print("\n📚 Next steps:")
        print("   1. Verify your credentials in config.json")
        print("   2. Run a test: python run.py --remove-followers --dry-run --limit 5")
        print("   3. Check the documentation in README.md")
    else:
        print("❌ SOME CHECKS FAILED")
        print("\n🔧 Please fix the issues above and run this test again")
        print("\n📚 For help:")
        print("   - Check README.md")
        print("   - Check docs/QUICKSTART.md")
        print("   - Run: ./scripts/install.sh (or scripts/install.bat on Windows)")
    
    print("=" * 60)
    print()
    
    return 0 if all(checks) else 1

if __name__ == "__main__":
    sys.exit(main())
