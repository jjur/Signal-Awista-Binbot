# 🗑️ Signal Bin Reminder Bot

A simple Python script that sends waste collection reminders via Signal messenger.

## How it works

1. Downloads the ICS calendar from AWISTA Düsseldorf
2. Checks for tomorrow's collection events
3. Sends a reminder to a Signal group

## Requirements

- Python 3.10+
- [signal-cli-rest-api](https://github.com/bbernhard/signal-cli-rest-api) running and configured

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your values
```

## Usage

```bash
python bin_reminder.py
```

## Configuration

Copy `.env.example` to `.env` and configure:

| Variable | Description |
|----------|-------------|
| `SIGNAL_API_URL` | URL of your signal-cli-rest-api instance |
| `PHONE_NUMBER` | Your registered Signal phone number |
| `DEV_GROUP` | Group ID for testing |
| `PROD_GROUP` | Group ID for production |
| `ACTIVE_GROUP` | Set to `DEV_GROUP` or `PROD_GROUP` |

