import discord
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

def get_iss_position():
    url = "http://api.open-notify.org/iss-now.json"
    res = requests.get(url)
    data = res.json()

    lat = data['iss_position']['latitude']
    lon = data['iss_position']['longitude']

    return lat, lon


@bot.command()
async def iss(ctx):
    lat, lon = get_iss_position()
    await ctx.send(f"ISS Şu An Burada:\nEnlem (Latitude): {lat}\nBoylam (Longitude): {lon}")

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

bot.run("X")