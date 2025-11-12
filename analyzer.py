# -*- coding: utf-8 -*-

from transformers import pipeline
from langdetect import detect, LangDetectException
import torch
import config
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM # Keep these imports here for direct use

class NewsAnalyzer:
    """
    Clase para analizar noticias, incluyendo detección de idioma, clasificación,
    análisis de sentimiento y resumen. Carga los modelos una sola vez.
    """
    def __init__(self):
        print("INFO: Cargando modelos de IA. Esto puede tardar unos minutos...")
        # Determinar el dispositivo (GPU si está disponible)
        self.device = 0 if torch.cuda.is_available() else -1
        
        try:
            # Pipeline para clasificación de temas (zero-shot)
            self.topic_classifier = pipeline(
                "zero-shot-classification",
                model=config.MODELOS["clasificacion_tema"],
                device=self.device
            )
            print("INFO: Modelo de clasificación de tema cargado.")

            # Pipeline para análisis de sentimiento
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model=config.MODELOS["sentimiento"],
                device=self.device
            )
            print("INFO: Modelo de análisis de sentimiento cargado.")

            # Pipelines para resúmenes
            self.summarizer_es = pipeline(
                "summarization",
                model=config.MODELOS["resumen_es"],
                device=self.device
            )
            print("INFO: Modelo de resumen (ES) cargado.")
            
            # Cargar el tokenizer y el modelo para el resumen en chino directamente
            self.tokenizer_zh = AutoTokenizer.from_pretrained(config.MODELOS["resumen_zh"])
            self.model_zh = AutoModelForSeq2SeqLM.from_pretrained(config.MODELOS["resumen_zh"])
            if self.device != -1: # If GPU is available
                self.model_zh.to(f'cuda:{self.device}')
            print("INFO: Modelo de resumen (ZH) cargado.")
            print("INFO: Todos los modelos han sido cargados exitosamente.")
            print("INFO: Todos los modelos han sido cargados exitosamente.")

        except Exception as e:
            print(f"ERROR: No se pudieron cargar los modelos de IA. Razón: {e}")
            raise

    def detect_language(self, text):
        """Detecta si el texto está en español ('es') o chino ('zh')."""
        try:
            lang = detect(text)
            if lang.startswith('zh'):
                return 'zh'
            elif lang == 'es':
                return 'es'
            return None
        except LangDetectException:
            return None

    def is_china_related(self, text):
        """Verifica si el texto contiene palabras clave sobre China."""
        return any(keyword in text for keyword in config.PALABRAS_CLAVE_CHINA)

    def classify_topic(self, text):
        """Clasifica el texto en uno de los temas predefinidos."""
        try:
            result = self.topic_classifier(text, config.TEMAS, multi_label=False)
            return result['labels'][0], result['scores'][0]
        except Exception as e:
            print(f"ERROR: Fallo en la clasificación de tema. Razón: {e}")
            return "Desconocido", 0.0

    def analyze_sentiment(self, text):
        """Analiza el sentimiento del texto y lo mapea a Favorable/Neutral/Desfavorable."""
        try:
            result = self.sentiment_analyzer(text)[0]
            score = result['score']
            label = result['label']

            # Mapeo de estrellas a categorías
            if label in ["5 stars", "4 stars"]:
                return "Favorable", score
            elif label == "3 stars":
                return "Neutral", score
            else: # 1 star, 2 stars
                return "Desfavorable", score
        except Exception as e:
            print(f"ERROR: Fallo en el análisis de sentimiento. Razón: {e}")
            return "Desconocido", 0.0

    def summarize_text(self, text, lang):
        """Genera un resumen del texto según el idioma."""
        try:
            # Truncar texto para evitar errores con textos muy largos en los modelos
            max_length = 1024
            text_to_summarize = text[:max_length]

            if lang == 'es':
                summary = self.summarizer_es(text_to_summarize, max_length=60, min_length=15, do_sample=False)
                return summary[0]['summary_text']
            elif lang == 'zh':
                # Usar el tokenizer y el modelo cargados directamente para chino
                inputs = self.tokenizer_zh(
                    text_to_summarize,
                    max_length=max_length,
                    truncation=True,
                    return_tensors="pt"
                )
                if self.device != -1:
                    inputs = {k: v.to(f'cuda:{self.device}') for k, v in inputs.items()}

                summary_ids = self.model_zh.generate(
                    inputs["input_ids"],
                    num_beams=4,
                    max_length=60,
                    min_length=15,
                    early_stopping=True
                )
                return self.tokenizer_zh.decode(summary_ids[0], skip_special_tokens=True)
            else:
                return "No se pudo generar resumen (idioma no soportado)."
        except Exception as e:
            print(f"ERROR: Fallo en la generación de resumen. Razón: {e}")
            return "No se pudo generar resumen."

    def get_source_provenance(self, media_name):
        """Determina la procedencia del medio."""
        return config.PROCEDENCIA_MEDIOS.get(media_name, "Desconocido")
