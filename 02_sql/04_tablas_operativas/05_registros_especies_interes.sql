DROP TABLE IF EXISTS operativo.registros_especies_interes CASCADE;

CREATE TABLE IF NOT EXISTS operativo.registros_especies_interes (

    id_registro SERIAL PRIMARY KEY,

    id_sitio INTEGER NOT NULL,

    id_especie INTEGER NOT NULL,

    id_estadio INTEGER NOT NULL,

    numero_individuos INTEGER,

    altura_promedio_cm NUMERIC(10,2),

    cobertura_ns_cm NUMERIC(10,2),

    cobertura_eo_cm NUMERIC(10,2),

    cobertura_promedio_cm NUMERIC(10,2),

    porcentaje_plaga NUMERIC(5,2),

    numero_cladodios INTEGER,

    diametro_normal_cm NUMERIC(10,2),

    diametro_basal_cm NUMERIC(10,2),

    numero_conos INTEGER,

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    -----------------------------------------------------------------
    -- EVITAR DUPLICADOS
    -----------------------------------------------------------------

    CONSTRAINT uq_sitio_especie_estadio
    UNIQUE (
        id_sitio,
        id_especie,
        id_estadio
    ),

    -----------------------------------------------------------------
    -- FOREIGN KEYS
    -----------------------------------------------------------------

    CONSTRAINT fk_registro_sitio
    FOREIGN KEY (id_sitio)
    REFERENCES operativo.sitios(id_sitio),

    CONSTRAINT fk_registro_especie
    FOREIGN KEY (id_especie)
    REFERENCES catalogos.especies_interes(id_especie),

    CONSTRAINT fk_registro_estadio
    FOREIGN KEY (id_estadio)
    REFERENCES catalogos.tipo_estadio(id_estadio)

);