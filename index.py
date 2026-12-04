import mangakatana
import discord
from discord.ext import tasks
import json
import os

TOKEN = os.getenv("DISCORD_TOKEN")
TARGET_CHAPTER = 1170
MANGA_TITLE = "One Piece"


try:
    with open("channels.json", "r") as f:
        notification_channels = json.load(f)
except FileNotFoundError:
    notification_channels = {}

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Bot(intents=intents)


def get_chapter_numbers():
    results = mangakatana.search(title=MANGA_TITLE)
    first = results[0]
    chapters = first.chapter_list()
    return [c.chapter for c in chapters]


@bot.slash_command(description="Set the channel for manga notifications")
async def set_channel(ctx, channel: discord.TextChannel):
    if ctx.author.guild_permissions.manage_guild:
        notification_channels[str(ctx.guild.id)] = channel.id
        with open("channels.json", "w") as f:
            json.dump(notification_channels, f)
        await ctx.respond(f"Notifications will be sent here: {channel.mention}")
    else:
        await ctx.respond("You need Manage Server permission to do this.")


async def main():
    for guild_id, channel_id in notification_channels.items():
        guild = bot.get_guild(int(guild_id))
        if guild:
            channel = guild.get_channel(int(channel_id))
            if channel and channel.permissions_for(guild.me).send_messages:
                await channel.send(f"{MANGA_TITLE} chapter {TARGET_CHAPTER} is out!")


@tasks.loop(minutes=10)
async def check_chapter():
    chapter_numbers = get_chapter_numbers()
    if TARGET_CHAPTER in chapter_numbers:
        await main()


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    check_chapter.start()  # Start the background task

bot.run(TOKEN)
