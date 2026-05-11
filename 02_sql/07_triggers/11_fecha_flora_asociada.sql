CREATE OR REPLACE FUNCTION operativo.fn_fecha_flora_asociada()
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

DROP TRIGGER IF EXISTS trg_fecha_flora_asociada
ON operativo.registros_flora_asociada;

-----------------------------------------------------------------
-- CREAR TRIGGER
-----------------------------------------------------------------

CREATE TRIGGER trg_fecha_flora_asociada
BEFORE UPDATE
ON operativo.registros_flora_asociada
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_fecha_flora_asociada();