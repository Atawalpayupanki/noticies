# -*- coding: utf-8 -*-

import pandas as pd

def save_to_csv(data, filename="analisis_noticias.csv"):
    """
    Guarda los datos analizados en un archivo CSV.

    Args:
        data (list): Lista de diccionarios con los datos de las noticias.
        filename (str): Nombre del archivo CSV de salida.
    """
    if not data:
        print("AVISO: No hay datos para exportar.")
        return

    print(f"INFO: Exportando {len(data)} noticias a {filename}...")
    
    try:
        df = pd.DataFrame(data)
        
        # Asegurar el orden de las columnas
        column_order = [
            "Procedencia", "Medio", "Fecha", "Tema", "Retrato", 
            "Resumen", "Idioma", "URL"
        ]
        df = df[column_order]

        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"INFO: Exportación completada. Archivo guardado en {filename}")
    except Exception as e:
        print(f"ERROR: No se pudo guardar el archivo CSV. Razón: {e}")
