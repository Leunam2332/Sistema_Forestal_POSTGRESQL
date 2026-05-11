CREATE OR REPLACE FUNCTION operativo.fn_validar_coordenadas()
RETURNS TRIGGER AS
$$
BEGIN

    -----------------------------------------------------------------
    -- VALIDAR COORDENADAS PLANEADAS COMPLETAS
    -----------------------------------------------------------------

    IF (
        NEW.longitud_x_planeada IS NOT NULL
        AND NEW.latitud_y_planeada IS NULL
    )
    OR (
        NEW.longitud_x_planeada IS NULL
        AND NEW.latitud_y_planeada IS NOT NULL
    )
    THEN

        RAISE EXCEPTION
        'Debe capturar ambas coordenadas planeadas';

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR COORDENADAS REALES COMPLETAS
    -----------------------------------------------------------------

    IF (
        NEW.longitud_x_real IS NOT NULL
        AND NEW.latitud_y_real IS NULL
    )
    OR (
        NEW.longitud_x_real IS NULL
        AND NEW.latitud_y_real IS NOT NULL
    )
    THEN

        RAISE EXCEPTION
        'Debe capturar ambas coordenadas reales';

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR RANGO LONGITUD REAL
    -----------------------------------------------------------------

    IF NEW.longitud_x_real IS NOT NULL THEN

        IF NEW.longitud_x_real < -180
        OR NEW.longitud_x_real > 180 THEN

            RAISE EXCEPTION
            'La longitud real está fuera de rango válido';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR RANGO LATITUD REAL
    -----------------------------------------------------------------

    IF NEW.latitud_y_real IS NOT NULL THEN

        IF NEW.latitud_y_real < -90
        OR NEW.latitud_y_real > 90 THEN

            RAISE EXCEPTION
            'La latitud real está fuera de rango válido';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR RANGO LONGITUD PLANEADA
    -----------------------------------------------------------------

    IF NEW.longitud_x_planeada IS NOT NULL THEN

        IF NEW.longitud_x_planeada < -180
        OR NEW.longitud_x_planeada > 180 THEN

            RAISE EXCEPTION
            'La longitud planeada está fuera de rango válido';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR RANGO LATITUD PLANEADA
    -----------------------------------------------------------------

    IF NEW.latitud_y_planeada IS NOT NULL THEN

        IF NEW.latitud_y_planeada < -90
        OR NEW.latitud_y_planeada > 90 THEN

            RAISE EXCEPTION
            'La latitud planeada está fuera de rango válido';

        END IF;

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_validar_coordenadas
ON operativo.sitios;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_validar_coordenadas
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validar_coordenadas();