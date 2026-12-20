# Dockerized Flask Notes App on AWS EC2

A simple Notes application built with **Python Flask** and **PostgreSQL**, containerized with **Docker** and **Docker Compose**, and deployed on an **AWS EC2** instance.

This project demonstrates practical Cloud and DevOps skills: containerization, application deployment, database persistence, AWS networking, IAM roles, S3 access control, and CloudWatch monitoring with SNS email notifications.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture Diagram](#architecture-diagram)
- [Technology Stack](#technology-stack)
- [Application Features](#application-features)
- [Project Structure](#project-structure)
- [AWS Infrastructure](#aws-infrastructure)
- [Docker Architecture](#docker-architecture)
- [Data Persistence](#data-persistence)
- [Docker Hub Image](#docker-hub-image)
- [Deployment](#deployment)
- [Verification](#verification)
- [Project Screenshots](#project-screenshots)
- [Key Learning Outcomes](#key-learning-outcomes)
- [Author](#author)

---

## Project Overview

The application lets users create and view notes through a web interface.

The Flask application handles HTTP requests and PostgreSQL stores the notes. Both services run as separate Docker containers managed by Docker Compose.

The application is deployed on an AWS EC2 Ubuntu instance inside a custom VPC and public subnet.

---

## Architecture Diagram

```mermaid
flowchart TB
    USER["User<br/>Laptop / Mobile"]
    IGW["Internet Gateway"]

    subgraph AWS["AWS Cloud"]
        subgraph VPC["VPC: app-vpc"]
            RT["Route Table<br/>0.0.0.0/0 → Internet Gateway"]
            subgraph SUBNET["Public Subnet: app-subnet"]
                SG["Security Group<br/>HTTP 80 → 0.0.0.0/0<br/>SSH 22 → Restricted IP"]
                subgraph EC2["EC2: app-server<br/>Ubuntu 24.04 · t3.micro"]
                    subgraph COMPOSE["Docker Compose"]
                        WEB["Flask Container<br/>Host 80 → Container 5000"]
                        DB["PostgreSQL 16 Container<br/>Port 5432 (internal only)"]
                        VOL[("Docker Named Volume<br/>PostgreSQL data")]
                    end
                end
            end
        end

        S3["Amazon S3 Bucket"]
        CW["Amazon CloudWatch<br/>EC2 CPUUtilization"]
        ALARM["CloudWatch Alarm<br/>CPU > 70%"]
        SNS["Amazon SNS Topic<br/>app-server-alerts"]
    end

    EMAIL["Email Notification"]

    USER -->|HTTP| IGW
    IGW --> SG
    SG --> WEB
    RT -.->|associated with| SUBNET
    WEB --> DB
    DB --> VOL

    EC2 -.->|"IAM Role (S3 Read-Only)"| S3
    EC2 -.->|metrics| CW
    CW --> ALARM
    ALARM --> SNS
    SNS --> EMAIL
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application programming |
| Flask | Web framework |
| PostgreSQL | Relational database |
| Docker | Application containerization |
| Docker Compose | Managing multiple containers |
| Docker Hub | Container image registry |
| AWS EC2 | Application hosting |
| AWS VPC | Network isolation |
| Security Groups | Instance-level traffic control |
| AWS IAM Role | Secure AWS service permissions |
| Amazon S3 | Object storage and access testing |
| Amazon CloudWatch | EC2 metrics and alarm monitoring |
| Amazon SNS | Email notifications |
| Ubuntu | EC2 operating system |

---

## Application Features

- Add new notes through the web interface.
- Store notes in a PostgreSQL database.
- View previously saved notes.
- Run the application and database in separate containers.
- Persist database records using a Docker named volume.
- Access the application from different devices through the EC2 public endpoint.

---

## Project Structure

```text
Flask-notes-app/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile             # Flask image build instructions
├── compose.yaml           # Flask + PostgreSQL services
├── templates/             # HTML templates (web interface)
├── screenshots/           # Project screenshots
├── .env                   # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## AWS Infrastructure

### 1. VPC and Networking

- Created a custom VPC named `app-vpc`.
- Created a public subnet named `app-subnet`.
- Attached an Internet Gateway.
- Configured a route table for internet connectivity.
- Deployed the EC2 instance in the public subnet.

### 2. EC2 Instance

| Setting | Value |
|---|---|
| Operating System | Ubuntu 24.04 |
| Instance Type | t3.micro |
| Role | Hosts the Dockerized application |

### 3. Security Group

Inbound rules:

| Type | Port | Source |
|---|---|---|
| HTTP | 80 | 0.0.0.0/0 |
| SSH | 22 | Restricted personal IP |
| EC2 Instance Connect | 22 | AWS regional prefix list |

> PostgreSQL port `5432` is **not** exposed through the EC2 Security Group.

### 4. IAM Role and S3

- Attached an IAM Role to the EC2 instance.
- Used the `AmazonS3ReadOnlyAccess` managed policy.
- Verified AWS identity using the AWS CLI.
- Tested S3 bucket listing and object download.
- Tested object upload and verified that the read-only role denied the operation.

### 5. CloudWatch and SNS

| Setting | Value |
|---|---|
| Metric | `CPUUtilization` |
| Statistic | Average |
| Period | 5 minutes |
| Threshold | Greater than 70% |
| Evaluation | 1 out of 1 datapoints |
| SNS Topic | `app-server-alerts` (Standard) |

- Configured and confirmed an email subscription.
- Connected the SNS topic to the CloudWatch alarm.

When the CPU threshold is breached, CloudWatch sends an alert through SNS.

---

## Docker Architecture

The application uses two services:

**Flask Web Container**

- Runs the Python Flask application.
- Handles incoming HTTP requests.
- Accessible through host port 80, mapped to container port 5000.

**PostgreSQL Container**

- Uses the `postgres:16-alpine` image.
- Stores application notes.
- Uses a Docker named volume for persistent storage.
- Its database port is not publicly exposed on the EC2 instance.

---

## Data Persistence

PostgreSQL data is stored in a Docker named volume. Database records persist when containers are stopped or recreated, as long as the named volume is retained.

---

## Docker Hub Image

Application image: `aman1030/aman-notes-app:v1`

Docker Hub: https://hub.docker.com/r/aman1030/aman-notes-app

---

## Deployment

### Prerequisites

- AWS account
- EC2 Ubuntu instance
- Docker Engine
- Docker Compose plugin
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/aman-pandey-devops/Docker-projects.git
```

### 2. Navigate to the Application Directory

```bash
cd Docker-projects/Flask-notes-app
```

### 3. Configure Environment Variables

Create the `.env` file with the database configuration used by the application:

```bash
nano .env
```

Example (use your own values and match the variable names in `compose.yaml`):

```env
POSTGRES_USER=<db-user>
POSTGRES_PASSWORD=<strong-password>
POSTGRES_DB=<db-name>
```

> **Important:** Never commit `.env` files, passwords, AWS credentials, or private keys to GitHub.

### 4. Start the Application

```bash
docker compose up -d --build
```

### 5. Verify Running Containers

```bash
docker compose ps
```

### 6. Check Application Logs

```bash
docker compose logs web
```

### 7. Access the Application

Open in a browser:

```text
http://<EC2-PUBLIC-IP>
```

---

## Verification

The following checks were performed during deployment:

- [x] Application accessed from laptop and mobile.
- [x] Notes added through the application.
- [x] Notes persisted and appeared across different devices.
- [x] Flask and PostgreSQL containers verified as running.
- [x] Database records verified in PostgreSQL.
- [x] S3 object read access verified.
- [x] S3 upload denied by the read-only IAM permissions.
- [x] CloudWatch CPU alarm created.
- [x] SNS email subscription confirmed.

---

## Project Screenshots

### Application running in browser
![Application running](screenshots/application-running-ss.png)

### Note added
![Note added](screenshots/note-added-ss.png)

### Docker containers running
![Containers running](screenshots/container-running-ss.png)

### Notes stored in PostgreSQL
![Database record](screenshots/database-record-ss.png)

### EC2 instance
![EC2 instance](screenshots/ec2-instance-ss.png)

### VPC architecture
![VPC architecture](screenshots/vpc-architecture-ss.png)

### Security Group rules
![Security group](screenshots/security-group-ss.png)

### S3 read access
![S3 read](screenshots/s3-read-access-ss.png)

### S3 write denied
![S3 write denied](screenshots/s3-write-denied-ss.png)

### CloudWatch alarm
![CloudWatch alarm](screenshots/cloudwatch-alarm-ss.png)

### SNS subscription
![SNS confirmed](screenshots/sns-confirmed-ss.png)

---

## Key Learning Outcomes

- Building and running Docker containers.
- Managing a multi-container application with Docker Compose.
- Connecting a Flask application with PostgreSQL.
- Persistent database storage using Docker volumes.
- Deploying a containerized application on AWS EC2.
- Configuring VPC, public subnet, Internet Gateway, and Security Groups.
- Using IAM Roles for AWS access without storing long-term credentials on EC2.
- Testing S3 read-only permissions using the AWS CLI.
- Monitoring EC2 CPU utilization with CloudWatch.
- Configuring SNS email notifications.

---

## Author

**Aman Pandey**

- GitHub: https://github.com/aman-pandey-devops
- Project Repository: https://github.com/aman-pandey-devops/Docker-projects
-
