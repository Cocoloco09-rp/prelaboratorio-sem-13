from curso import Curso


class CursoGrabado(Curso):
    def resumen(self):
        base = super().resumen()
        return f"[Grabado] {base} | Avanza a tu propio ritmo, sin horario fijo"


class CursoEnVivo(Curso):
    def __init__(self, titulo, nivel, horario, plataforma, cupo_max):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante):
        if len(self._inscritos) >= self.cupo_max:
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self):
        base = super().resumen()
        return (
            f"[En Vivo] {base}/{self.cupo_max} | "
            f"Horario: {self.horario} | Plataforma: {self.plataforma}"
        )