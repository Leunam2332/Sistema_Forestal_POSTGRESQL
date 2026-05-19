from __future__ import annotations

from forestal_backend.db.connection import connection_scope


class EspeciesInteresRepository:
    def listar_activas(self) -> list[dict]:
        query = """
            SELECT id_especie, nombre_comun, nombre_cientifico
            FROM catalogos.especies_interes
            WHERE activa = TRUE
            ORDER BY nombre_comun ASC;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                rows = cur.fetchall()

        return [
            {
                "id": row[0],
                "nombre_comun": row[1],
                "nombre_cientifico": row[2],
            }
            for row in rows
        ]