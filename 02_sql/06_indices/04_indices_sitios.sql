CREATE INDEX IF NOT EXISTS idx_sitios_rodal
ON operativo.sitios(id_rodal);

CREATE INDEX IF NOT EXISTS idx_sitios_subrodal
ON operativo.sitios(id_subrodal);

CREATE INDEX IF NOT EXISTS idx_sitios_plano
ON operativo.sitios(sitio_plano);

CREATE INDEX IF NOT EXISTS idx_sitios_gps
ON operativo.sitios(sitio_gps);

CREATE INDEX IF NOT EXISTS idx_sitios_responsable
ON operativo.sitios(responsable);

CREATE INDEX IF NOT EXISTS idx_sitios_estatus
ON operativo.sitios(estatus_captura);

CREATE INDEX IF NOT EXISTS idx_sitios_activo
ON operativo.sitios(activo);

CREATE INDEX IF NOT EXISTS idx_sitios_geom
ON operativo.sitios
USING GIST (geom);