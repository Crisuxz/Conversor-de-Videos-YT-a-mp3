import customtkinter as ctk
from tkinter import messagebox, filedialog
import yt_dlp
import threading
import requests
from PIL import Image
from io import BytesIO
import os

# --- Configuración Base ---
ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue")

class YtToMp3App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("YT to MP3 Converter Pro")
        self.geometry("500x500")
        self.resizable(False, False)
        
        self.download_path = os.path.join(os.path.expanduser('~'), 'Downloads')
        self.timer_id = None 

        # --- Widgets ---
        self.title_label = ctk.CTkLabel(self, text="YT to MP3 Pro 🎧", font=("Segoe UI", 24, "bold"))
        self.title_label.pack(pady=(20, 10))

        self.url_var = ctk.StringVar()
        self.url_var.trace_add("write", self.on_url_change)

        self.url_entry = ctk.CTkEntry(self, width=400, textvariable=self.url_var, placeholder_text="Pega la URL de YouTube aquí...")
        self.url_entry.pack(pady=(10, 20))

        self.thumbnail_label = ctk.CTkLabel(self, text="", width=320, height=180, fg_color="gray30", corner_radius=8)
        self.thumbnail_label.pack(pady=5)

        self.video_title_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 12), wraplength=400)
        self.video_title_label.pack(pady=5)

        self.path_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.path_frame.pack(pady=10)
        
        self.path_label = ctk.CTkLabel(self.path_frame, text=f"Ruta: {self.download_path}", font=("Segoe UI", 10))
        self.path_label.pack(side="left", padx=10)
        
        self.change_path_btn = ctk.CTkButton(self.path_frame, text="Cambiar", width=80, command=self.change_path)
        self.change_path_btn.pack(side="left")

        self.download_btn = ctk.CTkButton(self, text="Descargar MP3", command=self.download_audio_thread, state="disabled", height=40, font=("Segoe UI", 14, "bold"))
        self.download_btn.pack(pady=10)

        self.status_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 12))
        self.status_label.pack(pady=5)

    def change_path(self):
        new_path = filedialog.askdirectory(initialdir=self.download_path)
        if new_path:
            self.download_path = new_path
            self.path_label.configure(text=f"Ruta: {self.download_path}")

    # --- Lógica Automática de Vista Previa ---
    def on_url_change(self, *args):
        if self.timer_id is not None:
            self.after_cancel(self.timer_id)
        
        self.timer_id = self.after(400, self.evaluate_url)

    def evaluate_url(self):
        url = self.url_var.get().strip()
        
        if "youtube.com" in url or "youtu.be" in url:
            self.status_label.configure(text="Buscando información...", text_color="#f39c12")
            self.download_btn.configure(state="disabled")
            threading.Thread(target=self.fetch_video_info, args=(url,), daemon=True).start()
        else:
            self.update_preview_ui(None, "")
            self.status_label.configure(text="")
            self.download_btn.configure(state="disabled")

    def fetch_video_info(self, url):
        try:
            ydl_opts = {'quiet': True, 'extract_flat': 'in_playlist'}
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Detectar si es una playlist creada por usuario (PL)
                is_playlist = "list=PL" in url and 'entries' in info
                
                if is_playlist:
                    # Si es playlist, intentamos obtener el título de la lista
                    title = info.get('title', 'Playlist sin título')
                    # Para la miniatura, usamos la del primer video de la lista
                    first_entry = info['entries'][0] if len(info['entries']) > 0 else {}
                    thumb_url = first_entry.get('thumbnail')
                    if not thumb_url and first_entry.get('thumbnails'):
                        thumb_url = first_entry['thumbnails'][-1].get('url')
                else:
                    # Si es un video normal (o mix que tratamos como individual)
                    if 'entries' in info and len(info['entries']) > 0:
                        info = info['entries'][0]
                    
                    title = info.get('title', 'Video Desconocido')
                    thumb_url = info.get('thumbnail')
                    if not thumb_url and info.get('thumbnails'):
                        thumb_url = info['thumbnails'][-1].get('url')

                if thumb_url:
                    response = requests.get(thumb_url)
                    img_data = Image.open(BytesIO(response.content)).convert("RGB")
                    ctk_image = ctk.CTkImage(light_image=img_data, dark_image=img_data, size=(320, 180))
                    
                    self.after(0, self.update_preview_ui, ctk_image, title)
                else:
                    self.after(0, self.update_preview_ui, None, title)

        except Exception:
            self.after(0, lambda: self.status_label.configure(text="Error: Enlace no válido.", text_color="#c0392b"))
            self.after(0, lambda: self.update_preview_ui(None, ""))
            self.after(0, lambda: self.download_btn.configure(state="disabled"))

    def update_preview_ui(self, image, title):
        if image:
            self.thumbnail_label.configure(image=image, text="")
        else:
            text_to_show = "Sin miniatura" if title else ""
            self.thumbnail_label.configure(image="", text=text_to_show)
            
        self.video_title_label.configure(text=title)
        if title:
            self.status_label.configure(text="¡Información cargada!", text_color="#27ae60")
            self.download_btn.configure(state="normal") 

    # --- Lógica de Descarga Automatizada ---
    def download_audio_thread(self):
        url = self.url_var.get().strip()
        if not url: return

        download_playlist = "list=PL" in url

        self.status_label.configure(text="Descargando y convirtiendo...", text_color="#d35400")
        self.download_btn.configure(state="disabled")
        
        threading.Thread(target=self.process_download, args=(url, download_playlist), daemon=True).start()

    def process_download(self, url, download_playlist):
        try:
            if download_playlist:
                output_template = os.path.join(self.download_path, '%(playlist_title)s', '%(title)s.%(ext)s')
            else:
                output_template = os.path.join(self.download_path, '%(title)s.%(ext)s')

            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': output_template,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'noplaylist': not download_playlist, 
                'quiet': True,
                'no_warnings': True
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            self.after(0, lambda: self.status_label.configure(text="¡Descarga completada con éxito!", text_color="#27ae60"))
            
        except Exception as e:
            self.after(0, lambda: self.status_label.configure(text="Error en la descarga", text_color="#c0392b"))
            self.after(0, lambda: messagebox.showerror("Error", f"Ocurrió an error:\n{str(e)}"))
        finally:
            self.after(0, lambda: self.download_btn.configure(state="normal"))
            self.after(0, lambda: self.url_var.set("")) 

if __name__ == "__main__":
    app = YtToMp3App()
    app.mainloop()