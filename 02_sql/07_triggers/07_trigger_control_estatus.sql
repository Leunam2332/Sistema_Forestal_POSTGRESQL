CREATE OR REPLACE FUNCTION operativo.fn_control_estatus()
RETURNS TRIGGER AS
$$
BEGIN

    -----------------------------------------------------------------
    -- NORMALIZAR ESTATUS
    -----------------------------------------------------------------

    IF NEW.estatus_captura IS NOT NULL THEN

        NEW.estatus_captura :=
        INITCAP(TRIM(NEW.estatus_captura));

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR ESTATUS PERMITIDOS
    -----------------------------------------------------------------

    IF NEW.estatus_captura NOT IN (
        'Pendiente',
        'Capturado',
        'Validado',
        'Invalidado'
    )
    THEN

        RAISE EXCEPTION
        'El estatus "%" no es válido',
        NEW.estatus_captura;

    END IF;

    -----------------------------------------------------------------
    -- SI EL SITIO NO TIENE ESPECIES DE INTERÉS
    -- EL SITIO SIGUE SIENDO CAPTURADO
    -----------------------------------------------------------------

    IF NEW.sin_especies_interes = TRUE THEN

        NEW.estatus_captura := 'Capturado';

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_02_control_estatus
ON operativo.sitios;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_02_control_estatus
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_control_estatus();