CREATE INDEX IF NOT EXISTS idx_rodales_estudio
ON operativo.rodales(id_estudio);

CREATE INDEX IF NOT EXISTS idx_rodales_clave
ON operativo.rodales(clave_rodal);

CREATE INDEX IF NOT EXISTS idx_rodales_activo
ON operativo.rodales(activo);

CREATE INDEX IF NOT EXISTS idx_rodales_geom
ON operativo.rodales
USING GIST (geom);