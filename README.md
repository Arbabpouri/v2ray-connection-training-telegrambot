🌐 **English** · [فارسی](README.fa.md)

# V2Ray Connection Training Telegram Bot

A Persian-language Telegram bot built with **Telethon** and **SQLAlchemy** for delivering V2Ray/VPN connection tutorials across Windows, Android, and iOS, verifying channel membership, and rewarding users with subscription configs through a referral system.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telegram-Telethon-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-D71F00)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

## Features

- **Force-Join Channel Verification**: Verifies membership across all configured Telegram channels (`BotConfigs.CHANNELS`) before granting access; automatically drops channels where the bot lacks admin permissions and notifies the admin.
- **Start Menu & Referral Deep Linking**: Handles `/start` and `/start <inviter_id>` deep links, fetches welcome media from a configured Telegram channel post, and displays the main inline menu.
- **Multi-Platform Connection Guides**: Provides an interactive inline guide menu with video/media tutorials fetched from Telegram channel posts and client download links for:
  - **Windows** (`v2rayN`)
  - **Android** (`v2rayNG`)
  - **iOS** (`V2Box`)
  - Additional tutorial callbacks for IPv6 APN configuration (`_ipv6`, `_ipv2`) and manual subscription import (`_add2`).
- **Referral & VIP Reward System**: Generates personal invite links paired with a referral banner (`bot/referral.jpg`), credits the inviter (`+1` balance) when the referred user joins required channels, notifies the inviter, and redeems `REFERRALS_REQUIRED` points for a VIP subscription link.
- **SQLite Persistence**: Stores user IDs, phone numbers, referral balances, activation status, and inviter relationships in `database.db` via SQLAlchemy ORM.
- **Iranian Contact Verification**: Validates shared Telegram contacts (`MessageMediaContact`) against Iranian prefixes (`+98`, `98`, `0098`) and sender identity.
- **Admin Broadcast (`/send`)**: Allows the configured admin to reply to any message with `/send` to broadcast it to all registered users with rate-limit pacing and `FloodWaitError` handling.

## Tech Stack

- **Language**: Python 3.10+ (uses `match`/`case` structural pattern matching and PEP 604 union types)
- **Telegram Client**: [Telethon](https://github.com/LonamiWebs/Telethon)
- **ORM / Database**: [SQLAlchemy](https://www.sqlalchemy.org/) + SQLite

## Project Structure

```text
v2ray-connection-training-telegrambot/
├── bot/
│   ├── database.py      # SQLAlchemy Base, User model, and SQLite engine setup
│   ├── main.py          # BotConfigs, Telethon client, handlers, and bot entrypoint
│   └── referral.jpg     # Image sent with user referral links
├── .gitignore
├── README.fa.md
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Telegram API credentials (`API_ID`, `API_HASH`) from [my.telegram.org](https://my.telegram.org)
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Arbabpouri/v2ray-connection-training-telegrambot.git
   cd v2ray-connection-training-telegrambot
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install the required packages:

   ```bash
   pip install telethon sqlalchemy
   ```

## Configuration

All settings are defined in the `BotConfigs` class inside [`bot/main.py`](bot/main.py). Update the values below before running the bot:

| Key | Description |
| --- | --- |
| `SESSION_NAME` | Telethon session filename (default: `"Bot"`). |
| `API_ID` | Numeric Telegram API ID from `my.telegram.org`. |
| `API_HASH` | Telegram API hash from `my.telegram.org`. |
| `BOT_TOKEN` | Bot token obtained from `@BotFather`. |
| `BOT_USERNAME` | Bot username without `@`, used to build referral links. |
| `REFERRALS_REQUIRED` | Number of verified referrals needed to unlock the VIP config (default: `5`). |
| `START_MEDIA` | Telegram channel post URL (`https://t.me/c/<channel_id>/<post_id>`) used as the `/start` banner media. |
| `REFERRAL_IMAGE` | Path to the referral image sent with invite links (default: `./referral.jpg`). |
| `MEDIAS` | Mapping of tutorial keys (`windows`, `android`, `ios`, `ipv6`, `add2`, `ipv2`) to lists of Telegram post URLs. |
| `START_CAPTION` | Persian caption sent on `/start` and main menu return. |
| `HELP_CAPTION` | Persian caption with download links for `v2rayNG`, `V2Box`, and `v2rayN`. |
| `IPV_CAPTION`, `ADD_CAPTION`, `IPV2_CAPTION` | Persian captions for iOS IPv6 APN, manual import, and Android IPv6 APN guides. |
| `CHANNELS` | List of numeric Telegram channel IDs required for force-join verification (bot must be an admin). |
| `ADMIN` | Numeric Telegram user ID permitted to use `/send` and receive channel-admin alerts. |

> **Note:** `bot/main.py` loads `database.py` via a local import and references `./referral.jpg` and `sqlite:///database.db` relative to the working directory, so run the bot from inside the `bot/` directory.

## Usage

Run the bot from the `bot/` directory:

```bash
cd bot
python main.py
```

On first run, `database.db` is created automatically in `bot/` if it does not already exist.

### Bot Commands & Interactions

| Command / Action | Who | Description |
| --- | --- | --- |
| `/start` | Users | Checks channel membership, registers the user, and opens the main menu. |
| `/start <user_id>` | Users | Registers the user with `<user_id>` recorded as `invited_by`. |
| Inline Menu Buttons | Users | Access connection guides (`windows_help`, `android_help`, `ios_help`), referral link generation (`referral`), and VIP config redemption (`vip_config`). |
| `/send` *(reply to a message)* | Admin (`BotConfigs.ADMIN`) | Broadcasts the replied-to message to every user stored in `database.db`. |
