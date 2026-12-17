import os
import sqlite3
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        self.db_name = os.getenv("DB_NAME", "viajes_aventura.db")

    def obtener_conexion(self) -> sqlite3.Connection:
        conexion = sqlite3.connect(self.db_name)
        conexion.row_factory = sqlite3.Row
        # Habilitar integridad referencial (claves foráneas) en SQLite
        conexion.execute("PRAGMA foreign_keys = ON;")
        return conexion

    def inicializar_tablas(self) -> None:
        with self.obtener_conexion() as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    rol TEXT NOT NULL CHECK(rol IN ('cliente', 'admin'))
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS destinos (
                    id_destino INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    descripcion TEXT NOT NULL,
                    actividades TEXT NOT NULL,
                    costo_base REAL NOT NULL CHECK(costo_base >= 0),
                    disponible INTEGER NOT NULL DEFAULT 1
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS paquetes (
                    id_paquete INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    fecha_inicio TEXT NOT NULL,
                    fecha_fin TEXT NOT NULL,
                    cupos_disponibles INTEGER NOT NULL CHECK(cupos_disponibles >= 0)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS paquete_destinos (
                    id_paquete INTEGER NOT NULL,
                    id_destino INTEGER NOT NULL,
                    PRIMARY KEY (id_paquete, id_destino),
                    FOREIGN KEY (id_paquete) REFERENCES paquetes(id_paquete) ON DELETE CASCADE,
                    FOREIGN KEY (id_destino) REFERENCES destinos(id_destino) ON DELETE RESTRICT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reservas (
                    id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL,
                    id_paquete INTEGER NOT NULL,
                    fecha_reserva TEXT DEFAULT CURRENT_TIMESTAMP,
                    cantidad_pasajeros INTEGER NOT NULL CHECK(cantidad_pasajeros > 0),
                    total_pagado REAL NOT NULL CHECK(total_pagado >= 0),
                    estado TEXT NOT NULL DEFAULT 'Confirmada',
                    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
                    FOREIGN KEY (id_paquete) REFERENCES paquetes(id_paquete) ON DELETE RESTRICT
                )
            """)

            conn.commit()
