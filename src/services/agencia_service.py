from src.dao.destino_dao import DestinoDAO
from src.dao.paquete_dao import PaqueteDAO
from src.dao.reserva_dao import ReservaDAO
from src.models.destino import Destino
from src.models.paquete import PaqueteTuristico
from src.models.reserva import Reserva
from src.models.usuario import Usuario

class AgenciaService:
    def __init__(self, destino_dao: DestinoDAO, paquete_dao: PaqueteDAO, reserva_dao: ReservaDAO):
        self.destino_dao = destino_dao
        self.paquete_dao = paquete_dao
        self.reserva_dao = reserva_dao

    def _verificar_admin(self, usuario: Usuario) -> None:
        if not usuario or not usuario.es_admin():
            raise PermissionError("Acceso denegado: esta operación requiere rol de administrador.")

    # --- Destinos ---
    def crear_destino(self, usuario: Usuario, nombre: str, descripcion: str, actividades: str, costo_base: float) -> int:
        self._verificar_admin(usuario)
        if not nombre.strip() or costo_base < 0:
            raise ValueError("Nombre obligatorio y costo base debe ser mayor o igual a 0.")
        destino = Destino(nombre.strip(), descripcion.strip(), actividades.strip(), costo_base)
        return self.destino_dao.crear(destino)

    def listar_destinos(self) -> list[Destino]:
        return self.destino_dao.listar_todos()

    def modificar_destino(self, usuario: Usuario, id_destino: int, nombre: str, descripcion: str, actividades: str, costo_base: float, disponible: bool) -> bool:
        self._verificar_admin(usuario)
        actual = self.destino_dao.obtener_por_id(id_destino)
        if not actual:
            raise ValueError("Destino no encontrado.")
        if costo_base < 0:
            raise ValueError("El costo base no puede ser negativo.")
        destino_mod = Destino(nombre.strip(), descripcion.strip(), actividades.strip(), costo_base, disponible, id_destino)
        return self.destino_dao.actualizar(destino_mod)

    def eliminar_destino(self, usuario: Usuario, id_destino: int) -> bool:
        self._verificar_admin(usuario)
        return self.destino_dao.eliminar(id_destino)

    # --- Paquetes ---
    def crear_paquete(self, usuario: Usuario, nombre: str, fecha_inicio: str, fecha_fin: str, cupos: int, ids_destinos: list[int]) -> int:
        self._verificar_admin(usuario)
        if not nombre.strip() or cupos < 1:
            raise ValueError("Nombre obligatorio y cupos debe ser al menos 1.")
        if len(set(ids_destinos)) < 2:
            raise ValueError("Debe seleccionar al menos 2 destinos distintos.")
        for id_d in ids_destinos:
            if not self.destino_dao.obtener_por_id(id_d):
                raise ValueError(f"El destino con ID {id_d} no existe.")

        paquete = PaqueteTuristico(nombre.strip(), fecha_inicio.strip(), fecha_fin.strip(), cupos)
        return self.paquete_dao.crear_paquete(paquete, list(set(ids_destinos)))

    def listar_paquetes(self, solo_disponibles: bool = False) -> list[PaqueteTuristico]:
        return self.paquete_dao.listar_paquetes(solo_disponibles)

    # --- Reservas ---
    def realizar_reserva(self, usuario: Usuario, id_paquete: int, cantidad_pasajeros: int) -> dict:
        if cantidad_pasajeros <= 0:
            raise ValueError("La cantidad de pasajeros debe ser mayor a 0.")
        paquete = self.paquete_dao.obtener_por_id(id_paquete)
        if not paquete:
            raise ValueError("Paquete turístico no encontrado.")
        if cantidad_pasajeros > paquete.cupos_disponibles:
            raise ValueError(f"Solo quedan {paquete.cupos_disponibles} cupos disponibles.")

        total_pagar = paquete.calcular_costo_total() * cantidad_pasajeros
        reserva = Reserva(
            id_usuario=usuario.id_usuario,
            id_paquete=id_paquete,
            cantidad_pasajeros=cantidad_pasajeros,
            total_pagado=total_pagar
        )
        id_reserva = self.reserva_dao.crear_reserva(reserva)
        return {
            "id_reserva": id_reserva,
            "paquete": paquete.nombre,
            "pasajeros": cantidad_pasajeros,
            "total": total_pagar
        }

    def historial_cliente(self, usuario: Usuario) -> list[dict]:
        return self.reserva_dao.listar_por_usuario(usuario.id_usuario)

    def historial_general(self, usuario: Usuario) -> list[dict]:
        self._verificar_admin(usuario)
        return self.reserva_dao.listar_todas()