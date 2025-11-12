# -*- coding: utf-8 -*-

import rss_reader
from analyzer import NewsAnalyzer
import exporter
import config
from datetime import datetime

def main():
    """
    Función principal que orquesta la recolección, análisis y exportación de noticias.
    """
    print("Iniciando el sistema de análisis de noticias sobre China...")

    # 1. Recolectar noticias
    raw_noticias = rss_reader.fetch_news(config.RSS_FEEDS)
    if not raw_noticias:
        print("No se encontraron noticias para analizar. Saliendo.")
        return

    # Inicializar el analizador de noticias (carga los modelos de IA)
    try:
        analyzer = NewsAnalyzer()
    except Exception as e:
        print(f"ERROR: No se pudo inicializar el analizador de noticias. {e}")
        return

    analysed_results = []

    print(f"Procesando {len(raw_noticias)} noticias...")
    for i, noticia in enumerate(raw_noticias):
        print(f"[{i+1}/{len(raw_noticias)}] Procesando: {noticia['titulo'][:70]}...")

        # 2. Detección del idioma
        idioma = analyzer.detect_language(noticia["texto_completo"])
        if not idioma:
            print(f"  AVISO: No se pudo detectar el idioma de la noticia '{noticia['titulo']}'. Saltando.")
            continue
        noticia["idioma"] = idioma

        # 3. Filtrar noticias relevantes sobre China
        if not analyzer.is_china_related(noticia["texto_completo"]):
            print(f"  INFO: Noticia no relacionada con China: '{noticia['titulo']}'. Saltando.")
            continue

        # 4. Clasificación por tema
        tema, tema_score = analyzer.classify_topic(noticia["texto_completo"])
        noticia["tema"] = tema
        noticia["tema_score"] = tema_score

        # 5. Análisis del tono o sesgo hacia China
        retrato, retrato_score = analyzer.analyze_sentiment(noticia["texto_completo"])
        noticia["retrato"] = retrato
        noticia["retrato_score"] = retrato_score

        # 6. Resumen de la noticia
        resumen = analyzer.summarize_text(noticia["texto_completo"], idioma)
        noticia["resumen_generado"] = resumen

        # 7. Determinación de la procedencia del medio
        procedencia = analyzer.get_source_provenance(noticia["medio"])
        noticia["procedencia"] = procedencia

        # Formatear fecha
        fecha_dt = None
        if noticia["fecha_publicacion"]:
            try:
                # feedparser devuelve un objeto time.struct_time, convertir a datetime
                fecha_dt = datetime(*noticia["fecha_publicacion"][:6])
            except TypeError:
                # Si ya es un string o datetime, intentar parsear
                try:
                    fecha_dt = pd.to_datetime(noticia["fecha_publicacion"])
                except Exception:
                    fecha_dt = None
        
        fecha_formateada = fecha_dt.strftime("%Y-%m-%d %H:%M:%S") if fecha_dt else "Desconocida"

        # Estructura de salida
        analysed_results.append({
            "Procedencia": noticia.get("procedencia", "Desconocido"),
            "Medio": noticia.get("medio", "Desconocido"),
            "Fecha": fecha_formateada,
            "Tema": noticia.get("tema", "Desconocido"),
            "Retrato": noticia.get("retrato", "Desconocido"),
            "Resumen": noticia.get("resumen_generado", "No disponible"),
            "Idioma": noticia.get("idioma", "Desconocido"),
            "URL": noticia.get("enlace", "No disponible")
        })
    
    # 8. Exportar resultados
    if analysed_results:
        exporter.save_to_csv(analysed_results)
    else:
        print("No se generaron resultados para exportar.")

    print("Sistema de análisis de noticias finalizado.")

if __name__ == "__main__":
    main()
