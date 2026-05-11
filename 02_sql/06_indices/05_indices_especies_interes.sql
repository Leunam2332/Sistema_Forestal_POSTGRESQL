CREATE INDEX IF NOT EXISTS idx_registros_especie_sitio
ON operativo.registros_especies_interes(id_sitio);

CREATE INDEX IF NOT EXISTS idx_registros_especie
ON operativo.registros_especies_interes(id_especie);

CREATE INDEX IF NOT EXISTS idx_registros_estadio
ON operativo.registros_especies_interes(id_estadio);

CREATE INDEX IF NOT EXISTS idx_registros_activo
ON operativo.registros_especies_interes(activo);

CREATE INDEX IF NOT EXISTS idx_registros_fecha
ON operativo.registros_especies_interes(fecha_creacion);