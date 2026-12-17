from src.dao.database import Database
from src.models.paquete import PaqueteTuristico
from src.models.destino import Destino

class PaqueteDAO:
    def __init__(self, db: Database):
        self.db = db

    def crear_paquete(self, paquete: PaqueteTuristico, ids_destinos: list[int]) -> int:
        if len(ids_destinos) < 2:
            raise ValueError("Un paquete turístico debe combinar al menos 2 destinos.")

        with self.db.obtener_conexion() as conn:
            cursor = conn.execute(
                """
                INSERT INTO paquetes (nombre, fecha_inicio, fecha_fin, cupos_disponibles)
                VALUES (?, ?, ?, ?)
                """,
                (paquete.nombre, paquete.fecha_inicio, paquete.fecha_fin, paquete.cupos_disponibles)
            )
            id_paquete = cursor.lastrowid

            for id_destino in ids_destinos:
                conn.execute(
                    "INSERT INTO paquete_destinos (id_paquete, id_destino) VALUES (?, ?)",
                    (id_paquete, id_destino)
                )

            conn.commit()
            return id_paquete

    def listar_paquetes(self, solo_disponibles: bool = False) -> list[PaqueteTuristico]:
        query = "SELECT * FROM paquetes"
        if solo_disponibles:
            query += " WHERE cupos_disponibles > 0"
        query += " ORDER BY id_paquete"

        paquetes = []
        with self.db.obtener_conexion() as conn:
            filas = conn.execute(query).fetchall()
            for f in filas:
                paquete = PaqueteTuristico(
                    id_paquete=f["id_paquete"],
                    nombre=f["nombre"],
                    fecha_inicio=f["fecha_inicio"],
                    fecha_fin=f["fecha_fin"],
                    cupos_disponibles=f["cupos_disponibles"]
                )
                destinos_rows = conn.execute(
                    """
                    SELECT d.* FROM destinos d
                    INNER JOIN paquete_destinos pd ON d.id_destino = pd.id_destino
                    WHERE pd.id_paquete = ?
                    """,
                    (paquete.id_paquete,)
                ).fetchall()

                for d in destinos_rows:
                    paquete.agregar_destino(
                        Destino(
                            id_destino=d["id_destino"],
                            nombre=d["nombre"],
                            descripcion=d["descripcion"],
                            actividades=d["actividades"],
                            costo_base=d["costo_base"],
                            disponible=bool(d["disponible"])
                        )
                    )
                paquetes.append(paquete)
        return paquetes

    def obtener_por_id(self, id_paquete: int) -> PaqueteTuristico | None:
        for paquete in self.listar_paquetes(solo_disponibles=False):
            if paquete.id_paquete == id_paquete:
                return paquete
        return None