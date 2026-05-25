# MuDo

Programa simple en Python para selfhostear un downloader de canciones de YouTube directamente desde Telegram y descargarlas desde cualquier lugar en tu equipo o teléfono, pudiendo escuchar tus canciones favoritas de manera offline.

>[!WARNING]
>Si se quiere descargar una canción y pesa más de 50 MB, no se enviará debido al tamaño máximo permitido por Telegram.
>Este programa, de momento, está hecho para que solamente funcione con el usuario cuyo **CHAT ID** se ha almacenado en el archivo **.env**.

---

## Estructura

```md
├── downloader.py // Ejecutar para activar el downloader
├── Downloaded // Almacena las canciones descargadas
├── Sended // Almacena las canciones enviadas para luego eliminarlas
├── functions.py // Funciones utilizadas por el bot
├── requirements.txt // Librerías de Python necesarias
├── .env.example // Ejemplo para almacenar el token y el chat id
└── yt-dlp // Binario para descargar las canciones
```

## Requisitos

- Tener descargado el binario de yt-dlp
- Descargar **Deno** para evitar warnings (aunque puede funcionar sin él) y añadirlo al PATH (se hace automáticamente con el instalador oficial)
- Un entorno virtual de Python para evitar problemas con el sistema operativo
- Un **bot** de **Telegram**
- El user chat id

## Setup

```bash
$ python3 -m venv venv

$ source venv/bin/activate

$ pip install -r requirements.txt

# Install deno
$ curl -fsSL https://deno.land/install.sh | sh

$ python3 downloader.py
```
