pipeline {
    agent any

    environment {
        APP_NAME = "python-cli-app"
        DOCKER_IMAGE = "python-cli-app-image"
    }

    stages {

        stage('Checkout') {
            steps {
                echo "📥 Cloning repository..."
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                echo "⚙️ Installing environment..."
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --no-cache-dir pytest
                '''
            }
        }

        stage('Build') {
            steps {
                echo "🏗️ Building application..."
                sh '''
                    chmod +x app.py
                    python3 -m py_compile app.py
                '''
            }
        }

        stage('Docker Build & Run') {
            steps {
                echo "🐳 Building Docker image and running container..."
                sh '''
                    docker build -t ${DOCKER_IMAGE} .
                    docker run --name cli_test_container ${DOCKER_IMAGE} add 2 3
                '''
            }
            post {
                always {
                    echo "🧹 Cleaning Docker container if exists..."
                    sh '''
                        docker rm -f cli_test_container || true
                    '''
                }
            }
        }

        stage('Smoke Test') {
            steps {
                echo "🔥 Running smoke tests..."
                sh '''
                    python3 smoke_test.py > smoke_results.txt || true
                '''
            }
        }

        stage('Archive Artifacts') {
            steps {
                echo "📦 Archiving logs & test results..."
                archiveArtifacts artifacts: 'smoke_results.txt', fingerprint: true
            }
        }
    }

    post {
        success {
            echo "✅ Pipeline succeeded."
        }
        failure {
            echo "❌ Pipeline failed."
        }
        always {
            echo "🧼 Cleanup workspace..."
            cleanWs()
        }
    }
}
