-- ============================================
-- FUNCION PARA ACTUALIZAR FECHA_MODIFICACION
-- ============================================

CREATE OR REPLACE FUNCTION operativo.fn_actualizar_fecha_modificacion()
RETURNS TRIGGER AS
$$
BEGIN

    NEW.fecha_modificacion := CURRENT_TIMESTAMP;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-- ============================================
-- TRIGGER ESTUDIOS
-- ============================================

DROP TRIGGER IF EXISTS trg_fecha_modificacion_estudios
ON operativo.estudios;

CREATE TRIGGER trg_fecha_modificacion_estudios
BEFORE UPDATE
ON operativo.estudios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_actualizar_fecha_modificacion();

-- ============================================
-- TRIGGER RODALES
-- ============================================

DROP TRIGGER IF EXISTS trg_fecha_modificacion_rodales
ON operativo.rodales;

CREATE TRIGGER trg_fecha_modificacion_rodales
BEFORE UPDATE
ON operativo.rodales
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_actualizar_fecha_modificacion();

-- ============================================
-- TRIGGER SUBRODALES
-- ============================================

DROP TRIGGER IF EXISTS trg_fecha_modificacion_subrodales
ON operativo.subrodales;

CREATE TRIGGER trg_fecha_modificacion_subrodales
BEFORE UPDATE
ON operativo.subrodales
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_actualizar_fecha_modificacion();

-- ============================================
-- TRIGGER SITIOS
-- ============================================

DROP TRIGGER IF EXISTS trg_fecha_modificacion_sitios
ON operativo.sitios;

CREATE TRIGGER trg_fecha_modificacion_sitios
BEFORE UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_actualizar_fecha_modificacion();

