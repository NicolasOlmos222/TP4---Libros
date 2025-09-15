class Persona:
    def __init__(self, nombre, edad, dinero, banco, descuento):
        self.nombre = nombre
        self.edad = edad
        self.dinero = dinero
        self.banco = banco
        self.descuento = descuento
    
    def getInfo(self):
        return self.nombre, self.dinero, self.banco