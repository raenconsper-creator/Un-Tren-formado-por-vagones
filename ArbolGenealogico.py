
# Implementar un árbol genealógico en Python 
# utilizando una estructura de árbol 
# buscar y recorrer el árbol en preorden, inorden y postorden.

# Programador: Rafael Constanzo

class Persona:

    def __init__(self, nombre):
        self.nombre = nombre
        self.izquierdo = None
        self.derecho = None

class ArbolGenealogico:

    def __init__(self, nombre_raiz):
        self.raiz = Persona(nombre_raiz)

    def _buscar_nodo(self, nodo_actual, nombre):
        if nodo_actual is None:
            return None
        if nodo_actual.nombre == nombre:
            return nodo_actual
        encontrado = self._buscar_nodo(nodo_actual.izquierdo, nombre)
        if encontrado is not None:
            return encontrado

        encontrado = self._buscar_nodo(nodo_actual.derecho, nombre)
        if encontrado is not None:
            return encontrado

        return None

    def insertar(self, nombre, padre, posicion):
        padre = self._buscar_nodo(self.raiz, padre)
        if padre is None:
            print(f"No se encontró el padre '{padre}' en el árbol.")
            return

        nuevo = Persona(nombre)
        if posicion == "izquierdo":
            padre.izquierdo = nuevo
            
        elif posicion == "derecho":
            padre.derecho = nuevo
                
        else:
            print(f"Lado no válido.  Usar izquierdo o derecho.")
        

    def buscar(self, nombre):
        persona = self._buscar_nodo(self.raiz, nombre)
        if persona:
            print(f"{nombre} si se encontró en el árbol genealógico.")
        else:
            print(f"{nombre} no se encontró en el árbol genealógico.")
    

    def preorden(self, nodo=None, inicio=True):
            if inicio:
                nodo = self.raiz
            if nodo is None:
                return []
            else:
                result = [nodo.nombre]
                if nodo.izquierdo:
                    result.extend(self.preorden(nodo.izquierdo, False))
                if nodo.derecho:
                    result.extend(self.preorden(nodo.derecho, False))
                return result
            
    def inorden(self, nodo=None, inicio=True):
        if inicio:
            nodo = self.raiz
        if nodo is None:
            return []
        else:
            result = []
            if nodo.izquierdo:
                result.extend(self.inorden(nodo.izquierdo, False))
            result.append(nodo.nombre)
            if nodo.derecho:
                result.extend(self.inorden(nodo.derecho, False))
            return result

    def postorden(self, nodo=None, inicio=True):
        if inicio:
            nodo = self.raiz
        if nodo is None:
            return []
        else:
            result = []
            if nodo.izquierdo:
                result.extend(self.postorden(nodo.izquierdo, False))
            if nodo.derecho:
                result.extend(self.postorden(nodo.derecho, False))
            result.append(nodo.nombre)
            return result   


    def mostrar_preorden(self):
                print(" -> ".join(self.preorden()))
    
    def mostrar_inorden(self):
        print(" -> ".join(self.inorden()))

        
    def mostrar_postorden(self):
        print(" -> ".join(self.postorden())) 

def main() -> None:
    arbol = ArbolGenealogico("Carlos")
    arbol.insertar("Miguel", "Carlos", "izquierdo")
    arbol.insertar("Laura", "Carlos", "derecho")
    arbol.insertar("Pedro", "Miguel", "izquierdo")
    arbol.insertar("Ana", "Miguel", "derecho")
    arbol.insertar("Sofía", "Laura", "derecho")

    print("Árbol genealógico construido correctamente.\n")

    print("Recorrido preorden:")
    arbol.mostrar_preorden()
    print()

    print("Recorrido inorden:")
    arbol.mostrar_inorden()
    print()

    print("Recorrido postorden:")
    arbol.mostrar_postorden()
    print()

    print("Búsqueda de Ana:")
    arbol.buscar("Ana")


if __name__ == "__main__":
    main()