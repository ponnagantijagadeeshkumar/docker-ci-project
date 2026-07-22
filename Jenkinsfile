pipeline {

    agent any

    environment {
        IMAGE_NAME = "flask-ci-app"
        CONTAINER_NAME = "flask-app"
        PORT = "5000"
    }

    stages {

        stage('Verify Docker') {
            steps {
                bat 'docker --version'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "docker build -t %IMAGE_NAME%:%BUILD_NUMBER% ."
            }
        }

        stage('Stop Old Container') {
            steps {
                bat "docker stop %CONTAINER_NAME% || exit /b 0"
            }
        }

        stage('Remove Old Container') {
            steps {
                bat "docker rm %CONTAINER_NAME% || exit /b 0"
            }
        }

        stage('Run New Container') {
            steps {
                bat "docker run -d -p %PORT%:5000 --name %CONTAINER_NAME% %IMAGE_NAME%:%BUILD_NUMBER%"
            }
        }

        stage('Health Check') {

            steps {

                bat 'timeout /t 5 > nul'

                bat 'curl http://localhost:5000'

            }

        }

        stage('Verify Container') {

            steps {

                bat 'docker ps'

            }

        }

        stage('Container Logs') {

            steps {

                bat 'docker logs flask-app'

            }

        }

        stage('Cleanup') {

            steps {

                bat 'docker image prune -f'

            }

        }

    }

    post {

        success {
            echo "Deployment Successful"
        }

        failure {
            echo "Deployment Failed"
        }

    }

}