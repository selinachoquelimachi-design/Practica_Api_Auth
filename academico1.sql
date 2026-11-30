-- Base de datos academico1: tablas de la Practica 2 (carreras, estudiantes) + tabla usuarios de la Practica 3
CREATE DATABASE IF NOT EXISTS academico1 CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE academico1;

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;


INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Informática', 'Desarrollo de software y sistemas'),
(2, 'Matemática', 'Ciencias exactas'),
(3, 'Estadística', 'Análisis de datos');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Ana', 'Flores', 'estudiante1@ejemplo.com', 1),
(2, 'Juan', 'Mamani', 'estudiante2@ejemplo.com', 2),
(3, 'María', 'Quispe', 'estudiante3@ejemplo.com', 3),
(4, 'Luis', 'Condori', 'estudiante4@ejemplo.com', 1),
(5, 'Carla', 'Rojas', 'estudiante5@ejemplo.com', 2),
(6, 'Pedro', 'Vargas', 'estudiante6@ejemplo.com', 3),
(7, 'Lucía', 'Apaza', 'estudiante7@ejemplo.com', 1),
(8, 'Diego', 'Gutiérrez', 'estudiante8@ejemplo.com', 2),
(9, 'Sofía', 'Mendoza', 'estudiante9@ejemplo.com', 3),
(10, 'Jorge', 'Ticona', 'estudiante10@ejemplo.com', 1),
(11, 'Elena', 'Paredes', 'estudiante11@ejemplo.com', 2),
(12, 'Marco', 'Huanca', 'estudiante12@ejemplo.com', 3),
(13, 'Paola', 'Salazar', 'estudiante13@ejemplo.com', 1),
(14, 'Iván', 'Calle', 'estudiante14@ejemplo.com', 2),
(15, 'Rosa', 'Nina', 'estudiante15@ejemplo.com', 3);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_id` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);

--
-- Estructura de tabla para la tabla `usuarios` (Practica 3)
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('admin','editor') NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Contrasenas cifradas con generate_password_hash (admin123 / editor123)
INSERT INTO `usuarios` (`username`, `password_hash`, `rol`) VALUES
('admin', 'scrypt:32768:8:1$EeSe5isMrj07iyKZ$39e16a891ae32eb190b1bbec0e482285d45b099413afcb51817c9df7c48dedfeec869ab9113eecb2d383ec14af5d7177aa3653ce034c894a87dbcf1037ed2ce5', 'admin'),
('editor', 'scrypt:32768:8:1$BzLvbOeUuahMiqmE$5f71d985b68ad54899debed64787ce3177b4a0f1dc5c9dc9d0123f73def18759e049992ca83c08ce348ce5277d3786bcbfde2a471dc8949bbc7a65fda3a66612', 'editor');

COMMIT;
