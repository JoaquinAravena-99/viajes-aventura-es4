# Viajes Aventura — Sistema de Gestión Turística

**Asignatura:** Programación Orientada a Objeto Seguro (TI3021) — INACAP - Sede San Pedro de la Paz
**Evaluación:** Evaluación Sumativa 4 (ES4 - Unidad Integradora)  
**Docente:** Nilson Guerra Cabeza
---

## Descripción del Proyecto
Solución de software desarrollada en **Python** bajo el paradigma de Programación Orientada a Objetos (POO) para la agencia **Viajes Aventura**. El sistema digitaliza y asegura la operación integral del negocio, resolviendo el control de destinos turísticos, la creación y cálculo automatizado de paquetes, la persistencia de reservas en base de datos y la protección de credenciales y datos sensibles.

---

## Equipo de Trabajo y Roles (Metodología Ágil)

| Integrante | Rol en el Equipo | Responsabilidades Principales |
| :--- | :--- | :--- |
| **Joaquín Aravena** | **Líder de Proyecto / Full Stack & Seguridad** | Coordinación general, modelado UML/BPMN, diseño de base de datos SQLite, capa DAO/CRUD, implementación de hashing (`bcrypt`), control de acceso por roles (RBAC), sanitización de entradas y pruebas. |

---

## Arquitectura y Estructura del Repositorio

```text
viajes-aventura-es4/
├── docs/
│   ├── Informe_Tecnico_ES4.pdf
│   ├── diagramas/
│   │   ├── bpmn_reservas.png
│   │   ├── uml_casos_uso.png
│   │   └── uml_clases.png
│   └── sprint_backlog.md
├── src/
│   ├── models/          # Clases POO (Usuario, Destino, Paquete, Reserva)
│   ├── dao/             # Conexión a BD y consultas parametrizadas
│   ├── services/        # Lógica de negocio y validaciones
│   ├── security/        # Hashing de contraseñas y control de roles
│   └── main.py          # Interfaz / punto de entrada
├── .env.example         # Plantilla de variables de entorno (NUNCA subir .env real)
├── .gitignore           # Exclusión de credenciales, BD local (__pycache__, *.db, .env)
├── requirements.txt     # Librerías oficiales desde PyPI
└── README.md            # Documentación técnica del repositorio

