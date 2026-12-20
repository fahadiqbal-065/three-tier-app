pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Build and Deploy') {
            steps {
                dir('three-tier-app') {
                    sh 'docker compose up -d --build'
                    sh 'docker compose ps'
                }
            }
        }
        stage('Wait for App') {
            steps {
                sh 'for i in $(seq 1 30); do curl -sf http://localhost/api/health && exit 0; sleep 2; done; exit 1'
            }
        }
        stage('Selenium Tests') {
            steps {
                dir('three-tier-app') {
                    sh '''
                        python3 -m venv venv
                        . venv/bin/activate
                        pip install -q -r tests/requirements.txt
                        pytest tests -v -s
                    '''
                }
            }
        }
    }

    post {
        success { echo 'Deployment and Selenium tests passed!' }
        failure { echo 'Pipeline failed.' }
    }
}
