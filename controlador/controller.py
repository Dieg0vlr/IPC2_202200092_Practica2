from modelo.cola import cola
from modelo.paciente import paciente

class controller:
    def __init__(self):
        #cola FIFO de pacientes
        self.turnos = cola()

    def _tiempo_por_especialidad(self, esp):
        if esp == "Medicina General":
            return 10
        elif esp == "Pediatria":
            return 15
        elif esp == "Ginecologia":
            return 20
        elif esp == "Dermatologia":
            return 25
        return 10 #valor por si escriben otra cosa

    def _recalcular_tiempos(self):
        #recorre la cola acumulando espera y total
        acumulado = 0
        for p in self.turnos.iterar():
            p.tiempo_atencion = self._tiempo_por_especialidad(p.especialidad)
            p.tiempo_espera = acumulado
            p.tiempo_total = p.tiempo_espera + p.tiempo_atencion
            acumulado += p.tiempo_atencion

    #rutas
    def nuevo_turno(self, nombre, edad, especialidad):
        #valida entradas basicas
        if nombre is None or nombre.strip() == "":
            return False, "El nombre es obligatorio"
        try:
            #asegurar entero
            e = int(edad)
            if e < 0:
                return False, "La edad no puede ser negativa"
        except Exception:
            return False, "La edad debe ser un numero entero"

        p = paciente(nombre.strip(), e, especialidad.strip())
        #asigna tiempo de atencion segun especialidad antes de meter a la cola
        p.tiempo_atencion = self._tiempo_por_especialidad(p.especialidad)
        self.turnos.encolar(p)
        #despues de meter a la cola recalculamos espera
        self._recalcular_tiempos()
        return True, "Turno registrado"

    def atender_paciente(self):
        if self.turnos.esta_vacia():
            return False, None, "No hay turnos pendientes"
        p = self.turnos.desencolar()
        #despues de atender recalcular tiempos de quienes quedan
        self._recalcular_tiempos()
        return True, p, "Paciente atendido"

    def ver_cola(self):
        return self.turnos.iterar()

    def tamanio_cola(self):
        return len(self.turnos)
    
        


