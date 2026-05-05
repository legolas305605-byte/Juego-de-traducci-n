import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

#Configuraciones
sample_rate = 44100
duration = 4
#Variables de control
score = 0
errors = 0
max_errors = 3
#Diccionario de palabras por nivel
words_by_level = {
    "fácil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["plátano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnología", "universidad", "información", "pronunciación", "imaginación"]
    }
#Sellección de dificultad
print("¡Bienvenido al juego!")
print("Selecciona la dificultad: fácil, medio, difícil")
level = input("Dificultad: ").lower()
while level not in words_by_level:
    print("Dificultad no existente, escribe de nuevo.")
    level = input("Dificultad: ").lower()

#Lista de palabras seleccionadas:
word_list = words_by_level[level]
random.shuffle(word_list)
print("🧠 Verás una palabra en español. Intenta pronunciar su traducción al inglés.")
time.sleep(2)
#Ininciar herramientas
recognizer = sr.Recognizer()
translator = Translator()
#Bucle principl del juego
for word in word_list:
    print(f"Palabra: {word}")
    print("¡Habla ahora!")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Grabación completa, reconociendo...")
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            recognised = recognizer.recognize_google(audio, language="en").lower()
            print(f"Has dicho: {recognised}")
            #Traducir palabras
            translation = translator.translate(word, src="es", dest="en").text.lower()
            print(f"Traducción correcta: {translation}")
            #Comparar respuestas
            if recognised == translation:
                print("Correcto")
                score += 1
            else:
                print("Incorrecto")
                errors += 1
            if errors >= max_errors:
                print("Has alcanzado el máximo de errores. Fin del juego.")
                break
    except sr.UnknownValueError:
        errors += 1
        print(f"😕 No se pudo reconocer el habla. Errores: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Juego terminado. Cometiste 3 errores.")
            break
    except sr.RequestError as e:
        print(f"❗ Error del servicio: {e}")
        break
print(f"\n🏁 ¡Felicidades! Tu puntuación es: {score}")