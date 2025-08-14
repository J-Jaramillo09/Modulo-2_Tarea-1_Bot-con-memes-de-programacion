import discord
from discord.ext import commands
import os
import random
from dotenv import load_dotenv

load_dotenv(dotenv_path="discord_token.env")

TOKEN = os.getenv('DISCORD_TOKEN')

# Mostrar archivos disponibles en la carpeta 'images'
print(os.listdir('imagenes'))

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command(name='memes')
async def mem(ctx):
    # Lista de archivos de imagen disponibles
    imagenes = os.listdir('imagenes')
    imagen_aleatoria = random.choice(imagenes)

    # Abrimos la imagen seleccionada
    with open(f'imagenes/{imagen_aleatoria}', 'rb') as f:
        picture = discord.File(f)

    # Enviamos la imagen al canal
    await ctx.send(file=picture)

bot.run(TOKEN)

