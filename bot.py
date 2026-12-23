# discord.py kütüphanesini projeye dahil eder
import discord
# Bot sınıfı ve !komutları için commands modülünü dahil eder
from discord.ext import commands

# Mesaj içeriğini okuyabilmek için tüm intentleri açar
intents = discord.Intents.all()

# Client sınıfı: Discord'a bağlanan temel yapıdır
client = discord.Client(intents=intents)

# Bot sınıfı: ! ile başlayan komutları kolayca yazmayı sağlar
bot = commands.Bot(command_prefix="!", intents=intents)

# Bot Discord'a başarıyla bağlanınca bu fonksiyon çalışır
@bot.event
async def on_ready():
    print(f"{bot.user} giriş yaptı | Client sınıfı: {type(client).__name__}")

# !yardım yazılınca kısa bir yardım mesajı gönderir
@bot.command(name="yardım")
async def yardim(ctx):
    await ctx.send("Yardım için !komutlar yazabilirsin.")

# !komutlar yazılınca bottaki komutları listeler
@bot.command(name="komutlar")
async def komutlar(ctx):
    await ctx.send("Komutlar:\n!yardım - kısa yardım mesajı\n!komutlar - komut listesini gösterir")

# Botu token ile çalıştırır. TOKENINI_BURAYA_YAZ yerine kendi tokenini yaz
bot.run("tokenim") 
