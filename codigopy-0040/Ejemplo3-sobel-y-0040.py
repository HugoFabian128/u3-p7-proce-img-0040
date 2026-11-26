# =====================================================
# ALUMNO: Hugo Fabián | NO. CONTROL: 0040
# ARCHIVO: ejemplo3-sobel-y-0040.py
# =====================================================
import importlib
import numpy as np
import matplotlib.pyplot as plt

func = importlib.import_module("funciones-frecuencia-0040")

imagen = func.cargar_imagen()

sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
], dtype=np.float32)

resultado_y = func.aplicar_filtro_frecuencia(imagen, sobel_y)
espectro_y = func.obtener_espectro(resultado_y)
imagen_y_normalizada = func.normalizar_visualizacion(resultado_y)

figura, ejes = plt.subplots(1, 3, figsize=(15, 5))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original (Cereza) 0040")
ejes[0].axis("off")

ejes[1].imshow(espectro_y, cmap="gray")
ejes[1].set_title("Espectro después de Sobel Y 0040")
ejes[1].axis("off")

ejes[2].imshow(imagen_y_normalizada, cmap="gray")
ejes[2].set_title("Respuesta Sobel Y (Bordes Horizontales) 0040")
ejes[2].axis("off")

plt.tight_layout()
func.guardar_grafica(figura, "03_sobel_y.png")
plt.show()