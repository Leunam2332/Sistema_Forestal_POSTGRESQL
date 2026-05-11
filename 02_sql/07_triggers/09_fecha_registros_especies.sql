CREATE OR REPLACE FUNCTION operativo.fn_fecha_modificacion_registros()
RETURNS TRIGGER AS
$$
BEGIN

    NEW.fecha_modificacion := CURRENT_TIMESTAMP;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-----------------------------------------------------------------
-- ELIMINAR TRIGGER SI EXISTE
-----------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_fecha_modificacion_registros
ON operativo.registros_especies_interes;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_fecha_modificacion_registros
BEFORE UPDATE
ON operativo.registros_especies_interes
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_fecha_modificacion_registros();