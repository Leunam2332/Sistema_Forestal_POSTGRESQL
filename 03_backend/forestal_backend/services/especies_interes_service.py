from __future__ import annotations

from forestal_backend.repositories.especies_interes_repository import (
    EspeciesInteresRepository,
)


class EspeciesInteresService:
    def __init__(self) -> None:
        self.repository = EspeciesInteresRepository()

    def listar_activas(self) -> list[dict]:
        return self.repository.listar_activas()