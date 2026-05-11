CREATE INDEX IF NOT EXISTS idx_registros_flora_sitio
ON operativo.registros_flora_asociada(id_sitio);

CREATE INDEX IF NOT EXISTS idx_registros_flora_asociada
ON operativo.registros_flora_asociada(id_flora_asociada);

CREATE INDEX IF NOT EXISTS idx_registros_flora_activo
ON operativo.registros_flora_asociada(activo);

CREATE INDEX IF NOT EXISTS idx_registros_flora_fecha
ON operativo.registros_flora_asociada(fecha_creacion);