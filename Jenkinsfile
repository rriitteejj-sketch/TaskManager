pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out project...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'py --version'
                bat 'py -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'py -m pytest -v'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t taskmanager:latest .'
            }
        }
    }
}