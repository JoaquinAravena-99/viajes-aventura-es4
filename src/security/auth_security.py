import re
import bcrypt

class AuthSecurity:
    @staticmethod
    def hashear_password(password_plana: str) -> str:
        """Genera un hash seguro con salt aleatorio utilizando bcrypt."""
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password_plana.encode("utf-8"), salt)
        return hashed.decode("utf-8")

    @staticmethod
    def verificar_password(password_plana: str, password_hash: str) -> bool:
        """Verifica de forma segura una contraseña contra su hash almacenado."""
        try:
            return bcrypt.checkpw(password_plana.encode("utf-8"), password_hash.encode("utf-8"))
        except Exception:
            return False

    @staticmethod
    def validar_email(email: str) -> bool:
        patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(patron, email.strip()))

    @staticmethod
    def validar_fortaleza_password(password: str) -> tuple[bool, str]:
        """Exige mínimo 8 caracteres, una mayúscula, una minúscula y un número."""
        if len(password) < 8:
            return False, "La contraseña debe tener al menos 8 caracteres."
        if not re.search(r"[A-Z]", password):
            return False, "La contraseña debe incluir al menos una letra mayúscula."
        if not re.search(r"[a-z]", password):
            return False, "La contraseña debe incluir al menos una letra minúscula."
        if not re.search(r"\d", password):
            return False, "La contraseña debe incluir al menos un número."
        return True, "Contraseña válida."