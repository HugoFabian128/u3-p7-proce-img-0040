# =====================================================
# ALUMNO: Hugo Fabián | NO. CONTROL: 0040
# ARCHIVO: ejemplo1-espectro-0040.py
# =====================================================
import importlib
import matplotlib.pyplot as plt

func = importlib.import_module("funciones-frecuencia-0040")

imagen = func.cargar_imagen()
espectro = func.obtener_espectro(imagen)

print("--- EJEMPLO 1 (Hugo Fabián - 0040) ---")
print("Imagen real (cereza.jpeg) cargada.")
print(f"Dimensiones: Alto={imagen.shape[0]}, Ancho={imagen.shape[1]}")

figura, ejes = plt.subplots(1, 2, figsize=(12, 6))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original: Cereza (Dominio Espacial) 0040")
ejes[0].axis("off")

ejes[1].imshow(espectro, cmap="gray")
ejes[1].set_title("Espectro de Frecuencia (Dominio de Frecuencia) 0040")
ejes[1].axis("off")

plt.tight_layout()
func.guardar_grafica(figura, "01_imagen_y_espectro.png")
plt.show()