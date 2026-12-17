from src.dao.usuario_dao import UsuarioDAO
from src.models.usuario import Usuario
from src.security.auth_security import AuthSecurity

class AuthService:
    def __init__(self, usuario_dao: UsuarioDAO):
        self.usuario_dao = usuario_dao

    def registrar_usuario(self, nombre: str, email: str, password: str, rol: str = "cliente") -> Usuario:
        nombre = nombre.strip()
        email = email.strip().lower()

        if len(nombre) < 2:
            raise ValueError("El nombre debe tener al menos 2 caracteres.")
        if not AuthSecurity.validar_email(email):
            raise ValueError("El formato del correo electrónico no es válido.")

        es_valida, mensaje = AuthSecurity.validar_fortaleza_password(password)
        if not es_valida:
            raise ValueError(mensaje)

        if rol not in ("cliente", "admin"):
            rol = "cliente"

        password_hash = AuthSecurity.hashear_password(password)
        nuevo_usuario = Usuario(nombre=nombre, email=email, password_hash=password_hash, rol=rol)
        id_usuario = self.usuario_dao.crear_usuario(nuevo_usuario)

        return Usuario(nombre=nombre, email=email, password_hash=password_hash, rol=rol, id_usuario=id_usuario)

    def iniciar_sesion(self, email: str, password: str) -> Usuario:
        usuario = self.usuario_dao.obtener_por_email(email.strip().lower())
        if not usuario or not AuthSecurity.verificar_password(password, usuario.password_hash):
            # Mensaje genérico para evitar enumeración de usuarios
            raise ValueError("Credenciales inválidas.")
        return usuario