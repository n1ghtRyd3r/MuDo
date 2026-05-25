

from telegram.ext import ApplicationBuilder, CommandHandler # Build bot and handle chats
from telegram import Update # Stay alert for incoming messages 
from functions import *
import os
import subprocess

def bot():
        var_bot = ApplicationBuilder().token(str_TOKEN).build()


        var_bot.add_handler( CommandHandler("start", hola) )
        var_bot.add_handler( CommandHandler("download", download) )
        var_bot.add_handler( CommandHandler("help", opciones) )

        var_bot.run_polling(allowed_updates=Update.ALL_TYPES)



try:
    dir_Downloaded = os.path.exists("Downloaded") # Check if the directory to save downloaded songs exists
    dir_Sended = os.path.exists("Sended") # Check if the directory to save sended song before remove them from history exists
    file_env = os.path.exists(".env") # User ID chat & Telegram Bot Token
    bin_ytdlp = os.path.exists("yt-dlp")
    

    if dir_Downloaded & dir_Sended & file_env:
        bot()
    else:
        print("Verificando estructura de carpetas")
        match dir_Downloaded:
            case False:
                os.mkdir("Downloaded")
        match dir_Sended:
            case False:
                os.mkdir("Sended")
        match file_env:
            case False:
                print("Te falta el archivo con las variables de entorno. Mira el archivo .env.example para guiarte")
        match bin_ytdlp:
            case False:
                print("Te falta el binario de yt-dlp. Descargalo del repo oficial: https://github.com/yt-dlp/yt-dlp")

    try:
        bin_deno = subprocess.check_output(f"which deno",shell=True,text=True).strip()
    except:
        print("No se ha encontrado deno, es necesario para evitar warnings pero puede seguir funcionando. Descargalo de la página oficial:  \n  - https://github.com/yt-dlp/yt-dlp/wiki/EJS#deno \n  - https://docs.deno.com/runtime/getting_started/installation/)")
    
except:
      print("Error setting up the environment")