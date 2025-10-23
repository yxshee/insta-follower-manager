# System Architecture

## Component Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Instagram Manager                       │
│                    Complete Architecture                     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                         User Layer                           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────┐
        │          main.py                    │
        │    • CLI argument parsing           │
        │    • User interaction              │
        │    • Workflow orchestration        │
        └─────────────────────────────────────┘
                      │
                      ▼
        ┌─────────────────────────────────────┐
        │      instagram_manager.py           │
        │    • Core business logic           │
        │    • API interactions              │
        │    • Follower/following management │
        └─────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   config.py │ │  logger.py  │ │rate_limiter.│
│             │ │             │ │     py      │
│ • Load JSON │ │ • File logs │ │ • Delays    │
│ • Validate  │ │ • Console   │ │ • Batching  │
│ • Get values│ │ • Format    │ │ • Stats     │
└─────────────┘ └─────────────┘ └─────────────┘
                      │
                      ▼
        ┌─────────────────────────────────────┐
        │          instagrapi                  │
        │    Instagram API Client Library      │
        └─────────────────────────────────────┘
                      │
                      ▼
        ┌─────────────────────────────────────┐
        │       Instagram API                  │
        │    (External Service)               │
        └─────────────────────────────────────┘
```

## Data Flow

```
1. User Input
   ├── Command line arguments
   ├── Configuration file (config.json)
   └── Interactive prompts
          │
          ▼
2. Configuration Loading
   ├── Parse JSON
   ├── Validate credentials
   └── Load rate limits
          │
          ▼
3. Authentication
   ├── Load session (if exists)
   ├── Login to Instagram
   └── Save session
          │
          ▼
4. Data Retrieval
   ├── Fetch followers list
   └── Fetch following list
          │
          ▼
5. Processing
   ├── Filter whitelist
   ├── Apply limits
   └── Prepare action list
          │
          ▼
6. Execution
   ├── For each account:
   │   ├── Perform action
   │   ├── Log result
   │   └── Apply rate limit
   │
   └── Show progress bar
          │
          ▼
7. Results
   ├── Summary statistics
   ├── Log file saved
   └── User notification
```

## File Interactions

```
Configuration Flow:
config.json ─────────> ConfigManager ─────────> InstagramManager
                                    └──────────> RateLimiter
                                    └──────────> Logger

Session Flow:
session.json <────────> InstagramManager <────> instagrapi
                              │
                              ▼
                        Instagram API

Logging Flow:
Logger ─────────> logs/instagram_manager_YYYYMMDD_HHMMSS.log
  │
  ├─ File Handler (Detailed logs)
  └─ Console Handler (User feedback)
```

## Module Responsibilities

### main.py
- Entry point
- CLI interface
- User confirmations
- Workflow coordination
- Error handling (top level)

### instagram_manager.py
- Instagram API interactions
- Login/session management
- Follower removal logic
- Following/unfollowing logic
- Account information retrieval

### utils/config.py
- Load configuration file
- Validate required fields
- Provide config getters
- Handle nested configs

### utils/logger.py
- Set up file logging
- Set up console logging
- Format log messages
- Manage log directory

### utils/rate_limiter.py
- Calculate delays
- Track action count
- Implement batch logic
- Provide statistics

## Security Layers

```
┌─────────────────────────────────────────┐
│         User Credentials Layer          │
│  • Stored locally in config.json       │
│  • Never transmitted except to Instagram│
└─────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│         Session Management Layer        │
│  • Encrypted session tokens            │
│  • Stored in session.json              │
│  • Reused to minimize logins           │
└─────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│         Rate Limiting Layer             │
│  • Prevent spam detection              │
│  • Mimic human behavior                │
│  • Configurable delays                 │
└─────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│         API Communication Layer         │
│  • Direct to Instagram only            │
│  • HTTPS encrypted                     │
│  • No third-party servers              │
└─────────────────────────────────────────┘
```

## Error Handling Flow

```
Exception Occurs
      │
      ▼
┌──────────────────┐
│ Specific Handler │
│  • LoginRequired │
│  • RateLimit     │
│  • Challenge     │
│  • ClientError   │
└──────────────────┘
      │
      ├─────> Log Error
      │
      ├─────> User Notification
      │
      └─────> Graceful Recovery
              or Exit
```

## Execution Modes

### 1. Dry Run Mode
```
User Input
    │
    ▼
Load Config ───> Login ───> Fetch Data ───> Filter
    │                                          │
    └──────────────────────────────────────────┴───> Preview
                                                        │
                                                        ▼
                                                   No Actions
                                                   Log Preview
```

### 2. Normal Execution
```
User Input
    │
    ▼
Load Config ───> Login ───> Fetch Data ───> Filter
    │                                          │
    ▼                                          ▼
Confirm? ─No──> Exit                      Whitelist
    │                                          │
   Yes                                         ▼
    │                                     Apply Limit
    │                                          │
    └──────────────────────────────────────────┤
                                               ▼
                                        For Each Item:
                                        ├─ Execute Action
                                        ├─ Rate Limit
                                        ├─ Log Result
                                        └─ Update Progress
                                               │
                                               ▼
                                        Show Results
```

### 3. Interactive Mode
```
Start
  │
  ▼
Show Menu
  │
  ├─> Remove Followers ──┐
  ├─> Unfollow All ──────┤
  ├─> Both ──────────────┤
  ├─> View Info ─────────┼──> Get Options
  └─> Exit               │    ├─ Whitelist?
                         │    ├─ Dry run?
                         │    └─ Limit?
                         │         │
                         └─────────┴──> Execute
```

## Rate Limiting Strategy

```
Action 1 ─┬─> Random Delay (min_delay to max_delay)
Action 2 ─┤
   ...    │
Action N ─┴─> Batch Complete?
              │
              ├─ No ──> Continue
              │
              └─ Yes ──> Long Delay (batch_delay)
                         │
                         └──> Reset Counter
                              Continue
```

## Session Management

```
First Run:
Login ──> Save Session ──> Use Session

Subsequent Runs:
Load Session ──> Valid? ──┬─ Yes ──> Use Session
                          │
                          └─ No ──> New Login
                                    Save Session
```

## Logging Strategy

```
Event Occurs
     │
     ├──> Console Handler
     │    └─> INFO and above
     │        (User-friendly messages)
     │
     └──> File Handler
          └─> DEBUG and above
              (Detailed technical info)
```

## Component Dependencies

```
main.py
  ├─ Depends on: instagram_manager.py
  ├─ Depends on: utils (all)
  └─ Depends on: argparse, sys

instagram_manager.py
  ├─ Depends on: instagrapi
  ├─ Depends on: utils.rate_limiter
  ├─ Depends on: utils.logger
  └─ Depends on: tqdm

utils/config.py
  └─ Depends on: json, os

utils/logger.py
  └─ Depends on: logging, datetime, os

utils/rate_limiter.py
  └─ Depends on: time, random, logging
```

## Installation Process

```
Run install.sh / install.bat
           │
           ├─> Check Python
           │   └─> Exit if missing
           │
           ├─> Check pip
           │   └─> Exit if missing
           │
           ├─> Install dependencies
           │   └─> requirements.txt
           │
           ├─> Create config.json
           │   └─> From config.example.json
           │
           └─> Create logs/ directory
               │
               └─> Success!
```

## User Journey

```
1. Installation
   └─> Run install script

2. Configuration
   └─> Edit config.json

3. Testing
   └─> Run with --dry-run

4. Small Batch
   └─> Run with --limit 10

5. Review
   └─> Check logs

6. Full Execution
   └─> Run without limits

7. Monitor
   └─> Check logs and account
```

---

This architecture ensures:
- ✅ Separation of concerns
- ✅ Maintainability
- ✅ Security
- ✅ User safety
- ✅ Error resilience
- ✅ Logging and monitoring
- ✅ Rate limiting
- ✅ Session management
