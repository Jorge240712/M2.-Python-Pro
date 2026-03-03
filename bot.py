import discord
from discord.ext import commands
import datetime
import yt_dlp
import random
import requests
import os

# Intents
intents = discord.Intents.default()
intents.message_content = True

# Crear bot con prefijo $
bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

# --- COMANDOS SIMPLES ---
@bot.command()
async def hello(ctx):
    await ctx.send("Hola!")

@bot.command()
async def bye(ctx):
    await ctx.send("Adiós 🙂")

@bot.command()
async def como_estas(ctx):
    await ctx.send("Bien, gracias por preguntar.")

@bot.command()
async def joke(ctx):
    await ctx.send("¿Por qué los carpinteros nunca se estresan? Porque siempre encuentran una solución a mano")

@bot.command()
async def animales(ctx):
    img_name = random.choice(os.listdir('M1.L3/animal'))
    with open(f'M1.L3/animal/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def programacion(ctx):
    img_name = random.choice(os.listdir('M1.L3/programacion'))
    with open(f'M1.L3/programacion/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

# --- COMANDOS DE JUEGOS Y UTILIDADES ---
@bot.command()
async def extra(ctx, category):
    category = category.lower()
    if category == "joke":
        await ctx.send("¿Por qué los carpinteros nunca se estresan? Porque siempre encuentran una solución a mano")
    elif category == "adivinanza":
        await ctx.send(
            "Soy pequeño pero poderoso,\nsi me olvidás todo se rompe,\nvoy al final de muchas líneas\ny en algunos lenguajes soy obligatorio.\nRespuesta: El punto y coma."
        )
    else:
        await ctx.send("Actividad no reconocida. Prueba con 'joke' o 'adivinanza'.")

@bot.command()
async def time(ctx):
    now = datetime.datetime.now()
    await ctx.send(f"La hora actual es: {now.strftime('%H:%M:%S')}")

@bot.command()
async def video(ctx, *, busqueda: str):
    opciones = {"quiet": True, "default_search": "ytsearch1", "noplaylist": True}
    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(busqueda, download=False)
        if not info or "entries" not in info or len(info["entries"]) == 0:
            await ctx.send("❌ No encontré resultados.")
            return
        video_data = info["entries"][0]
        await ctx.send(f"🎬 **Encontré esto:**\n{video_data['webpage_url']}")

@bot.command()
async def ppt(ctx):
    await ctx.send("¿Piedra, papel o tijera? Escribe tu opción: 🪨 📄 ✂️")
    opciones = ['piedra', 'papel', 'tijera']
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.lower() in opciones

    msg = await bot.wait_for('message', check=check)
    user_choice = msg.content.lower()
    bot_choice = random.choice(opciones)

    if user_choice == bot_choice:
        await ctx.send(f"Empate. Ambos elegimos **{bot_choice}**. 🤝")
    elif (user_choice == 'piedra' and bot_choice == 'tijera') or \
         (user_choice == 'papel' and bot_choice == 'piedra') or \
         (user_choice == 'tijera' and bot_choice == 'papel'):
        await ctx.send(f"¡Ganaste! Yo elegí **{bot_choice}**. 🏆")
    else:
        await ctx.send(f"Perdiste. Yo elegí **{bot_choice}**. 👻")

def get_dog_image_url():    
    url = 'https://dog.ceo/api/breeds/image/random'
    res = requests.get(url)
    return res.json()['message']

@bot.command('dog')
async def dog(ctx):
    await ctx.send(f"¡Aquí tienes un perrito! 🐶\n{get_dog_image_url()}")

@bot.command()
async def guess(ctx):
    answer = random.randint(1, 20)
    intentos = 0
    await ctx.send('He pensado un número entre **1 y 20**. ¡Intenta adivinarlo! 🧐')
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.isdigit()

    while True:
        msg = await bot.wait_for('message', check=check)
        intentos += 1
        guess_int = int(msg.content)
        if guess_int == answer:
            await ctx.send(f'¡Felicidades! 🎉 Era el **{answer}**. Lo lograste en **{intentos}** intentos.')
            break
        elif guess_int < answer:
            await ctx.send('Es **mayor**... ⬆️')
        else:
            await ctx.send('Es **menor**... ⬇️')

bot.run("MTQ3NDUzNzcxMjg1Njk4OTg1OA.GIwbH4.fDJga3Q4scuVOISpHtng43wpbieOjh0do5JFSg")