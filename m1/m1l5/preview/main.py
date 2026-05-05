import os
import random
import discord
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

lista_mem = os.listdir('images')
#print(lista_mem)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    # with open('images/mem1.png', 'rb') as f:
    #     #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
    #     picture = discord.File(f)
    img_name = random.choice(lista_mem)
    with open(f'images/{img_name}', 'rb') as f:
            picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Sempre que a requisição de pato é chamada, o programa chama a função **get_duck_image_url**.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

bot.run("TOKEN")