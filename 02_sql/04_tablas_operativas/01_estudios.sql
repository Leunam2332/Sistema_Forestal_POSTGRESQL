DROP TABLE IF EXISTS operativo.estudios CASCADE;

CREATE TABLE IF NOT EXISTS operativo.estudios (

    id_estudio SERIAL PRIMARY KEY,

    nombre_estudio VARCHAR(250) NOT NULL,

    predio VARCHAR(250),

    cliente VARCHAR(250),

    responsable VARCHAR(250),

    fecha_estudio DATE,

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    geom GEOMETRY(GEOMETRY, 4326)

);