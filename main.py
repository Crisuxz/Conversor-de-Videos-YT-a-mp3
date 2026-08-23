import customtkinter as ctk
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os
from pathlib import Path

# Configuración del tema de CustomTkinter
ctk.set_appearance_mode("System")  # Opciones: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")  # Opciones: "blue", "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración de la ventana principal
        self.title("YT to MP3 Pro")
        self.geometry("550x260")
        self.resizable(False, False)
        
        # Ruta de descarga por defecto (Carpeta 'Descargas' del usuario)
        self.download_path = str(Path.home() / "Downloads")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Título
        self.title_label = ctk.CTkLabel(self, text="YouTube a MP3", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(20, 10))
        
        # Entrada de URL
        self.url_entry = ctk.CTkEntry(self, placeholder_text="Pega el enlace del video o playlist aquí...", width=450)
        self.url_entry.pack(pady=10)
        
        # Marco para la selección de ruta
        self.path_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.path_frame.pack(pady=5)
        
        self.path_entry = ctk.CTkEntry(self.path_frame, width=340)
        self.path_entry.insert(0, self.download_path)
        self.path_entry.configure(state="readonly") # Solo lectura para evitar errores de escritura manual
        self.path_entry.pack(side="left", padx=(0, 10))
        
        self.browse_btn = ctk.CTkButton(self.path_frame, text="Examinar...", width=100, command=self.choose_directory)
        self.browse_btn.pack(side="left")
        
        # Botón de Descarga
        self.download_btn = ctk.CTkButton(self, text="Descargar Audio", font=ctk.CTkFont(weight="bold"), command=self.start_download)
        self.download_btn.pack(pady=(15, 5))
        
        # Etiqueta de estado
        self.status_label = ctk.CTkLabel(self, text="", text_color="gray", font=ctk.CTkFont(size=12))
        self.status_label.pack(pady=0)
        
    def choose_directory(self):
        # Abrir el explorador de archivos para elegir carpeta
        folder_selected = filedialog.askdirectory(initialdir=self.download_path)
        if folder_selected:
            self.download_path = folder_selected
            self.path_entry.configure(state="normal")
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, self.download_path)
            self.path_entry.configure(state="readonly")
            
    def start_download(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Advertencia", "Por favor, ingresa una URL válida.")
            return
            
        self.status_label.configure(text="Descargando y convirtiendo... (Puede tardar)", text_color="#d35400")
        self.download_btn.configure(state="disabled")
        
        # Ejecutamos en un hilo separado
        threading.Thread(target=self.process_download, args=(url,), daemon=True).start()
        
    def process_download(self, url):
        try:
            # Configuración de la ruta de salida basada en la carpeta seleccionada
            if 'list=' in url:
                # Crea una subcarpeta con el nombre de la playlist
                outtmpl = os.path.join(self.download_path, '%(playlist_title)s', '%(title)s.%(ext)s')
            else:
                outtmpl = os.path.join(self.download_path, '%(title)s.%(ext)s')
                
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': outtmpl,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'noplaylist': False,
                'quiet': True,
                'no_warnings': True
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            # Actualizar interfaz de forma segura
            self.after(0, self.download_success)
            
        except Exception as e:
            self.after(0, self.download_error, str(e))
            
    def download_success(self):
        self.status_label.configure(text="¡Descarga completada con éxito!", text_color="#27ae60")
        self.url_entry.delete(0, "end")
        self.download_btn.configure(state="normal")
        
    def download_error(self, error_msg):
        self.status_label.configure(text="Error en la descarga", text_color="#c0392b")
        messagebox.showerror("Error", f"Ocurrió un error:\n{error_msg}")
        self.download_btn.configure(state="normal")

if __name__ == "__main__":
    app = App()
    app.mainloop()