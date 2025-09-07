from modelo.nodo import nodo

class lista:
    def __init__(self):
        self.cabeza = None #apunta al primer nodo
        self._largo = 0 #contador de elementos

    def esta_vacia(self):
        return self.cabeza is None #retorna true si la lista no tiene nodos

    def agregar_al_final(self, dato):
        nuevo = nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.sig is not None: #recorre hasta el ultimo
                actual = actual.sig
            actual.sig = nuevo
        self._largo += 1

    def agregar_al_inicio(self, dato):
        #inserta un nuevo nodo al inicio moviendo la cabeza
        nuevo = nodo(dato)
        nuevo.sig = self.cabeza
        self.cabeza = nuevo
        self._largo +=1

    def eliminar_por_predicado(self, coincide):
        #elimina el primer nodo en el que su dato cumpla la condicion (lambda)
        anterior = None
        actual = self.cabeza
        while actual is not None:
            if coincide(actual.dato):
                if anterior is None: #si es el primero
                    self.cabeza = actual.sig
                else:
                    anterior.sig = actual.sig
                self._largo -= 1
                return True
            anterior = actual
            actual = actual.sig
        return False    

    def buscar_por_predicado(self, coincide):
        actual = self.cabeza
        while actual is not None:
            if coincide(actual.dato):
                return actual.dato
            actual = actual.sig
        return None

    #permite usar len(lista)
    def __len__(self):
        return self._largo

    #iterador para recorrer la lista con for
    def iterar(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.sig

    def extraer_primero(self):
        # elimina y retorna el primer elemento
        if self.cabeza is None:
            return None
        dato = self.cabeza.dato
        self.cabeza = self.cabeza.sig
        self._largo -= 1
        return dato


    def ver_primero(self):
        # retorna el dato del primer nodo sin eliminarlo
        return None if self.cabeza is None else self.cabeza.dato