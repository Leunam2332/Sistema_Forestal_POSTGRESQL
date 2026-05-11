DROP TABLE IF EXISTS operativo.sitios CASCADE;

CREATE TABLE IF NOT EXISTS operativo.sitios (

    id_sitio SERIAL PRIMARY KEY,

    id_rodal INTEGER,

    id_subrodal INTEGER,

    sitio_plano VARCHAR(50),

    sitio_gps VARCHAR(50),

    -----------------------------------------------------------------
    -- COORDENADAS PLANEADAS DESDE OFICINA
    -----------------------------------------------------------------

    longitud_x_planeada NUMERIC(12,8),
    latitud_y_planeada NUMERIC(12,8),

    -----------------------------------------------------------------
    -- COORDENADAS REALES LEVANTADAS EN CAMPO
    -----------------------------------------------------------------

    longitud_x_real NUMERIC(12,8),
    latitud_y_real NUMERIC(12,8),

    -----------------------------------------------------------------
    -- DATOS GENERALES DEL SITIO
    -----------------------------------------------------------------

    altura_msnm NUMERIC(8,2),

    pendiente_grados NUMERIC(5,2),

    paraje VARCHAR(250),

    erosion VARCHAR(100),

    exposicion VARCHAR(100),

    tipo_suelo VARCHAR(150),

    vegetacion VARCHAR(150),

    gps_utilizado VARCHAR(150),

    responsable VARCHAR(250),

    -----------------------------------------------------------------
    -- CONTROL DE CAPTURA
    -----------------------------------------------------------------

    estatus_captura VARCHAR(50) DEFAULT 'Pendiente',

    sin_especies_interes BOOLEAN DEFAULT FALSE,

    observaciones TEXT,

    activo BOOLEAN DEFAULT TRUE,

    -----------------------------------------------------------------
    -- FECHAS
    -----------------------------------------------------------------

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    fecha_modificacion TIMESTAMP,

    -----------------------------------------------------------------
    -- GEOMETRÍA
    -----------------------------------------------------------------

    geom GEOMETRY(POINT, 4326),

    -----------------------------------------------------------------
    -- RELACIONES
    -----------------------------------------------------------------

    CONSTRAINT fk_sitios_rodal
    FOREIGN KEY (id_rodal)
    REFERENCES operativo.rodales(id_rodal),

    CONSTRAINT fk_sitios_subrodal
    FOREIGN KEY (id_subrodal)
    REFERENCES operativo.subrodales(id_subrodal)

);