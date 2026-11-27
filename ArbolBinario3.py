from collections import deque
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

raiz = Nodo(int(input("¿Cuál es tu raíz? ")))
nivel = 1
arbol = deque([raiz])
while True:

    if not raiz:
        print("No hay más nodos pendientes en el árbol")
        break
    actual = arbol[0]

    opc = input("Nodo actual ["+str(nivel)+"] - ¿Agregar (i)zquierda, (d)erecha, (s)iguiente nodo ó (t)erminar: ")
    if opc == "i":
        valor = int(input("-> Valor para el hijo izquierdo: "))
        actual.izquierda = Nodo(valor)
        arbol.append(actual.izquierda)

    if opc == "d":
        valor = int(input("-> Valor para el hijo derecho: "))
        actual.derecha = Nodo(valor)
        arbol.append(actual.derecha)

    if opc == "s":
        nivel = nivel + 1
        arbol.popleft()

    if opc == "t":
        def imprimir_arbol(nodo, nivel=0, prefijo="Raíz: "):
            if nodo is not None:
                print("     "* nivel + prefijo + str(nodo.valor))
                imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
                imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ")

        imprimir_arbol(raiz)
        break