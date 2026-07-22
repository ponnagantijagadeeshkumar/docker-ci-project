pipeline {

    agent any

    environment {
        IMAGE_NAME     = "flask-ci-app"
        CONTAINER_NAME = "flask-app"
        PORT           = "5000"
    }

    stages {

        stage('Verify Docker') {
            steps {
                echo "Verifying Docker installation..."
                bat 'docker --version'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                bat "docker build -t %IMAGE_NAME%:%BUILD_NUMBER% ."
            }
        }

        stage('List Docker Images') {
            steps {
                echo "Listing available Docker images..."
                bat 'docker images'
            }
        }

        stage('Stop Old Container') {
            steps {
                echo "Stopping old container (if running)..."
                bat "docker stop %CONTAINER_NAME% || exit /b 0"
            }
        }

        stage('Remove Old Container') {
            steps {
                echo "Removing old container (if exists)..."
                bat "docker rm %CONTAINER_NAME% || exit /b 0"
            }
        }

        stage('Run New Container') {
            steps {
                echo "Starting new container..."
                bat "docker run -d -p %PORT%:5000 --name %CONTAINER_NAME% %IMAGE_NAME%:%BUILD_NUMBER%"
            }
        }

        stage('Health Check') {
            steps {
                echo "Waiting for application to start..."

                // Wait approximately 5 seconds
                bat 'ping 127.0.0.1 -n 6 > nul'

                echo "Checking application health..."

                bat 'curl -f http://localhost:5000'
            }
        }

        stage('Verify Running Container') {
            steps {
                echo "Verifying running containers..."
                bat 'docker ps'
            }
        }

        stage('Container Logs') {
            steps {
                echo "Displaying container logs..."
                bat "docker logs %CONTAINER_NAME%"
            }
        }

        stage('Cleanup') {
            steps {
                echo "Removing unused Docker images..."
                bat 'docker image prune -f'
            }
        }
    }

    post {

        success {
            echo "====================================="
            echo "Docker CI Pipeline Completed Successfully"
            echo "Image Name      : ${IMAGE_NAME}"
            echo "Container Name  : ${CONTAINER_NAME}"
            echo "Build Number    : ${BUILD_NUMBER}"
            echo "Application URL : http://localhost:5000"
            echo "====================================="
        }

        failure {
            echo "====================================="
            echo "Docker CI Pipeline Failed"
            echo "Check the failed stage and console logs."
            echo "====================================="
        }

        always {
            echo "Pipeline execution completed."
        }
    }
}