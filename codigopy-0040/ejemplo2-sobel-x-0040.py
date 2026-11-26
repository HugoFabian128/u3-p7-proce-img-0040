# =====================================================
# ALUMNO: Hugo Fabián | NO. CONTROL: 0040
# ARCHIVO: ejemplo2-sobel-x-0040.py
# =====================================================
import importlib
import numpy as np
import matplotlib.pyplot as plt

func = importlib.import_module("funciones-frecuencia-0040")

imagen = func.cargar_imagen()

sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
], dtype=np.float32)

resultado_x = func.aplicar_filtro_frecuencia(imagen, sobel_x)
espectro_x = func.obtener_espectro(resultado_x)
imagen_x_normalizada = func.normalizar_visualizacion(resultado_x)

figura, ejes = plt.subplots(1, 3, figsize=(15, 5))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original (Cereza) 0040")
ejes[0].axis("off")

ejes[1].imshow(espectro_x, cmap="gray")
ejes[1].set_title("Espectro después de Sobel X 0040")
ejes[1].axis("off")

ejes[2].imshow(imagen_x_normalizada, cmap="gray")
ejes[2].set_title("Respuesta Sobel X (Bordes Verticales) 0040")
ejes[2].axis("off")

plt.tight_layout()
func.guardar_grafica(figura, "02_sobel_x.png")
plt.show()