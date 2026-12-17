import sqlite3
from src.dao.database import Database
from src.models.destino import Destino

class DestinoDAO:
    def __init__(self, db: Database):
        self.db = db

    def crear(self, destino: Destino) -> int:
        query = """
            INSERT INTO destinos (nombre, descripcion, actividades, costo_base, disponible)
            VALUES (?, ?, ?, ?, ?)
        """
        with self.db.obtener_conexion() as conn:
            cursor = conn.execute(
                query,
                (destino.nombre, destino.descripcion, destino.actividades, destino.costo_base, int(destino.disponible))
            )
            conn.commit()
            return cursor.lastrowid

    def listar_todos(self) -> list[Destino]:
        query = "SELECT * FROM destinos ORDER BY id_destino"
        with self.db.obtener_conexion() as conn:
            filas = conn.execute(query).fetchall()
            return [
                Destino(
                    id_destino=f["id_destino"],
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    actividades=f["actividades"],
                    costo_base=f["costo_base"],
                    disponible=bool(f["disponible"])
                )
                for f in filas
            ]

    def obtener_por_id(self, id_destino: int) -> Destino | None:
        query = "SELECT * FROM destinos WHERE id_destino = ?"
        with self.db.obtener_conexion() as conn:
            f = conn.execute(query, (id_destino,)).fetchone()
            if f:
                return Destino(
                    id_destino=f["id_destino"],
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    actividades=f["actividades"],
                    costo_base=f["costo_base"],
                    disponible=bool(f["disponible"])
                )
        return None

    def actualizar(self, destino: Destino) -> bool:
        query = """
            UPDATE destinos
            SET nombre = ?, descripcion = ?, actividades = ?, costo_base = ?, disponible = ?
            WHERE id_destino = ?
        """
        with self.db.obtener_conexion() as conn:
            cursor = conn.execute(
                query,
                (destino.nombre, destino.descripcion, destino.actividades,
                 destino.costo_base, int(destino.disponible), destino.id_destino)
            )
            conn.commit()
            return cursor.rowcount > 0

    def eliminar(self, id_destino: int) -> bool:
        query = "DELETE FROM destinos WHERE id_destino = ?"
        try:
            with self.db.obtener_conexion() as conn:
                cursor = conn.execute(query, (id_destino,))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            raise ValueError("No se puede eliminar el destino porque pertenece a un paquete turístico.")
