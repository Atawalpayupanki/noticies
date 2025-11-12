# -*- coding: utf-8 -*-

# Fuentes RSS para la recolección de noticias
# Puedes añadir más URLs de feeds RSS aquí
RSS_FEEDS = [
    # Medios en Español
    "https://www.abc.es/rss/feeds/abc_Internacional.xml",
    "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/section/internacional/portada.xml",
    "https://www.elmundo.es/rss/internacional.xml",
    "https://www.lavanguardia.com/rss/internacional.xml",
    "https://www.elconfidencial.com/rss/mundo.xml",
    "https://feeds.reuters.com/reuters/worldNews",
    
    # Medios en Chino
    "http://www.news.cn/rss/world.xml",       # Xinhua
    "http://www.people.com.cn/rss/world.xml", # People's Daily
]

# Palabras clave para filtrar noticias relacionadas con China
PALABRAS_CLAVE_CHINA = [
    "China", "Pekín", "Beijing", "Xi Jinping", "Yuan", "PCCh",
    "中国", "北京", "习近平", "人民币", "中共"
]

# Temas para la clasificación "zero-shot"
TEMAS = [
    "Economía", 
    "Política interior", 
    "Geopolítica",
    "Política social", 
    "Territorio, geografía y medioambiente", 
    "Cultura", 
    "Ciencia", 
    "Tecnología de consumo", 
    "Tecnología industrial"
]

# Base de datos para determinar la procedencia de los medios
PROCEDENCIA_MEDIOS = {
    # Medios Occidentales
    "ABC.es": "Occidental",
    "El País": "Occidental",
    "EL MUNDO": "Occidental",
    "La Vanguardia": "Occidental",
    "El Confidencial": "Occidental",
    "Reuters": "Occidental",
    "BBC News": "Occidental",
    "CNN": "Occidental",
    
    # Medios Chinos
    "Xinhua Net": "Chino",
    "People's Daily Online": "Chino",
    "Global Times": "Chino",
    "SCMP": "Chino"
}

# Nombres de los modelos de Hugging Face a utilizar
MODELOS = {
    "clasificacion_tema": "MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli",
    "sentimiento": "nlptown/bert-base-multilingual-uncased-sentiment",
    "resumen_es": "facebook/bart-large-cnn",
    "resumen_zh": "csebuetnlp/mT5_multilingual_XLSum"
}
