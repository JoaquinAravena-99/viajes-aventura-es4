class Destino:
    def __init__(self, nombre: str, descripcion: str, actividades: str, costo_base: float, disponible: bool = True, id_destino: int = None):
        self.__id_destino = id_destino
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__actividades = actividades
        self.__costo_base = float(costo_base)
        self.__disponible = disponible

    @property
    def id_destino(self) -> int:
        return self.__id_destino

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @property
    def actividades(self) -> str:
        return self.__actividades

    @property
    def costo_base(self) -> float:
        return self.__costo_base

    @property
    def disponible(self) -> bool:
        return self.__disponible

    def actualizar_costo(self, nuevo_costo: float) -> None:
        if nuevo_costo < 0:
            raise ValueError("El costo base no puede ser negativo.")
        self.__costo_base = float(nuevo_costo)
