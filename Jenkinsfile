pipeline {
    agent {
        label 'python-agent'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    environment {
        APP_ENV = 'jenkins'
        CUSTOMER_NAME = 'Jenkins Customer'
        PRODUCT_NAME = 'Laptop Bag'
        UNIT_PRICE = '1200'
        QUANTITY = '2'
        DISCOUNT_PERCENT = '10'
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Set Up Python') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    . .venv/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Parallel Validation') {
            parallel {
                stage('Lint') {
                    steps {
                        sh '''
                            . .venv/bin/activate
                            ruff check .
                        '''
                    }
                }
                stage('Unit Tests') {
                    steps {
                        sh '''
                            . .venv/bin/activate
                            pytest -v --junitxml=test-results.xml
                        '''
                    }
                }
            }
        }

        stage('Run Python Application') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python app.py | tee application-output.txt
                '''
            }
        }

        stage('Archive Output') {
            steps {
                archiveArtifacts artifacts: 'application-output.txt,test-results.xml', fingerprint: true
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-results.xml'
            echo 'Pipeline execution completed.'
        }
        success { echo 'Python application executed successfully.' }
        failure { echo 'Pipeline failed. Check console output.' }
        cleanup { deleteDir() }
    }
}
