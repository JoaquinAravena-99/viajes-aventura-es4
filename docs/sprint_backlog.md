# Planificación Ágil — Proyecto "Viajes Aventura" (ES4)
## 1. Roles del Equipo Scrum
* **Líder de Proyecto / Scrum Master:** [Nombre Integrante 1] — Gestión de tablero, seguimiento de avances, revisión de PRs y coordinación con docente.
* **Desarrollador Backend & Base de Datos:** [Nombre Integrante 2] — Implementación de modelos POO, esquema SQLite y capa DAO.
* **Especialista en Seguridad & QA:** [Nombre Integrante 3] — Implementación de hashing (`bcrypt`), control de roles (RBAC), validación de entradas y pruebas.
---
## 2. Product Backlog Priorizado
| ID | Historia de Usuario (HU) | Requerimiento Asociado | Prioridad | Estimación (Story Points) |
| :--- | :--- | :--- | :--- | :--- |
| **HU-01** | Como usuario, quiero registrarme e iniciar sesión de forma segura para acceder al sistema según mi rol. | RF-01, RF-02, RNF-01, RNF-04 | Alta | 5 |
| **HU-02** | Como administrador, quiero crear, listar, editar y eliminar destinos turísticos para mantener el catálogo actualizado. | RF-03, RF-04, RF-05, RF-06 | Alta | 5 |
| **HU-03** | Como administrador, quiero armar paquetes combinando destinos con cálculo automático de costos y control de cupos. | RF-07, RF-08, RF-09 | Alta | 8 |
| **HU-04** | Como cliente autenticado, quiero reservar paquetes disponibles y consultar mi historial de reservas en base de datos. | RF-10, RF-11, RF-12, RNF-05 | Alta | 8 |
| **HU-05** | Como equipo técnico, debemos asegurar todas las entradas y consultas SQL para proteger datos sensibles. | RNF-02, RNF-03, RNF-06 | Alta | 5 |
---
## 3. Planificación de Sprints (4 Semanas: Semanas 15 a 18)
### Sprint 1 (Semanas 15–16): Análisis, Modelado, Arquitectura y Seguridad Base
* **Objetivo:** Definir requerimientos, modelos UML/BPMN, base de datos relacional y módulo de autenticación segura.
* **Entregables:** Documento de requerimientos, diagramas en `docs/diagramas/`, conexión a SQLite y módulo `security/` operativo.
* **Tareas (Sprint Backlog):**
  * [x] Levantamiento de RF y RNF (`HU-01`, `HU-05`).
  * [x] Diseño de Diagrama de Clases, Casos de Uso y Flujo BPMN.
  * [ ] Creación de tablas SQLite con integridad referencial (`usuarios`, `destinos`, `paquetes`, `paquete_destinos`, `reservas`).
  * [ ] Implementación de registro y login con `bcrypt` y validación de roles.
### Sprint 2 (Semanas 17–18): Lógica de Negocio (CRUDs), Pruebas y Documentación Final
* **Objetivo:** Completar gestión de destinos, paquetes y reservas con persistencia transaccional y finalizar el Informe Técnico.
* **Entregables:** Sistema completo en `src/`, pruebas de validación de seguridad e Informe Técnico PDF.
* **Tareas (Sprint Backlog):**
  * [ ] Implementar CRUD completo de Destinos (`HU-02`).
  * [ ] Implementar creación de Paquetes y cálculo automático de costos (`HU-03`).
  * [ ] Implementar flujo de Reservas con descuento atómico de cupos e historial (`HU-04`).
  * [ ] Auditoría de seguridad (inyección SQL, manejo de excepciones) y redacción de Informe Técnico.