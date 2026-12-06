class Curso:
    def __init__(self, titulo, nivel):
        self.titulo = titulo
        self.nivel = nivel
        self._inscritos = []

    def inscribir(self, nombre_estudiante):
        nombre_limpio = nombre_estudiante.strip()
        if not nombre_limpio:
            return False
        if nombre_limpio in self._inscritos:
            return False
        self._inscritos.append(nombre_limpio)
        return True

    def obtener_inscritos(self):
        return self._inscritos.copy()

    def resumen(self):
        return f"{self.titulo} ({self.nivel}) - Inscritos: {len(self._inscritos)}"