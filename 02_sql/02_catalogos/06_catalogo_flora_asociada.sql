DROP TABLE IF EXISTS catalogos.flora_asociada CASCADE;

CREATE TABLE IF NOT EXISTS catalogos.flora_asociada (

    id_flora_asociada SERIAL PRIMARY KEY,

    nombre_temporal VARCHAR(250) NOT NULL,

    nombre_comun_region VARCHAR(250),

    nombre_cientifico_botanico VARCHAR(250),

    gbif_id BIGINT,

    validado_gbif BOOLEAN DEFAULT FALSE,

    observaciones TEXT,

    activa BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);