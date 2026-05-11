CREATE OR REPLACE FUNCTION operativo.fn_validacion_flora_asociada()
RETURNS TRIGGER AS
$$
DECLARE

    v_count INTEGER;

BEGIN

    -----------------------------------------------------------------
    -- VALIDAR SITIO ACTIVO
    -----------------------------------------------------------------

    SELECT COUNT(*)
    INTO v_count
    FROM operativo.sitios
    WHERE id_sitio = NEW.id_sitio
    AND activo = TRUE;

    IF v_count = 0 THEN

        RAISE EXCEPTION
        'El sitio seleccionado no existe o está inactivo';

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR FLORA ACTIVA
    -----------------------------------------------------------------

    SELECT COUNT(*)
    INTO v_count
    FROM catalogos.flora_asociada
    WHERE id_flora_asociada = NEW.id_flora_asociada
    AND activa = TRUE;

    IF v_count = 0 THEN

        RAISE EXCEPTION
        'La flora asociada no existe o está inactiva';

    END IF;

    -----------------------------------------------------------------
    -- EVITAR DUPLICADOS EN EL MISMO SITIO
    -----------------------------------------------------------------

    SELECT COUNT(*)
    INTO v_count
    FROM operativo.registros_flora_asociada
    WHERE id_sitio = NEW.id_sitio
    AND id_flora_asociada = NEW.id_flora_asociada
    AND id_registro_flora_asociada <>
        COALESCE(
            NEW.id_registro_flora_asociada,
            -1
        );

    IF v_count > 0 THEN

        RAISE EXCEPTION
        'La flora asociada ya fue registrada en este sitio';

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR OBSERVACIONES
    -----------------------------------------------------------------

    IF NEW.observaciones IS NOT NULL THEN

        NEW.observaciones :=
        INITCAP(TRIM(NEW.observaciones));

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_validacion_flora_asociada
ON operativo.registros_flora_asociada;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_validacion_flora_asociada
BEFORE INSERT OR UPDATE
ON operativo.registros_flora_asociada
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validacion_flora_asociada();