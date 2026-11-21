CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    tipo TEXT NOT NULL DEFAULT 'ciudadano'   -- 'ciudadano' o 'admin'
);
CREATE TABLE IF NOT EXISTS estados (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);
INSERT OR IGNORE INTO estados(id, nombre) VALUES (1,'Pendiente'),(2,'En revisión'),(3,'Atendido');
CREATE TABLE IF NOT EXISTS reportes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descripcion TEXT NOT NULL,
    colonia TEXT,
    lat REAL NOT NULL,
    lng REAL NOT NULL,
    foto TEXT,
    fecha TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_estado INTEGER NOT NULL DEFAULT 1 REFERENCES estados(id),
    resultado_ia TEXT,
    id_usuario INTEGER NOT NULL REFERENCES usuarios(id)
);
