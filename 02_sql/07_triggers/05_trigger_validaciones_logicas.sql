CREATE OR REPLACE FUNCTION operativo.fn_validaciones_logicas()
RETURNS TRIGGER AS
$$
DECLARE
    v_count INTEGER;

BEGIN

    -----------------------------------------------------------------
    -- VALIDAR PENDIENTE
    -----------------------------------------------------------------

    IF NEW.pendiente_grados IS NOT NULL THEN

        IF NEW.pendiente_grados < 0
        OR NEW.pendiente_grados > 90 THEN

            RAISE EXCEPTION
            'La pendiente debe estar entre 0 y 90 grados';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR EXPOSICIÓN
    -----------------------------------------------------------------

    IF NEW.exposicion IS NOT NULL THEN

        SELECT COUNT(*)
        INTO v_count
        FROM catalogos.exposicion
        WHERE LOWER(clave_exposicion) = LOWER(NEW.exposicion);

        IF v_count = 0 THEN

            RAISE EXCEPTION
            'La exposición "%" no existe en catálogo',
            NEW.exposicion;

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR GPS
    -----------------------------------------------------------------

    IF NEW.gps_utilizado IS NOT NULL THEN

        SELECT COUNT(*)
        INTO v_count
        FROM catalogos.gps
        WHERE LOWER(nombre_gps) = LOWER(NEW.gps_utilizado);

        IF v_count = 0 THEN

            RAISE EXCEPTION
            'El GPS "%" no existe en catálogo',
            NEW.gps_utilizado;

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR VEGETACIÓN
    -----------------------------------------------------------------

    IF NEW.vegetacion IS NOT NULL THEN

        SELECT COUNT(*)
        INTO v_count
        FROM catalogos.vegetacion
        WHERE LOWER(clave_vegetacion) = LOWER(NEW.vegetacion);

        IF v_count = 0 THEN

            RAISE EXCEPTION
            'La vegetación "%" no existe en catálogo',
            NEW.vegetacion;

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR ALTURA
    -----------------------------------------------------------------

    IF NEW.altura_msnm IS NOT NULL THEN

        IF NEW.altura_msnm < 0 THEN

            RAISE EXCEPTION
            'La altura no puede ser negativa';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR ESTATUS CAPTURA
    -----------------------------------------------------------------

    IF NEW.estatus_captura IS NOT NULL THEN

        IF NEW.estatus_captura NOT IN (
            'Pendiente',
            'Capturado',
            'Validado',
            'Invalidado'
        ) THEN

            RAISE EXCEPTION
            'Estatus de captura no válido';

        END IF;

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_validaciones_logicas
ON operativo.sitios;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_validaciones_logicas
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validaciones_logicas();