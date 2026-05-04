import random
generated_number = random.randint(1, 10)
userGuess = int(input("Bienvenido al juego de adivinar el número! Introduce tu suposición: "))
if userGuess == generated_number:
    print("¡Felicidades! Has adivinado el número.")
elif userGuess < generated_number:
    print("Tu suposición es demasiado baja. Intenta de nuevo.")
else:
    print("Tu suposición es demasiado alta. Intenta de nuevo.")

