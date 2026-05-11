-- ============================================
-- FUNCION VALIDAR GEOMETRIAS
-- ============================================

CREATE OR REPLACE FUNCTION operativo.fn_validar_geometria()
RETURNS TRIGGER AS
$$
BEGIN

    -- ============================================
    -- GEOMETRÍA OPCIONAL
    -- Se permite NULL: estudios, rodales y sitios
    -- pueden crearse antes de tener geometría GIS.
    -- ============================================

    IF NEW.geom IS NULL THEN
        RETURN NEW;
    END IF;

    -- ============================================
    -- VALIDAR GEOMETRIA VALIDA (solo si existe)
    -- ============================================

    IF NOT ST_IsValid(NEW.geom) THEN

        RAISE EXCEPTION
        'La geometría es inválida';

    END IF;

    RETURN NEW;

END;
$$
LANGUAGE plpgsql;

-- ============================================
-- TRIGGER ESTUDIOS
-- ============================================

DROP TRIGGER IF EXISTS trg_validar_geom_estudios
ON operativo.estudios;

CREATE TRIGGER trg_validar_geom_estudios
BEFORE INSERT OR UPDATE
ON operativo.estudios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validar_geometria();

-- ============================================
-- TRIGGER RODALES
-- ============================================

DROP TRIGGER IF EXISTS trg_validar_geom_rodales
ON operativo.rodales;

CREATE TRIGGER trg_validar_geom_rodales
BEFORE INSERT OR UPDATE
ON operativo.rodales
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validar_geometria();

-- ============================================
-- TRIGGER SUBRODALES
-- ============================================

DROP TRIGGER IF EXISTS trg_validar_geom_subrodales
ON operativo.subrodales;

CREATE TRIGGER trg_validar_geom_subrodales
BEFORE INSERT OR UPDATE
ON operativo.subrodales
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validar_geometria();

-- ============================================
-- TRIGGER SITIOS
-- ============================================

DROP TRIGGER IF EXISTS trg_validar_geom_sitios
ON operativo.sitios;

CREATE TRIGGER trg_validar_geom_sitios
BEFORE INSERT OR UPDATE
ON operativo.sitios
FOR EACH ROW
EXECUTE FUNCTION operativo.fn_validar_geometria();