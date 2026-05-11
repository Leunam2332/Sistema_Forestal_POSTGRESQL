DROP TABLE IF EXISTS operativo.rodales CASCADE;

CREATE TABLE IF NOT EXISTS operativo.rodales (

    id_rodal SERIAL PRIMARY KEY,

    id_estudio INTEGER NOT NULL,

    clave_rodal VARCHAR(50) NOT NULL,

    superficie_ha NUMERIC(10,2),

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    geom GEOMETRY(GEOMETRY, 4326),

    CONSTRAINT fk_rodales_estudio
    FOREIGN KEY (id_estudio)
    REFERENCES operativo.estudios(id_estudio)

);