-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 17-09-2025 a las 08:38:00
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `proyecto1`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `curso`
--

CREATE TABLE `curso` (
  `id_curso` int(11) NOT NULL,
  `nombre_curso` varchar(100) DEFAULT NULL,
  `id_pensum` int(11) DEFAULT NULL,
  `creditos` int(11) DEFAULT NULL,
  `h_Teoricas` int(11) DEFAULT NULL,
  `h_Practicas` int(11) DEFAULT NULL,
  `semestre` varchar(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `curso`
--

INSERT INTO `curso` (`id_curso`, `nombre_curso`, `id_pensum`, `creditos`, `h_Teoricas`, `h_Practicas`, `semestre`) VALUES
(2518, 'INNOVACIÓN Y EMPRENDIMIENTO I', 172, 1, 1, 4, '5'),
(2520, 'FORMULACION Y EVALUACION DE PROYECTOS', 172, 2, 1, 3, '6'),
(2562, 'TEORÍA DE COMPILADORES', 172, 2, 1, 3, '8'),
(2563, 'PROYECTO FINAL DE DISEÑO DE INGENIERÍA DE SISTEMAS', 172, 2, 1, 3, '9'),
(2564, 'GESTIÓN DE PROYECTOS', 172, 2, 1, 3, '9'),
(5073, 'PROCESOS COMUNICATIVOS I', 172, 3, 0, 6, '1'),
(5074, 'CATEDRA BOLIVARIANA: CIUDADANÍA Y DEMOCRACIA', 172, 2, 0, 4, '1'),
(5075, 'DESARROLLO PERSONAL I', 172, 2, 0, 4, '1'),
(5076, 'ALGEBRA Y TRIGONOMETRÍA', 172, 3, 0, 6, '1'),
(5077, 'LÓGICA MATEMÁTICA', 172, 2, 0, 4, '1'),
(5078, 'ALGORITMIA Y PROGRAMACIÓN I', 172, 4, 3, 3, '1'),
(5079, 'INTRODUCCIÓN A LA INGENIERÍA DE SISTEMAS', 172, 2, 0, 4, '1'),
(5080, 'PROCESOS COMUNICATIVOS II', 172, 3, 3, 0, '2'),
(5081, 'DESARROLLO PERSONAL II', 172, 2, 2, 0, '2'),
(5082, 'CALCULO DIFERENCIAL', 172, 3, 3, 0, '2'),
(5083, 'ALGEBRA LINEAL', 172, 3, 3, 0, '2'),
(5084, 'ALGORITMIA Y PROGRAMACION II', 172, 4, 3, 3, '2'),
(5085, 'TEORÍA DE SISTEMAS', 172, 3, 3, 0, '2'),
(5086, 'ELECTIVA DESARROLLO PERSONAL III', 172, 2, 2, 0, '3'),
(5087, 'FISICA MECANICA', 172, 3, 3, 2, '3'),
(5088, 'CALCULO INTEGRAL', 172, 3, 3, 0, '3'),
(5089, 'ESTRUCTURA DE DATOS', 172, 3, 3, 6, '12'),
(5090, 'BASES DE DATOS', 172, 3, 3, 6, '12'),
(5103, 'FORMACIÓN PARA LA INVESTIGACIÓN I', 170, 2, 2, 0, '7'),
(9783, 'ELECTIVA DE FILOSOFÍA Y HUMANIDADES', 172, 2, 0, 4, '5'),
(9789, 'ECUACIONES DIFERENCIALES', 172, 3, 1, 5, '5'),
(9790, 'ESTADISTICA INFERENCIAL', 172, 3, 1, 5, '6'),
(9807, 'FORMACIÓN PARA LA INVESTIGACION II', 170, 2, 2, 0, '8'),
(9812, 'ELECTIVA COMPLEMENTARIA I', 172, 3, 0, 6, '8'),
(9819, 'PRACTICA PROFESIONAL', 172, 0, 27, 0, '10'),
(9820, 'ELECTIVA INTERDISCIPLINAR II', 172, 3, 0, 6, '10'),
(9862, 'PROCESOS COMUNICATIVOS I', 150, 3, 3, 0, '1'),
(9863, 'CATEDRA BOLIVARIANA: CIUDADANIA Y DEMOCRACIA', 170, 2, 2, 0, '1'),
(9864, 'DESARROLLO PERSONAL I', 170, 2, 2, 0, '1'),
(9865, 'ALGEBRA Y TRIGONOMETRIA', 170, 3, 3, 1, '1'),
(9866, 'ALGORITMIA Y PROGRAMACION I', 170, 4, 3, 3, '1'),
(9867, 'INTRODUCCIÓN A LA INGENIERIA DE SISTEMAS', 170, 2, 2, 0, '1'),
(9868, 'PROCESOS COMUNICATIVOS II', 170, 3, 3, 0, '2'),
(9869, 'DESARROLLO PERSONAL II', 170, 2, 2, 0, '2'),
(9870, 'CALCULO DIFERENCIAL', 170, 3, 3, 1, '2'),
(9871, 'ALGEBRA LINEAL', 170, 3, 3, 1, '2'),
(9873, 'ELECTIVA DE DESARROLLO PERSONAL III', 170, 2, 2, 0, '3'),
(9874, 'LOGICA MATEMATICA', 170, 3, 3, 0, '3'),
(9875, 'CALCULO INTEGRAL', 170, 3, 3, 1, '3'),
(9876, 'FISICA MECANICA', 170, 3, 4, 1, '3'),
(9877, 'ESTRUCTURA DE DATOS', 170, 4, 3, 3, '3'),
(9878, 'PROGRAMACION ORIENTADA A OBJETOS', 170, 3, 2, 3, '3'),
(9879, 'ELECTIVA CIENCIAS SOCIALES', 172, 2, 0, 4, '4'),
(9880, 'CALCULO DE VARIAS VARIABLES', 172, 3, 1, 5, '4'),
(9881, 'FISICA ELECTRICIDAD Y MAGNETISMO', 172, 4, 1, 4, '4'),
(9882, 'ESTADISTICA DESCRIPTIVA Y PROBABILIDAD', 172, 3, 1, 5, '4'),
(9883, 'BASES DE DATOS', 172, 3, 3, 6, '4'),
(9884, 'ANALISIS DE ALGORITMOS', 172, 3, 1, 5, '4'),
(9887, 'INGENIERÍA DEL SOFTWARE I', 172, 3, 3, 6, '5'),
(9888, 'ARQUITECTURA DEL COMPUTADOR', 172, 3, 3, 6, '5'),
(9889, 'TEORÍA DE SISTEMAS', 172, 3, 0, 6, '5'),
(9892, 'INGENIERÍA DEL SOFTWARE II', 172, 3, 3, 6, '6'),
(9893, 'SISTEMAS OPERATIVOS', 172, 3, 3, 6, '6'),
(9894, 'REDES Y COMUNICACIONES', 172, 3, 3, 6, '6'),
(9897, 'MATEMÁTICAS DISCRETAS', 172, 3, 1, 5, '7'),
(9898, 'TECNOLOGÍAS WEB', 172, 2, 3, 4, '7'),
(9899, 'ARQUITECTURA DE SOFTWARE', 172, 2, 1, 3, '7'),
(9900, 'INTELIGENCIA ARTIFICIAL', 172, 3, 1, 5, '7'),
(9901, 'ELECTIVA PROFESIONAL I', 172, 3, 1, 5, '7'),
(9903, 'ANÁLISIS NUMÉRICO', 172, 3, 1, 5, '8'),
(9905, 'ELECTIVA PROFESIONAL II', 172, 3, 1, 5, '8'),
(9908, 'ETICA PROFESIONAL', 172, 2, 0, 4, '9'),
(9911, 'ELECTIVA PROFESIONAL III', 172, 3, 1, 5, '9'),
(9912, 'ELECTIVA COMPLEMENTARIA II', 172, 3, 0, 6, '9'),
(9913, 'ELECTIVA INTERDISCIPLINAR I', 172, 3, 0, 6, '9');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `franja`
--

CREATE TABLE `franja` (
  `id_franja` int(11) NOT NULL,
  `hora` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `franja`
--

INSERT INTO `franja` (`id_franja`, `hora`) VALUES
(1, '6:00-7:00am'),
(2, '7:00-8:00am'),
(3, '8:00-9:00am'),
(4, '9:00-10:00am'),
(5, '10:00-11:00am'),
(6, '11:00am-12:00pm'),
(7, '12:00-1:00pm'),
(8, '1:00-2:00pm'),
(9, '2:00-3:00pm'),
(10, '3:00-4:00pm'),
(11, '4:00-5:00pm'),
(12, '5:00-6:00pm'),
(13, '6:00-7:00pm'),
(14, '7:00-8:00pm'),
(15, '8:00-9:00pm');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `horario`
--

CREATE TABLE `horario` (
  `id_horario` int(11) NOT NULL,
  `dia_semana` varchar(20) DEFAULT NULL,
  `id_franja` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `horario`
--

INSERT INTO `horario` (`id_horario`, `dia_semana`, `id_franja`) VALUES
(102, 'viernes', 15),
(1015, 'viernes', 4),
(1052, 'lunes', 15),
(1121, 'Miercoles', 11),
(1142, 'jueves', 9),
(1340, 'miércoles', 13),
(1368, 'viernes', 8),
(1484, 'Viernes', 14),
(1536, 'jueves', 1),
(1681, 'lunes', 9),
(1790, 'viernes', 13),
(1875, 'jueves', 7),
(1931, 'martes', 4),
(2041, 'jueves', 12),
(2108, 'jueves', 14),
(2136, 'jueves', 11),
(2368, 'viernes', 1),
(2381, 'Martes', 13),
(2384, 'martes', 9),
(2525, 'lunes', 12),
(2655, 'lunes', 14),
(2730, 'Miercoles', 15),
(2796, 'jueves', 13),
(2935, 'jueves', 10),
(3089, 'jueves', 6),
(3094, 'miércoles', 8),
(3196, 'viernes', 11),
(3904, 'lunes', 1),
(4364, 'Martes', 3),
(4394, 'Viernes', 7),
(4509, 'viernes', 12),
(4639, 'martes', 14),
(4797, 'Martes', 6),
(4818, 'lunes', 11),
(4833, 'Martes', 5),
(4868, 'miércoles', 4),
(5142, 'martes', 11),
(5166, 'miércoles', 6),
(5444, 'jueves', 3),
(5460, 'jueves', 8),
(5550, 'martes', 7),
(5772, 'lunes', 10),
(5789, 'miércoles', 7),
(5945, 'Martes', 15),
(6131, 'martes', 10),
(6185, 'lunes', 5),
(6223, 'Viernes', 9),
(6307, 'viernes', 2),
(6552, 'miércoles', 10),
(6862, 'martes', 8),
(6903, 'miércoles', 9),
(7083, 'Jueves', 4),
(7177, 'miércoles', 5),
(7203, 'miércoles', 2),
(7323, 'miércoles', 12),
(7617, 'lunes', 2),
(8018, 'Viernes', 10),
(8060, 'Miercoles', 14),
(8183, 'Viernes', 5),
(8291, 'miércoles', 1),
(8440, 'jueves', 2),
(8487, 'jueves', 5),
(8615, 'viernes', 3),
(8675, 'lunes', 4),
(8693, 'viernes', 6),
(8694, 'Jueves', 15),
(8766, 'lunes', 13),
(8908, 'lunes', 6),
(9421, 'lunes', 8),
(9573, 'miércoles', 3),
(9596, 'Martes', 12),
(9597, 'Martes', 1),
(9598, 'Martes', 2),
(9601, 'lunes', 3),
(9997, 'lunes', 7),
(9998, 'Miercoles', 3),
(9999, 'Miercoles', 4);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `horario_profesor`
--

CREATE TABLE `horario_profesor` (
  `id_Horarioprofe` int(11) NOT NULL,
  `grupo` varchar(20) DEFAULT NULL,
  `periodo` varchar(20) DEFAULT NULL,
  `id_profesor` int(11) DEFAULT NULL,
  `id_curso` int(11) DEFAULT NULL,
  `id_horario` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `horario_profesor`
--

INSERT INTO `horario_profesor` (`id_Horarioprofe`, `grupo`, `periodo`, `id_profesor`, `id_curso`, `id_horario`) VALUES
(1025, 'T01', '2025-B', 2, 5078, 9597),
(1026, 'T01', '2025-B', 2, 5078, 9598),
(1027, 'T01', '2025-B', 2, 5078, 8291),
(1028, 'T01', '2025-B', 2, 5078, 7203),
(1029, 'T01', '2025-B', 2, 5078, 1536),
(1030, 'T01', '2025-B', 2, 5078, 8440),
(3307, 'T03', '2025-A  ', 3761, 9905, 2730),
(4392, 'T01', '2024-B  ', 5629, 9812, 8060),
(4412, 'T03', '2025-B  ', 8475, 9865, 8018),
(5091, 'T01', '2024-A  ', 5867, 9888, 6223),
(5377, 'T03', '2024-A  ', 8949, 9898, 8694),
(6393, 'T03', '2025-B  ', 1018, 9892, 5945),
(9017, 'T01', '2025-B  ', 8257, 2520, 4797),
(9019, 'T01', '2025-A', 2421, 9864, 8183),
(9020, 'T01', '2025-A', 9945, 9883, 9597),
(9021, 'T01', '2025-A', 9945, 9883, 9598),
(9022, 'T01', '2025-A', 1122, 9867, 9598),
(11001, 'T01', '2025-B', 1, 5084, 9597),
(11002, 'T01', '2025-B', 1, 5084, 9598),
(11003, 'T01', '2025-B', 1, 5084, 8291),
(11004, 'T01', '2025-B', 1, 5084, 7203),
(11005, 'T01', '2025-B', 1, 5084, 1536),
(11006, 'T01', '2025-B', 1, 5084, 8440),
(12001, 'T01', '2025-B', 1, 9887, 9573),
(12002, 'T01', '2025-B', 1, 9887, 4868),
(12003, 'T01', '2025-B', 1, 9887, 5444),
(12004, 'T01', '2025-B', 1, 9887, 7083),
(12005, 'T01', '2025-B', 1, 9887, 8615),
(12006, 'T01', '2025-B', 1, 9887, 1015),
(13001, 'T01', '2025-B', 6, 5090, 9601),
(13002, 'T01', '2025-B', 6, 5090, 8675),
(13003, 'T01', '2025-B', 6, 5090, 9597),
(13004, 'T01', '2025-B', 6, 5090, 9598),
(13005, 'T01', '2025-B', 6, 5090, 4833),
(13006, 'T01', '2025-B', 6, 5090, 4797),
(13007, 'T01', '2025-B', 6, 5090, 8291),
(13008, 'T01', '2025-B', 6, 5090, 7203),
(13009, 'T01', '2025-B', 6, 5090, 1536),
(13010, 'T01', '2025-B', 6, 5090, 8440),
(13011, 'T01', '2025-B', 6, 5090, 8615),
(13012, 'T01', '2025-B', 6, 5090, 1015),
(13013, 'T01', '2025-B', 6, 5085, 4364),
(13014, 'T01', '2025-B', 6, 5085, 1931),
(13015, 'T01', '2025-B', 6, 5085, 8183),
(13016, 'T01', '2025-B', 3, 9899, 7617),
(13017, 'T01', '2025-B', 3, 9899, 9597),
(13018, 'T01', '2025-B', 3, 9899, 9598),
(13019, 'T01', '2025-B', 3, 9898, 8291),
(13020, 'T01', '2025-B', 3, 9898, 7203),
(13021, 'T01', '2025-B', 3, 9898, 1536),
(13022, 'T01', '2025-B', 3, 9898, 8440),
(13023, 'T01', '2025-B', 3, 5079, 2368),
(13024, 'T01', '2025-B', 3, 5079, 6307),
(13025, 'T01', '2025-B', 4, 5089, 3904),
(13026, 'T01', '2025-B', 4, 5089, 7617),
(13027, 'T01', '2025-B', 4, 5089, 9597),
(13028, 'T01', '2025-B', 4, 5089, 9598),
(13029, 'T01', '2025-B', 4, 5089, 2368),
(13030, 'T01', '2025-B', 4, 5089, 6307),
(13031, 'T01', '2025-B', 4, 9807, 9601),
(13032, 'T01', '2025-B', 4, 9807, 8675),
(13033, 'T01', '2025-B', 4, 9900, 4364),
(13034, 'T01', '2025-B', 4, 9900, 1931),
(13035, 'T01', '2025-B', 4, 9900, 5444),
(13036, 'T01', '2025-B', 4, 9900, 7083),
(13037, 'T02', '2025-B', 4, 9900, 8060),
(13038, 'T02', '2025-B', 4, 9900, 2730),
(13039, 'T02', '2025-B', 4, 9900, 2796),
(13040, 'T02', '2025-B', 4, 9900, 2108),
(13041, 'T02', '2025-B', 4, 9884, 4639),
(13042, 'T02', '2025-B', 4, 9884, 5945),
(13043, 'T01', '2025-B', 7, 9884, 3904),
(13044, 'T01', '2025-B', 7, 9884, 7617),
(13045, 'T01', '2025-B', 7, 9884, 2368),
(13046, 'T01', '2025-B', 7, 9884, 6307),
(13047, 'T01', '2025-B', 7, 9892, 9601),
(13048, 'T01', '2025-B', 7, 9892, 8675),
(13049, 'T01', '2025-B', 7, 9892, 9597),
(13050, 'T01', '2025-B', 7, 9892, 9598),
(13051, 'T01', '2025-B', 7, 9892, 1536),
(13052, 'T01', '2025-B', 7, 9892, 8440),
(13053, 'T02', '2025-B', 7, 9892, 4639),
(13054, 'T02', '2025-B', 7, 9892, 5945),
(13055, 'T02', '2025-B', 7, 9892, 8060),
(13056, 'T02', '2025-B', 7, 9892, 2730),
(13057, 'T02', '2025-B', 7, 9892, 2796),
(13058, 'T02', '2025-B', 7, 9892, 2108),
(13059, 'T01', '2025-B', 1, 9887, 9573);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pensum`
--

CREATE TABLE `pensum` (
  `id_pensum` int(11) NOT NULL,
  `creditos` int(11) DEFAULT NULL,
  `id_programa` int(11) DEFAULT NULL,
  `id_estado` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `pensum`
--

INSERT INTO `pensum` (`id_pensum`, `creditos`, `id_programa`, `id_estado`) VALUES
(150, 140, 117490, 102),
(160, 167, 106948, 102),
(162, 165, 106948, 102),
(170, 160, 7856, 102),
(172, 153, 7856, 101),
(180, 150, 106951, 102),
(182, 145, 109261, 102),
(190, 153, 106951, 102),
(192, 150, 109261, 101);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `profesor`
--

CREATE TABLE `profesor` (
  `id_profesor` int(11) NOT NULL,
  `nombre` varchar(50) DEFAULT NULL,
  `apellido` varchar(50) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `correo_electronico` varchar(100) DEFAULT NULL,
  `direccion` varchar(100) DEFAULT NULL,
  `idEstado` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `profesor`
--

INSERT INTO `profesor` (`id_profesor`, `nombre`, `apellido`, `telefono`, `correo_electronico`, `direccion`, `idEstado`) VALUES
(1, 'Johel', 'Rodriguez', '3114837422', 'Johel@unisimon.edu.co', 'av 5 #0-14 barrio blanco', 102),
(2, 'Yaritza', 'Martinez', '3125508421', 'Yaritza@unisimon.edu.co', 'cll 16 #15-42 barrio gaitan', 102),
(3, 'Jover', 'Cabrales', '3235698478', 'Jover@unisimon.edu.co', 'dg 11b #10n-30 barrio pizarro', 102),
(4, 'Anderson', 'Florez', '3143701358', 'Anderson@unisimon.edu.co', 'cll 5 #13-22 barrio san miguel', 102),
(5, 'Carlota', 'Bernal', '3142874856', 'Carlota@unisimon.edu.co', 'cll 8 #8bis-10 barrio san fernando', 102),
(6, 'Heidy', 'Adarme', '3107928509', 'Heidy@unisimon.edu.co', 'av 3 #17-23 barrio el porvenir', 102),
(7, 'Miguel', 'Perez', '3003454836', 'Miguel@unisimon.edu.co', 'cll 5a norte #40 barrio los patios', 102),
(8, 'Frank', 'Saenz', '3046747507', 'Frnak@unisimon.edu.co', 'av 25 #17-42 barrio los patios', 102),
(9, 'Alvaro', 'Salamanca', '3265987859', 'Alvaro@unisimon.edu.co', 'cll 10 sur #11-14 barrio carora', 102),
(10, 'Oswaldo', 'Laguado', '3202140000', 'Oswaldo@unisimon.edu.co', 'dg 13 #23-15 barrio colsag', 102),
(1018, 'Elisa', 'Múgica', '3118906477', 'elisa.mugica@gmail.com  ', 'Calle 46 #62-49, Medellín', 101),
(1122, 'Aurelia', 'Machado', '3897220116', 'aurelia.machado@gmail.com', 'Calle 55 #94-76, Cali', 101),
(1422, 'Jose Ramón', 'Salamanca', '3257378282', 'joseramon.salamanca@gmail.com  ', 'Calle 76 #21-50, Medellín', 101),
(1995, 'Aurelio', 'Soto', '3631428817', 'aurelio.soto@gmail.com  ', 'Calle 23 #85-19, Cúcuta', 101),
(2269, 'Reynaldo', 'Villegas', '3794851439', 'reynaldo.villegas@gmail.com  ', 'Calle 7 #14-39, Barranquilla', 101),
(2421, 'Ana Sofía', 'Toledo', '3715649084', 'anasofia.toledo@gmail.com  ', 'Calle 67 #42-85, Medellín', 101),
(2492, 'Manuelita', 'Morcillo', '3663185118', 'manuelita.morcillo@gmail.com  ', 'Calle 31 #51-57, Bogotá', 101),
(3554, 'Guadalupe', 'Múñiz', '3389944852', 'guadalupe.muniz@gmail.com  ', 'Calle 62 #33-46, Cali', 101),
(3761, 'Desiderio', 'Segarra', '3745284660', 'desiderio.segarra@gmail.com  ', 'Calle 78 #95-33, Cali', 101),
(5601, 'Macario', 'Baró', '3442257233', 'macario.baro@gmail.com  ', 'Calle 9 #86-62, Medellín', 101),
(5629, 'Florentina', 'Mateo', '3057207727', 'florentina.mateo@gmail.com  ', 'Calle 70 #71-68, Cali', 101),
(5867, 'Prudencia', 'Llabrés', '3937879278', 'prudencia.llabres@gmail.com  ', 'Calle 61 #44-72, Bucaramanga', 101),
(5876, 'Pascual', 'Gilabert', '3913791175', 'pascual.gilabert@gmail.com  ', 'Calle 57 #65-77, Medellín', 101),
(6113, 'Cándido', 'Asenjo', '3733141309', 'candido.asenjo@gmail.com  ', 'Calle 69 #25-50, Cali', 101),
(6542, 'Eugenio', 'Armas', '3122517187', 'eugenio.armas@gmail.com  ', 'Calle 37 #21-10, Cali', 101),
(6734, 'Pastora', 'Avilés', '3785787560', 'pastora.aviles@gmail.com  ', 'Calle 6 #9-33, Manizales', 101),
(7140, 'Jacinta', 'Mateo', '3079494711', 'jacinta.mateo@gmail.com  ', 'Calle 31 #42-92, Cúcuta', 101),
(7231, 'Esperanza', '', '3623457968', 'esperanza.escobar@gmail.com  ', 'Calle 80 #8-51, Medellín', 101),
(7351, 'Eva María', 'Vallejo', '3013380067', 'evamaria.vallejo@gmail.com  ', 'Calle 82 #69-20, Cúcuta', 101),
(7848, 'Josefina', 'Nieto', '3773706485', 'josefina.nieto@gmail.com  ', 'Calle 31 #79-31, Bucaramanga', 101),
(7919, 'Filomena', 'Daza', '3965259953', 'filomena.daza@gmail.com  ', 'Calle 30 #67-61, Pereira', 101),
(7937, 'Jose Luis', 'Galindo', '3120098708', 'joseluis.galindo@gmail.com  ', 'Calle 77 #14-85, Bucaramanga', 101),
(7948, 'Javier', 'Palomar', '3859609826', 'javier.palomar@gmail.com  ', 'Calle 87 #5-23, Bogotá', 101),
(8041, 'Glauco', 'Barba', '3330420597', 'glauco.barba@gmail.com  ', 'Calle 29 #5-51, Bucaramanga', 101),
(8257, 'Silvestre', 'Acevedo', '3048946553', 'silvestre.acevedo@gmail.com  ', 'Calle 66 #15-63, Bucaramanga', 101),
(8475, 'Celestina', 'Iriarte', '3413549937', 'celestina.iriarte@gmail.com  ', 'Calle 76 #22-34, Manizales', 101),
(8606, 'Cintia', 'Bustamante', '3424291116', 'cintia.bustamante@gmail.com  ', 'Calle 91 #64-12, Medellín', 101),
(8949, 'Paulina', 'González', '3254808082', 'paulina.gonzalez@gmail.com  ', 'Calle 56 #84-51, Barranquilla', 101),
(9141, 'Jose', 'Barros', '3437291685', 'jose.barros@gmail.com  ', 'Calle 50 #70-95, Bogotá', 101),
(9942, 'Pepe', 'Bravo', '3837428028', 'pepe.bravo@gmail.com  ', 'Calle 54 #61-39, Manizales', 101),
(9943, 'daniela', 'cervantes', '3209225480', 'helena1@gmail.com', 'av 5#24-30 motilon', 101),
(9945, 'Heidy', 'Adarmen', '3125678765', 'heidy@gmail.com', 'centro', 101),
(9946, 'Emely', 'cervantes', '3209225480', 'helena@gmail.com', 'dg 11b #4-6', 101),
(9947, 'JORGE', 'PEREZ', '3118906434', 'Jorge@gmail.com', 'centro', 101);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `restriccion`
--

CREATE TABLE `restriccion` (
  `id_restriccion` int(11) NOT NULL,
  `id_franja` int(11) DEFAULT NULL,
  `periodo` varchar(20) DEFAULT NULL,
  `id_profesor` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `restriccion`
--

INSERT INTO `restriccion` (`id_restriccion`, `id_franja`, `periodo`, `id_profesor`) VALUES
(1, 1, '2025-B', 1),
(2, 2, '2025-B', 1),
(3, 1, '2025-B', 10),
(4, 2, '2025-B', 10),
(5, 3, '2025-B', 10),
(6, 4, '2025-B', 10),
(7, 13, '2025-B', 10),
(8, 14, '2025-B', 10),
(9, 15, '2025-B', 10),
(10, 1, '2025-B', 2),
(11, 2, '2025-B', 2),
(12, 1, '2025-B', 3),
(13, 2, '2025-B', 3),
(14, 13, '2025-B', 3),
(15, 14, '2025-B', 3),
(16, 1, '2025-B', 4),
(17, 2, '2025-B', 4),
(18, 3, '2025-B', 4),
(19, 4, '2025-B', 4),
(20, 13, '2025-B', 4),
(21, 14, '2025-B', 4),
(22, 15, '2025-B', 4),
(23, 1, '2025-B', 5),
(24, 2, '2025-B', 5),
(25, 5, '2025-B', 5),
(26, 6, '2025-B', 5),
(27, 13, '2025-B', 5),
(28, 14, '2025-B', 5),
(29, 15, '2025-B', 5),
(30, 1, '2025-B', 6),
(31, 2, '2025-B', 6),
(32, 3, '2025-B', 6),
(33, 4, '2025-B', 6),
(34, 5, '2025-B', 6),
(35, 6, '2025-B', 6),
(36, 1, '2025-B', 7),
(37, 2, '2025-B', 7),
(38, 3, '2025-B', 7),
(39, 4, '2025-B', 7),
(40, 13, '2025-B', 7),
(41, 14, '2025-B', 7),
(42, 15, '2025-B', 7),
(43, 1, '2025-B', 8),
(44, 2, '2025-B', 8),
(45, 14, '2025-B', 9),
(46, 15, '2025-B', 9),
(47, 3, '2025-B', 1),
(48, 4, '2025-B', 1);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `curso`
--
ALTER TABLE `curso`
  ADD PRIMARY KEY (`id_curso`),
  ADD KEY `id_pensum` (`id_pensum`);

--
-- Indices de la tabla `franja`
--
ALTER TABLE `franja`
  ADD PRIMARY KEY (`id_franja`);

--
-- Indices de la tabla `horario`
--
ALTER TABLE `horario`
  ADD PRIMARY KEY (`id_horario`),
  ADD KEY `id_franja` (`id_franja`);

--
-- Indices de la tabla `horario_profesor`
--
ALTER TABLE `horario_profesor`
  ADD PRIMARY KEY (`id_Horarioprofe`),
  ADD KEY `id_profesor` (`id_profesor`),
  ADD KEY `id_curso` (`id_curso`),
  ADD KEY `id_horario` (`id_horario`);

--
-- Indices de la tabla `pensum`
--
ALTER TABLE `pensum`
  ADD PRIMARY KEY (`id_pensum`),
  ADD KEY `fk_pensum_programa` (`id_programa`),
  ADD KEY `fk_pensum_estado` (`id_estado`);

--
-- Indices de la tabla `profesor`
--
ALTER TABLE `profesor`
  ADD PRIMARY KEY (`id_profesor`),
  ADD KEY `fk_profesor_estado` (`idEstado`);

--
-- Indices de la tabla `restriccion`
--
ALTER TABLE `restriccion`
  ADD PRIMARY KEY (`id_restriccion`),
  ADD KEY `id_franja` (`id_franja`),
  ADD KEY `id_profesor` (`id_profesor`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `curso`
--
ALTER TABLE `curso`
  MODIFY `id_curso` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9915;

--
-- AUTO_INCREMENT de la tabla `franja`
--
ALTER TABLE `franja`
  MODIFY `id_franja` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT de la tabla `horario`
--
ALTER TABLE `horario`
  MODIFY `id_horario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10000;

--
-- AUTO_INCREMENT de la tabla `horario_profesor`
--
ALTER TABLE `horario_profesor`
  MODIFY `id_Horarioprofe` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13060;

--
-- AUTO_INCREMENT de la tabla `pensum`
--
ALTER TABLE `pensum`
  MODIFY `id_pensum` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=193;

--
-- AUTO_INCREMENT de la tabla `profesor`
--
ALTER TABLE `profesor`
  MODIFY `id_profesor` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9948;

--
-- AUTO_INCREMENT de la tabla `restriccion`
--
ALTER TABLE `restriccion`
  MODIFY `id_restriccion` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=49;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `curso`
--
ALTER TABLE `curso`
  ADD CONSTRAINT `curso_ibfk_1` FOREIGN KEY (`id_pensum`) REFERENCES `pensum` (`id_pensum`);

--
-- Filtros para la tabla `horario`
--
ALTER TABLE `horario`
  ADD CONSTRAINT `horario_ibfk_1` FOREIGN KEY (`id_franja`) REFERENCES `franja` (`id_franja`);

--
-- Filtros para la tabla `horario_profesor`
--
ALTER TABLE `horario_profesor`
  ADD CONSTRAINT `horario_profesor_ibfk_1` FOREIGN KEY (`id_profesor`) REFERENCES `profesor` (`id_profesor`),
  ADD CONSTRAINT `horario_profesor_ibfk_2` FOREIGN KEY (`id_curso`) REFERENCES `curso` (`id_curso`),
  ADD CONSTRAINT `horario_profesor_ibfk_3` FOREIGN KEY (`id_horario`) REFERENCES `horario` (`id_horario`);

--
-- Filtros para la tabla `pensum`
--
ALTER TABLE `pensum`
  ADD CONSTRAINT `fk_pensum_estado` FOREIGN KEY (`id_estado`) REFERENCES `estado` (`id_estado`),
  ADD CONSTRAINT `fk_pensum_programa` FOREIGN KEY (`id_programa`) REFERENCES `programa` (`id_programa`);

--
-- Filtros para la tabla `profesor`
--
ALTER TABLE `profesor`
  ADD CONSTRAINT `fk_profesor_estado` FOREIGN KEY (`idEstado`) REFERENCES `estado` (`id_estado`);

--
-- Filtros para la tabla `restriccion`
--
ALTER TABLE `restriccion`
  ADD CONSTRAINT `fk_restriccion_franja` FOREIGN KEY (`id_franja`) REFERENCES `franja` (`id_franja`),
  ADD CONSTRAINT `fk_restriccion_profesor` FOREIGN KEY (`id_profesor`) REFERENCES `profesor` (`id_profesor`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
