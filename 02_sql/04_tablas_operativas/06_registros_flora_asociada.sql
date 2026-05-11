DROP TABLE IF EXISTS operativo.registros_flora_asociada CASCADE;

CREATE TABLE IF NOT EXISTS operativo.registros_flora_asociada (

    id_registro_flora_asociada SERIAL PRIMARY KEY,

    id_sitio INTEGER NOT NULL,

    id_flora_asociada INTEGER NOT NULL,

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    CONSTRAINT fk_flora_sitio
    FOREIGN KEY (id_sitio)
    REFERENCES operativo.sitios(id_sitio),

    CONSTRAINT fk_flora_asociada
    FOREIGN KEY (id_flora_asociada)
    REFERENCES catalogos.flora_asociada(id_flora_asociada)

);