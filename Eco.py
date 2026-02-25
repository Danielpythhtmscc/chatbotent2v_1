import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True

Ecolly = commands.Bot(command_prefix="/", intents=intents)

@Ecolly.event
async def on_ready():
    print(f"Bot conectado como: {Ecolly.user}!")

@Ecolly.command()
async def saludar(ctx):
    await ctx.send("Howdy!, soy Ecolly tu bot ecológico de confianza <:D")

@Ecolly.command()
async def despedir(ctx):
    await ctx.send("Adios!, buen día!")

@Ecolly.command()
async def contaminacion(ctx):
    await ctx.send("La contaminación ocurre cuando en un entorno ingresan elementos o sustancias que normalmente no deberían estar en él y que afectan el equilibrio del ecosistema")

@Ecolly.command()
async def solucion(ctx):
    await ctx.send("Para solucionar este problema se pueden hacer muchas cosas como: no tirar basuara a la calle, reciclar los materiales que tengamos, utilizar el papel por ambos lados o y reducir el uso de agua!")

@Ecolly.command()
async def manualidades(ctx):
    await ctx.send("Las manualidades sirven para reciclar materiales como:"
    "1.Basurero ecológico: Cualquier botella que tengas es perfecta para contener diferentes residuos plásticos y al llenarse puede  servir como ladrillo ecológico!"
    "2.Maceta ecológica: Cualquier material biodegradable con una apertura en la parte superior puede llenarse con tierra para contener una planta y así de un objeto que destruiría la vida, lo modificamos y ahora la conserva")

@Ecolly.command()
async def help_me(ctx):
    await ctx.send("Tengo muchos comandos tales como:" \
    "1.saludar" \
    "2.despedir" \
    "3.contaminacion" \
    "4.solucion" \
    "5.manualidades" \
    "6.help")
Ecolly.run("")
