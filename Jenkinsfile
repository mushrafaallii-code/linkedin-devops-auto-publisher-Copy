
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting LinkedIn automation project'
                checkout scm
            }
        }

        stage('Python Environment') {
            steps {
                sh '''
                    python3 --version
                    python3 -m py_compile \
                        check_token.py \
                        get_secret.py \
                        linkedin_test.py \
                        publish_test.py
                '''
            }
        }

        stage('Build Success') {
            steps {
                echo 'Python files compiled successfully!'
                echo 'No LinkedIn post published in this test.'
            }
        }
    }

    post {
        success {
            echo 'Jenkins pipeline completed successfully!'
        }
        failure {
            echo 'Jenkins pipeline failed. Check console output.'
        }
    }
}
