
# AWS CI/CD Infrastructure Architecture

## Architecture Diagram

```mermaid
flowchart TD
    DEV[Developer] -->|Git Commit| GH[GitHub - Master Branch]

    subgraph AWS[AWS Cloud - Mumbai Region]
        subgraph VPC[AWS VPC]
            subgraph JENKINS[Jenkins EC2 Server]
                J[Jenkins Pipeline]
                B[Build and Dependency Validation]
                T[Pytest Automated Tests]
                J --> B --> T
                CA1[CloudWatch Agent]
            end

            subgraph APP[Application EC2 Server]
                N[Nginx - Port 80]
                G[Gunicorn - Port 8000]
                F[Python Flask REST API]
                H[Health Check Endpoint]
                CA2[CloudWatch Agent]
                N --> G --> F --> H
            end

            T -->|SSH and SCP - Private IP| F
            J -->|HTTP Health Verification| N
        end

        CW[Amazon CloudWatch]
        DASH[Infrastructure Dashboard]
        ALARM[Six CloudWatch Alarms]
        SNS[Amazon SNS]

        CA1 -->|Memory and Disk| CW
        CA2 -->|Memory and Disk| CW
        JENKINS -->|EC2 CPU Metrics| CW
        APP -->|EC2 CPU Metrics| CW
        CW --> DASH
        CW --> ALARM
        ALARM --> SNS
    end

    GH -->|SCM Polling| J
    SNS --> EMAIL[Email Notifications]
```

## Architecture Components

### Jenkins Server

- Source code checkout from GitHub
- Automatic SCM polling
- Python dependency installation
- Automated Pytest execution
- SSH and SCP deployment
- Application health verification

### Application Server

- Python Flask REST API
- Gunicorn WSGI application server
- Nginx reverse proxy
- Systemd service management
- Application backup and rollback logic

### Monitoring and Alerting

- Amazon CloudWatch dashboard
- CPU, memory and disk monitoring
- Six infrastructure alarms
- Amazon SNS email notifications

### Security

- AWS VPC networking
- Security group access control
- Private IP-based deployment
- SSH key authentication
- SSH host key verification

## Architecture Scope

This diagram represents the logical architecture of the
implemented portfolio project. It does not represent
a highly available production environment.

Rollback logic is implemented but recovery execution
requires separate validation.
