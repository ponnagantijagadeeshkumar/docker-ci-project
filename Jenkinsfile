pipeline {

    agent any

    stages {

        stage('Checkout') {

            steps {
                echo "Source code downloaded from GitHub."
            }

        }

        stage('Verify Docker') {

            steps {
                bat 'docker --version'
                bat 'docker images'
            }

        }

        stage('Build Docker Image') {

            steps {

                bat 'docker build -t flask-ci-app:v1 .'

            }

        }

    }

    post {

        success {

            echo "Docker Image Built Successfully"

        }

        failure {

            echo "Build Failed"

        }

    }

}