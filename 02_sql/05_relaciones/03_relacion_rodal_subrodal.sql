/*
=========================================================
RELACIÓN: RODAL → SUBRODALES
=========================================================

Un rodal puede contener cero, uno
o múltiples subrodales.

Los subrodales NO son obligatorios.

La subrodalización ocurre posteriormente
al análisis técnico de información
capturada en campo.

El analista determina si existen diferencias
suficientes en:
- densidad
- cobertura
- regeneración
- composición
- estructura
- aprovechamiento

para justificar subdivisiones internas.

Cardinalidad:
RODAL 1 ──── N SUBRODALES

Tabla principal:
operativo.subrodales

Llave foránea:
id_rodal → operativo.rodales(id_rodal)

=========================================================
*/