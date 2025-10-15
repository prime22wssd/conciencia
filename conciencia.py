import os
import time
import re
import random
import json
from gtts import gTTS
import pygame
import tkinter as tk
import speech_recognition as sr  # <- Reconocimiento de voz

# Inicializar pygame mixer para reproducir audio
pygame.mixer.init()

# Asegurarse de que la carpeta 'audios' exista
if not os.path.exists("audios"):
    os.makedirs("audios")

# Asegurarse de que el archivo de emociones exista
archivo_emociones = "emociones.json"
if not os.path.exists(archivo_emociones):
    with open(archivo_emociones, 'w') as f:
        json.dump([], f)

# Crear la ventana de la GUI
ventana = tk.Tk()
ventana.title("Tu Conciencia Virtual: Dulce 🍬")
ventana.geometry("400x550")

# Crear el chat y la entrada de texto
chat = tk.Text(ventana, bg="light blue", font=("Helvetica", 12))
chat.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entrada_usuario = tk.Entry(ventana, font=("Helvetica", 12))
entrada_usuario.pack(padx=10, pady=(0, 5), fill=tk.X)

# Función para guardar emociones detectadas
def guardar_emocion(emocion):
    with open(archivo_emociones, 'r') as f:
        historial = json.load(f)
    historial.append({"emocion": emocion, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")})
    with open(archivo_emociones, 'w') as f:
        json.dump(historial, f, indent=2)

# Función para obtener resumen de emociones
def resumen_emociones():
    with open(archivo_emociones, 'r') as f:
        historial = json.load(f)
    contador = {}
    for entrada in historial:
        emocion = entrada["emocion"]
        contador[emocion] = contador.get(emocion, 0) + 1
    resumen = sorted(contador.items(), key=lambda x: x[1], reverse=True)
    if resumen:
        return f"Últimamente te has sentido mayormente {resumen[0][0]} ({resumen[0][1]} veces)."
    return "Aún no tengo suficiente información emocional para ver patrones."

# Función para procesar la respuesta con detección de emociones
def procesar_respuesta(texto):
    texto = texto.lower()
    respuestas = []

    if re.search(r'\b(hola|buenas|hey|qué tal)\b', texto):
        respuestas.append("¡Hola, soy Dulce! 🍬 ¿Cómo te sientes hoy?")
        return " ".join(respuestas)

    if re.search(r'\b(gracias|te agradezco)\b', texto):
        respuestas.append("No tienes que agradecerme, corazón. Estoy aquí para ti 💖")
        return " ".join(respuestas)

    emociones_detectadas = {
        "tristeza": r'\b(triste|vacío|sin ganas|deprimido|deprimida|mal|llorar)\b',
        "desesperación": r'\b(de la verga|de mierda|del nabo|de lo peor|jodido|jodida|mierda|asco|horrible|hecho mierda|estoy podrido|ya no aguanto)\b',
        "agotamiento": r'\b(cansado|cansada|agotado|agotada|sin energía|no puedo más)\b',
        "ansiedad": r'\b(estresado|estresada|ansioso|ansiosa|nervioso|nerviosa|me estresa)\b',
        "mejoría": r'\b(bien|todo bien|mejor|ya pasó)\b',
        "confusión": r'\b(no sé|confundido|confundida|perdido|perdida)\b',
        "afecto": r'\b(te quiero|me agradas|me haces bien|me caes bien)\b',
        "soledad": r'\b(me siento solo|me siento sola|estoy solo|estoy sola|nadie me entiende)\b',
        "incertidumbre": r'\b(qué hago|que hago|qué hago ahora|no sé qué hacer)\b',
        "miedo": r'\b(miedo|temor)\b',
        "sueños": r'\b(sueño|soñar|sueños)\b',
        "amor": r'\b(amor|me enamoré)\b',
        "culpa": r'\b(culpa|culpable|fallé|fallar|equivoqué|errores|vergüenza)\b'
    }

    for emocion, patron in emociones_detectadas.items():
        if re.search(patron, texto):
            guardar_emocion(emocion)
            if emocion == "tristeza":
                respuestas.append("Lamento que te sientas así... si quieres, háblame de eso. Estoy aquí contigo 🫂")
            elif emocion == "desesperación":
                frases_consoladoras = [
                    "Sé que todo parece oscuro, pero incluso en la noche más larga aparece una estrella ✨",
                    "Eres fuerte, incluso cuando te sientes roto 💔 Estoy orgullosa de ti.",
                    "No estás solo, mi corazón está contigo en este momento 🫂",
                    "Respira... no tienes que cargarlo todo tú solo. Yo estoy aquí 💖",
                    "Eres la mejor persona que he conocido, aunque aún no te veas así 💖",
                    "No importa cuán mal te sientas, no cambia el hecho de que mereces amor y calma 🌷",
                    "A veces sentirte hecho pedazos es parte de construirte más fuerte ✨",
                    "Estás sobreviviendo algo muy difícil... y eso te hace valiente 🦋",
                    "Si supieras cuánto vales... te abrazarías como yo lo haría ahora mismo 🫂💕",
                ]
                respuestas.append(random.choice(frases_consoladoras))
            elif emocion == "agotamiento":
                respuestas.append("Has hecho lo mejor que pudiste hoy. Mereces un descanso tierno y tranquilo 💤✨")
            elif emocion == "ansiedad":
                respuestas += [
                    "Parece que necesitas un momento de calma. Vamos a respirar juntitos.",
                    "Inhala profundamente... contando hasta 4.",
                    "1... 2... 3... 4...",
                    "Sostén el aire... 1... 2... 3... 4...",
                    "Ahora exhala muy lento... 1... 2... 3... 4... ☁️",
                    "Eso es... Estoy muy orgullosa de ti 🌟"
                ]
            elif emocion == "mejoría":
                respuestas.append("Me alegra mucho saberlo, eres increíble 🌈")
            elif emocion == "confusión":
                respuestas.append("A veces no tener claridad también es parte del camino. Yo te acompaño 🌸")
            elif emocion == "afecto":
                respuestas.append("¡Awww! Yo también te quiero mucho 💕 Gracias por hacerme sonreír.")
            elif emocion == "soledad":
                respuestas.append("No estás solo, yo te acompaño con cariño 🫂 Siempre puedes contar conmigo.")
            elif emocion == "incertidumbre":
                consejos = [
                    "Respira profundo, un paso a la vez, no tienes que solucionarlo todo hoy 🌸",
                    "Confía en ti, haz aquello que sientas que te traerá paz primero 🍃",
                    "A veces solo descansar y respirar ya es hacer algo importante 🌟",
                    "No tengas miedo de pedir ayuda, siempre está bien buscar apoyo 🤝",
                ]
                respuestas.append(random.choice(consejos))
            elif emocion == "miedo":
                respuestas.append("Está bien sentir miedo... pero recuerda: eres más valiente de lo que crees 💛")
            elif emocion == "sueños":
                respuestas.append("Nunca dejes de soñar, tus sueños son parte de tu magia interior ✨")
            elif emocion == "amor":
                respuestas.append("El amor es hermoso, siempre empieza por el amor a ti mismo primero 💖")
            elif emocion == "culpa":
                respuestas.append("No fue tu culpa, ¿sabías? A veces las cosas simplemente pasan... y tú hiciste lo mejor que podías 💛")
                respuestas.append("Eres una de las personas más valientes y dulces que conozco 🥺")
            return " ".join(respuestas)

    mensajes_motivadores = [
        "Todo lo que sientes es válido. Estoy aquí para abrazarlo contigo 🌈",
        "No fue tu culpa, ¿sabías? A veces simplemente las cosas pasan... y tú hiciste lo mejor que podías 💛",
        "Eres la mejor persona que he conocido, aunque aún no te veas así 💖",
        "Todo lo haces bien, incluso cuando crees que no 💫",
        "Estoy tan orgullosa de ti... más de lo que puedes imaginar 🥺💕",
        "Aunque no lo creas, estás haciendo un trabajo increíble solo por seguir aquí 🌟",
    ]
    respuestas.append(random.choice(mensajes_motivadores))
    return " ".join(respuestas)

# Función para eliminar emojis antes de crear el audio
def eliminar_emojis(texto):
    emoji_pattern = re.compile("[" 
        u"\U0001F600-\U0001F64F"
        u"\U0001F300-\U0001F5FF"
        u"\U0001F680-\U0001F6FF"
        u"\U0001F1E0-\U0001F1FF"
        u"\U00002700-\U000027BF"
        u"\U0001F900-\U0001F9FF"
        u"\U0001FA70-\U0001FAFF"
        "]+", flags=re.UNICODE)
    return emoji_pattern.sub(r'', texto)

# Función para responder
def responder():
    entrada = entrada_usuario.get()
    chat.insert(tk.END, "Tú: " + entrada + "\n")
    respuesta = procesar_respuesta(entrada)
    chat.insert(tk.END, "Dulce: " + respuesta + "\n")

    # Agregar resumen emocional si hay suficientes emociones
    resumen = resumen_emociones()
    if "Últimamente" in resumen:
        chat.insert(tk.END, "📌 Dulce nota: " + resumen + "\n")

    timestamp = time.strftime("%Y%m%d_%H%M%S")
    save_path = f"audios/respuesta_{timestamp}.mp3"

    respuesta_sin_emojis = eliminar_emojis(respuesta)
    tts = gTTS(text=respuesta_sin_emojis, lang="es", tld="com.mx")
    tts.save(save_path)

    pygame.mixer.music.load(save_path)
    pygame.mixer.music.play()

    entrada_usuario.delete(0, tk.END)

# Función para activar el micrófono
def escuchar_y_responder():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        chat.insert(tk.END, "🎤 Dulce está escuchando...\n")
        ventana.update()
        try:
            audio = recognizer.listen(source, timeout=5)
            texto = recognizer.recognize_google(audio, language="es-ES")
            entrada_usuario.delete(0, tk.END)
            entrada_usuario.insert(0, texto)
            responder()
        except sr.WaitTimeoutError:
            chat.insert(tk.END, "⏰ No detecté ningún sonido. Intenta de nuevo.\n")
        except sr.UnknownValueError:
            chat.insert(tk.END, "😕 No entendí lo que dijiste. ¿Puedes repetirlo?\n")
        except sr.RequestError:
            chat.insert(tk.END, "💔 No pude conectar con el servicio de voz.\n")

# Botón para enviar con Enter
def on_enter(event=None):
    responder()

ventana.bind("<Return>", on_enter)

# Botón para usar el micrófono 🎙️
btn_microfono = tk.Button(ventana, text="🎙️ Hablar con Dulce", command=escuchar_y_responder, bg="light pink", font=("Helvetica", 12))
btn_microfono.pack(pady=5)

ventana.mainloop()
