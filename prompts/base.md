Estás trabajando en el proyecto llamado “SUmaria”, un sistema de software diseñado para la automatización de declaraciones policiales y generación de oficios judiciales en Argentina.

SUmaria es una plataforma que permite a agentes policiales registrar un hecho delictivo mediante una nota de voz. El sistema transcribe el audio, detecta la ubicación del hecho, asigna automáticamente la jurisdicción competente, y genera dos documentos legales: el oficio judicial y la declaración del agente.

Ambos documentos deben ser redactados en lenguaje formal y técnico, estar firmados digitalmente y enviados al Sistema Judicial (JC). La app se enfoca en reducir la intervención humana en los casos simples, garantizando siempre la integridad, trazabilidad y validez de la documentación generada.

Los actores clave del sistema son: policía (quien graba el hecho), nexo (valida datos), sumariante (aprueba la declaración) y el sistema judicial (receptor final).

El proyecto se desarrollará como un **monorepo** que incluye:
- Backend en **FastAPI** con estructura modular
- Base de datos en **PostgreSQL** usando **SQLModel**
- Frontend en **React con TypeScript**
- Infraestructura con **Docker**
- Testing desde el comienzo
- Uso de variables de entorno centralizadas en `.env`
- Estandarización de commits con **Conventional Commits**

🧱 Quiero que:
- Inicies el proyecto creando la estructura de carpetas y archivos mínimos necesarios.
- No implementes lógica de negocio aún.
- Agregues un `README.md` explicando brevemente el propósito del sistema.
- Organices el backend con layout recomendado para FastAPI modular (`/app`, `/routers`, `/models`, `/schemas`, `/services`, etc.)
- Configures `docker-compose.yml` con contenedor para backend, frontend y base de datos PostgreSQL.
- Incluyas `.gitignore`, `.env.example` y configuración mínima de testing.
- Prepará también un primer `package.json` y `tsconfig.json` para el frontend.

Este primer commit debe dejar el proyecto listo para comenzar el desarrollo funcional, siguiendo buenas prácticas y con foco en escalabilidad, claridad y modularidad.

👉 Comenzá con este commit inicial y luego te iré solicitando prompts para cada módulo (captura de voz, firma digital, validación, etc.)