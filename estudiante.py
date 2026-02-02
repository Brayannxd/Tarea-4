class Estudiante:
    """Clase que representa a un estudiante"""
    
    def __init__(self, codigo, nombre, apellido):
        self.codigo = codigo
        self.nombre = nombre
        self.apellido = apellido
        self.notas = []  # Lista de objetos Nota
    
    def agregar_nota(self, nota):
        """Agrega una nota al estudiante"""
        self.notas.append(nota)
    
    def obtener_promedio(self):
        """Calcula el promedio de todas las notas del estudiante"""
        if not self.notas:
            return 0
        total = sum(nota.calificacion for nota in self.notas)
        return round(total / len(self.notas), 2)
    
    def mostrar_informacion(self):
        """Muestra la información del estudiante"""
        print(f"\nCódigo: {self.codigo}")
        print(f"Nombre: {self.nombre} {self.apellido}")
        print(f"Cantidad de notas: {len(self.notas)}")
        print(f"Promedio: {self.obtener_promedio()}")
    
    def mostrar_notas(self):
        """Muestra todas las notas del estudiante"""
        print(f"\n{'='*60}")
        print(f"Notas de {self.nombre} {self.apellido} (Código: {self.codigo})")
        print(f"{'='*60}")
        if not self.notas:
            print("No tiene notas registradas")
        else:
            print(f"{'Materia':<20} {'Aporte':<15} {'Calificación':>10}")
            print("-" * 60)
            for nota in self.notas:
                print(f"{nota.materia:<20} {nota.tipo_aporte:<15} {nota.calificacion:>10.2f}")
            print("-" * 60)
            print(f"{'PROMEDIO':<35} {self.obtener_promedio():>10.2f}")
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre} {self.apellido}"
