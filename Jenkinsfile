pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "maheenaamir90/malware-detector"
    }

    stages {

        stage('Clone Repo') {
            steps {
                git 'https://github.com/maheenaamir90/cyber-def25'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $DOCKER_IMAGE .'
            }
        }

        stage('Login to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh 'echo $PASS | docker login -u $USER --password-stdin'
                }
            }
        }

        stage('Push Image') {
            steps {
                sh 'docker push $DOCKER_IMAGE'
            }
        }

        stage('Run with Docker Compose') {
            steps {
                sh 'docker-compose up --build -d'
            }
        }
    }
}
