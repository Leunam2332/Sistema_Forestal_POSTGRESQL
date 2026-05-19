from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from forestal_backend.repositories.estudios_repository import EstudiosRepository


@dataclass
class EstudioCreate:
    nombre: str
    cliente_propietario: str
    municipio: str
    estado: str
    superficie_total: float | None
    cantidad_rodales: int
    cantidad_subrodales: int
    fecha_estudio: date
    responsable_tecnico: str
    responsable_botanico: str
    coordinador_campo: str
    responsable_calculos: str
    especies_ids: list[int] = field(default_factory=list)


class EstudiosService:
    def __init__(self) -> None:
        self.repository = EstudiosRepository()

    def crear_estudio(self, data: EstudioCreate) -> tuple[bool, str]:
        if not data.nombre.strip():
            return False, "El nombre del estudio es obligatorio."

        if not data.municipio.strip():
            return False, "El municipio es obligatorio."

        if not data.estado.strip():
            return False, "El estado es obligatorio."

        if not data.responsable_tecnico.strip():
            return False, "El responsable técnico es obligatorio."

        if data.cantidad_rodales < 1:
            return False, "La cantidad de rodales debe ser al menos 1."

        if data.cantidad_subrodales < 0:
            return False, "La cantidad de subrodales no puede ser negativa."

        clave = self.repository.generar_siguiente_clave()
        self.repository.crear_estudio(clave, data)
        return True, f"Estudio creado correctamente con clave {clave}."

    def listar_estudios(self) -> list[dict]:
        return self.repository.listar_estudios()

    def obtener_estudio_activo(self) -> dict | None:
        return self.repository.obtener_estudio_activo()

    def activar_estudio(self, estudio_id: int) -> tuple[bool, str]:
        self.repository.activar_estudio(estudio_id)
        return True, "Estudio activado correctamente."

    def eliminar_estudio(self, estudio_id: int) -> tuple[bool, str]:
        self.repository.eliminar_logicamente_estudio(estudio_id)
        return True, "Estudio eliminado lógicamente."

    def listar_rodales_estudio_activo(self) -> list[dict]:
        estudio = self.repository.obtener_estudio_activo()
        if not estudio:
            return []
        return self.repository.listar_rodales_por_estudio(estudio["id"])

    def actualizar_superficie_rodal(self, rodal_id: int, superficie_ha: float) -> tuple[bool, str]:
        if superficie_ha < 0:
            return False, "La superficie del rodal no puede ser negativa."

        self.repository.actualizar_superficie_rodal(rodal_id, superficie_ha)
        return True, "Superficie del rodal actualizada."

    def listar_subrodales_por_rodal(self, rodal_id: int) -> list[dict]:
        return self.repository.listar_subrodales_por_rodal(rodal_id)

    def ajustar_subrodales_rodal(
        self,
        rodal_id: int,
        numero_rodal: int,
        cantidad_subrodales: int,
    ) -> tuple[bool, str]:
        if cantidad_subrodales < 0:
            return False, "La cantidad de subrodales no puede ser negativa."

        self.repository.ajustar_subrodales_por_rodal(
            rodal_id=rodal_id,
            numero_rodal=numero_rodal,
            cantidad_subrodales=cantidad_subrodales,
        )
        return True, "Subrodales ajustados correctamente."

    def actualizar_superficie_subrodal(
        self,
        subrodal_id: int,
        superficie_ha: float,
    ) -> tuple[bool, str]:
        if superficie_ha < 0:
            return False, "La superficie del subrodal no puede ser negativa."

        self.repository.actualizar_superficie_subrodal(subrodal_id, superficie_ha)
        return True, "Superficie del subrodal actualizada."

    def obtener_validacion_subrodales_rodal(
        self,
        rodal_id: int,
        superficie_rodal: float,
    ) -> dict:
        subrodales = self.repository.listar_subrodales_por_rodal(rodal_id)
        suma_subrodales = round(sum(float(s["superficie_ha"] or 0) for s in subrodales), 2)
        superficie_rodal = round(float(superficie_rodal or 0), 2)

        if not subrodales:
            return {
                "estado": "gris",
                "mensaje": "Sin subrodales.",
                "suma_subrodales": suma_subrodales,
                "cantidad": 0,
            }

        diferencia = round(superficie_rodal - suma_subrodales, 2)
        if diferencia == 0:
            estado = "verde"
            mensaje = "Subrodales balanceados con el rodal."
        elif diferencia > 0:
            estado = "amarillo"
            mensaje = "Subrodales por debajo de la superficie del rodal."
        else:
            estado = "rojo"
            mensaje = "Subrodales exceden la superficie del rodal."

        return {
            "estado": estado,
            "mensaje": mensaje,
            "suma_subrodales": suma_subrodales,
            "cantidad": len(subrodales),
        }

    def obtener_resumen_superficies_estudio_activo(self) -> dict:
        estudio = self.repository.obtener_estudio_activo()
        if not estudio:
            return {
                "estado": "gris",
                "mensaje": "No hay estudio activo.",
                "superficie_estudio": 0.0,
                "superficie_rodales": 0.0,
                "diferencia": 0.0,
            }

        rodales = self.repository.listar_rodales_por_estudio(estudio["id"])
        superficie_estudio = float(estudio["superficie_total"] or 0)
        superficie_rodales = sum(float(r["superficie_ha"] or 0) for r in rodales)
        diferencia = round(superficie_estudio - superficie_rodales, 2)

        if diferencia == 0:
            estado = "verde"
            mensaje = "Superficie correcta: la suma de rodales coincide con el estudio."
        elif diferencia > 0:
            estado = "amarillo"
            mensaje = "Falta superficie por asignar a los rodales."
        else:
            estado = "rojo"
            mensaje = "La superficie de rodales excede la superficie del estudio."

        return {
            "estado": estado,
            "mensaje": mensaje,
            "superficie_estudio": superficie_estudio,
            "superficie_rodales": superficie_rodales,
            "diferencia": diferencia,
        }

    def obtener_especies_estudio_activo(self) -> list[dict]:
        estudio = self.repository.obtener_estudio_activo()
        if not estudio:
            return []
        return self.repository.obtener_especies_por_estudio(estudio["id"])