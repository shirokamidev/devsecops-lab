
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

El laboratorio contempla las siguientes líneas de trabajo:

- Integración continua y despliegue automatizado.
- Pruebas automatizadas de seguridad.
- Análisis de código y dependencias.
- Monitorización del entorno.

Las herramientas y funcionalidades adicionales serán
incorporadas progresivamente durante el desarrollo.

## Automatización de pruebas de seguridad

El laboratorio incorpora análisis estático del código fuente,
análisis de dependencias y pruebas dinámicas de seguridad
mediante un pipeline declarativo de Jenkins.

### Aplicación web de prueba

La aplicación Flask contiene una vulnerabilidad XSS reflejada
intencionalmente incorporada para fines académicos.

> **Advertencia:** esta aplicación está destinada exclusivamente
> a entornos de laboratorio controlados. No debe desplegarse
> como servicio público ni utilizarse en producción.

### Herramientas de seguridad

| Herramienta | Tipo | Propósito |
| --- | --- | --- |
| SonarQube | SAST | Análisis estático del código fuente. |
| OWASP Dependency-Check | SCA | Identificación de vulnerabilidades en dependencias. |
| OWASP ZAP | DAST | Análisis dinámico de la aplicación web. |

### Arquitectura de seguridad

```mermaid
flowchart TD
    A[GitHub] --> B[Jenkins]

    B --> C[Build]
    C --> D[Test]
    D --> E[Analyze]
    E --> F[Security Test]
    F --> G[Deploy]

    E --> H[SonarQube]
    F --> I[Dependency-Check]
    F --> J[OWASP ZAP]
    J --> K[Flask]

    I --> L[Reportes de seguridad]
    J --> L
```

### Instalación de dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
```

### Ejecución local de Flask

```bash
python app.py
```

La aplicación utiliza la siguiente dirección local:

http://127.0.0.1:5000/hello?name=TEST

### Pruebas unitarias

```bash
python -m unittest discover -v
```

### Pipeline DevSecOps

| Etapa | Responsabilidad |
| --- | --- |
| Build | Instalación de dependencias y verificación de sintaxis. |
| Test | Ejecución automatizada de pruebas unitarias. |
| Analyze | Análisis estático mediante SonarQube. |
| Security Test | Análisis de dependencias y seguridad dinámica. |
| Deploy | Validación del despliegue de prueba. |

### Servicios del laboratorio

| Servicio | Dirección |
| --- | --- |
| Jenkins | http://127.0.0.1:8080 |
| SonarQube | http://127.0.0.1:9000 |
| OWASP ZAP | http://zap:8090 (red Docker interna) |
| Flask | http://127.0.0.1:5000 (prueba local) |

### Credenciales

Las credenciales necesarias para el pipeline se administran
mediante Jenkins Credentials.

- `sonarqube-token`
- `nvd-api-key`
- `zap-api-key`

Los valores de estas credenciales no forman parte del repositorio.

### Reportes de seguridad

Los reportes generados durante la ejecución del pipeline
se almacenan como artefactos de Jenkins.

```text
reportes-seguridad/
├── dependency-check-report.html
├── dependency-check-report.xml
├── flask.log
├── zap-report.html
└── zap-report.json
```

### Rama de pruebas de seguridad

La rama `feature/security-testing` contiene la implementación
del laboratorio de análisis automatizado de seguridad.

La aplicación vulnerable se mantiene separada de las versiones
estables hasta que se apliquen las mejoras de seguridad.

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
