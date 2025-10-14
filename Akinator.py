from sklearn.tree import DecisionTreeClassifier
import pandas as pd

# Base de datos de ejemplo: características de géneros musicales
data = {
    # Preguntas: ritmo rápido, voces destacadas, electrónica, letras complejas,
    # guitarra eléctrica, orquesta, batería fuerte, melodía relajada,
    # bajo prominente, para bailar
    'ritmo_rapido': [1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'voces_destacadas': [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'instrumentos_electronicos': [1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'letras_complejas': [1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1],
    'guitarra_electrica': [0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0],
    'orquesta': [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    'bateria_fuerte': [1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'melodia_relajada': [0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1],
    'bajo_prominente': [1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0],
    'para_bailar': [1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0],
    'genero': ['Hip-Hop', 'Electrónica', 'Rock', 'Clásica', 'Reggaetón',
               'Pop', 'Techno', 'Jazz', 'Salsa', 'Metal', 'K-pop', 'R&B']
}

# Crear DataFrame y separar características (X) y etiquetas (y)
df = pd.DataFrame(data)
X = df.drop('genero', axis=1)
y = df['genero']

# Entrenar el árbol de decisión
model = DecisionTreeClassifier()
model.fit(X, y)

# Función para hacer preguntas y recolectar respuestas
def preguntar():
    print("\n¡Bienvenido al Akinator Musical! Responde con 's' (sí) o 'n' (no).")
    preguntas = [
        "¿Te gusta el ritmo rápido en la música?",
        "¿Prefieres canciones con voces destacadas?",
        "¿Te gustan los instrumentos electrónicos?",
        "¿Disfrutas letras complejas o profundas?",
        "¿Te gusta la guitarra eléctrica?",
        "¿Prefieres música con orquesta?",
        "¿Te atrae la batería fuerte?",
        "¿Disfrutas melodías relajadas?",
        "¿Te gusta el bajo prominente?",
        "¿Prefieres música para bailar?"
    ]
    respuestas = []
    for pregunta in preguntas:
        respuesta = input(f"{pregunta} (s/n): ").lower()
        while respuesta not in ['s', 'n']:
            print("Respuesta no válida. Usa 's' o 'n'.")
            respuesta = input(f"{pregunta} (s/n): ").lower()
        respuestas.append(1 if respuesta == 's' else 0)
    return respuestas

# Función para adivinar el género
def adivinar_genero(respuestas):
    return model.predict([respuestas])[0]

# Bucle principal
while True:
    respuestas_usuario = preguntar()
    genero_adivinado = adivinar_genero(respuestas_usuario)
    print(f"\n¡Creo que tu género musical es: **{genero_adivinado}**!")

    repetir = input("\n¿Quieres jugar de nuevo? (s/n): ").lower()
    if repetir != 's':
        print("\n¡Gracias por jugar! 🎶")
        break
