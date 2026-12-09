import discord
from logic import Tip
from discord.ext import commands
description="Enseña sobre formas de reciclar y ahorro"
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix="#",description=description,intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command(description="Manda un tip aleatorio sobre reciclar o reutilizar")
async def tip(ctx):
    await ctx.send(Tip())

bot.run("Token_Va_Aqui")
