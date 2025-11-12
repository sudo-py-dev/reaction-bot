# Auto Reaction Bot

A Telegram bot that allows setting up automatic reactions to messages in groups.

## Features

- Set up automatic reactions to messages in groups
- Multi-language support
- Easy-to-use management interface
- Support for group administrators

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sudo-py-dev/reaction-bot.git
cd reaction-bot
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your credentials:
```env
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
DATABASE_URL=sqlite:///database.db
```

## Running the Bot

```bash
python main.py
```

## Usage

1. Add the bot to your group
2. Make the bot an admin in the group
3. Use the following commands:
   - `/reactions` - Update reactions list
   - `/help` - Show help

## License

MIT [LICENSE](LICENSE)

---
[עברית](README.md)
