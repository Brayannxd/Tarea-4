class Nota:
    """Clase que representa una calificación de un estudiante"""
    
    def __init__(self, materia, tipo_aporte, calificacion):
        self.materia = materia
        self.tipo_aporte = tipo_aporte  # Ej: "Examen", "Tarea", "Proyecto", etc.
        self.calificacion = calificacion
    
    def mostrar_informacion(self):
        """Muestra la información de la nota"""
        print(f"Materia: {self.materia}")
        print(f"Tipo de Aporte: {self.tipo_aporte}")
        print(f"Calificación: {self.calificacion}")
    
    def __str__(self):
        return f"{self.materia} - {self.tipo_aporte}: {self.calificacion}"
