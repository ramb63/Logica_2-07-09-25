#1 variable de control, contador, suma o condicion que regule el cliclo de estar inicializada

#x =5 
#while x > 0:
#    print(f"iteracion de x: {x}")
#    x = x -1 #actulizador de condicion
#print("fin")

#errores que generan un buble infinito:

#no actulizar la condicion dentro del bucle

#colocar mal la condicion (siempre verdadera o siempre falsa)

#cuando estamos comparando algo usando = en vez de ==, esto en python da error, pero hay otros lenguajes donde funciona

#lecturas no acotadas, uso de sentinelas

# un sentinela es un valor especial que indica "terminar"

#texto = input("escribe algo o (fin) para terminar: ")
#while texto != "fin":
#    print(f"He leido siguiente {texto}")
#    texto = input("escribe algo o (fin) para terminar: ")
#print("Listo")


#while True:
#    n = int(input("numero (0 para terminar: )"))
#    if n == 0:
#        break
#    print(F"cuadro {n * n}")
#print("terminado")






#sentinela con contadores y acumuladores.

#suma, conteo = 0 , 0
#while True:
#    dato = input("Monto (enter vacio para terminar): ")
#    if dato == "":
#        break
#    monto =float(dato)
#    suma = suma + monto
#    conteo = conteo + 1

#if conteo > 0:
#    print(f"El total es {suma} y el promedio es {suma/conteo}")
#else: 
#    print("Joa, no agregaste nada mani")
    

#banderas o flags

# una bandera es una variable boleana que recuerda si paso algo

#encontrado = False
#while True:
#    palabra = input("Escriba una palabra o X para salir: ")
#    if palabra == "x":
#        break
#    if palabra == "python":
#        encontrado = True

#if encontrado:
#    print("aparecio 'python' al menos una vez")
#else:
#    print("nunca se escribio la palabra 'python'")

# break y continue
# break frena el ciclo
# continue : salta a la siguiente iteracion.
# 
#saltar numeros negativos y solo a sumar positivos
#
suma = 0

while True:
    n = int(input("ingrese un numero (0 para finalizar: )"))
    if n == 0:
        break
    if n < 0:
        continue
    suma = suma + n
print(f" la suma unicamente de los positivos es {suma}")
