from datetime import datetime # For logs
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes # Build bot and handle chats
from telegram import Update # Stay alert for incoming messages 
import re # For checking url format
import os # System calls and file handler
import subprocess # System calls
from dotenv import load_dotenv
load_dotenv()

int_ID = int(os.getenv("int_ID"))
str_TOKEN = os.getenv("str_TOKEN")

def is_root(update):
    int_userID = update.message.from_user.id # Almacenamos el ID del usuario 
    if int_ID == int_userID:
        return True
    else:
        return False
    

# Funcion /start
async def hola(update:Update, context:ContextTypes):
    root_func=is_root(update)
    str_message = update.message.text # Almacenamos el mensaje enviado por el usuario 

    if root_func:
        list_responses = ["GUAU GUAU","GILIPOLLAS"] # Lista con posibles respuestas
        int_logs = int # Variable que almacena la respuesta del bot para mostrarla en los logs

        if "Perro" in str_message: # Si el comando start va acompañado de Perro
            await update.message.reply_text(list_responses[0]) # Enviamos la respuesta esperada
            int_logs = 0 # Almacenamos 
        else:
            await update.message.reply_text(list_responses[1])
            int_logs = 1

        print(f"[{datetime.now()}] USER [{update.message.chat.username}] SEND [{str_message}] --> RESPONSE [{list_responses[int_logs]}]")
    else:
        no_root = "QUIEN COHONES ERES FRIKI, FUERA DE AQUÍ"
        await update.message.reply_text(no_root)
        print(f"[ALERT] -- [{datetime.now()}] USER [{update.message.chat.username}] SEND [{str_message}] --> RESPONSE [{no_root}]")


# Funcion /download
async def download(update:Update, context:ContextTypes.DEFAULT_TYPE):
    root_func=is_root(update)
    ## str_message = update.message.text # Almacenamos el mensaje enviado por el usuario 
    pattern = r'^(http(s)?:\/\/)?((w){3}.)?youtu(be|.be)?(\.com)?\/.+'
    
    try:
        str_url = context.args[0]

        if root_func:

            await update.message.reply_text("Descargando la canción")

            if re.match(pattern, str_url):
                str_songName = subprocess.check_output(f"./yt-dlp --get-title {str_url}",shell=True,text=True).strip()
                # Valid YouTube URL   
                print(f"[VALID REQ] -- [{datetime.now()}] USER [{update.message.chat.username}] SONG [{str_songName}]")
                try:
                    str_denoRoute = subprocess.check_output("which deno",shell=True,text=True).strip()
                    os.system(f"./yt-dlp -f bestaudio --extract-audio  --audio-quality 0 --js-runtimes deno:{str_denoRoute} --embed-thumbnail -o './Downloaded/%(title)s.%(ext)s' {str_url} > /dev/null")
                    
                except:
                    print("Error al descargar la canción")

                list_songs = os.listdir("Downloaded")
                try:

                    for _ in list_songs:

                        await update.message.reply_text("Descarga finalizada")
                        await update.message.reply_document(document=f"Downloaded/{_}") # Enviamos la canción     
                        os.rename(f"Downloaded/{_}", f"Sended/{_}") # Movemos la canción enviada al directorio de canciones enviadas
                except:
                    await update.message.reply_text("Error al enviar las canciones descargadas")

                try:
                    list_sended = os.listdir("Sended")
                    for _ in list_sended:
                        os.remove(f"Sended/{_}")
                except:
                    await update.message.reply_text("Error al eliminar las canciones descargadas")
            else:
                print(f"[INVALID REQ] -- [{datetime.now()}] USER [{update.message.chat.username}] URL [{str_url}]")
        else:
            print(f"[ILLEGAL ACCESS] -- [{datetime.now()}] USER [{update.message.chat.username}]")

    except:
        await update.message.reply_text("# Formato \n /download https://url")

 # Funcion /help
async def opciones(update:Update, context:ContextTypes.DEFAULT_TYPE):
    if is_root(update):
        await update.message.reply_text("Opciones Disponibles: \n  - /help \n  - /start \n  - /download")
    else:
        await update.message.reply_text("FUERA DE AQUÍ FRIKI")