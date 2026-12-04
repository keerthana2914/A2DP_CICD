pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Project source code is ready'
            }
        }

        stage('Check Tools') {
            steps {
                sh '''
                    python3 --version
                    arduino-cli version
                    arduino-cli core list
                '''
            }
        }

        stage('Install Python Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Compile ESP32 Firmware') {
            steps {
                sh '''
                    arduino-cli compile \
                    --fqbn esp32:esp32:esp32 \
                    firmware/a2dp_source_code
                '''
            }
        }

        stage('Python Automation Tests') {
            steps {
                sh '''
                    mkdir -p reports
                    .venv/bin/pytest tests/test_a2dp_offline.py -v \
                    --junitxml=reports/junit_report.xml \
                    --html=reports/a2dp_test_report.html \
                    --self-contained-html
                '''
            }
        }

        stage('Generate CSV Report') {
            steps {
                sh '''
                    python3 automation/generate_csv_report.py
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/junit_report.xml'

            archiveArtifacts artifacts: 'reports/*',
                             allowEmptyArchive: true
        }

        success {
            echo 'ESP32 CI pipeline completed successfully'
        }

        failure {
            echo 'Project source code is ready'
        }
    }
}
