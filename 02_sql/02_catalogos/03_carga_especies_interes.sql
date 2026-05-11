INSERT INTO catalogos.especies_interes
(nombre_comun, nombre_cientifico)
VALUES

('Maguey áspero', 'Agave asperrima'),
('Lechuguilla', 'Agave lechuguilla'),
('Maguey liso', 'Agave salmiana'),
('Sotol', 'Dasylirion cendrosanum'),
('Candelilla', 'Euphorbia antisyphilitica'),
('Hojasén', 'Florencia cernua'),
('Sangre de drago', 'Jatropha dioica'),
('Gobernadora', 'Larrea tridentata'),
('Oregano', 'Lippia graveolens'),
('Cortadillo', 'Nolina cespitifera'),
('Nopal rastrero', 'Opuntia rastrera'),
('Mariola', 'Parthenium incanum'),
('Pino piñonero', 'Pinus cembroides')
ON CONFLICT DO NOTHING;