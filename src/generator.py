import asyncio
import edge_tts
from config.settings import PROCESSED_DATA_PATH

async def create_voiceover_free(text, output_filename):
    print("🎙️ Generando locución gratuita (Edge-TTS)...")
    
    # "es-ES-AlvaroNeural" es una voz de hombre muy buena
    # "es-MX-DaliaNeural" es una voz de mujer muy clara
    voice = "es-ES-AlvaroNeural" 
    
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_filename)
    print(f"✅ Audio guardado en: {output_filename}")

if __name__ == "__main__":
    # Para probar este script
    TEXTO_PRUEBA = "Este es un audio generado totalmente gratis para mi canal de ciencia."
    OUTPUT = f"{PROCESSED_DATA_PATH}/test_gratis.mp3"
    
    asyncio.run(create_voiceover_free(TEXTO_PRUEBA, OUTPUT))