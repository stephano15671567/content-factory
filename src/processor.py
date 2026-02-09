import os
import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_viral_script(topic):
    print(f"🤖 Gemini está redactando tu guion sobre: {topic}...")
    
    prompt = f"""
    Eres un guionista experto en TikToks virales. 
    Tema: {topic}. 
    Escribe un guion de 40-50 segundos. 
    Formato: Empieza con un gancho agresivo, 3 puntos clave y un CTA.
    IMPORTANTE: Solo entrega el texto que se va a locutar, nada de [música] o [escena].
    """
    
    response = model.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    # Prueba de fuego
    print(generate_viral_script("Por qué los informáticos toman tanto café"))