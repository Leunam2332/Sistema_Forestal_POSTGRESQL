CREATE OR REPLACE FUNCTION operativo.fn_normalizar_textos()
RETURNS TRIGGER AS
$$
BEGIN

    -----------------------------------------------------------------
    -- NORMALIZAR EXPOSICIÓN
    -----------------------------------------------------------------

    IF NEW.exposicion IS NOT NULL THEN

        NEW.exposicion :=
        UPPER(TRIM(NEW.exposicion));

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR VEGETACIÓN
    -----------------------------------------------------------------

    IF NEW.vegetacion IS NOT NULL THEN

        NEW.vegetacion :=
        UPPER(TRIM(NEW.vegetacion));

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR GPS
    -----------------------------------------------------------------

    IF NEW.gps_utilizado IS NOT NULL THEN

        NEW.gps_utilizado :=
        TRIM(NEW.gps_utilizado);

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR RESPONSABLE
    -----------------------------------------------------------------

    IF NEW.responsable IS NOT NULL THEN

        NEW.responsable :=
        TRIM(NEW.responsable);

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR PARAJE
    -----------------------------------------------------------------

    IF NEW.paraje IS NOT NULL THEN

        NEW.paraje :=
        TRIM(NEW.paraje);

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR EROSIÓN
    -----------------------------------------------------------------

    IF NEW.erosion IS NOT NULL THEN

        NEW.erosion :=
        TRIM(NEW.erosion);

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR TIPO SUELO
    -----------------------------------------------------------------

    IF NEW.tipo_suelo IS NOT NULL THEN

        NEW.tipo_suelo :=
        TRIM(NEW.tipo_suelo);

    END IF;

    -----------------------------------------------------------------
    -- NORMALIZAR ESTATUS CAPTURA
    -----------------------------------------------------------------

    IF NEW.estatus_captura IS NOT NULL THEN

        NEW.estatus_captura :=
        INITCAP(TRIM(NEW.estatus_captura));

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_01_normalizar_textos
ON operativo.sitios;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_01_normalizar_textos
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_normalizar_textos();