DROP TRIGGER IF EXISTS trg_estudios_updated_at ON estudios;

CREATE TRIGGER trg_estudios_updated_at
BEFORE UPDATE ON estudios
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();