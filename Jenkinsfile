
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        DEPLOY_HOST = '10.0.10.198'
        DEPLOY_USER = 'ec2-user'
        SSH_KEY = '/var/lib/jenkins/.ssh/id_ed25519'
        HEALTH_URL = 'http://10.0.10.198/health'
    }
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
                    set -eu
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

        stage('Transfer Application') {
            steps {
                sh '''
                    set -eu

                    ssh -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        -o StrictHostKeyChecking=yes \
                        "$DEPLOY_USER@$DEPLOY_HOST" \
                        "mkdir -p /opt/flask-app/backups/staging-$BUILD_NUMBER"

                    scp -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        -o StrictHostKeyChecking=yes \
                        app.py requirements.txt \
                        "$DEPLOY_USER@$DEPLOY_HOST:/opt/flask-app/backups/staging-$BUILD_NUMBER/"
                '''
            }
        }

        stage('Deploy and Verify') {
            steps {
                sh '''
                    set -eu

                    ssh -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        -o StrictHostKeyChecking=yes \
                        "$DEPLOY_USER@$DEPLOY_HOST" \
                        "bash -s -- $BUILD_NUMBER" <<'REMOTE'

                    set -eu

                    BUILD="$1"
                    APP_DIR="/opt/flask-app/source"
                    VENV="/opt/flask-app/venv312"
                    BACKUP="/opt/flask-app/backups/build-$BUILD"
                    STAGING="/opt/flask-app/backups/staging-$BUILD"

                   health_check() {
    for attempt in $(seq 1 15); do
        echo "Health check attempt $attempt/15"

        if response=$(curl -fsS --max-time 5 http://127.0.0.1/health 2>/dev/null); then
            if printf '%s' "$response" | "$VENV/bin/python" -c 'import json,sys; sys.exit(json.load(sys.stdin).get("status") != "healthy")' 2>/dev/null; then
                echo "Health check passed"
                return 0
            fi
        fi

        echo "Application not ready. Retrying..."
        sleep 2
    done

    echo "Health check failed after 15 attempts"
    return 1
}

                    mkdir "$BACKUP"

                    cp -p "$APP_DIR/app.py" "$BACKUP/"
                    cp -p "$APP_DIR/requirements.txt" "$BACKUP/"

                    echo "Application backup completed"

                    if ! cmp -s "$STAGING/requirements.txt" "$APP_DIR/requirements.txt"; then
                        echo "Dependency changes require a separate deployment procedure."
                        exit 1
                    fi

                    deploy() {
                        "$VENV/bin/python" -m pip check || return 1

                        install -m 644 "$STAGING/app.py" \
                            "$APP_DIR/app.py" || return 1

                        sudo -n systemctl restart flask-app.service || return 1

                        health_check || return 1
                    }

                    rollback() {
                        echo "Starting rollback"

                        cp -p "$BACKUP/app.py" "$APP_DIR/" || return 1
                        cp -p "$BACKUP/requirements.txt" "$APP_DIR/" || return 1

                        sudo -n systemctl restart flask-app.service || return 1

                        health_check || return 1

                        echo "Rollback completed successfully"
                    }

                    if deploy; then
                        echo "Deployment successful"
                    else
                        if ! rollback; then
                            echo "CRITICAL: Rollback failed"
                        fi
                        exit 1
                    fi

REMOTE
                '''
            }
        }

        stage('Final Health Check') {
            steps {
                sh '''
                    set -eu

                    curl -fsS --max-time 10 "$HEALTH_URL" |
                        .venv/bin/python -c 'import json,sys; sys.exit(json.load(sys.stdin).get("status") != "healthy")'

                    echo "Application is healthy"

                    curl -fsS --max-time 10 \
                        "http://$DEPLOY_HOST/"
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
