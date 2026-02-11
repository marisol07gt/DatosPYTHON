"""
Implementacin de Estructuras Lineales en Python
Autor: Estudiante
Fecha: [Fecha Actual]
"""

class Nodo:
    """Nodo para estructuras lineales"""
    def __init__(self, dato):
        self.dato = dato        # Almacena el valor del nodo
        self.siguiente = None   # Referencia al siguiente nodo (None inicialmente)

class ListaEnlazadaSimple:
    """Implementación de Lista Enlazada Simple"""
    def __init__(self):
        self.cabeza = None  # Referencia al primer nodo
        self.cola = None    # Referencia al ltimo nodo (optimizacion O(1))
    
    def insertar_inicio(self, dato):
        """
        Inserción al inicio: O(1) - tiempo constante
        Logica: Nuevo nodo apunta a cabeza actual, luego cabeza apunta al nuevo nodo
        """
        nuevo_nodo = Nodo(dato)
        
        if self.cabeza is None:  # Lista vacia
            self.cabeza = nuevo_nodo
            self.cola = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self.cabeza  # Nuevo nodo -> antigua cabeza
            self.cabeza = nuevo_nodo            # Actualizar cabeza
    
    def insertar_final(self, dato):
        """
        Inserción al final: O(1) con referencia cola
        Logica: Último nodo actual apunta al nuevo, actualizar referencia cola
        """
        nuevo_nodo = Nodo(dato)
        
        if self.cabeza is None:  # Lista vacia
            self.cabeza = nuevo_nodo
            self.cola = nuevo_nodo
        else:
            self.cola.siguiente = nuevo_nodo  # ultimo nodo -> nuevo nodo
            self.cola = nuevo_nodo            # Actualizar cola
    
    def eliminar(self, dato):
        """
        Eliminacion por valor: O(n) - busqueda lineal
        Logica: Buscar nodo y ajustar referencias del nodo anterior
        """
        if self.cabeza is None:  # Lista vacia
            return False
        
        # Caso especial: eliminar cabeza
        if self.cabeza.dato == dato:
            self.cabeza = self.cabeza.siguiente
            if self.cabeza is None:  # Lista quedó vacia
                self.cola = None
            return True
        
        # Buscar nodo a eliminar
        actual = self.cabeza
        while actual.siguiente is not None and actual.siguiente.dato != dato:
            actual = actual.siguiente
        
        if actual.siguiente is not None:
            # Nodo encontrado, saltarlo en la referencia
            actual.siguiente = actual.siguiente.siguiente
            
            # Actualizar cola si se elimino el ultimo
            if actual.siguiente is None:
                self.cola = actual
            return True
        
        return False  # No encontrado
    
    def recorrer(self):
        """
        Recorrido/Impresión: O(n) - visita cada nodo una vez
        Lógica: Iterar desde cabeza hasta None
        """
        actual = self.cabeza
        elementos = []
        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.siguiente  # Avanzar al siguiente nodo
        print("Lista: " + " -> ".join(elementos) + " -> None")

class Pila:
    """Implementacion de Pila (LIFO) usando Lista Enlazada"""
    def __init__(self):
        self.cima = None  # Referencia al nodo superior
    
    def push(self, dato):
        """
        Push: O(1) - insertar en cima
        Logica: Nuevo nodo apunta a cima actual, actualizar cima
        """
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cima  # Nuevo nodo -> antigua cima
        self.cima = nuevo_nodo            # Actualizar cima
    
    def pop(self):
        """
        Pop: O(1) - eliminar y retornar cima
        Logica: Retirar nodo superior, actualizar referencia cima
        """
        if self.cima is None:
            print("Pila vacia")
            return None
        
        valor = self.cima.dato           # Guardar valor a retornar
        self.cima = self.cima.siguiente  # Mover cima al siguiente nodo
        return valor
    
    def peek(self):
        """
        Peek: O(1) - observar cima sin modificar
        Logica: Retornar valor sin cambiar referencias
        """
        if self.cima is None:
            print("Pila vacia")
            return None
        return self.cima.dato
    
    def mostrar(self):
        """Mostrar estado de la pila: O(n)"""
        actual = self.cima
        elementos = []
        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
        print("Pila (cima -> base): " + " ".join(elementos) if elementos else "Pila vacía")

class Cola:
    """Implementacion de Cola (FIFO) usando Lista Enlazada"""
    def __init__(self):
        self.frente = None    # Referencia al primer nodo
        self.final_cola = None  # Referencia al ultimo nodo
    
    def enqueue(self, dato):
        """
        Enqueue: O(1) - insertar al final
        Logica: Último nodo apunta al nuevo, actualizar final_cola
        """
        nuevo_nodo = Nodo(dato)
        
        if self.frente is None:  # Cola vacia
            self.frente = nuevo_nodo
            self.final_cola = nuevo_nodo
        else:
            self.final_cola.siguiente = nuevo_nodo  # ultimo nodo -> nuevo nodo
            self.final_cola = nuevo_nodo            # Actualizar final_cola
    
    def dequeue(self):
        """
        Dequeue: O(1) - eliminar y retornar frente
        Logica: Retirar primer nodo, actualizar referencia frente
        """
        if self.frente is None:
            print("Cola vacia")
            return None
        
        valor = self.frente.dato           # Guardar valor a retornar
        self.frente = self.frente.siguiente  # Mover frente al siguiente
        
        # Si cola quedo vacia, actualizar final_cola
        if self.frente is None:
            self.final_cola = None
        
        return valor
    
    def front(self):
        """
        Front: O(1) - observar frente sin modificar
        Logica: Retornar valor sin cambiar referencias
        """
        if self.frente is None:
            print("Cola vacia")
            return None
        return self.frente.dato
    
    def mostrar(self):
        """Mostrar estado de la cola: O(n)"""
        actual = self.frente
        elementos = []
        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
        print("Cola (frente -> final): " + " ".join(elementos) if elementos else "Cola vacia")

# Programa principal para pruebas
if __name__ == "__main__":
    print("PRUEBA LISTA ENLAZADA SIMPLE")
    lista = ListaEnlazadaSimple()
    lista.insertar_inicio(10)
    lista.insertar_final(20)
    lista.insertar_inicio(5)
    lista.recorrer()
    lista.eliminar(10)
    lista.recorrer()
    
    print("\nPRUEBA PILA")
    pila = Pila()
    pila.push(1)
    pila.push(2)
    pila.push(3)
    pila.mostrar()
    print(f"Peek: {pila.peek()}")
    print(f"Pop: {pila.pop()}")
    pila.mostrar()
    
    print("\nPRUEBA COLA ")
    cola = Cola()
    cola.enqueue(10)
    cola.enqueue(20)
    cola.enqueue(30)
    cola.mostrar()
    print(f"Front: {cola.front()}")
    print(f"Dequeue: {cola.dequeue()}")
    cola.mostrar()