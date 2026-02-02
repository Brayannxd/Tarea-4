"""
Archivo de prueba con datos de ejemplo
Este archivo demuestra cómo usar las clases del sistema
"""

from estudiante import Estudiante
from nota import Nota

# Crear estudiantes
estudiante1 = Estudiante("EST001", "Juan", "Pérez")
estudiante2 = Estudiante("EST002", "María", "González")
estudiante3 = Estudiante("EST003", "Carlos", "Ramírez")

# Crear notas para estudiante 1
nota1 = Nota("Matemáticas", "Examen", 85.5)
nota2 = Nota("Matemáticas", "Tarea", 92.0)
nota3 = Nota("Física", "Proyecto", 88.0)
nota4 = Nota("Programación", "Examen", 95.0)

# Agregar notas al estudiante 1
estudiante1.agregar_nota(nota1)
estudiante1.agregar_nota(nota2)
estudiante1.agregar_nota(nota3)
estudiante1.agregar_nota(nota4)

# Crear notas para estudiante 2
nota5 = Nota("Matemáticas", "Examen", 78.0)
nota6 = Nota("Física", "Tarea", 85.0)
nota7 = Nota("Programación", "Proyecto", 90.0)

estudiante2.agregar_nota(nota5)
estudiante2.agregar_nota(nota6)
estudiante2.agregar_nota(nota7)

# Crear notas para estudiante 3
nota8 = Nota("Matemáticas", "Examen", 92.0)
nota9 = Nota("Programación", "Examen", 88.0)

estudiante3.agregar_nota(nota8)
estudiante3.agregar_nota(nota9)

# Mostrar información
print("="*60)
print("DEMOSTRACIÓN DEL SISTEMA")
print("="*60)

print("\n--- ESTUDIANTE 1 ---")
estudiante1.mostrar_informacion()
estudiante1.mostrar_notas()

print("\n--- ESTUDIANTE 2 ---")
estudiante2.mostrar_informacion()
estudiante2.mostrar_notas()

print("\n--- ESTUDIANTE 3 ---")
estudiante3.mostrar_informacion()
estudiante3.mostrar_notas()
