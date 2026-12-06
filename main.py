from tipos_curso import CursoGrabado, CursoEnVivo


# Creación de cursos (al menos uno grabado y uno en vivo)
curso_python = CursoGrabado("Python desde Cero", "principiante")
curso_poo = CursoEnVivo(
    "POO en Python",
    "intermedio",
    "Martes y Jueves 6:00 PM",
    "Zoom",
    2,
)
curso_git = CursoEnVivo(
    "Git y GitHub Práctico",
    "principiante",
    "Sábados 10:00 AM",
    "Google Meet",
    15,
)

# Pruebas de inscripción en curso grabado
print("Inscribir Ana en Python:", curso_python.inscribir("Ana"))        # True
print("Inscribir Luis en Python:", curso_python.inscribir("Luis"))      # True
print("Inscribir Ana repetida:", curso_python.inscribir("Ana"))         # False
print("Inscribir nombre vacío:", curso_python.inscribir("   "))         # False

# Pruebas de inscripción y cupo máximo en curso en vivo
print("Inscribir María en POO:", curso_poo.inscribir("María"))          # True
print("Inscribir Carlos en POO:", curso_poo.inscribir("Carlos"))        # True
print("Inscribir Sofía (sin cupo):", curso_poo.inscribir("Sofía"))      # False

# Verificar que obtener_inscritos() devuelve una copia
copia = curso_python.obtener_inscritos()
copia.append("Intruso")
print("Inscritos reales en Python:", curso_python.obtener_inscritos())

# Polimorfismo: recorrer lista sin usar if ni isinstance()
cursos = [curso_python, curso_poo, curso_git]
print("\n--- Resumen de cursos ---")
for c in cursos:
    print(c.resumen())

# Filtrado por nivel "principiante" mediante comprensión de listas
principiantes = [c for c in cursos if c.nivel == "principiante"]
print(f"\nCursos de nivel principiante encontrados: {len(principiantes)}")
for c in principiantes:
    print("-", c.titulo)