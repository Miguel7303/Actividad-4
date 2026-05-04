from collections import deque

# ACTIVIDAD: RECORRIDOS EN ÁRBOLES Y GRAFOS

# Primera parte 
# Ejemplo: Árbol de decisión sobre dolor torácico

# CLASE PARA REPRESENTAR UN NODO DEL ÁRBOL

class Nodo:
    def __init__(self, numero, valor): #metodo constructor 
        self.numero = numero
        self.valor = valor
        self.hijos = []

    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)

    def __str__(self):
        return f"{self.numero}. {self.valor}"

# Nodo raíz
n1 = Nodo(1, "Dolor torácico")

# Segundo nivel
n2 = Nodo(2, "Enfermedades metabólicas")
n1.agregar_hijo(n2)

# Tercer nivel
n3 = Nodo(3, "Sí")
n4 = Nodo(4, "No")

n2.agregar_hijo(n3)
n2.agregar_hijo(n4)

# Rama izquierda: Sí
n5 = Nodo(5, "Dolor en reposo")
n3.agregar_hijo(n5)

n8 = Nodo(8, "Sospecha de infarto agudo")
n5.agregar_hijo(n8)

n11 = Nodo(11, "Dificultad para respirar")
n12 = Nodo(12, "Alteración de la consciencia")
n13 = Nodo(13, "Edema miembros inferiores")

n8.agregar_hijo(n11)
n8.agregar_hijo(n12)
n8.agregar_hijo(n13)

n16 = Nodo(16, "Posible edema pulmonar")
n17 = Nodo(17, "Trombosis venosa profunda")

n11.agregar_hijo(n16)
n11.agregar_hijo(n17)

n23 = Nodo(23, "Tromboembolismo pulmonar")
n17.agregar_hijo(n23)

n18 = Nodo(18, "Hipoxia cerebral")
n12.agregar_hijo(n18)

n24 = Nodo(24, "Arresto cardiaco")
n18.agregar_hijo(n24)

n19 = Nodo(19, "Falla cardiaca congestiva")
n13.agregar_hijo(n19)

n25 = Nodo(25, "Infarto del lado derecho")
n19.agregar_hijo(n25)

# Rama derecha: No
n6 = Nodo(6, "Dolor con actividad")
n7 = Nodo(7, "Dolor a la palpación")

n4.agregar_hijo(n6)
n4.agregar_hijo(n7)

n9 = Nodo(9, "No mejora con el reposo")
n6.agregar_hijo(n9)

n14 = Nodo(14, "Sí")
n15 = Nodo(15, "No")

n9.agregar_hijo(n14)
n9.agregar_hijo(n15)

n20 = Nodo(20, "Angina inestable")
n21 = Nodo(21, "Angina estable")

n14.agregar_hijo(n20)
n15.agregar_hijo(n21)

n10 = Nodo(10, "Antecedente de gripe")
n7.agregar_hijo(n10)

n22 = Nodo(22, "Costocondritis")
n10.agregar_hijo(n22)

# RECORRIDOS DE ÁRBOLES

def preorden(nodo):
    """
    Recorrido Preorden:
    Primero visita el nodo actual y luego sus hijos.
    """
    resultado = [str(nodo)]

    for hijo in nodo.hijos:
        resultado.extend(preorden(hijo))

    return resultado


def postorden(nodo):
    """
    Recorrido Postorden:
    Primero visita los hijos y al final el nodo actual.
    """
    resultado = []

    for hijo in nodo.hijos:
        resultado.extend(postorden(hijo))

    resultado.append(str(nodo))

    return resultado


def inorden(nodo):
    """
    Recorrido Inorden:
    1. Se recorre el primer hijo.
    2. Se visita el nodo actual.
    3. Se recorren los demás hijos.
    """
    resultado = []

    if len(nodo.hijos) > 0:
        resultado.extend(inorden(nodo.hijos[0]))

    resultado.append(str(nodo))

    for hijo in nodo.hijos[1:]:
        resultado.extend(inorden(hijo))

    return resultado

# SEGUNDA PARTE
# REPRESENTACIÓN DEL ÁRBOL COMO GRAFO

grafo = {
    "1. Dolor torácico": ["2. Enfermedades metabólicas"],
    "2. Enfermedades metabólicas": ["3. Sí", "4. No"],

    "3. Sí": ["5. Dolor en reposo"],
    "5. Dolor en reposo": ["8. Sospecha de infarto agudo"],
    "8. Sospecha de infarto agudo": [
        "11. Dificultad para respirar",
        "12. Alteración de la consciencia",
        "13. Edema miembros inferiores"
    ],

    "11. Dificultad para respirar": [
        "16. Posible edema pulmonar",
        "17. Trombosis venosa profunda"
    ],
    "17. Trombosis venosa profunda": ["23. Tromboembolismo pulmonar"],

    "12. Alteración de la consciencia": ["18. Hipoxia cerebral"],
    "18. Hipoxia cerebral": ["24. Arresto cardiaco"],

    "13. Edema miembros inferiores": ["19. Falla cardiaca congestiva"],
    "19. Falla cardiaca congestiva": ["25. Infarto del lado derecho"],

    "4. No": [
        "6. Dolor con actividad",
        "7. Dolor a la palpación"
    ],

    "6. Dolor con actividad": ["9. No mejora con el reposo"],
    "9. No mejora con el reposo": ["14. Sí", "15. No"],

    "14. Sí": ["20. Angina inestable"],
    "15. No": ["21. Angina estable"],

    "7. Dolor a la palpación": ["10. Antecedente de gripe"],
    "10. Antecedente de gripe": ["22. Costocondritis"],

    "16. Posible edema pulmonar": [],
    "23. Tromboembolismo pulmonar": [],
    "24. Arresto cardiaco": [],
    "25. Infarto del lado derecho": [],
    "20. Angina inestable": [],
    "21. Angina estable": [],
    "22. Costocondritis": []
}

# RECORRIDO DFS

def dfs(grafo, inicio, visitados=None):
    """
    DFS: Búsqueda en profundidad.
    Explora una rama completa antes de regresar.
    """
    if visitados is None:
        visitados = set()

    recorrido = []

    if inicio not in visitados:
        visitados.add(inicio)
        recorrido.append(inicio)

        for vecino in grafo[inicio]:
            recorrido.extend(dfs(grafo, vecino, visitados))

    return recorrido

# RECORRIDO BFS

def bfs(grafo, inicio):
    """
    BFS: Búsqueda en anchura.
    Recorre primero los nodos más cercanos al nodo inicial.
    """
    visitados = set()
    cola = deque([inicio])
    recorrido = []

    while cola:
        nodo = cola.popleft()

        if nodo not in visitados:
            visitados.add(nodo)
            recorrido.append(nodo)

            for vecino in grafo[nodo]:
                if vecino not in visitados:
                    cola.append(vecino)

    return recorrido

# EJECUCIÓN DE LOS ALGORITMOS

print("RECORRIDO PREORDEN:")
print(" -> ".join(preorden(n1)))

print("\nRECORRIDO INORDEN:")
print(" -> ".join(inorden(n1)))

print("\nRECORRIDO POSTORDEN:")
print(" -> ".join(postorden(n1)))

print("\nRECORRIDO DFS:")
print(" -> ".join(dfs(grafo, "1. Dolor torácico")))

print("\nRECORRIDO BFS:")
print(" -> ".join(bfs(grafo, "1. Dolor torácico")))