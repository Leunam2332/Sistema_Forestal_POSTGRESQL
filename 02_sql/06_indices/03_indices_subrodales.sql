CREATE INDEX IF NOT EXISTS idx_subrodales_rodal
ON operativo.subrodales(id_rodal);

CREATE INDEX IF NOT EXISTS idx_subrodales_clave
ON operativo.subrodales(clave_subrodal);

CREATE INDEX IF NOT EXISTS idx_subrodales_tipo_vegetacion
ON operativo.subrodales(tipo_vegetacion);

CREATE INDEX IF NOT EXISTS idx_subrodales_activo
ON operativo.subrodales(activo);

CREATE INDEX IF NOT EXISTS idx_subrodales_geom
ON operativo.subrodales
USING GIST (geom);