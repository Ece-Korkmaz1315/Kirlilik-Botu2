import discord
import os
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='*', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir geri dönüşüm botuyum!')
@bot.command()
async def merhaba(ctx):
    await ctx.send("merhaba")
@bot.command()
async def petşişe(ctx):
    liste = os.listdir("gorsellerpetsise")
    resim = random.choice(liste)
    with open(f'gorsellerpetsise/{resim}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)
    await ctx.send("Bu şekilde bir pet şişeyi tekrar kullanabilirsin.")
@bot.command()
async def kagit(ctx):
    liste2 = os.listdir("gorsellerkagit")
    resim2 = random.choice(liste2)
    with open(f'gorsellerkagit/{resim2}', 'rb') as f:
        picture2 = discord.File(f)
    await ctx.send(file=picture2)
    await ctx.send("Bu şekilde bir kağıdı tekrar kullanabilirsin.")

bot.run("")