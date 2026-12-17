class Reserva:
    def __init__(self, id_usuario: int, id_paquete: int, cantidad_pasajeros: int, total_pagado: float,
                 fecha_reserva: str = None, estado: str = "Confirmada", id_reserva: int = None):
        self.__id_reserva = id_reserva
        self.__id_usuario = id_usuario
        self.__id_paquete = id_paquete
        self.__fecha_reserva = fecha_reserva
        self.__cantidad_pasajeros = int(cantidad_pasajeros)
        self.__total_pagado = float(total_pagado)
        self.__estado = estado

    @property
    def id_reserva(self) -> int:
        return self.__id_reserva

    @property
    def id_usuario(self) -> int:
        return self.__id_usuario

    @property
    def id_paquete(self) -> int:
        return self.__id_paquete

    @property
    def fecha_reserva(self) -> str:
        return self.__fecha_reserva

    @property
    def cantidad_pasajeros(self) -> int:
        return self.__cantidad_pasajeros

    @property
    def total_pagado(self) -> float:
        return self.__total_pagado

    @property
    def estado(self) -> str:
        return self.__estado