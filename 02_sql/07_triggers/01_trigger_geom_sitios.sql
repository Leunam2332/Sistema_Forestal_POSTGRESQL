CREATE OR REPLACE FUNCTION operativo.fn_actualizar_geom_sitio()
RETURNS TRIGGER AS
$$
BEGIN

    -----------------------------------------------------------------
    -- GENERAR GEOMETRÍA AUTOMÁTICAMENTE
    -----------------------------------------------------------------

    IF NEW.longitud_x_real IS NOT NULL
    AND NEW.latitud_y_real IS NOT NULL THEN

        NEW.geom :=
        ST_SetSRID(
            ST_MakePoint(
                NEW.longitud_x_real,
                NEW.latitud_y_real
            ),
            4326
        );

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_actualizar_geom_sitio
ON operativo.sitios;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_actualizar_geom_sitio
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_actualizar_geom_sitio();