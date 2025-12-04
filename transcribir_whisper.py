import whisper
import os
from pydub import AudioSegment

# Cargar el modelo
model = whisper.load_model("small")

# Ruta del archivo de audio (usa raw string para evitar problemas con backslashes)
audio_path = r"C:\grabacion.mp3" 
# Ruta del archivo de salida (en el mismo directorio que el audio)
output_path = os.path.join(os.path.dirname(audio_path), "transcripcion.txt")
os.environ["PATH"] += os.pathsep + r'C:\ffmpeg\bin' 

try:
    # Verificar si el archivo de audio existe
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"El archivo {audio_path} no existe")
    
    # Transcribir el audio
    print("Procesando el audio..."+audio_path)
 
    result = model.transcribe(audio_path, language="es")
    
    
    # Guardar resultado en archivo txt
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    print(f"Transcripción completada. Resultado guardado en:\n{output_path}")

except Exception as e:
    print(f"Error: {str(e)}")