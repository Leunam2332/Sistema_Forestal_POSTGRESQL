CREATE INDEX IF NOT EXISTS idx_estudios_nombre
ON operativo.estudios(nombre_estudio);

CREATE INDEX IF NOT EXISTS idx_estudios_cliente
ON operativo.estudios(cliente);

CREATE INDEX IF NOT EXISTS idx_estudios_responsable
ON operativo.estudios(responsable);

CREATE INDEX IF NOT EXISTS idx_estudios_fecha
ON operativo.estudios(fecha_estudio);

CREATE INDEX IF NOT EXISTS idx_estudios_activo
ON operativo.estudios(activo);

CREATE INDEX IF NOT EXISTS idx_estudios_geom
ON operativo.estudios
USING GIST (geom);