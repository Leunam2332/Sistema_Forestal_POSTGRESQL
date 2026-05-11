/*
=========================================================
RELACIÓN: ESTUDIO → RODALES
=========================================================

Un estudio técnico forestal puede contener
uno o múltiples rodales.

Cada rodal pertenece obligatoriamente
a un único estudio.

Los rodales representan unidades principales
de manejo forestal dentro del predio evaluado.

Los rodales son definidos inicialmente
durante la etapa de planeación técnica.

Posteriormente:
- Los sitios de muestreo se asignan
  directamente a cada rodal.

Cardinalidad:
ESTUDIO 1 ──── N RODALES

Tabla principal:
operativo.rodales

Llave foránea:
id_estudio → operativo.estudios(id_estudio)

=========================================================
*/