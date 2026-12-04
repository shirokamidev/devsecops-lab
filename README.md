
# DevSecOps Lab

Laboratorio de integración continua, despliegue automatizado,
análisis de seguridad y monitorización mediante Docker,
Jenkins y Python.

Proyecto académico correspondiente a la asignatura
Ciberseguridad en Desarrollo (OCY1102) de Duoc UC.

---

## Descripción del proyecto

DevSecOps Lab tiene como objetivo implementar progresivamente
prácticas de desarrollo, integración continua, automatización
de pruebas, análisis de seguridad y monitorización.

El proyecto utiliza una aplicación de ejemplo desarrollada
en Python y un pipeline declarativo de Jenkins ejecutado
en un entorno controlado mediante Docker.

## Objetivos

- Implementar un entorno de integración continua.
- Automatizar la validación del código fuente.
- Ejecutar pruebas unitarias mediante Jenkins.
- Automatizar el despliegue en un entorno de prueba.
- Aplicar buenas prácticas de control de versiones.
- Incorporar progresivamente herramientas de seguridad.
- Establecer una base para la monitorización del entorno.

## Tecnologías

| Tecnología | Propósito |
| --- | --- |
| Kali Linux | Sistema operativo del laboratorio. |
| Docker | Contenedores y aislamiento de servicios. |
| Jenkins | Automatización de pipelines CI/CD. |
| Java 21 | Entorno de ejecución de Jenkins. |
| Python 3 | Desarrollo de la aplicación. |
| unittest | Implementación de pruebas unitarias. |
| Git | Control de versiones. |
| GitHub | Repositorio remoto del proyecto. |

## Arquitectura

El entorno de integración continua utiliza GitHub como
repositorio remoto y Jenkins como herramienta de
automatización de las etapas del pipeline.

```mermaid
flowchart LR
    A[Desarrollador] --> B[Git]
    B --> C[GitHub]
    C --> D[Jenkins]
    subgraph Docker
        D --> E[Build]
        E --> F[Test]
        F --> G[Deploy]
    end
```

## Estructura del proyecto

```text
devsecops-lab/
├── .gitignore
├── Dockerfile.jenkins
├── Jenkinsfile
├── README.md
├── hola.py
└── test_hola.py
```

| Archivo | Responsabilidad |
| --- | --- |
| `.gitignore` | Exclusión de archivos temporales y sensibles. |
| `Dockerfile.jenkins` | Definición de la imagen personalizada de Jenkins. |
| `Jenkinsfile` | Configuración del pipeline declarativo. |
| `README.md` | Documentación general del proyecto. |
| `hola.py` | Código fuente de la aplicación. |
| `test_hola.py` | Pruebas unitarias de la aplicación. |

## Requisitos

- Kali Linux o una distribución Linux compatible.
- Docker.
- Git.
- Python 3.
- Jenkins con soporte para pipelines declarativos.

## Instalación y configuración

### Clonar el repositorio

```bash
git clone https://github.com/shirokamidev/devsecops-lab.git
cd devsecops-lab
```

### Construir la imagen de Jenkins

```bash
sudo docker build -f Dockerfile.jenkins -t jenkins-python:local .
```

### Crear el volumen persistente

```bash
sudo docker volume create jenkins_home
```

### Iniciar Jenkins

```bash
sudo docker run -d \
    --name jenkins \
    --restart unless-stopped \
    -p 127.0.0.1:8080:8080 \
    -v jenkins_home:/var/jenkins_home \
    jenkins-python:local
```

### Acceder a Jenkins

Abrir la siguiente dirección desde el navegador del entorno
donde se ejecuta Docker:

http://127.0.0.1:8080/

Completar la configuración inicial e instalar los plugins
requeridos para la integración con Git y la ejecución
de pipelines.

## Ejecución de la aplicación

### Ejecutar localmente

```bash
python3 hola.py
```

Resultado esperado:

```text
Hola Mundo desde DevSecOps
```

### Verificar la sintaxis

```bash
python3 -m py_compile hola.py test_hola.py
```

### Ejecutar las pruebas unitarias

```bash
python3 -m unittest discover -v
```

## Pipeline CI/CD

El pipeline se encuentra definido en el archivo `Jenkinsfile`.

### Build

Verifica la sintaxis del código fuente de la aplicación
y de los archivos de pruebas unitarias.

### Test

Ejecuta las pruebas unitarias de Python y comprueba
el comportamiento esperado de la aplicación.

### Deploy

Copia la aplicación al directorio de despliegue y ejecuta
el código dentro del espacio de trabajo de Jenkins.

El despliegue corresponde a un entorno de prueba y no
a un entorno de producción.

### Configuración SCM

| Parámetro | Valor |
| --- | --- |
| Definition | Pipeline script from SCM |
| SCM | Git |
| Repository | https://github.com/shirokamidev/devsecops-lab.git |
| Branch | main |
| Script Path | Jenkinsfile |

## Estrategia de ramas

| Rama | Propósito |
| --- | --- |
| `main` | Versiones estables y verificadas. |
| `develop` | Integración de funcionalidades. |
| `feature/pipeline-ci-cd` | Desarrollo y validación del pipeline CI/CD. |
| `feature/security-testing` | Laboratorio de pruebas automatizadas de seguridad. |
| `feature/monitoring` | Implementación y validación del entorno de monitorización. |

Las funcionalidades se desarrollan en ramas independientes
y se integran en `develop` después de su validación.

Posteriormente, los cambios verificados se incorporan
a la rama principal `main`.

## Convención de commits

El proyecto utiliza Conventional Commits para mantener
un historial organizado y facilitar la trazabilidad
de los cambios.

### Formato

```text
tipo(scope): mensaje descriptivo
```

### Tipos de commits

| Tipo | Propósito |
| --- | --- |
| `feat` | Incorporación de funcionalidades. |
| `fix` | Corrección de errores. |
| `test` | Incorporación o modificación de pruebas. |
| `docs` | Cambios en la documentación. |
| `build` | Configuración de construcción y dependencias. |
| `ci` | Configuración de integración continua. |
| `refactor` | Reorganización del código fuente. |
| `chore` | Mantenimiento general del repositorio. |

## Seguridad

- Exclusión de credenciales y archivos sensibles mediante
  `.gitignore`.
- Persistencia de la configuración de Jenkins mediante
  un volumen Docker.
- Acceso local a Jenkins mediante la interfaz de loopback.
- Separación de ramas de desarrollo e integración.
- Validación del código antes de integrar cambios.

## Estado del proyecto

El proyecto contempla tres líneas de trabajo:

- Integración continua y despliegue automatizado.
- Análisis automatizado de seguridad en un laboratorio
  independiente.
- Monitorización de aplicaciones y centralización
  de registros.

La rama `main` conserva las implementaciones estables.

El laboratorio de seguridad con vulnerabilidades
intencionales permanece en `feature/security-testing`.

## Monitorización del entorno

El laboratorio incorpora herramientas de monitorización
orientadas a la recopilación de métricas, visualización
de indicadores y centralización de registros de actividad.

La implementación se encuentra en el directorio
`monitorizacion/` y utiliza un servicio Flask independiente.

### Arquitectura de monitorización

```mermaid
flowchart TD
    A[Solicitudes HTTP] --> B[Flask]

    B -->|Logs JSON| C[Logstash]
    C --> D[Elasticsearch]
    D --> E[Kibana]

    F[Prometheus] -->|Scraping de metricas| B
    G[Grafana] -->|Consultas PromQL| F
```

### Tecnologías de monitorización

| Herramienta | Propósito |
| --- | --- |
| Flask | Servicio instrumentado de ejemplo. |
| Prometheus Client | Generación de métricas de aplicación. |
| Prometheus | Recopilación y almacenamiento de métricas. |
| Grafana | Visualización mediante dashboards. |
| Elasticsearch | Indexación y almacenamiento de registros. |
| Logstash | Recepción y procesamiento de registros JSON. |
| Kibana | Consulta y visualización de registros. |
| Docker Compose | Administración de los contenedores. |

### Estructura del directorio

```text
monitorizacion/
├── .dockerignore
├── Dockerfile
├── app.py
├── docker-compose.yml
├── docker-compose-elk.yml
├── logstash.conf
├── prometheus.yml
├── requirements.txt
└── test_app.py
```

### Preparación del entorno

```bash
cd monitorizacion
sudo docker network create red-monitorizacion
```

La red debe crearse únicamente si no existe previamente.

### Construcción de la aplicación

```bash
sudo docker build \
    -t devsecops-flask-monitoring:local .
```

### Ejecución de pruebas unitarias

```bash
sudo docker run --rm \
    devsecops-flask-monitoring:local \
    python -m unittest discover -v
```

### Iniciar el entorno de métricas

```bash
sudo docker compose \
    -p devsecops-monitoring \
    up -d --build
```

### Iniciar ELK Stack

```bash
sudo docker compose \
    -p devsecops-elk \
    -f docker-compose-elk.yml \
    up -d
```

### Servicios y accesos

| Servicio | Dirección |
| --- | --- |
| Flask | http://127.0.0.1:5000 |
| Prometheus | http://127.0.0.1:9090 |
| Grafana | http://127.0.0.1:3000 |
| Elasticsearch | http://127.0.0.1:9200 |
| Kibana | http://127.0.0.1:5601 |
| Logstash | http://logstash:5000 |

Logstash se encuentra disponible exclusivamente dentro
de la red Docker del laboratorio.

### Endpoints de la aplicación

| Endpoint | Descripción |
| --- | --- |
| `/` | Página de bienvenida. |
| `/hello` | Saludo personalizado. |
| `/health` | Comprobación de disponibilidad. |
| `/metrics` | Exposición de métricas para Prometheus. |

### Indicadores de monitorización

El dashboard de Grafana incorpora indicadores relacionados
con la disponibilidad y el comportamiento del servicio.

- Disponibilidad de Flask.
- Cantidad total de solicitudes HTTP.
- Solicitudes HTTP por segundo.
- Tiempo medio de procesamiento.

### Centralización de registros

Flask genera registros estructurados en formato JSON.

Los registros son enviados a Logstash mediante HTTP
y almacenados en el índice `flask-app-logs`
de Elasticsearch.

Kibana permite consultar los registros, aplicar filtros
por códigos HTTP y visualizar su distribución temporal.

### Administración de recursos

El entorno contempla límites de memoria por contenedor,
rotación de registros Docker y retención limitada de
métricas de Prometheus.

Los volúmenes Docker permiten conservar los datos
y la configuración de los servicios.

### Seguridad del entorno

- Acceso a los servicios mediante localhost.
- Comunicación interna mediante una red Docker.
- Ejecución de Flask con un usuario no privilegiado.
- Desactivación del modo de depuración de Flask.
- Exclusión de credenciales del repositorio.
- Limitación de la información registrada.

> Este entorno corresponde a un laboratorio académico.
> Elasticsearch utiliza una configuración local sin
> autenticación que no debe exponerse públicamente
> ni utilizarse en producción.

### Detener los servicios

```bash
sudo docker compose \
    -p devsecops-elk \
    -f docker-compose-elk.yml \
    stop

sudo docker compose \
    -p devsecops-monitoring \
    stop
```

Los contenedores y volúmenes se conservan para
su utilización posterior.

## Contexto académico

- **Institución:** Duoc UC
- **Asignatura:** Ciberseguridad en Desarrollo
- **Código:** OCY1102
- **Año:** 2026

## Autor

**Benjamín Aliste Paredes**

GitHub: [@shirokamidev](https://github.com/shirokamidev)

---

Proyecto desarrollado con fines académicos y de aprendizaje
de prácticas DevSecOps.
