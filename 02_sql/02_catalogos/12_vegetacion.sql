DROP TABLE IF EXISTS catalogos.vegetacion CASCADE;

CREATE TABLE IF NOT EXISTS catalogos.vegetacion (

    id_vegetacion SERIAL PRIMARY KEY,

    clave_vegetacion VARCHAR(15) UNIQUE NOT NULL,

    nombre_vegetacion VARCHAR(250) UNIQUE NOT NULL,

    activo BOOLEAN DEFAULT TRUE

);