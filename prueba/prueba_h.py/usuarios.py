usuarioUno= 9
usuarioDos= 10
usuarioTres= 7

if (usuarioUno > usuarioDos) and (usuarioUno > usuarioTres):
    print("El usuario con más puntos es el usuarioUno con", usuarioUno, "puntos.")
elif (usuarioDos > usuarioUno) and (usuarioDos > usuarioTres):
    print("El usuario con más puntos es el usuarioDos con", usuarioDos, "puntos.")
else:
    print("El usuario con más puntos es el usuarioTres con", usuarioTres, "puntos.")