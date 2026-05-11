/*
=========================================================
RELACIÓN: RODAL → SITIOS
=========================================================

Un rodal puede contener múltiples sitios
de muestreo.

Cada sitio pertenece obligatoriamente
a un rodal.

Los sitios son diseñados inicialmente
en oficina mediante SIG/QGIS.

Posteriormente:
- Los sitios son distribuidos entre brigadas.
- Cada brigada realiza captura en campo.
- Los datos ambientales y dasométricos
  se asocian directamente al sitio.

Los sitios constituyen la unidad principal
de captura de información forestal.

Cardinalidad:
RODAL 1 ──── N SITIOS

Tabla principal:
operativo.sitios

Llave foránea:
id_rodal → operativo.rodales(id_rodal)

=========================================================
*/