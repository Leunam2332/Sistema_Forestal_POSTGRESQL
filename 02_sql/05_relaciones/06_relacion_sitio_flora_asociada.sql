/*
=========================================================
RELACIÓN: SITIO → FLORA ASOCIADA
=========================================================

Cada sitio puede contener múltiples
registros de flora asociada.

La flora asociada corresponde a especies
vegetales observadas dentro del sitio
durante el levantamiento de campo.

La captura de flora asociada contempla:
- nombre temporal
- fotografías
- observaciones
- validación taxonómica posterior

NO se registran variables dasométricas
ni conteos estructurales.

La identificación definitiva puede realizarse
posteriormente mediante revisión técnica
y validación botánica.

Cardinalidad:
SITIO 1 ──── N REGISTROS FLORA ASOCIADA

Tabla principal:
operativo.registros_flora_asociada

Llaves foráneas:
id_sitio → operativo.sitios(id_sitio)
id_flora_asociada → catalogos.flora_asociada(id_flora_asociada)

=========================================================
*/