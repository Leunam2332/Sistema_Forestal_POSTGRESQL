DROP TABLE IF EXISTS catalogos.exposicion CASCADE;

CREATE TABLE IF NOT EXISTS catalogos.exposicion (

    id_exposicion SERIAL PRIMARY KEY,

    clave_exposicion VARCHAR(5) UNIQUE NOT NULL,

    descripcion VARCHAR(50) NOT NULL,

    activo BOOLEAN DEFAULT TRUE

);