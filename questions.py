import random
categorias = {
    "Programacion" : ["python", "programa", "variable", "funcion", "bucle", "cadena", "entero", "lista"],
    "Clubes" : ["lanus", "quilmes", "chacarita", "velez", "boca", "river", "yupanqui"],
    "Computadora" : ["monitor", "grafica", "procesador", "gabinete", "mouse", "teclado", "ram", "fuente"]
}

print("¡Bienvenido al Ahorcado!")
print("Categorías disponibles:")
for cat in categorias.keys():
    print(f"    {cat}")

while True:
    # le decimos que elija una categoría
    categoria_elegida = input("Ingrese el nombre de la categoría: ").capitalize()
    
    # nos fijamos si existe esa categoría
    if categoria_elegida in categorias:
        # mezclamos la categoría para que salgan palabras al azar y no se repitan
        lista_palabras = random.sample(categorias[categoria_elegida], len(categorias[categoria_elegida]))
        break
    else:    
        print("Categoría no existente")

for word in lista_palabras:
    puntaje = 0
    guessed = []
    attempts = 6
    gano = False
    while attempts > 0:
        # Mostrar progreso: letras adivinadas y guiones para las que faltan
        progress = ""
        for letter in word:
            if letter in guessed:
                progress += letter + " "
            else:
                progress += "_ "
        print(progress)
        # Verificar si el jugador ya adivinó la palabra completa
        if "_" not in progress:
            print("¡Ganaste!")
            puntaje += 6
            gano = True
            break
        elif "_" in progress:
            print(f"Intentos restantes: {attempts}")
            print(f"Letras usadas: {', '.join(guessed)}")
            letter = input("Ingresá una letra: ")
            if len(letter) == 1 and letter.isalpha():
                if letter in guessed:
                    print("Ya usaste esa letra.")
                elif letter in word:
                    guessed.append(letter)
                    print("¡Bien! Esa letra está en la palabra.")
                else:
                    guessed.append(letter)
                    attempts -= 1
                    puntaje -= 1
                    print("Esa letra no está en la palabra.")
                    print()
            else:
                print("Entrada no válida")
    if not gano:
        puntaje = 0
        print(f"¡Perdiste! La palabra era: {word}")
    print(f"Puntaje Final: {puntaje}/6")