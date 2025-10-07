    
__author__ = "nicoll López"
__license__ = "GPL"
__version__ = "1.0.0"
__email__ = "nicoll.lopez@campusucc.edu.co"

class Contacto:
    
    def __init__(self, nombre: str, direccion: str, telefono: int, correo: str):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo


    def __str__(self):
        return f'Nombre: {self.nombre}, Dirección: {self.direccion}, Teléfono: {self.telefono}, Correo: {self.correo}'

class Empresa:
    def __init__(self, nombre: str, direccion: str, telefono: int):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.contactos = []

    def agregar_contacto(self, nombre, direccion, telefono, correo):
        if (correo == c.correo for c in self.contactos):
            print("Correo ya registrado. No se puede agregar el contacto.")
            return False
        nuevo = Contacto(nombre, direccion, telefono, correo)
        self.contactos.append(nuevo)
        print("Contacto agregado exitosamente.")
        return True

    def buscar_contacto(self, nombre=None, correo=None):
        for c in self.contactos:
            if nombre and c.nombre == nombre:
                return c
            if correo and c.correo == correo:
                return c
        print("Usuario inexistente")
        return None

    def eliminar_contacto(self, nombre):
        for c in self.contactos:
            if c.nombre == nombre:
                self.contactos.remove(c)
                print("Contacto eliminado.")
                return True
        print("Usuario inexistente")
        return False

    def listar_contactos(self):
        if not self.contactos:
            print("No hay contactos registrados.")
        for c in self.contactos:
            print(c)

    def guardar_archivo(self, filename):
        with open(filename, 'w') as file:
            for c in self.contactos:
                file.write(str(c) + '\n')
        print("Archivo guardado exitosamente.")

    def actualizar_contacto(self, nombre, nueva_direccion, nuevo_telefono):
        contacto = self.buscar_contacto(nombre=nombre)
        if contacto:
            contacto.direccion = nueva_direccion
            contacto.telefono = nuevo_telefono
            print("Contacto actualizado.")
            return True
        print("Usuario inexistente")
        return False

def menu():
    empresa = Empresa("Mi Empresa", "Calle Principal 123", 5551234)
    while True:
        print("\n--- Menú ---")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Listar contactos")
        print("5. Guardar contactos en archivo")
        print("6. Actualizar contacto")
        print("7. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            n = input("Nombre: ")
            d = input("Dirección: ")
            t = int(input("Teléfono: "))
            c = input("Correo: ")
            empresa.agregar_contacto(n, d, t, c)
        elif opcion == "2":
            criterio = input("Buscar por (nombre/correo): ")
            valor = input(f"Ingrese {criterio}: ")
            contacto = empresa.buscar_contacto(nombre=valor if criterio=="nombre" else None, correo=valor if criterio=="correo" else None)
            if contacto:
                print(contacto)
        elif opcion == "3":
            n = input("Nombre del contacto a eliminar: ")
            empresa.eliminar_contacto(n)
        elif opcion == "4":
            empresa.listar_contactos()
        elif opcion == "5":
            f = input("Nombre del archivo: ")
            empresa.guardar_archivo(f)
        elif opcion == "6":
            n = input("Nombre del contacto a actualizar: ")
            d = input("Nueva dirección: ")
            t = int(input("Nuevo teléfono: "))
            empresa.actualizar_contacto(n, d, t)
        elif opcion == "7":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()