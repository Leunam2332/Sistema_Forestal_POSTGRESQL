CREATE TABLE IF NOT EXISTS estudios (
    id BIGSERIAL PRIMARY KEY,
    clave VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(255) NOT NULL,
    predio VARCHAR(255) NOT NULL,
    cliente_propietario VARCHAR(255),
    municipio VARCHAR(150) NOT NULL,
    estado VARCHAR(150) NOT NULL,
    superficie_total NUMERIC(12, 2),
    fecha_estudio DATE NOT NULL,
    responsable_tecnico VARCHAR(255) NOT NULL,
    responsable_botanico VARCHAR(255),
    coordinador_campo VARCHAR(255),
    responsable_calculos VARCHAR(255),
    observaciones TEXT,
    activo BOOLEAN NOT NULL DEFAULT FALSE,
    eliminado_logico BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_estudios_clave ON estudios(clave);
CREATE INDEX IF NOT EXISTS idx_estudios_activo ON estudios(activo);
CREATE INDEX IF NOT EXISTS idx_estudios_eliminado_logico ON estudios(eliminado_logico);