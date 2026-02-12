# Conversor de imagenes a ICO

[Descargar ejecutable (.exe)](https://github.com/Luis-Alberto-Lara-Martinez/image2ico/raw/main/image2ico.exe)

## Propósito
Este script de Python convierte imagenes a formato ICO (archivo de icono), que es ampliamente utilizado en aplicaciones de escritorio y sitios web.

## Funcionalidad
El script `image2ico.py` realiza las siguientes acciones:

1. **Interfaz grafica**: Muestra una ventana con botones y etiquetas
2. **Seleccion de archivo**: Permite elegir una imagen desde un dialogo
3. **Valida entrada**: Verifica que la imagen se puede abrir
4. **Convierte formato de imagen**: Adapta automaticamente el modo de la imagen (RGB, RGBA) para el formato ICO
5. **Genera multiples tamaños**: Crea automaticamente 5 variantes de la imagen:
   - 16x16 píxeles
   - 32x32 píxeles
   - 48x48 píxeles
   - 256x256 píxeles
   - 512x512 píxeles
6. **Guarda el resultado**: Solicita la ubicacion del archivo ICO de salida
7. **Muestra informacion detallada**: Indica el resultado de la conversion

## Requisitos

Antes de ejecutar este script, asegúrate de tener instalados los siguientes componentes:

### 1. Python
Necesitas tener **Python 3.x** instalado en tu sistema. Descárgalo desde:
- [python.org](https://www.python.org/downloads/)

Para verificar si Python está instalado, abre una terminal o símbolo del sistema y ejecuta:
```bash
python --version
```

### 2. Biblioteca Pillow
Este script requiere la biblioteca **Pillow** (Python Imaging Library) para procesar imagenes. Si prefieres instalarla manualmente, ejecuta:
```bash
pip install pillow
```

## Uso

1. Abre una terminal en el directorio del proyecto
2. Ejecuta el script con:
   ```bash
   python image2ico.py
   ```
3. Selecciona una imagen desde el dialogo
4. Elige donde guardar el archivo ICO

## Crear un ejecutable (.exe)

Para compilar el script en un archivo `.exe` ejecutable en Windows, utiliza **PyInstaller**:

1. Primero, instala PyInstaller si aún no lo tienes:
   ```bash
   pip install pyinstaller
   ```

2. Ejecuta el siguiente comando en la carpeta del proyecto:
   ```bash
   pyinstaller --noconsole --onefile --clean --strip --icon=icono.ico --add-data "icono.ico;." image2ico.py
   ```

3. El archivo `.exe` se generará en la carpeta `dist/`

**Explicación de las opciones:**
- `--noconsole`: No muestra la consola de comandos
- `--onefile`: Genera un único archivo ejecutable
- `--clean`: Limpia archivos temporales previos
- `--strip`: Reduce el tamaño del ejecutable
- `--icon=icono.ico`: Establece el icono del ejecutable
- `--add-data "icono.ico;."`: Incluye el icono dentro del paquete ejecutable

## Características mejoradas
- ✓ Interfaz grafica simple
- ✓ Validacion de archivos de entrada
- ✓ Manejo robusto de errores
- ✓ Soporte para imágenes con transparencia
- ✓ Mensajes claros de resultado
- ✓ Código bien documentado y estructurado

## Notas
- Si el archivo no se puede abrir, el script mostrara un mensaje de error claro
- El nombre del archivo de salida lo eliges al guardar
- El script soporta imagenes en diferentes modos (RGB, RGBA, etc.)