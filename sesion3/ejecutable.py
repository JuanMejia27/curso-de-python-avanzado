'''class MiMetaClass(type):
    def __new__(cls, name, bases, attrs):
        # Aquí puedes modificar los atributos de la clase antes de crearla
        print(f"Creando clase {name} con metaclase MiMetaClass")
        return super().__new__(cls, name, bases, attrs)

class MiClase(metaclass=MiMetaClass):
    pass

class Ejemplo:
    atributo = "Valor del atributo"

obj1 = Ejemplo()
#hasattr(obj1, "atributo") #True
#getattr(obj1, "atributo") #Valor del atributo
setattr(obj1, "atributo", 42)
print(obj1.atributo) #42
delattr(obj1, "atributo")
print(obj1.atributo) '''

#Metaclases para registrar clases derivadas
class RegistroClases(type):
    clases_registradas = []

    def __new__(cls, nombre, base_clases, diccionario):
        nueva_clase = super().__new__(cls, nombre, base_clases, diccionario)
        cls.clases_registradas.append(nueva_clase)
        return nueva_clase


class ClaseBase(metaclass=RegistroClases):
    pass


class ClaseDerivada1(ClaseBase):
    pass


class ClaseDerivada2(ClaseBase):
    pass

for clase in RegistroClases.clases_registradas:
    print(clase.__name__)


class Validacion:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
    def validar(self):
        for atributo in dir(self):
            if atributo.startswith('val_'):
                metodo = getattr(self, atributo)
                if callable(metodo):
                    metodo()

class MiFormulario(Validacion):
    def __init__(self, nombre, edad):
        super().__init__(nombre=nombre, edad=edad)

    def val_nombre(self):
        if not isinstance(self.nombre, str):
            print("El nombre no es una cadena de texto.")

    def val_edad(self):
        if not (isinstance(self.edad, (int, float))and self.edad > 0):
            print("La edad no es un número.")
        elif self.edad < 0:
            print("La edad no puede ser negativa.")


formulario = MiFormulario(nombre="Juan", edad=32)
formulario.validar()  # Esto ejecutará los métodos de validación definidos en MiFormulario
formulario2 = MiFormulario(nombre=123, edad=-5)
formulario2.validar()  # Esto ejecutará los métodos de validación definidos en MiFormulario
formulario3 = MiFormulario(nombre="Ana", edad="veinticinco")
formulario3.validar()  # Esto ejecutará los métodos de validación definidos en Mi