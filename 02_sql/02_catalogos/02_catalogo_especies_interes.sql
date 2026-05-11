CREATE TABLE IF NOT EXISTS catalogos.especies_interes (

    id_especie SERIAL PRIMARY KEY,

    nombre_comun VARCHAR(150) NOT NULL,

    nombre_cientifico VARCHAR(200) NOT NULL,

    activa BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_especie_interes_nombre_cientifico
ON catalogos.especies_interes(nombre_cientifico);