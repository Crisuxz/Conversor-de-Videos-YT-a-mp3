<div align="center">
  <h1>🎧 YT to MP3 Converter Pro</h1>
  <p><i>Una herramienta de escritorio moderna, minimalista y segura para descargar audios y playlists de YouTube.</i></p>

  ![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white)
  ![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-darkgreen?style=for-the-badge)
  ![yt-dlp](https://img.shields.io/badge/Engine-yt--dlp-red?style=for-the-badge&logo=youtube)
  ![FFmpeg](https://img.shields.io/badge/Audio-FFmpeg-black?style=for-the-badge&logo=ffmpeg)
</div>

---

## 📌 Descripción

**YT to MP3 Converter Pro** es una aplicación de escritorio diseñada para simplificar la descarga de música y audios desde YouTube. A diferencia de las páginas web llenas de publicidad, esta herramienta ofrece una interfaz limpia, modo oscuro/claro automático, y la capacidad de procesar tanto videos individuales como listas de reproducción (playlists) completas.

## ✨ Características Principales

| Característica | Descripción |
| :--- | :--- |
| 🎨 **Interfaz Moderna** | Construida con `CustomTkinter` para un diseño elegante con bordes redondeados. |
| 📂 **Gestor de Directorios** | Selecciona visualmente dónde guardar tus archivos (por defecto en *Descargas*). |
| 🎶 **Soporte para Playlists** | Descarga listas de reproducción completas organizándolas automáticamente en carpetas. |
| ⚡ **Descarga Asíncrona** | Utiliza `Threading` para evitar que la aplicación se congele durante la descarga. |
| 🎵 **Conversión Automática** | Transforma el audio al formato MP3 en alta calidad (192kbps) gracias a FFmpeg. |

---

## 🛠️ Requisitos Previos

Para ejecutar este proyecto, asegúrate de tener instalado:

1. **Python 3.7** o superior.
2. **FFmpeg**: Es el motor encargado de la conversión a MP3.
   - 🪟 **Windows**: Descargar desde [gyan.dev](https://www.gyan.dev/ffmpeg/builds/), extraer y agregar la carpeta `bin` a las **Variables de Entorno (PATH)**.
   - 🐧 **Linux**: `sudo apt install ffmpeg`
   - 🍎 **macOS**: `brew install ffmpeg`

---

## 📦 Instalación y Configuración

1. **Clona el repositorio** o descarga los archivos fuente:
   ```bash
   git clone https://github.com/tu-usuario/yt-to-mp3-pro.git
   cd Conversor-de-Videos-YT-a-mp3
   ```

2. **(Opcional pero recomendado)** Crea un entorno virtual:
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```

3. **Instala las dependencias necesarias**:
   ```bash
   pip install yt-dlp customtkinter
   ```

---

## 🚀 Uso

Inicia la aplicación ejecutando el script principal desde tu terminal:

```bash
python main.py
```

1. **Pega la URL**: Ingresa el enlace del video o de la playlist de YouTube en el campo de texto.
2. **Elige la ruta (Opcional)**: Si deseas guardar las canciones en un lugar específico, haz clic en "Seleccionar Carpeta".
3. **Descarga**: Presiona "Descargar MP3" y observa el estado en la parte inferior de la ventana.

> **Nota para Playlists:** Si descargas una lista de reproducción, el programa creará automáticamente una carpeta con el nombre de la playlist dentro del directorio que hayas seleccionado.

---

## 👨‍💻 Autor

**Cristian Alexis Figueroa Vega**  
*Estudiante de Ingeniería de Software*  
Universidad de Colima

---

<div align="center">
  <sub>Desarrollado con fines educativos y de uso personal. Uso libre</sub>
</div>