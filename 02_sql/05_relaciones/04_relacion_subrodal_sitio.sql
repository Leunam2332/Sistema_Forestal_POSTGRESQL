/*
=========================================================
RELACIÓN: SUBRODAL → SITIOS
=========================================================

La asociación de sitios a subrodales
ocurre posteriormente al análisis técnico.

Inicialmente:
- Todo sitio pertenece únicamente
  a un rodal.

Posteriormente:
- El analista puede asignar sitios
  específicos a subrodales.

Un sitio puede:
- no pertenecer a subrodal
- pertenecer a un único subrodal

La relación es opcional.

Cardinalidad:
SUBRODAL 1 ──── N SITIOS

Tabla relacionada:
operativo.sitios

Llave foránea:
id_subrodal → operativo.subrodales(id_subrodal)

=========================================================
*/