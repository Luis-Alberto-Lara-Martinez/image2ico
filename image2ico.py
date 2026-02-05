# Tkinter: Componentes para crear la interfaz gráfica (ventana, botones, etiquetas, diálogos)
from tkinter import Tk, Button, Label, filedialog, messagebox

# Utilidades del sistema de archivos
import os, sys

# Pillow (PIL): Biblioteca para manipulación de imágenes
from PIL import Image

# Tamaños estándar para iconos
ICON_SIZES = [
    (16, 16),
    (32, 32),
    (48, 48),
    (256, 256),
    (512, 512),
]

# Variable global para almacenar la ruta de la imagen seleccionada
IMAGE_ACTUAL_PATH = None


def convertirRgba(imagen):
    """
    Convierte una imagen a modo RGBA para asegurar compatibilidad con formato ICO.

    Args:
        imagen: Objeto Image de PIL con la imagen a convertir

    Returns:
        Image: Imagen convertida a modo RGBA
    """
    # Si ya está en RGBA, no hacer nada
    if imagen.mode == "RGBA":
        return imagen

    # Convertir imágenes con transparencia (LA o P con canal alfa)
    if imagen.mode == "LA" or (imagen.mode == "P" and "transparency" in imagen.info):
        return imagen.convert("RGBA")

    # Para otros modos, crear fondo blanco y pegar la imagen
    fondo = Image.new("RGBA", imagen.size, (255, 255, 255, 255))
    if imagen.mode == "P":
        imagen = imagen.convert("RGB")
    fondo.paste(imagen.convert("RGB"), (0, 0))
    return fondo


def seleccionarImagen():
    """
    Abre un diálogo para seleccionar una imagen y muestra su información.
    Activa el botón de conversión si la imagen se carga correctamente.
    """
    global IMAGE_ACTUAL_PATH

    # Abrir diálogo de selección de archivo
    ruta = filedialog.askopenfilename(
        title="Selecciona una imagen",
        filetypes=[
            ("Imágenes", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.webp"),
            ("Todos los archivos", "*.*"),
        ],
    )

    # Si no se seleccionó nada, cancelar
    if not ruta:
        return

    # Mostrar la ruta seleccionada
    labelRuta.config(text=f"Imagen seleccionada:\n{ruta}")

    # Intentar abrir y validar la imagen
    try:
        img = Image.open(ruta)
        # Mostrar información de la imagen
        labelInfo.config(
            text=f"Formato: {img.format} | Modo: {img.mode} | Tamaño: {img.size}"
        )
        # Guardar ruta y mostrar botón de conversión
        IMAGE_ACTUAL_PATH = ruta
        botonConvertir.pack(pady=5)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir la imagen:\n{e}")


def iniciarConversion():
    """
    Inicia el proceso de conversión de la imagen seleccionada a formato ICO.
    Valida que haya una imagen seleccionada antes de proceder.
    """
    if not IMAGE_ACTUAL_PATH:
        messagebox.showwarning("Advertencia", "Primero debes seleccionar una imagen")
        return
    convertirIco(IMAGE_ACTUAL_PATH)


def convertirIco(rutaImagen):
    """
    Convierte la imagen especificada a formato ICO con múltiples resoluciones.

    Args:
        rutaImagen: Ruta del archivo de imagen a convertir
    """
    try:
        # Cargar y convertir imagen a RGBA
        img = Image.open(rutaImagen)
        imgRgba = convertirRgba(img)

        # Solicitar ubicación de guardado
        rutaSalida = filedialog.asksaveasfilename(
            defaultextension=".ico",
            filetypes=[("Icono ICO", "*.ico")],
            title="Guardar icono como ...",
        )

        # Si no se especificó ruta, cancelar
        if not rutaSalida:
            return

        # Guardar el icono con múltiples tamaños
        imgRgba.save(rutaSalida, format="ICO", sizes=ICON_SIZES)

        # Confirmar éxito
        messagebox.showinfo("Éxito", f"Icono creado correctamente:\n{rutaSalida}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo convertir la imagen:\n{e}")


# ==================== CONFIGURACIÓN DE LA INTERFAZ GRÁFICA ====================

# Crear ventana principal
ventana = Tk()
ventana.title("Image2Ico")

# Icono de la ventana/barra de tareas (Windows usa .ico)
BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(__file__))
ICON_PATH = os.path.join(BASE_DIR, "icono.ico")
if os.path.isfile(ICON_PATH):
    ventana.iconbitmap(ICON_PATH)

# Configurar dimensiones de la ventana
anchoVentana = 420
altoVentana = 260

# Obtener dimensiones de la pantalla
anchoPantalla = ventana.winfo_screenwidth()
altoPantalla = ventana.winfo_screenheight()

# Calcular posición para centrar la ventana
x = (anchoPantalla - anchoVentana) // 2
y = (altoPantalla - altoVentana) // 2

# Aplicar geometría y deshabilitar redimensionamiento
ventana.geometry(f"{anchoVentana}x{altoVentana}+{x}+{y}")
ventana.resizable(False, False)

# ==================== ELEMENTOS DE LA INTERFAZ ====================

# Título principal
Label(ventana, text="Conversor de imágenes a ICO", font=("Arial", 14, "bold")).pack(
    pady=10
)

# Botón para seleccionar imagen
Button(
    ventana, text="Seleccionar imagen", font=("Arial", 11), command=seleccionarImagen
).pack(pady=10)

# Etiqueta para mostrar la ruta de la imagen seleccionada
labelRuta = Label(ventana, text="Ninguna imagen seleccionada", wraplength=380)
labelRuta.pack(pady=5)

# Botón de conversión (inicialmente oculto, aparece al seleccionar imagen)
botonConvertir = Button(
    ventana,
    text="Convertir a ICO",
    font=("Arial", 11),
    command=iniciarConversion,
)

# Etiqueta para mostrar información de la imagen (formato, modo, tamaño)
labelInfo = Label(ventana, text="")
labelInfo.pack(pady=5)

# Iniciar el bucle principal de la aplicación
ventana.mainloop()
