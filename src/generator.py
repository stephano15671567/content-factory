import asyncio
import edge_tts
import os
from config.settings import PROCESSED_DATA_PATH

async def generate_audio(text, filename):
    """
    Genera un archivo de audio MP3 a partir de texto usando Microsoft Edge TTS.
    """
    output_path = os.path.join(PROCESSED_DATA_PATH, filename)
    
    # Voces recomendadas: 
    # es-ES-AlvaroNeural (Hombre, España)
    # es-MX-DaliaNeural (Mujer, México)
    # es-CL-LorenzoNeural (Hombre, Chile) -> ¡Prueba esta!
    voice = "es-CL-LorenzoNeural" 
    
    print(f"🎙️ Generando voz ({voice})...")
    
    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)
        print(f"✅ Audio guardado exitosamente en: {output_path}")
        return output_path
    except Exception as e:
        print(f"❌ Error al generar audio: {e}")
        return None

if __name__ == "__main__":
    # Test rápido de funcionamiento
    SAMPLE_TEXT = "Hola, estoy probando el motor de audio gratuito de mi fábrica de contenido."
    asyncio.run(generate_audio(SAMPLE_TEXT, "test_final.mp3"))