CREATE TABLE IF NOT EXISTS gis.predios (
    id_predio UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    
    clave_predio VARCHAR(50) UNIQUE,
    nombre_predio VARCHAR(200) NOT NULL,
    
    estado VARCHAR(100),
    municipio VARCHAR(100),
    ejido_comunidad VARCHAR(200),
    
    superficie_ha NUMERIC(12,2),

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,

    geom GEOMETRY(MULTIPOLYGON, 32613)
);

CREATE INDEX IF NOT EXISTS idx_predios_geom
ON gis.predios
USING GIST (geom);



CREATE TABLE IF NOT EXISTS gis.rodales (
    id_rodal UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    id_predio UUID NOT NULL,

    clave_rodal VARCHAR(50) NOT NULL,
    descripcion TEXT,

    superficie_ha NUMERIC(12,2),

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,

    geom GEOMETRY(MULTIPOLYGON, 32613),

    CONSTRAINT fk_rodales_predio
    FOREIGN KEY (id_predio)
    REFERENCES gis.predios(id_predio)
);

CREATE INDEX IF NOT EXISTS idx_rodales_geom
ON gis.rodales
USING GIST (geom);



CREATE TABLE IF NOT EXISTS gis.subrodales (
    id_subrodal UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    id_rodal UUID NOT NULL,

    clave_subrodal VARCHAR(50) NOT NULL,
    descripcion TEXT,

    superficie_ha NUMERIC(12,2),

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,

    geom GEOMETRY(MULTIPOLYGON, 32613),

    CONSTRAINT fk_subrodales_rodal
    FOREIGN KEY (id_rodal)
    REFERENCES gis.rodales(id_rodal)
);

CREATE INDEX IF NOT EXISTS idx_subrodales_geom
ON gis.subrodales
USING GIST (geom);



CREATE TABLE IF NOT EXISTS gis.sitios (
    id_sitio UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    id_subrodal UUID NOT NULL,

    numero_sitio INTEGER,
    tipo_sitio VARCHAR(100),

    fecha_levantamiento DATE,

    responsable VARCHAR(200),

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,

    geom GEOMETRY(POINT, 4326),

    CONSTRAINT fk_sitios_subrodal
    FOREIGN KEY (id_subrodal)
    REFERENCES gis.subrodales(id_subrodal)
);

CREATE INDEX IF NOT EXISTS idx_sitios_geom
ON gis.sitios
USING GIST (geom);