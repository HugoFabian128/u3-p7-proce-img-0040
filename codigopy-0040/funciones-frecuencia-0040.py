# =====================================================
# ALUMNO: Hugo Fabián
# NO. CONTROL: 0040
# ARCHIVO: funciones-frecuencia-0040.py
# PROPÓSITO: Funciones compartidas para procesamiento en frecuencia
# =====================================================
import numpy as np
import cv2
import os
import matplotlib.pyplot as plt

def cargar_imagen():
    """Carga la imagen real cereza.jpeg en escala de grises."""
    ruta_cereza = "cereza.jpeg"
    img_cereza = cv2.imread(ruta_cereza, cv2.IMREAD_GRAYSCALE)
    
    if img_cereza is None:
        raise FileNotFoundError(f"No se encontró '{ruta_cereza}' en la carpeta raíz.")
    
    return img_cereza

def obtener_espectro(imagen):
    """Calcula la Transformada de Fourier y devuelve el espectro visualizable."""
    f_transform = np.fft.fft2(imagen)
    f_shift = np.fft.fftshift(f_transform)
    espectro = 20 * np.log(np.abs(f_shift) + 1)
    return espectro

def aplicar_filtro_frecuencia(imagen, kernel):
    """Aplica un kernel en el dominio de la frecuencia con padding reflejado."""
    pad_size = 1
    imagen_padded = np.pad(imagen, pad_size, mode='reflect')
    rows, cols = imagen_padded.shape
    
    kernel_padded = np.zeros((rows, cols), dtype=np.float32)
    k_rows, k_cols = kernel.shape
    start_r = (rows - k_rows) // 2
    start_c = (cols - k_cols) // 2
    kernel_padded[start_r:start_r+k_rows, start_c:start_c+k_cols] = kernel
    
    kernel_padded_shifted = np.fft.ifftshift(kernel_padded)
    
    fft_img = np.fft.fft2(imagen_padded)
    fft_ker = np.fft.fft2(kernel_padded_shifted)
    
    resultado_fft = fft_img * fft_ker
    resultado_complejo = np.fft.ifft2(resultado_fft)
    resultado_real = np.real(resultado_complejo)
    
    return resultado_real[pad_size:-pad_size, pad_size:-pad_size]

def normalizar_visualizacion(imagen):
    """Convierte una respuesta de filtro a rango 0-255."""
    imagen_abs = np.abs(imagen)
    imagen_normalizada = cv2.normalize(
        imagen_abs, None, 0, 255, cv2.NORM_MINMAX
    )
    return imagen_normalizada.astype(np.uint8)

def guardar_grafica(figura, nombre_archivo):
    """Guarda una figura de matplotlib dentro de resultados-img-0040."""
    carpeta = "resultados-img-0040"
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, nombre_archivo)
    figura.savefig(ruta, dpi=150, bbox_inches="tight")
    print(f"✅ Imagen guardada correctamente en: {ruta}")