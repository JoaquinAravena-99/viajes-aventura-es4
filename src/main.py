import getpass
import sys
import os

# Permitir imports desde la raíz del proyecto al ejecutar `python src/main.py`
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.dao.database import Database
from src.dao.usuario_dao import UsuarioDAO
from src.dao.destino_dao import DestinoDAO
from src.dao.paquete_dao import PaqueteDAO
from src.dao.reserva_dao import ReservaDAO
from src.services.auth_service import AuthService
from src.services.agencia_service import AgenciaService


def semilla_datos_iniciales(auth_service: AuthService, usuario_dao: UsuarioDAO):
    """Crea un usuario administrador por defecto si no existe."""
    if not usuario_dao.obtener_por_email("admin@viajesaventura.cl"):
        auth_service.registrar_usuario(
            nombre="Administrador",
            email="admin@viajesaventura.cl",
            password="Admin1234",
            rol="admin"
        )


def mostrar_destinos(agencia: AgenciaService):
    destinos = agencia.listar_destinos()
    if not destinos:
        print("No hay destinos registrados.")
        return
    print("\n--- DESTINOS ---")
    for d in destinos:
        estado = "Disponible" if d.disponible else "No disponible"
        print(f"[{d.id_destino}] {d.nombre} | ${d.costo_base:,.0f} | {estado} | {d.actividades}")


def mostrar_paquetes(agencia: AgenciaService, solo_disponibles: bool = False):
    paquetes = agencia.listar_paquetes(solo_disponibles=solo_disponibles)
    if not paquetes:
        print("No hay paquetes disponibles.")
        return
    print("\n--- PAQUETES TURÍSTICOS ---")
    for p in paquetes:
        nombres_dest = ", ".join(d.nombre for d in p.destinos)
        print(
            f"[{p.id_paquete}] {p.nombre} | {p.fecha_inicio} al {p.fecha_fin} | "
            f"Cupos: {p.cupos_disponibles} | Precio/persona: ${p.calcular_costo_total():,.0f}\n"
            f"    Destinos incluidos: {nombres_dest}"
        )


def menu_admin(usuario, agencia: AgenciaService):
    while True:
        print(f"\n=== PANEL ADMINISTRADOR ({usuario.nombre}) ===")
        print("1. Listar destinos")
        print("2. Registrar nuevo destino")
        print("3. Modificar destino")
        print("4. Eliminar destino")
        print("5. Crear paquete turístico (2+ destinos)")
        print("6. Listar paquetes turísticos")
        print("7. Ver reporte general de reservas")
        print("0. Cerrar sesión")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                mostrar_destinos(agencia)
            elif opcion == "2":
                nombre = input("Nombre del destino: ")
                desc = input("Descripción: ")
                act = input("Actividades: ")
                costo = float(input("Costo base: "))
                id_d = agencia.crear_destino(usuario, nombre, desc, act, costo)
                print(f"Destino creado con ID {id_d}.")
            elif opcion == "3":
                mostrar_destinos(agencia)
                id_d = int(input("ID del destino a modificar: "))
                nombre = input("Nuevo nombre: ")
                desc = input("Nueva descripción: ")
                act = input("Nuevas actividades: ")
                costo = float(input("Nuevo costo base: "))
                disp = input("¿Disponible? (s/n): ").strip().lower() == "s"
                agencia.modificar_destino(usuario, id_d, nombre, desc, act, costo, disp)
                print("Destino actualizado correctamente.")
            elif opcion == "4":
                mostrar_destinos(agencia)
                id_d = int(input("ID del destino a eliminar: "))
                if agencia.eliminar_destino(usuario, id_d):
                    print("Destino eliminado.")
                else:
                    print("No se encontró el destino.")
            elif opcion == "5":
                mostrar_destinos(agencia)
                nombre = input("Nombre del paquete: ")
                f_ini = input("Fecha inicio (YYYY-MM-DD): ")
                f_fin = input("Fecha término (YYYY-MM-DD): ")
                cupos = int(input("Cupos disponibles: "))
                ids_str = input("IDs de destinos separados por coma (ej. 1,2): ")
                ids = [int(x.strip()) for x in ids_str.split(",") if x.strip()]
                id_p = agencia.crear_paquete(usuario, nombre, f_ini, f_fin, cupos, ids)
                print(f"Paquete creado con ID {id_p}.")
            elif opcion == "6":
                mostrar_paquetes(agencia)
            elif opcion == "7":
                reservas = agencia.historial_general(usuario)
                if not reservas:
                    print("No hay reservas registradas.")
                for r in reservas:
                    print(
                        f"Reserva #{r['id_reserva']} | Cliente: {r['cliente']} ({r['email']}) | "
                        f"Paquete: {r['paquete']} | Pasajeros: {r['cantidad_pasajeros']} | "
                        f"Total: ${r['total_pagado']:,.0f} | Estado: {r['estado']}"
                    )
            elif opcion == "0":
                break
            else:
                print("Opción inválida.")
        except (ValueError, PermissionError) as e:
            print(f"[Aviso] {e}")
        except Exception:
            print("[Error] No se pudo completar la operación. Verifique los datos ingresados.")


def menu_cliente(usuario, agencia: AgenciaService):
    while True:
        print(f"\n=== PANEL CLIENTE ({usuario.nombre}) ===")
        print("1. Ver destinos disponibles")
        print("2. Ver paquetes turísticos disponibles")
        print("3. Realizar reserva")
        print("4. Ver mi historial de reservas")
        print("0. Cerrar sesión")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                mostrar_destinos(agencia)
            elif opcion == "2":
                mostrar_paquetes(agencia, solo_disponibles=True)
            elif opcion == "3":
                mostrar_paquetes(agencia, solo_disponibles=True)
                id_p = int(input("ID del paquete a reservar: "))
                pasajeros = int(input("Cantidad de pasajeros: "))
                res = agencia.realizar_reserva(usuario, id_p, pasajeros)
                print(
                    f"\n¡Reserva confirmada! #{res['id_reserva']} | "
                    f"Paquete: {res['paquete']} | Pasajeros: {res['pasajeros']} | "
                    f"Total: ${res['total']:,.0f}"
                )
            elif opcion == "4":
                reservas = agencia.historial_cliente(usuario)
                if not reservas:
                    print("Aún no tienes reservas registradas.")
                for r in reservas:
                    print(
                        f"Reserva #{r['id_reserva']} | Paquete: {r['paquete']} | "
                        f"Fecha: {r['fecha_reserva']} | Pasajeros: {r['cantidad_pasajeros']} | "
                        f"Total: ${r['total_pagado']:,.0f} | Estado: {r['estado']}"
                    )
            elif opcion == "0":
                break
            else:
                print("Opción inválida.")
        except (ValueError, PermissionError) as e:
            print(f"[Aviso] {e}")
        except Exception:
            print("[Error] No se pudo completar la operación. Verifique los datos ingresados.")


def main():
    db = Database()
    db.inicializar_tablas()

    usuario_dao = UsuarioDAO(db)
    auth_service = AuthService(usuario_dao)
    agencia_service = AgenciaService(DestinoDAO(db), PaqueteDAO(db), ReservaDAO(db))

    semilla_datos_iniciales(auth_service, usuario_dao)

    while True:
        print("\n=======================================")
        print("   VIAJES AVENTURA — SISTEMA SEGURO")
        print("=======================================")
        print("1. Iniciar sesión")
        print("2. Registrarse como cliente")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                email = input("Correo electrónico: ")
                password = getpass.getpass("Contraseña: ")
                usuario = auth_service.iniciar_sesion(email, password)
                if usuario.es_admin():
                    menu_admin(usuario, agencia_service)
                else:
                    menu_cliente(usuario, agencia_service)
            elif opcion == "2":
                nombre = input("Nombre completo: ")
                email = input("Correo electrónico: ")
                password = getpass.getpass("Contraseña (mín. 8 car., mayús, minús, número): ")
                auth_service.registrar_usuario(nombre, email, password, rol="cliente")
                print("Registro exitoso. Ya puedes iniciar sesión.")
            elif opcion == "0":
                print("¡Hasta pronto!")
                break
            else:
                print("Opción inválida.")
        except ValueError as e:
            print(f"[Aviso] {e}")
        except Exception:
            print("[Error] Ocurrió un problema inesperado.")


if __name__ == "__main__":
    main()