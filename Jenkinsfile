
pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        timestamps()
    }

    stages {
        stage('Build') {
            steps {
                echo 'ETAPA 1: BUILD'

                sh '''
                    python3 -m venv .venv

                    .venv/bin/python -m pip install \
                        -r requirements-lock.txt

                    .venv/bin/python -m py_compile \
                        hola.py \
                        test_hola.py \
                        app.py \
                        test_app.py \
                        scripts/zap_scan.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'ETAPA 2: TEST'

                sh '''
                    .venv/bin/python \
                        -m unittest discover -v
                '''
            }
        }

        stage('Analyze') {
            steps {
                echo 'ETAPA 3: ANALISIS ESTATICO'

                script {
                    def scannerHome = tool 'SonarScanner-DSO'

                    withSonarQubeEnv('SonarQube-DSO') {
                        sh """
                            "${scannerHome}/bin/sonar-scanner"
                        """
                    }
                }
            }
        }

        stage('Security Test') {
            steps {
                echo 'ETAPA 4: PRUEBAS DE SEGURIDAD'

                sh '''
                    mkdir -p reportes-seguridad
                    mkdir -p despliegue
                    mkdir -p /var/jenkins_home/dependency-check-data
                '''

                echo 'Analisis de dependencias'

                dependencyCheck(
                    odcInstallation: 'DependencyCheck-DSO',
                    nvdCredentialsId: 'nvd-api-key',
                    additionalArguments: '''
                        --project "DevSecOps Lab"
                        --scan requirements.txt
                        --scan requirements-lock.txt
                        --scan .venv/lib
                        --enableExperimental
                        --format HTML
                        --format XML
                        --out reportes-seguridad
                        --data /var/jenkins_home/dependency-check-data
                    '''
                )

                dependencyCheckPublisher(
                    pattern: 'reportes-seguridad/dependency-check-report.xml'
                )

                echo 'Analisis dinamico de seguridad'

                withCredentials([
                    string(
                        credentialsId: 'zap-api-key',
                        variable: 'ZAP_API_KEY'
                    )
                ]) {
                    sh '''
                        set -eu
                        set +x

                        cp app.py despliegue/app.py

                        .venv/bin/python -m flask \
                            --app despliegue/app.py run \
                            --host=0.0.0.0 \
                            --port=5000 \
                            > reportes-seguridad/flask.log 2>&1 &

                        FLASK_PID=$!

                        trap 'kill "$FLASK_PID" 2>/dev/null || true' EXIT

                        .venv/bin/python - <<'PY'
import time
import urllib.request

url = "http://127.0.0.1:5000/hello?name=TEST"

for intento in range(30):
    try:
        with urllib.request.urlopen(url, timeout=2) as respuesta:
            print(respuesta.read().decode())
            break
    except Exception:
        time.sleep(2)
else:
    raise RuntimeError("Flask no pudo iniciar")
PY

                        .venv/bin/python scripts/zap_scan.py
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                echo 'ETAPA 5: DEPLOY'

                sh '''
                    cp requirements-lock.txt despliegue/

                    .venv/bin/python -c "
from despliegue.app import app

respuesta = app.test_client().get('/hello?name=TEST')

assert respuesta.status_code == 200

print(respuesta.get_data(as_text=True))
"

                    echo 'DESPLIEGUE DE PRUEBA VALIDADO'
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts(
                artifacts: 'reportes-seguridad/**/*, despliegue/*.py, despliegue/requirements-lock.txt',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'PIPELINE COMPLETADO CORRECTAMENTE'
        }

        unstable {
            echo 'PIPELINE COMPLETADO CON ADVERTENCIAS'
        }

        failure {
            echo 'ERROR EN LA EJECUCION DEL PIPELINE'
        }
    }
}
