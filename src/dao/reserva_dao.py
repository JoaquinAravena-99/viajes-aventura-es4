from src.dao.database import Database
from src.models.reserva import Reserva

class ReservaDAO:
    def __init__(self, db: Database):
        self.db = db

    def crear_reserva(self, reserva: Reserva) -> int:
        with self.db.obtener_conexion() as conn:
            # Descuento atómico: solo actualiza si hay cupos suficientes
            cursor_update = conn.execute(
                """
                UPDATE paquetes
                SET cupos_disponibles = cupos_disponibles - ?
                WHERE id_paquete = ? AND cupos_disponibles >= ?
                """,
                (reserva.cantidad_pasajeros, reserva.id_paquete, reserva.cantidad_pasajeros)
            )
            if cursor_update.rowcount == 0:
                raise ValueError("No hay cupos suficientes disponibles para este paquete.")

            cursor_insert = conn.execute(
                """
                INSERT INTO reservas (id_usuario, id_paquete, cantidad_pasajeros, total_pagado, estado)
                VALUES (?, ?, ?, ?, ?)
                """,
                (reserva.id_usuario, reserva.id_paquete, reserva.cantidad_pasajeros,
                 reserva.total_pagado, reserva.estado)
            )
            conn.commit()
            return cursor_insert.lastrowid

    def listar_por_usuario(self, id_usuario: int) -> list[dict]:
        query = """
            SELECT r.id_reserva, p.nombre AS paquete, r.fecha_reserva,
                   r.cantidad_pasajeros, r.total_pagado, r.estado
            FROM reservas r
            INNER JOIN paquetes p ON r.id_paquete = p.id_paquete
            WHERE r.id_usuario = ?
            ORDER BY r.fecha_reserva DESC
        """
        with self.db.obtener_conexion() as conn:
            filas = conn.execute(query, (id_usuario,)).fetchall()
            return [dict(f) for f in filas]

    def listar_todas(self) -> list[dict]:
        query = """
            SELECT r.id_reserva, u.nombre AS cliente, u.email, p.nombre AS paquete,
                   r.fecha_reserva, r.cantidad_pasajeros, r.total_pagado, r.estado
            FROM reservas r
            INNER JOIN usuarios u ON r.id_usuario = u.id_usuario
            INNER JOIN paquetes p ON r.id_paquete = p.id_paquete
            ORDER BY r.fecha_reserva DESC
        """
        with self.db.obtener_conexion() as conn:
            filas = conn.execute(query).fetchall()
            return [dict(f) for f in filas]