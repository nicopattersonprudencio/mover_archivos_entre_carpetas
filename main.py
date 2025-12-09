import os
import shutil

carpeta = r"C:\Users\nicop\Downloads"
cadena_buscada = "Tarea 2__Actividades con riesgo electrico"

# Directorio actual donde está el script
destino = os.getcwd()

encontrado = False

for archivo in os.listdir(carpeta):
    if cadena_buscada.lower() in archivo.lower():  # coincidencia parcial
        origen = os.path.join(carpeta, archivo)
        destino_archivo = os.path.join(destino, archivo)

        print("Moviendo:", archivo)
        shutil.move(origen, destino_archivo)

        encontrado = True
        break

if not encontrado:
    print("Archivo no encontrado")
else:
    print("Movimiento completado.")