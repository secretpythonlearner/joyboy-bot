import discord
from discord.ext import commands

# --- CONFIG ---
BOT_TOKEN = "MTUwMDczMTEyMTA2NTc4NzUxMw.GfMkrg.e1txXF7TJb7mBWOuRAPeNCYqChojPWhBLR0jdQ"
PREFIX = "!"

intents = discord.Intents.default()
intents.members = True          # Required to fetch all members
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command(name="dmall")
@commands.has_permissions(administrator=True)   # Only admins can run this
async def dm_all(ctx, *, message: str):
    """Usage: !dmall Hello everyone!"""
    guild = ctx.guild
    success, failed = 0, 0

    await ctx.send(f"📨 Sending DMs to {guild.member_count} members...")

    for member in guild.members:
        if member.bot:
            continue  # Skip other bots
        try:
            await member.send(message)
            success += 1
        except discord.Forbidden:
            failed += 1  # Member has DMs disabled

    await ctx.send(f"✅ Done! Sent: {success} | Failed (DMs closed): {failed}")

bot.run(BOT_TOKEN)