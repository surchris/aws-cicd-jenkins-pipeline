
# AWS Automated CI/CD Pipeline with Jenkins

## Project Overview

An automated CI/CD pipeline for deploying a Python Flask REST API
on AWS EC2 using Jenkins, GitHub, Gunicorn, Nginx, Amazon
CloudWatch and Amazon SNS.

This project demonstrates automated software delivery,
infrastructure monitoring, application testing, deployment
validation and failure handling in a production-style environment.

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS EC2 | Jenkins and application hosting |
| AWS VPC | Network infrastructure |
| Security Groups | Network access control |
| AWS IAM | AWS access management |
| GitHub | Source code management |
| Jenkins | CI/CD automation |
| Python 3.12 | Application development |
| Flask | REST API framework |
| Pytest | Automated application testing |
| Gunicorn | WSGI application server |
| Nginx | Reverse proxy |
| Linux | Server administration |
| SSH and SCP | Remote deployment |
| CloudWatch | Infrastructure monitoring |
| CloudWatch Agent | Memory and disk metrics |
| Amazon SNS | Email alert notifications |

## Architecture

The project uses two dedicated AWS EC2 instances:

- Jenkins Server: Build, test and deployment automation.
- Application Server: Flask application hosting using
  Gunicorn and Nginx.

Jenkins communicates with the application server using
private networking and SSH authentication.

## CI/CD Pipeline Workflow

1. Developer commits source code to GitHub.
2. Jenkins detects changes using SCM polling.
3. Jenkins checks out the latest source code.
4. Python virtual environment is created.
5. Application dependencies are installed and validated.
6. Automated Pytest tests are executed.
7. Application files are transferred using SCP.
8. Existing application files are backed up.
9. Updated application is deployed.
10. Application service is restarted.
11. Application health is verified.
12. Test results and pipeline status are recorded.

## Pipeline Stages

- Checkout
- Build
- Test
- Transfer Application
- Deploy and Verify
- Final Health Check

## Automated Deployment

Jenkins uses Poll SCM to check GitHub for changes
approximately every two minutes.

```groovy
triggers {
    pollSCM('H/2 * * * *')
}
```

Successful code changes are automatically tested and
deployed without manual build initiation.

Failed tests prevent application deployment.

## REST API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| / | GET | Application information and version |
| /health | GET | Application health status |

### Application Response

```json
{
  "application": "AWS CI/CD Pipeline",
  "environment": "production",
  "status": "running",
  "version": "1.0.3",
  "technologies": [
    "Python",
    "Flask",
    "Jenkins",
    "AWS EC2",
    "Nginx",
    "CloudWatch"
  ]
}
```

### Health Check Response

```json
{
  "status": "healthy"
}
```

## Infrastructure Monitoring

Amazon CloudWatch monitors both EC2 instances.

Monitored metrics:

- CPU utilization
- Memory utilization
- Disk utilization

Custom CloudWatch dashboard:

`CICD-Infrastructure-Dashboard`

## CloudWatch Alarms

| Server | Metric | Threshold |
|---|---|---|
| Jenkins | CPU | >= 80% |
| Jenkins | Memory | >= 80% |
| Jenkins | Disk | >= 80% |
| Application | CPU | >= 80% |
| Application | Memory | >= 80% |
| Application | Disk | >= 80% |

CPU alarms evaluate two datapoints within ten minutes.
Memory and disk alarms evaluate three datapoints within
three minutes.

Amazon SNS provides email notifications when configured
alarm conditions are met.

## Deployment Safety

- Automated testing before deployment
- Concurrent build prevention
- SSH host key verification
- Application backup before deployment
- Dependency change protection
- Automated health check retries
- Rollback logic for deployment failures

Rollback logic is implemented but requires separate
failure-recovery validation.

## Testing and Validation

The following scenarios were successfully validated:

- Jenkins service availability
- Nginx service availability
- Gunicorn application processes
- REST API response
- Application health endpoint
- Automated Pytest execution
- Failed test deployment prevention
- Automatic SCM-triggered pipeline execution
- Successful deployment of version 1.0.3
- CloudWatch metric collection
- Six CloudWatch alarms
- SNS email notification delivery
- Alarm recovery after threshold restoration

Build #19 demonstrated deployment prevention when an
application version assertion failed.

Build #20 demonstrated successful automatic deployment
after the test assertion was corrected.

## Repository Structure

```text
aws-cicd-jenkins-pipeline/
├── app.py
├── test_app.py
├── Jenkinsfile
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Project Outcomes

- Automated application build, testing and deployment
- Separation of CI/CD and application infrastructure
- Private network-based application deployment
- Infrastructure monitoring and proactive alerting
- Deployment failure prevention
- Application health verification

## Known Limitations

- Rollback execution requires additional validation.
- External Jenkins browser connectivity requires
  separate verification.
- Dependency-changing deployments require a separate
  deployment procedure.
- This is a learning and portfolio environment, not
  a highly available production system.

## Author

Suraj Christopher

AWS Cloud Engineering | DevOps | CI/CD Automation

## License

MIT License
