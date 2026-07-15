# Python Order Processing Application

## Scenario
A small order-processing application reads customer/order details from environment variables, calculates subtotal, discount and final amount, runs tests, and stores output as artifacts.

## What this repository demonstrates
- Python execution in GitHub Actions
- Workflow-level and GitHub Environment variables
- GitHub Environment secrets
- Ruff lint and Pytest unit tests
- Artifact upload
- GitHub Actions triggering Jenkins
- Jenkins reading `Jenkinsfile` from GitHub using Pipeline from SCM

## Configure GitHub Environment
Go to `Settings -> Environments -> New environment` and create `development`.

Add environment variables:
- `CUSTOMER_NAME` = `Pooja`
- `JENKINS_JOB_NAME` = `python-order-service`

Add environment secrets:
- `JENKINS_URL` = `http://YOUR-PUBLIC-JENKINS-IP:8080`
- `JENKINS_USER` = your Jenkins username
- `JENKINS_API_TOKEN` = Jenkins API token

Do not add a trailing slash to `JENKINS_URL`.

## Configure Jenkins
1. Install Python on the Jenkins agent:
   `sudo apt update && sudo apt install python3 python3-venv git -y`
2. Create a Pipeline job named `python-order-service`.
3. Enable `This project is parameterized`.
4. Add String Parameter: `GIT_BRANCH`, default `main`.
5. Under Pipeline select `Pipeline script from SCM`.
6. SCM: Git.
7. Repository URL: your GitHub repository URL.
8. Branch Specifier: `*/main`.
9. Script Path: `Jenkinsfile`.
10. Save.

## Important clarification
GitHub Actions does not directly execute a Jenkinsfile. It sends an authenticated request to a Jenkins Pipeline job. That Jenkins job checks out this GitHub repository and executes the Jenkinsfile through Pipeline from SCM.

## Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export CUSTOMER_NAME=Pooja
ruff check .
pytest -v
python app.py
```

## Automatic flow
Push to `main` -> GitHub Actions lint/test/run -> upload artifacts -> trigger Jenkins -> Jenkins checks out repository -> executes Jenkinsfile.

## Assignment screenshots
1. Repository showing `app.py`, `Jenkinsfile`, and `.github/workflows/python-ci-jenkins.yml`.
2. GitHub Environment page showing variable/secret names, with values hidden.
3. Successful GitHub Actions workflow with `python-ci` and `trigger-jenkins` green.
4. Python application output in Actions logs.
5. Downloadable `python-ci-output` artifact.
6. Jenkins Pipeline-from-SCM configuration.
7. Successful Jenkins Stage View.
8. Jenkins archived `application-output.txt` and `test-results.xml`.

## Network note
A GitHub-hosted runner must be able to reach Jenkins. A Jenkins server available only on a private IP cannot be called from GitHub-hosted runners. For private Jenkins, use a self-hosted GitHub Actions runner in the same network.
