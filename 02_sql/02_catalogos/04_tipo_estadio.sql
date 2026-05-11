CREATE TABLE IF NOT EXISTS catalogos.tipo_estadio (

    id_estadio SERIAL PRIMARY KEY,

    nombre_estadio VARCHAR(50) NOT NULL UNIQUE,

    usa_estadio BOOLEAN DEFAULT TRUE
);