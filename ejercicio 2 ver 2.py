class Paciente:
    def __init__(self):
        self.__nombre = ""
        self.__cedula = 0
        self.__genero = ""
        self.__servicio = ""

 
    def asignarNombre(self, n):
        self.__nombre = n
    def asignarCedula(self, c):
        self.__cedula = c
    def asignarGenero(self, g):
        self.__genero = g
    def asignarServicio(self, s):
        self.__servicio = s


    def verNombre(self):
        return self.__nombre
    def verCedula(self):
        return self.__cedula
    def verGenero(self):
        return self.__genero
    def verServicio(self):
        return self.__servicio

class Sistema:
    def __init__(self):
        self.__lista_pacientes = []

    def ingresarPaciente(self, p):
        self.__lista_pacientes.append(p)

    def verDatosPaciente(self, c):
        for p in self.__lista_pacientes:
            if c == p.verCedula():
                return p
        return None

    def verNumeroPacientes(self):
        return len(self.__lista_pacientes)

def main():
    sis = Sistema()
    while True:
        opcion = int(input("\n1. Ingresar paciente\n2. Ver paciente\n3. Ver cantidad\n4. Salir\n> "))
        
        if opcion == 1:
            nombre = input("Nombre: ")
            cedula = int(input("Cédula: "))
            genero = input("Género: ")
            servicio = input("Servicio: ")
            
            p = Paciente()
            p.asignarNombre(nombre)
            p.asignarCedula(cedula)
            p.asignarGenero(genero)
            p.asignarServicio(servicio)
            
            sis.ingresarPaciente(p) 
            
        elif opcion == 2:
            c = int(input("Cédula a buscar: "))
            p = sis.verDatosPaciente(c)
            if p:
                print(f"Nombre: {p.verNombre()}, Servicio: {p.verServicio()}")
            else:
                print("Paciente no encontrado")
                
        elif opcion == 3:
            print(f"Total pacientes: {sis.verNumeroPacientes()}")
            
        elif opcion == 4:
            print("Saliendo del sistema...")
            break

if __name__ == "__main__":
    main()
