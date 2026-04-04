import tkinter as tk
from tkinter import Label
from PIL import Image, ImageTk
import json
import requests
from datetime import datetime
import geopandas as gpd
import contextily as ctx
import matplotlib.pyplot as plt
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.patches import FancyArrow
from matplotlib.lines import Line2D

# GLOBAL
dataset = []  # Lista de mapas
index_imagen = 0  # Índice para actualizar imágenes en GIF
actualizando = False  # Controla si la función actualizar_imagen está corriendo
mostrar_mapa2 = False  # Alternar entre el primer y segundo mapa

base = "https://valencia.opendatasoft.com/api/explore/v2.1"


def descarga_dataset(dataset_id, version=2.1):

    # variable url, en formato f-string __________________________
    url = f"{base}/catalog/datasets/{dataset_id}/exports/geojson"

    response = requests.get(url)

    if response.status_code < 200 or response.status_code > 300:
        dataset = None

    else:
        print("Dataset descargado")
        dataset = json.loads(response.text)

    return dataset


def crear_mapa():

    # variable dataset_id __________________________
    dataset_id = "valenbisi-disponibilitat-valenbisi-dsiponibilidad"

    dataset = descarga_dataset(dataset_id)
    hora = datetime.now().strftime("%d%m%Y_%H%M%S")

    ruta_capa = f"geojson/valenbisi_{hora}.geojson"

    with open(ruta_capa, "w", encoding="utf-8") as f:
        f.write(json.dumps(dataset))

    print("Dataset descargado")

    gdf = gpd.read_file(ruta_capa)
    gdf = gdf.to_crs(epsg=3857)

    # CREAR MAPA 1: DISPONIBILIDAD DE BICIS
    fig1, ax1 = plt.subplots(figsize=(12, 12))

    # Dibujamos los puntos base (opcional, puedes hacerlos pequeños)
    gdf.plot(ax=ax1, color="white", markersize=5, alpha=0.5)
    ctx.add_basemap(ax1, source=ctx.providers.Esri.WorldImagery)

    for x, y, bicis, huecos in zip(
        gdf.geometry.x, gdf.geometry.y, gdf["available"], gdf["free"]
    ):
        total = bicis + huecos
        if total == 0:
            continue

        porcentaje_bicis = (bicis / total) * 100

        if porcentaje_bicis > 70:
            bgcolor = "green"
        elif porcentaje_bicis >= 30:
            bgcolor = "yellow"
        else:
            bgcolor = "red"

        # Cambiamos {huecos} por {total} para que sea lógico (ej: 12/20)
        ax1.text(
            x,
            y,
            f"{bicis}/{total}",
            fontsize=7,
            ha="center",
            va="center",
            color="black",
            fontweight="bold",
            bbox=dict(
                facecolor=bgcolor,
                alpha=0.9,
                edgecolor="black",
                boxstyle="round,pad=0.2",
            ),
            zorder=10,
        )  # <-- zorder alto para que no lo tape nada

    legend_elements = [
        Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            label=">70% bicis disponibles (verde)",
            markerfacecolor="green",
            markersize=10,
        ),
        Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            label="30%-70% bicis disponibles (amarillo)",
            markerfacecolor="yellow",
            markersize=10,
        ),
        Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            label="<30% bicis disponibles (rojo)",
            markerfacecolor="red",
            markersize=10,
        ),
    ]
    ax1.legend(
        handles=legend_elements,
        loc="lower left",
        title="Leyenda de disponibilidad",
        fontsize=10,
    )

    arrow = FancyArrow(
        0.05,
        0.9,
        0,
        0.05,
        transform=ax1.transAxes,
        color="black",
        width=0.02,
        head_width=0.05,
        head_length=0.05,
    )
    ax1.add_patch(arrow)

    scalebar = ScaleBar(1, units="m", dimension="si-length", location="lower right")
    ax1.add_artist(scalebar)

    ax1.text(
        0.95,
        0.95,
        hora,
        transform=ax1.transAxes,
        fontsize=12,
        verticalalignment="top",
        horizontalalignment="right",
        bbox=dict(facecolor="white", alpha=0.7, edgecolor="none"),
    )

    ax1.set_title(
        "Mapa valenbisi de Valencia - Disponibilidad de bicicletas", fontsize=15
    )
    ax1.set_axis_off()

    plt.tight_layout()

    # SALIDA DE MAPA
    # ruta de salida del mapa en f-string. Hay que tener en cuenta que irá en la carpeta "mapas" __________________________
    ruta_salida_mapa = f"mapas/valenbisi_{hora}.png"

    plt.savefig(ruta_salida_mapa, dpi=300, bbox_inches="tight")

    return ruta_salida_mapa


def ajustar_imagen(imagen, max_width, max_height):

    original_width, original_height = imagen.size
    ratio = min(max_width / original_width, max_height / original_height)

    new_width = int(original_width * ratio)
    new_height = int(original_height * ratio)

    return imagen.resize((new_width, new_height), Image.Resampling.LANCZOS)


def actualizar_dataset():
    global dataset, actualizando, index_imagen

    actualizando = True
    index_imagen = 0

    # variable ruta_nueva ¿qué hace? __________________________
    ruta_nueva = crear_mapa()
    dataset.append(ruta_nueva)

    if len(dataset) > 6:
        del dataset[0]

    print(f"Dataset: {dataset}")
    print("Actualización en 10 minutos")

    actualizando = False
    root.after(600000, actualizar_dataset)


def actualizar_imagen():
    global index_imagen, actualizando, dataset, mostrar_mapa2

    if not actualizando and dataset:
        nueva_imagen = dataset[index_imagen]

        imagen = Image.open(nueva_imagen)
        imagen_ajustada = ajustar_imagen(imagen, 1800, 780)
        image_tk = ImageTk.PhotoImage(imagen_ajustada)

        # ACTUALIZAR EL LIENZO DEL GIF
        label.config(image=image_tk)
        label.image = image_tk

        # BORRAR
        imagen_texto.set(f"Mostrando: {dataset[index_imagen]}")

        # CONTROL DE IMAGEN MOSTRADA
        index_imagen = (index_imagen + 1) % len(dataset)

    root.after(1000, actualizar_imagen)


root = tk.Tk()
# root.state("zoomed")
root.title("Actualización de Dataset e Imagen")
root.geometry("1850x850")

label = Label(root)
label.pack(padx=0, pady=0, expand=True, fill=tk.BOTH, anchor="n")

lista_texto = tk.StringVar()
imagen_texto = tk.StringVar()
tiempo_texto = tk.StringVar()

root.after(0, actualizar_dataset)
root.after(0, actualizar_imagen)

root.mainloop()
