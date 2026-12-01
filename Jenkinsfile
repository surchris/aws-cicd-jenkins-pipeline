pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        APP_DIR = '/opt/cicd-app'
        BACKUP_DIR = '/opt/cicd-backups'
        HEALTH_URL = 'http://127.0.0.1/health'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'Master',
                    url: 'https://github.com/surchris/aws-cicd-jenkins-pipeline.git'
            }
        }

        stage('Build') {
            steps {
                sh '''
                    rm -rf .venv
                    python3.12 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python -m pip check
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v --junitxml=test-results.xml
                '''
            }
        }

        stage('Backup') {
            steps {
                sh '''
                    set -eu

                    BACKUP="$BACKUP_DIR/build-$BUILD_NUMBER"

                    mkdir "$BACKUP"

                    cp -a "$APP_DIR/." "$BACKUP/"

                    test -f "$BACKUP/app.py"
                    test -x "$BACKUP/venv/bin/gunicorn"

                    echo "Application backup completed"
                '''
            }
        }

        stage('Deploy and Verify') {
            steps {
                sh '''
                    set -eu

                    BACKUP="$BACKUP_DIR/build-$BUILD_NUMBER"

                    health_check() {
                        for attempt in $(seq 1 15); do
                            if curl -fsS --max-time 5 "$HEALTH_URL" |
                                python3.12 -c 'import json,sys; sys.exit(json.load(sys.stdin).get("status") != "healthy")'
                            then
                                return 0
                            fi
                            sleep 2
                        done
                        return 1
                    }

                    rollback() {
                        echo "Deployment failed. Starting rollback."

                        rm -rf "$APP_DIR/venv"
                        cp -a "$BACKUP/." "$APP_DIR/" || return 1

                        sudo -n /usr/bin/systemctl restart cicd-app.service || return 1

                        health_check || return 1

                        echo "Rollback completed successfully"
                    }

                    deploy() {
                        install -m 644 app.py "$APP_DIR/app.py" || return 1
                        install -m 644 requirements.txt "$APP_DIR/requirements.txt" || return 1

                        rm -rf "$APP_DIR/venv" || return 1
                        python3.12 -m venv "$APP_DIR/venv" || return 1

                        "$APP_DIR/venv/bin/python" -m pip install -r "$APP_DIR/requirements.txt" || return 1

                        "$APP_DIR/venv/bin/python" -m pip check || return 1

                        sudo -n /usr/bin/systemctl restart cicd-app.service || return 1

                        health_check || return 1
                    }

                    if deploy; then
                        echo "Deployment successful"
                    else
                        if ! rollback; then
                            echo "CRITICAL: Rollback failed. Manual recovery required."
                        fi
                        exit 1
                    fi
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'test-results.xml',
                  allowEmptyResults: true
        }

        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD pipeline failed. Check console logs.'
        }
    }
}
