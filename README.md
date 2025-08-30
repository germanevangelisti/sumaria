# SUmaria 📝

SUmaria es un sistema de software diseñado para la automatización de declaraciones policiales y generación de oficios judiciales en Argentina. La plataforma simplifica y agiliza el proceso de registro y documentación de hechos delictivos.

## 🎯 Propósito

El sistema permite a los agentes policiales registrar hechos delictivos mediante notas de voz, automatizando:
- Transcripción de audio a texto
- Detección de ubicación del hecho
- Asignación automática de jurisdicción
- Generación de documentación legal (oficios judiciales y declaraciones)
- Firma digital de documentos
- Integración con el Sistema Judicial

## 🏗️ Arquitectura

El proyecto está estructurado como un monorepo que incluye:

- **Backend**: FastAPI con estructura modular
- **Frontend**: React + TypeScript
- **Base de datos**: PostgreSQL con SQLModel
- **Infraestructura**: Docker
- **Testing**: Cobertura completa desde el inicio

## 👥 Actores del Sistema

- **Policía**: Registra el hecho mediante nota de voz
- **Nexo**: Valida los datos ingresados
- **Sumariante**: Aprueba la declaración final
- **Sistema Judicial**: Receptor final de la documentación

## 🚀 Inicio Rápido

```bash
# Clonar el repositorio
git clone [url-del-repo]

# Instalar dependencias
make install

# Configurar variables de entorno
cp .env.example .env

# Iniciar servicios con Docker
docker-compose up
```

## 📜 Licencia

[Tipo de Licencia]

## 🤝 Contribución

[Instrucciones para contribuir]
