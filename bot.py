import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_member_join(member):
    if member.guild.system_channel:
        await member.guild.system_channel.send(f"أهلاً بك {member.mention} في **SLAYER CITY**!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.strip() == "سلام":
        await message.channel.send("وعليكم السلام، أهلاً بك في SLAYER SYSTEM!")
    await bot.process_commands(message)

token = os.environ.get("DISCORD_TOKEN")
bot.run(token)
