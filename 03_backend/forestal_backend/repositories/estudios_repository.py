from __future__ import annotations

from datetime import datetime

from forestal_backend.db.connection import connection_scope


class EstudiosRepository:
    def _resolver_tabla_subrodales(self, conn) -> dict | None:
        """Resuelve tabla y columnas de subrodales para soportar esquemas legacy y actuales."""
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    COALESCE(to_regclass('subrodales')::text, ''),
                    COALESCE(to_regclass('operativo.subrodales')::text, '');
                """
            )
            row = cur.fetchone()

            table_name = row[0] or row[1]
            if not table_name:
                return None

            if "." in table_name:
                schema_name, only_table = table_name.split(".", 1)
            else:
                schema_name, only_table = "public", table_name

            cur.execute(
                """
                SELECT column_name
                FROM information_schema.columns
                WHERE table_schema = %s
                  AND table_name = %s;
                """,
                (schema_name, only_table),
            )
            columns = {r[0] for r in cur.fetchall()}

        id_col = "id" if "id" in columns else "id_subrodal"
        rodal_fk_col = "rodal_id" if "rodal_id" in columns else "id_rodal"
        clave_col = "nombre" if "nombre" in columns else "clave_subrodal"
        activo_col = "activo" if "activo" in columns else None

        return {
            "table": table_name,
            "id_col": id_col,
            "rodal_fk_col": rodal_fk_col,
            "clave_col": clave_col,
            "activo_col": activo_col,
            "columns": columns,
        }

    def generar_siguiente_clave(self) -> str:
        year = datetime.now().year
        prefix = f"PMFS-{year}-"

        query = """
            SELECT clave
            FROM estudios
            WHERE clave LIKE %s
            ORDER BY id DESC
            LIMIT 1;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (f"{prefix}%",))
                row = cur.fetchone()

        if not row:
            return f"{prefix}001"

        last_key = row[0]
        last_number = int(last_key.split("-")[-1])
        next_number = last_number + 1

        return f"{prefix}{next_number:03d}"

    def crear_estudio(self, clave: str, data) -> None:
        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute("UPDATE estudios SET activo = FALSE WHERE activo = TRUE;")

                cur.execute(
                    """
                    INSERT INTO estudios (
                        clave,
                        nombre,
                        cliente_propietario,
                        municipio,
                        estado,
                        superficie_total,
                        cantidad_rodales,
                        cantidad_subrodales,
                        fecha_estudio,
                        responsable_tecnico,
                        responsable_botanico,
                        coordinador_campo,
                        responsable_calculos,
                        activo,
                        eliminado_logico
                    )
                    VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE, FALSE
                    )
                    RETURNING id;
                    """,
                    (
                        clave,
                        data.nombre.strip(),
                        data.cliente_propietario.strip() or None,
                        data.municipio.strip(),
                        data.estado.strip(),
                        data.superficie_total,
                        data.cantidad_rodales,
                        data.cantidad_subrodales,
                        data.fecha_estudio,
                        data.responsable_tecnico.strip(),
                        data.responsable_botanico.strip() or None,
                        data.coordinador_campo.strip() or None,
                        data.responsable_calculos.strip() or None,
                    ),
                )

                estudio_id = cur.fetchone()[0]

                for numero in range(1, data.cantidad_rodales + 1):
                    cur.execute(
                        """
                        INSERT INTO rodales (
                            estudio_id,
                            numero_rodal,
                            nombre,
                            superficie_ha
                        )
                        VALUES (%s, %s, %s, 0);
                        """,
                        (estudio_id, numero, f"Rodal {numero}"),
                    )

                for especie_id in data.especies_ids:
                    cur.execute(
                        """
                        INSERT INTO estudio_especies_interes (
                            estudio_id,
                            especie_id
                        )
                        VALUES (%s, %s)
                        ON CONFLICT DO NOTHING;
                        """,
                        (estudio_id, especie_id),
                    )

    def listar_estudios(self) -> list[dict]:
        query = """
            SELECT
                id,
                clave,
                fecha_estudio,
                nombre,
                CASE
                    WHEN activo = TRUE THEN 'Activo'
                    ELSE 'Inactivo'
                END AS estatus
            FROM estudios
            WHERE eliminado_logico = FALSE
            ORDER BY created_at DESC;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                rows = cur.fetchall()

        estudios = []
        for row in rows:
            estudios.append(
                {
                    "id": row[0],
                    "clave": row[1],
                    "fecha_estudio": row[2],
                    "nombre": row[3],
                    "estatus": row[4],
                }
            )

        return estudios

    def obtener_estudio_activo(self) -> dict | None:
        query = """
            SELECT id, clave, fecha_estudio, nombre, superficie_total
            FROM estudios
            WHERE activo = TRUE
              AND eliminado_logico = FALSE
            LIMIT 1;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                row = cur.fetchone()

        if not row:
            return None

        return {
            "id": row[0],
            "clave": row[1],
            "fecha_estudio": row[2],
            "nombre": row[3],
            "superficie_total": float(row[4] or 0),
        }

    def activar_estudio(self, estudio_id: int) -> None:
        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute("UPDATE estudios SET activo = FALSE WHERE activo = TRUE;")
                cur.execute(
                    """
                    UPDATE estudios
                    SET activo = TRUE
                    WHERE id = %s
                      AND eliminado_logico = FALSE;
                    """,
                    (estudio_id,),
                )

    def eliminar_logicamente_estudio(self, estudio_id: int) -> None:
        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE estudios
                    SET eliminado_logico = TRUE,
                        activo = FALSE
                    WHERE id = %s;
                    """,
                    (estudio_id,),
                )

    def listar_rodales_por_estudio(self, estudio_id: int) -> list[dict]:
        query = """
            SELECT id, numero_rodal, nombre, superficie_ha
            FROM rodales
            WHERE estudio_id = %s
            ORDER BY numero_rodal ASC;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (estudio_id,))
                rows = cur.fetchall()

        return [
            {
                "id": row[0],
                "numero_rodal": row[1],
                "nombre": row[2],
                "superficie_ha": float(row[3] or 0),
            }
            for row in rows
        ]

    def actualizar_superficie_rodal(self, rodal_id: int, superficie_ha: float) -> None:
        query = """
            UPDATE rodales
            SET superficie_ha = %s
            WHERE id = %s;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (superficie_ha, rodal_id))

    def obtener_especies_por_estudio(self, estudio_id: int) -> list[dict]:
        query = """
            SELECT e.id_especie, e.nombre_comun, e.nombre_cientifico
            FROM estudio_especies_interes rel
            INNER JOIN catalogos.especies_interes e
                ON e.id_especie = rel.especie_id
            WHERE rel.estudio_id = %s
            ORDER BY e.nombre_comun ASC;
        """

        with connection_scope() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (estudio_id,))
                rows = cur.fetchall()

        return [
            {
                "id": row[0],
                "nombre_comun": row[1],
                "nombre_cientifico": row[2],
            }
            for row in rows
        ]

    def listar_subrodales_por_rodal(self, rodal_id: int) -> list[dict]:
        with connection_scope() as conn:
            mapping = self._resolver_tabla_subrodales(conn)
            if not mapping:
                return []

            activo_filter = ""
            if mapping["activo_col"]:
                activo_filter = f" AND {mapping['activo_col']} = TRUE"

            query = f"""
                SELECT {mapping['id_col']}, {mapping['clave_col']}, superficie_ha
                FROM {mapping['table']}
                WHERE {mapping['rodal_fk_col']} = %s
                {activo_filter}
                ORDER BY {mapping['id_col']} ASC;
            """

            with conn.cursor() as cur:
                cur.execute(query, (rodal_id,))
                rows = cur.fetchall()

        return [
            {
                "id": row[0],
                "clave": row[1],
                "superficie_ha": float(row[2] or 0),
            }
            for row in rows
        ]

    def ajustar_subrodales_por_rodal(
        self,
        rodal_id: int,
        numero_rodal: int,
        cantidad_subrodales: int,
    ) -> None:
        cantidad_subrodales = max(0, cantidad_subrodales)

        with connection_scope() as conn:
            mapping = self._resolver_tabla_subrodales(conn)
            if not mapping:
                return

            with conn.cursor() as cur:
                activo_filter = ""
                if mapping["activo_col"]:
                    activo_filter = f" AND {mapping['activo_col']} = TRUE"

                cur.execute(
                    f"""
                    SELECT {mapping['id_col']}, {mapping['clave_col']}
                    FROM {mapping['table']}
                    WHERE {mapping['rodal_fk_col']} = %s
                    {activo_filter}
                    ORDER BY {mapping['id_col']} ASC;
                    """,
                    (rodal_id,),
                )
                existentes = cur.fetchall()

                if len(existentes) > cantidad_subrodales:
                    ids_eliminar = [row[0] for row in existentes[cantidad_subrodales:]]
                    cur.execute(
                        f"""
                        DELETE FROM {mapping['table']}
                        WHERE {mapping['id_col']} = ANY(%s);
                        """,
                        (ids_eliminar,),
                    )

                for index in range(len(existentes) + 1, cantidad_subrodales + 1):
                    clave = f"R{numero_rodal}-S{index}"
                    if mapping["activo_col"]:
                        cur.execute(
                            f"""
                            INSERT INTO {mapping['table']} (
                                {mapping['rodal_fk_col']},
                                {mapping['clave_col']},
                                superficie_ha,
                                {mapping['activo_col']}
                            )
                            VALUES (%s, %s, 0, TRUE);
                            """,
                            (rodal_id, clave),
                        )
                    else:
                        cur.execute(
                            f"""
                            INSERT INTO {mapping['table']} (
                                {mapping['rodal_fk_col']},
                                {mapping['clave_col']},
                                superficie_ha
                            )
                            VALUES (%s, %s, 0);
                            """,
                            (rodal_id, clave),
                        )

                cur.execute(
                    f"""
                    SELECT {mapping['id_col']}
                    FROM {mapping['table']}
                    WHERE {mapping['rodal_fk_col']} = %s
                    {activo_filter}
                    ORDER BY {mapping['id_col']} ASC;
                    """,
                    (rodal_id,),
                )
                rows_actuales = cur.fetchall()

                for idx, (subrodal_id,) in enumerate(rows_actuales, start=1):
                    clave = f"R{numero_rodal}-S{idx}"
                    cur.execute(
                        f"""
                        UPDATE {mapping['table']}
                        SET {mapping['clave_col']} = %s
                        WHERE {mapping['id_col']} = %s;
                        """,
                        (clave, subrodal_id),
                    )

    def actualizar_superficie_subrodal(self, subrodal_id: int, superficie_ha: float) -> None:
        with connection_scope() as conn:
            mapping = self._resolver_tabla_subrodales(conn)
            if not mapping:
                return

            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    UPDATE {mapping['table']}
                    SET superficie_ha = %s
                    WHERE {mapping['id_col']} = %s;
                    """,
                    (superficie_ha, subrodal_id),
                )