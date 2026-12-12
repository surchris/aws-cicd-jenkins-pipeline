
# Testing and Validation

## Project Information

- Project: AWS Automated CI/CD Pipeline with Jenkins
- AWS Region: Asia Pacific (Mumbai)
- Application Version: 1.0.3
- Validation Date: December 12, 2026

## 1. Infrastructure Validation

| Component | Validation | Result |
|---|---|---|
| Jenkins EC2 | Instance running | PASS |
| Application EC2 | Instance running | PASS |
| Jenkins | Service active | PASS |
| Nginx | Service active | PASS |
| Gunicorn | Master and worker processes running | PASS |
| Private Networking | Jenkins-to-application connectivity | PASS |
| CloudWatch Agent | Metrics received from both servers | PASS |

## 2. Application Validation

The application was verified using HTTP requests.

### Application Endpoint

GET /

Expected results:

- HTTP status: 200
- Application status: running
- Environment: production
- Application version: 1.0.3

Result: PASS

### Health Endpoint

GET /health

Expected response:

```json
{
  "status": "healthy"
}
```

Result: PASS

## 3. Automated Testing

Pytest was integrated into the Jenkins pipeline.

Test cases:

- Home endpoint HTTP status
- Home endpoint response validation
- Health endpoint HTTP status
- Health endpoint response validation
- Invalid endpoint handling

Test reports are generated in JUnit XML format
and recorded by Jenkins.

## 4. Failed Deployment Prevention

Build Number: 19

The application version was updated to 1.0.3,
while the automated test still expected version 1.0.2.

Observed results:

- Four tests passed.
- One test failed.
- Jenkins marked the pipeline as FAILURE.
- Application transfer was skipped.
- Deployment was skipped.
- Final health check stage was skipped.

Result: PASS

The pipeline successfully prevented deployment
of code that failed automated testing.

## 5. Automatic CI/CD Deployment

Build Number: 20

The version assertion in test_app.py was corrected
to match application version 1.0.3.

Jenkins detected the GitHub commit using SCM polling.

Observed build trigger:

Started by an SCM change

Pipeline result:

Finished: SUCCESS

Application version after deployment: 1.0.3

Application health status: healthy

Result: PASS

## 6. Infrastructure Monitoring

Amazon CloudWatch collected CPU, memory and disk
utilization metrics from both EC2 instances.

Dashboard:

CICD-Infrastructure-Dashboard

| Metric | Jenkins Server | Application Server |
|---|---|---|
| CPU Utilization | PASS | PASS |
| Memory Utilization | PASS | PASS |
| Disk Utilization | PASS | PASS |

## 7. CloudWatch Alarm Validation

| Alarm | Threshold | Final State |
|---|---|---|
| Jenkins CPU | 80% | OK |
| Jenkins Memory | 80% | OK |
| Jenkins Disk | 80% | OK |
| Application CPU | 80% | OK |
| Application Memory | 80% | OK |
| Application Disk | 80% | OK |

All six alarms were configured with actions enabled.

## 8. SNS Email Notification Testing

The Jenkins memory alarm threshold was temporarily
reduced from 80% to 10% for controlled testing.

Observed results:

- Memory utilization was approximately 18.83%.
- CloudWatch detected the threshold breach.
- Alarm transitioned from OK to ALARM.
- Amazon SNS delivered an email notification.
- Threshold was restored to 80%.
- Alarm returned to OK.

Result: PASS

## 9. Deployment Safety

Implemented safeguards:

- Automated testing before deployment
- Concurrent build prevention
- SSH host key verification
- Application backup
- Dependency change protection
- Application health check retries
- Automatic rollback logic

Rollback execution is implemented but has not
been independently validated through a controlled
deployment failure.

## 10. Known Limitations

- External Jenkins browser connectivity was not
  fully resolved during final validation.
- Rollback recovery requires additional testing.
- Dependency-changing deployments require a
  separate deployment procedure.
- High availability and load testing are outside
  the scope of this project.

## 11. Final Validation Summary

| Validation | Result |
|---|---|
| Infrastructure availability | PASS |
| Application deployment | PASS |
| Automated testing integration | PASS |
| Failed deployment prevention | PASS |
| Automatic SCM triggering | PASS |
| Application health verification | PASS |
| Infrastructure monitoring | PASS |
| Alarm configuration | PASS |
| SNS notification delivery | PASS |
| Alarm recovery | PASS |
| Rollback execution | NOT TESTED |

## Conclusion

The core automated CI/CD workflow was successfully
implemented and validated, including source code
integration, automated testing, remote deployment,
application health verification, infrastructure
monitoring and email alerting.
