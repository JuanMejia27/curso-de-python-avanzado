'''class Vehiculo:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def arrancar(self):
        print(f"El vehículo {self.marca} {self.modelo} está arrancando.")

    def detener(self):
        print(f"El vehículo {self.marca} {self.modelo} se ha detenido.")

    def mostrar_informacion(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}, Color: {self.color}")


class Coche(Vehiculo):
    def __init__(self, marca, modelo, color, num_puertas):
        super().__init__(marca, modelo, color)
        self.num_puertas = num_puertas

    def encender_luces(self):
        print(f"El coche {self.marca} {self.modelo} ha encendido las luces.")

    def arrancar(self):
        print(f"El coche {self.marca} de color {self.color} está arrancando.")


mi_coche = Coche("Toyota", "Corolla", "Rojo", 4)
mi_coche.arrancar()'''

#Clase Empleado y Reporte con herencia y polimorfismo
'''class Empleado:
    def _init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def calcular_salario(self):
        return self.salario


class Reporte:
    def imprimir_reporte(self, empleado):
        print(f"Empleado: {empleado.nombre}, Salario: {empleado.calcular_salario()}")


empleado1 = Empleado("Juan", 3000)
reporte = Reporte()
reporte.imprimir_reporte(empleado1)'''

#
class Empleado:
    def calcular_salario(self):
        pass


class EmpleadoTiempoCompleto(Empleado):
    def calcular_calario(self):
        return 4000


class EmpleadoMedioTiempo(Empleado):
    def calcular_salario(self):
        return 2000