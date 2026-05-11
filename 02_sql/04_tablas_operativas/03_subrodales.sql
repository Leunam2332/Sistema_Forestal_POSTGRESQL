DROP TABLE IF EXISTS operativo.subrodales CASCADE;

CREATE TABLE IF NOT EXISTS operativo.subrodales (

    id_subrodal SERIAL PRIMARY KEY,

    id_rodal INTEGER NOT NULL,

    clave_subrodal VARCHAR(50) NOT NULL,

    superficie_ha NUMERIC(10,2),

    tipo_vegetacion VARCHAR(150),

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    geom GEOMETRY(GEOMETRY, 4326),

    CONSTRAINT fk_subrodales_rodal
    FOREIGN KEY (id_rodal)
    REFERENCES operativo.rodales(id_rodal)

);