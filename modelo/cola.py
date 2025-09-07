
from modelo.lista import lista

class cola:
    def __init__(self):
        self._datos = lista()

    def encolar(self, x):
        self._datos.agregar_al_final(x)

    def desencolar(self):
        return self._datos.extraer_primero()
    
    #mira el primero sin remover
    def frente(self):
        # mira el primero sin remover
        return self._datos.ver_primero()
    
    def esta_vacia(self):
        return self._datos.esta_vacia()
    
    def __len__(self):
        return len(self._datos)
    
    #muestra el iterador de la lista para recorrer la cola
    def iterar(self):
        return self._datos.iterar()
