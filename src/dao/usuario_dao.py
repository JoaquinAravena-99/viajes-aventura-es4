import sqlite3
from src.dao.database import Database
from src.models.usuario import Usuario

class UsuarioDAO:
    def __init__(self, db: Database):
        self.db = db

    def crear_usuario(self, usuario: Usuario) -> int:
        query = """
            INSERT INTO usuarios (nombre, email, password_hash, rol)
            VALUES (?, ?, ?, ?)
        """
        try:
            with self.db.obtener_conexion() as conn:
                cursor = conn.execute(
                    query,
                    (usuario.nombre, usuario.email.lower().strip(), usuario.password_hash, usuario.rol)
                )
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("El correo electrónico ya se encuentra registrado.")

    def obtener_por_email(self, email: str) -> Usuario | None:
        query = "SELECT * FROM usuarios WHERE email = ?"
        with self.db.obtener_conexion() as conn:
            fila = conn.execute(query, (email.lower().strip(),)).fetchone()
            if fila:
                return Usuario(
                    id_usuario=fila["id_usuario"],
                    nombre=fila["nombre"],
                    email=fila["email"],
                    password_hash=fila["password_hash"],
                    rol=fila["rol"]
                )
        return None