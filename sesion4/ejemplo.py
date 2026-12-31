#Ejemplo de Principio de Responsabilidad Única (SRP) en Python
class Factura:
    def __init__(self, items):
        self.items = items

    '''def calcular_total(self):
        total = 0
        for item in self.items:
            total += item['precio']
        return total'''

    '''def imprimir_factura(self):
        for item in self.items:
            print(f"Producto: {item['nombre']}, Precio: {item['precio']}")'''


class CalculadoraFactura:
    def calcular_total(self, items):
        total = 0
        for item in items:
            total += item['precio']
        return total


class ImpresoraFactura:
    def imprimir_factura(self, items):
        for item in items:
            print(f"Producto: {item['nombre']}, Precio: {item['precio']}")


#Ejemplo de
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

class Empleado:
    def __init__(self, Empleado):
        self.Empleado = Empleado
    def mostrar_empleado(self):
        print(f"Empleado: {self.Empleado}")


class IEmpleado:
    def mostrar_empleado(self):
        pass


class EmpleadoAdaptacion(IEmpleado):
    def __init__(self, nombre):
        self.nombre = nombre

    def obtener_nombre(self):
        return self.nombre


class GestionEmpleados:
    def __init__(self, Empleado):
        self.empleado = Empleado

    def mostrar_empleado(self):
        print(f"Nombre: {self.empleado.obtener_nombre()}")

empleado = EmpleadoAdaptacion("Juan")
gestion = GestionEmpleados(empleado)
gestion.mostrar_empleado()