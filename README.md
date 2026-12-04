# Manga Discord Bot

A Discord bot that tells your server when a new manga chapter is out.

Every 10 minutes it checks [MangaKatana](https://mangakatana.com) for the chapter you're waiting for. When it appears, the bot posts a message in the channel you picked.

## Commands

| Command | What it does |
| --- | --- |
| `/set_channel #channel` | Choose where notifications go. Needs the **Manage Server** permission. |

Channel choices are saved to `channels.json`, so they survive a restart.

## Setup

1. Create a bot in the [Discord Developer Portal](https://discord.com/developers/applications), turn on the **Message Content** intent, and invite it to your server.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set your bot token as an environment variable:

   ```bash
   # macOS / Linux
   export DISCORD_TOKEN=your-token-here
   # Windows PowerShell
   $env:DISCORD_TOKEN="your-token-here"
   ```

4. Run it:

   ```bash
   python index.py
   ```

## Configuration

At the top of `index.py`:

- `MANGA_TITLE`: the manga to watch (default: One Piece)
- `TARGET_CHAPTER`: the chapter number to wait for

## Built with

Python, [Pycord](https://pycord.dev), [mangakatana](https://pypi.org/project/mangakatana/)
