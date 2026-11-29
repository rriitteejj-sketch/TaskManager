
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
                bat '"C:\\Users\\Yomna\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" --version'
                bat '"C:\\Users\\Yomna\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"C:\\Users\\Yomna\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" -m pytest -v'
            }
        }

        stage('Docker Build') {
            steps {
                bat '"C:\\Users\\Yomna\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t taskmanager:latest .'
            }
        }

        stage('Deploy Container') {
            steps {
                script {
                    bat(returnStatus: true, script: '"C:\\Users\\Yomna\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" rm -f taskmanager-jenkins')
                }
                bat '"C:\\Users\\Yomna\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" run -d --name taskmanager-jenkins -p 5002:5000 taskmanager:latest'
            }
        }
    }
}
