class PaqueteTuristico:
    def __init__(self, nombre: str, fecha_inicio: str, fecha_fin: str, cupos_disponibles: int, id_paquete: int = None):
        self.__id_paquete = id_paquete
        self.__nombre = nombre
        self.__fecha_inicio = fecha_inicio
        self.__fecha_fin = fecha_fin
        self.__cupos_disponibles = int(cupos_disponibles)
        self.__destinos = []

    @property
    def id_paquete(self) -> int:
        return self.__id_paquete

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def fecha_inicio(self) -> str:
        return self.__fecha_inicio

    @property
    def fecha_fin(self) -> str:
        return self.__fecha_fin

    @property
    def cupos_disponibles(self) -> int:
        return self.__cupos_disponibles

    @property
    def destinos(self) -> list:
        return self.__destinos

    def agregar_destino(self, destino) -> None:
        self.__destinos.append(destino)

    def calcular_costo_total(self) -> float:
        return sum(d.costo_base for d in self.__destinos)

    def descontar_cupos(self, cantidad: int) -> bool:
        if cantidad <= 0 or cantidad > self.__cupos_disponibles:
            return False
        self.__cupos_disponibles -= cantidad
        return True
    