INSERT INTO catalogos.tipo_estadio
(nombre_estadio, usa_estadio)
VALUES

('Adulto', TRUE),
('Juvenil', TRUE),
('Renuevo', TRUE),
('No aplica', FALSE)
ON CONFLICT DO NOTHING;