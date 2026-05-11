/*
=========================================================
RELACIÓN: SITIO → ESPECIES DE INTERÉS
=========================================================

Cada sitio puede contener múltiples
registros de especies de interés.

Las especies de interés corresponden
a recursos forestales maderables
y no maderables evaluados técnicamente.

Los registros pueden incluir:
- número de individuos
- altura
- cobertura
- plaga
- cladodios
- diámetros
- conos
- estadio

Dependiendo de la especie evaluada,
algunas variables pueden no aplicar.

Cardinalidad:
SITIO 1 ──── N REGISTROS ESPECIES INTERÉS

Tabla principal:
operativo.registros_especies_interes

Llaves foráneas:
id_sitio → operativo.sitios(id_sitio)
id_especie → catalogos.especies_interes(id_especie)

=========================================================
*/