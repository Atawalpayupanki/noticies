# -*- coding: utf-8 -*-

import feedparser
import re
from urllib.parse import urlparse

def get_media_name(feed_title, entry_source):
    """
    Obtiene un nombre limpio para el medio de comunicación.
    """
    if hasattr(entry_source, 'title') and entry_source.title:
        return entry_source.title
    
    # Intenta extraer el nombre del dominio si el título del feed no es útil
    try:
        # Extrae el nombre del feed si está disponible y es descriptivo
        if feed_title and not feed_title.lower().startswith("rss"):
            # Limpia nombres comunes
            common_suffixes = [" - Internacional", " - Portada", " - World"]
            for suffix in common_suffixes:
                if feed_title.endswith(suffix):
                    feed_title = feed_title[:-len(suffix)]
            return feed_title

        # Como último recurso, usa el nombre de dominio
        if hasattr(entry_source, 'href'):
            parsed_uri = urlparse(entry_source.href)
            domain = '{uri.netloc}'.format(uri=parsed_uri)
            # Limpia el dominio
            domain = domain.replace("www.", "").replace(".com", "").replace(".es", "").replace(".cn", "")
            return domain.capitalize()

    except Exception:
        return "Desconocido"
    
    return "Desconocido"


def fetch_news(rss_feeds):
    """
    Recolecta noticias desde una lista de URLs de feeds RSS.

    Args:
        rss_feeds (list): Lista de URLs de feeds RSS.

    Returns:
        list: Una lista de diccionarios, donde cada diccionario representa una noticia.
    """
    noticias = []
    print(f"INFO: Iniciando recolección de noticias desde {len(rss_feeds)} fuentes RSS...")

    for url in rss_feeds:
        try:
            feed = feedparser.parse(url)
            feed_title = feed.feed.get("title", "Sin Título")
            
            for entry in feed.entries:
                # Extraer título, resumen y enlace
                titulo = entry.get("title", "Sin Título")
                resumen = entry.get("summary", "")
                enlace = entry.get("link", "")
                
                # Limpiar HTML del resumen
                if resumen:
                    resumen = re.sub('<[^<]+?>', '', resumen)

                # Obtener fecha de publicación
                fecha = entry.get("published_parsed", entry.get("updated_parsed", None))
                
                # Obtener el nombre del medio
                medio = get_media_name(feed_title, entry.get("source", feed.feed))

                if titulo and enlace:
                    noticia = {
                        "titulo": titulo,
                        "resumen": resumen,
                        "enlace": enlace,
                        "fecha_publicacion": fecha,
                        "medio": medio,
                        "texto_completo": f"{titulo}. {resumen}" # Para análisis
                    }
                    noticias.append(noticia)
        except Exception as e:
            print(f"ERROR: No se pudo procesar el feed {url}. Razón: {e}")
            continue
            
    print(f"INFO: Recolección finalizada. Se encontraron {len(noticias)} artículos.")
    return noticias
