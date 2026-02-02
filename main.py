from estudiante import Estudiante
from nota import Nota

class SistemaGestion:
       
    def __init__(self):
        self.estudiantes = []
    
    def buscar_estudiante(self, codigo):
     
        for estudiante in self.estudiantes:
            if estudiante.codigo == codigo:
                return estudiante
        return None
    
    def menu_estudiantes(self):
      
        while True:
            print("\n" + "="*50)
            print("GESTIÓN DE ESTUDIANTES")
            print("="*50)
            print("1. Agregar estudiante")
            print("2. Listar estudiantes")
            print("3. Buscar estudiante")
            print("4. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                self.agregar_estudiante()
            elif opcion == "2":
                self.listar_estudiantes()
            elif opcion == "3":
                self.buscar_estudiante_menu()
            elif opcion == "4":
                break
            else:
                print("Opción no válida")
    
    def agregar_estudiante(self):
  
        print("\n--- AGREGAR ESTUDIANTE ---")
        codigo = input("Código del estudiante: ")
        
        # Verificar si ya existe
        if self.buscar_estudiante(codigo):
            print("¡Error! Ya existe un estudiante con ese código")
            return
        
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        
        estudiante = Estudiante(codigo, nombre, apellido)
        self.estudiantes.append(estudiante)
        print(f"✓ Estudiante {nombre} {apellido} agregado exitosamente")
    
    def listar_estudiantes(self):
      
        print("\n" + "="*50)
        print("LISTA DE ESTUDIANTES")
        print("="*50)
        
        if not self.estudiantes:
            print("No hay estudiantes registrados")
            return
        
        for estudiante in self.estudiantes:
            estudiante.mostrar_informacion()
            print("-" * 50)
    
    def buscar_estudiante_menu(self):
       
        codigo = input("\nIngrese el código del estudiante: ")
        estudiante = self.buscar_estudiante(codigo)
        
        if estudiante:
            estudiante.mostrar_informacion()
        else:
            print("Estudiante no encontrado")
    
    def menu_calificaciones(self):
      
        while True:
            print("\n" + "="*50)
            print("GESTIÓN DE CALIFICACIONES")
            print("="*50)
            print("1. Agregar calificación")
            print("2. Listar todas las calificaciones")
            print("3. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                self.agregar_calificacion()
            elif opcion == "2":
                self.listar_calificaciones()
            elif opcion == "3":
                break
            else:
                print("Opción no válida")
    
    def agregar_calificacion(self):
        
        print("\n--- AGREGAR CALIFICACIÓN ---")
        
        if not self.estudiantes:
            print("No hay estudiantes registrados. Agregue estudiantes primero.")
            return
        
        codigo = input("Código del estudiante: ")
        estudiante = self.buscar_estudiante(codigo)
        
        if not estudiante:
            print("Estudiante no encontrado")
            return
        
        materia = input("Materia: ")
        tipo_aporte = input("Tipo de aporte (Examen/Tarea/Proyecto/etc): ")
        
        try:
            calificacion = float(input("Calificación (0-100): "))
            if calificacion < 0 or calificacion > 100:
                print("La calificación debe estar entre 0 y 100")
                return
        except ValueError:
            print("Calificación inválida")
            return
        
        nota = Nota(materia, tipo_aporte, calificacion)
        estudiante.agregar_nota(nota)
        print(f"✓ Calificación agregada exitosamente a {estudiante.nombre} {estudiante.apellido}")
    
    def listar_calificaciones(self):
       
        print("\n" + "="*60)
        print("TODAS LAS CALIFICACIONES")
        print("="*60)
        
        if not self.estudiantes:
            print("No hay estudiantes registrados")
            return
        
        hay_notas = False
        for estudiante in self.estudiantes:
            if estudiante.notas:
                hay_notas = True
                estudiante.mostrar_notas()
        
        if not hay_notas:
            print("No hay calificaciones registradas")
    
    def menu_notas_por_estudiante(self):
       
        print("\n--- NOTAS POR ESTUDIANTE ---")
        
        if not self.estudiantes:
            print("No hay estudiantes registrados")
            return
        
        codigo = input("Ingrese el código del estudiante: ")
        estudiante = self.buscar_estudiante(codigo)
        
        if estudiante:
            estudiante.mostrar_notas()
        else:
            print("Estudiante no encontrado")
    
    def menu_notas_por_aporte(self):
     
        print("\n--- NOTAS POR TIPO DE APORTE ---")
        
        if not self.estudiantes:
            print("No hay estudiantes registrados")
            return
        
        tipo_aporte = input("Ingrese el tipo de aporte (Examen/Tarea/Proyecto/etc): ")
        
        print(f"\n{'='*70}")
        print(f"CALIFICACIONES - TIPO: {tipo_aporte}")
        print(f"{'='*70}")
        print(f"{'Estudiante':<30} {'Materia':<20} {'Calificación':>10}")
        print("-" * 70)
        
        encontradas = False
        for estudiante in self.estudiantes:
            for nota in estudiante.notas:
                if nota.tipo_aporte.lower() == tipo_aporte.lower():
                    encontradas = True
                    nombre_completo = f"{estudiante.nombre} {estudiante.apellido}"
                    print(f"{nombre_completo:<30} {nota.materia:<20} {nota.calificacion:>10.2f}")
        
        if not encontradas:
            print(f"No se encontraron calificaciones del tipo '{tipo_aporte}'")
        print("-" * 70)
    
    def ejecutar(self):
      
        while True:
            print("\n" + "="*50)
            print("*** SISTEMA DE REGISTRO DE CALIFICACIONES ***")
            print("="*50)
            print("1. Estudiantes")
            print("2. Calificaciones")
            print("3. Notas por Estudiante")
            print("4. Notas por Aporte")
            print("5. Salir")
            print("="*50)
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                self.menu_estudiantes()
            elif opcion == "2":
                self.menu_calificaciones()
            elif opcion == "3":
                self.menu_notas_por_estudiante()
            elif opcion == "4":
                self.menu_notas_por_aporte()
            elif opcion == "5":
                print("\n¡Gracias por usar el sistema! Hasta pronto.")
                break
            else:
                print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")


if __name__ == "__main__":
    sistema = SistemaGestion()
    sistema.ejecutar()
