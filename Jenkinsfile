
pipeline {
    agent any

    environment {
        LINKEDIN_MEMBER_ID = 'NLfzk8rUlu'
        LINKEDIN_POST_TEXT = 'Day 1: Infrastructure problems are not always application problems. Sometimes the real challenge starts with manually managing infrastructure. Terraform helps bring consistency through Infrastructure as Code.'
        DRY_RUN = 'false'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Environment') {
            steps {
                sh '''
                    /var/lib/jenkins/linkedin-venv/bin/python --version

                    /var/lib/jenkins/linkedin-venv/bin/python -m py_compile \
                    jenkins_publish.py duplicate_check.py
                '''
            }
        }

        stage('LinkedIn Dry Run') {
            steps {
                sh '''
                    /var/lib/jenkins/linkedin-venv/bin/python jenkins_publish.py
                '''
            }
        }
    }

    post {
        success {
            echo 'LinkedIn dry run completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}

