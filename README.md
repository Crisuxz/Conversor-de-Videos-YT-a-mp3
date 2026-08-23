<div align="center">
  <h1>🎧 Conversor de Videos YT a MP3</h1>
  <p><i>Una herramienta de escritorio moderna, minimalista y fluida para descargar audios y playlists de YouTube con vista previa automatizada.</i></p>

  ![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white)
  ![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-darkgreen?style=for-the-badge)
  ![yt-dlp](https://img.shields.io/badge/Engine-yt--dlp-red?style=for-the-badge&logo=youtube)
  ![FFmpeg](https://img.shields.io/badge/Audio-FFmpeg-black?style=for-the-badge&logo=ffmpeg)
</div>

---

## 📌 Descripción

**Conversor de Videos YT a MP3** es una aplicación de escritorio diseñada para simplificar la descarga de música y audios desde YouTube. Destaca por un sistema inteligente que **carga automáticamente la miniatura y el título** del video en cuanto pegas el enlace, garantizando una experiencia de usuario fluida, rápida y sin clics innecesarios.

## ✨ Características Principales

| Característica | Descripción |
| :--- | :--- |
| ⚡ **Vista Previa Automática** | Detecta el enlace pegado e inmediatamente muestra la miniatura y el título, validando el video sin necesidad de botones extra. |
| 🎨 **Interfaz Moderna** | Construida con `CustomTkinter` para un diseño elegante con bordes redondeados y modo oscuro/claro adaptable. |
| 📂 **Gestor de Directorios** | Selecciona visualmente dónde guardar tus archivos (por defecto en tu carpeta de *Descargas*). |
| 🎶 **Soporte para Playlists** | Descarga listas de reproducción completas organizándolas automáticamente en carpetas exclusivas. |
| 🛡️ **Rendimiento Asíncrono** | Utiliza `Threading` y técnicas de `Debounce` para evitar que la aplicación se congele durante la búsqueda o descarga. |
| 🎵 **Conversión a MP3** | Transforma el archivo descargado a un MP3 de alta calidad (192kbps) mediante FFmpeg. |

---

## 🛠️ Requisitos Previos

Para ejecutar este proyecto desde el código fuente, asegúrate de tener instalado:

1. **Python 3.7** o superior.
2. **FFmpeg**: Es el motor encargado de la conversión.
   - 🪟 **Windows**: Descargar desde [gyan.dev](https://www.gyan.dev/ffmpeg/builds/), extraer y agregar la carpeta `bin` a las **Variables de Entorno (PATH)**.
   - 🐧 **Linux**: `sudo apt install ffmpeg`
   - 🍎 **macOS**: `brew install ffmpeg`

---

## 📦 Instalación y Configuración

1. **Clona el repositorio** o descarga los archivos fuente:
   ```bash
   git clone [https://github.com/tu-usuario/Conversor-de-Videos-YT-a-mp3.git](https://github.com/tu-usuario/Conversor-de-Videos-YT-a-mp3.git)
   cd Conversor-de-Videos-YT-a-mp3