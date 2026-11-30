-- Base de datos academico1 (Practica 2 + tabla usuarios de la Practica 3)
CREATE DATABASE IF NOT EXISTS academico1 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE academico1;

DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS estudiantes;
DROP TABLE IF EXISTS carreras;

CREATE TABLE carreras (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE estudiantes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  correo VARCHAR(150) NOT NULL UNIQUE,
  carrera_id INT NOT NULL,
  FOREIGN KEY (carrera_id) REFERENCES carreras(id)
) ENGINE=InnoDB;

CREATE TABLE usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  rol ENUM('admin','editor') NOT NULL
) ENGINE=InnoDB;

INSERT INTO carreras (nombre) VALUES ('Informática'), ('Estadística'), ('Matemática');

INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES
('Ana', 'Mamani', 'ana.mamani@umsa.bo', 1),
('Luis', 'Quispe', 'luis.quispe@umsa.bo', 1),
('Carla', 'Flores', 'carla.flores@umsa.bo', 2);

-- Contraseñas cifradas con generate_password_hash (admin123 / editor123)
INSERT INTO usuarios (username, password_hash, rol) VALUES
('admin', 'scrypt:32768:8:1$EeSe5isMrj07iyKZ$39e16a891ae32eb190b1bbec0e482285d45b099413afcb51817c9df7c48dedfeec869ab9113eecb2d383ec14af5d7177aa3653ce034c894a87dbcf1037ed2ce5', 'admin'),
('editor', 'scrypt:32768:8:1$BzLvbOeUuahMiqmE$5f71d985b68ad54899debed64787ce3177b4a0f1dc5c9dc9d0123f73def18759e049992ca83c08ce348ce5277d3786bcbfde2a471dc8949bbc7a65fda3a66612', 'editor');
