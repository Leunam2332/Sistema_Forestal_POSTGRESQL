INSERT INTO catalogos.gps
(nombre_gps)
VALUES

('Garmin Etrex 10 (Amarillo)'),

('Garmin Etrex SE (Amarillo 1)'),
('Garmin Etrex SE (Amarillo 2)'),

('Garmin Etrex 20 (Naranja)'),

('Garmin Etrex 22x (Azul)'),

('Garmin GPSMAP 65s (Antenita)')
ON CONFLICT DO NOTHING;