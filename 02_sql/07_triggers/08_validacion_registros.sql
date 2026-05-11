CREATE OR REPLACE FUNCTION operativo.fn_validacion_registros()
RETURNS TRIGGER AS
$$
BEGIN

    -----------------------------------------------------------------
    -- VALIDAR COBERTURAS
    -----------------------------------------------------------------

    IF (
        NEW.cobertura_ns_cm IS NOT NULL
        AND NEW.cobertura_eo_cm IS NULL
    )
    OR (
        NEW.cobertura_ns_cm IS NULL
        AND NEW.cobertura_eo_cm IS NOT NULL
    )
    THEN

        RAISE EXCEPTION
        'Debe capturar ambas coberturas: NS y EO';

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR COBERTURAS MAYORES A CERO
    -----------------------------------------------------------------

    IF NEW.cobertura_ns_cm IS NOT NULL
    AND NEW.cobertura_eo_cm IS NOT NULL THEN

        IF NEW.cobertura_ns_cm < 0
        OR NEW.cobertura_eo_cm < 0 THEN

            RAISE EXCEPTION
            'Las coberturas no pueden ser negativas';

        END IF;

        -----------------------------------------------------------------
        -- CALCULAR COBERTURA PROMEDIO
        -----------------------------------------------------------------

        NEW.cobertura_promedio_cm :=
        (
            NEW.cobertura_ns_cm
            +
            NEW.cobertura_eo_cm
        ) / 2;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR ALTURA
    -----------------------------------------------------------------

    IF NEW.altura_promedio_cm IS NOT NULL THEN

        IF NEW.altura_promedio_cm < 0 THEN

            RAISE EXCEPTION
            'La altura no puede ser negativa';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR PORCENTAJE DE PLAGA
    -----------------------------------------------------------------

    IF NEW.porcentaje_plaga IS NOT NULL THEN

        IF NEW.porcentaje_plaga < 0
        OR NEW.porcentaje_plaga > 100 THEN

            RAISE EXCEPTION
            'El porcentaje de plaga debe estar entre 0 y 100';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR NÚMERO DE INDIVIDUOS
    -----------------------------------------------------------------

    IF NEW.numero_individuos IS NOT NULL THEN

        IF NEW.numero_individuos < 0 THEN

            RAISE EXCEPTION
            'El número de individuos no puede ser negativo';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR CLADODIOS
    -----------------------------------------------------------------

    IF NEW.numero_cladodios IS NOT NULL THEN

        IF NEW.numero_cladodios < 0 THEN

            RAISE EXCEPTION
            'El número de cladodios no puede ser negativo';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR CONOS
    -----------------------------------------------------------------

    IF NEW.numero_conos IS NOT NULL THEN

        IF NEW.numero_conos < 0 THEN

            RAISE EXCEPTION
            'El número de conos no puede ser negativo';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR DIÁMETRO NORMAL
    -----------------------------------------------------------------

    IF NEW.diametro_normal_cm IS NOT NULL THEN

        IF NEW.diametro_normal_cm < 0 THEN

            RAISE EXCEPTION
            'El diámetro normal no puede ser negativo';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR DIÁMETRO BASAL
    -----------------------------------------------------------------

    IF NEW.diametro_basal_cm IS NOT NULL THEN

        IF NEW.diametro_basal_cm < 0 THEN

            RAISE EXCEPTION
            'El diámetro basal no puede ser negativo';

        END IF;

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR QUE NO EXISTAN
    -- AMBOS DIÁMETROS MAYORES A CERO
    -----------------------------------------------------------------

    IF
        COALESCE(NEW.diametro_normal_cm, 0) > 0
        AND
        COALESCE(NEW.diametro_basal_cm, 0) > 0
    THEN

        RAISE EXCEPTION
        'No puede capturar diámetro basal y normal al mismo tiempo';

    END IF;

    -----------------------------------------------------------------
    -- VALIDAR PINO CEMBROIDES
    -----------------------------------------------------------------

    IF NEW.numero_conos IS NOT NULL
    AND NEW.numero_conos > 0 THEN

        IF NEW.numero_individuos IS DISTINCT FROM 1 THEN

            RAISE EXCEPTION
            'Los registros con conos deben tener un individuo';

        END IF;

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_validacion_registros
ON operativo.registros_especies_interes;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_validacion_registros
BEFORE INSERT OR UPDATE
ON operativo.registros_especies_interes
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validacion_registros();