 # Dockerized Flask Notes App on AWS EC2

A simple Notes Application built with Python Flask and PostgreSQL, containerized using Docker and Docker Compose, and deployed on an AWS EC2 instance.

This project demonstrates practical Cloud and DevOps skills, including containerization, application deployment, database persistence, AWS networking, IAM roles, S3 access control, and CloudWatch monitoring with SNS email notifications.

Project Overview

The application allows users to create and view notes through a web interface.

The Flask application handles requests, while PostgreSQL stores the notes. Both services run as separate Docker containers managed by Docker Compose.

The application is deployed on an AWS EC2 Ubuntu instance inside a custom VPC and public subnet.

Architecture Diagram

flowchart TB
    U["User Browser<br/>Laptop / Mobile"]
    IGW["Internet Gateway"]
    SG["Security Group<br/>HTTP 80 / Restricted SSH 22"]
    subgraph VPC["AWS VPC: app-vpc"]
        subgraph SUBNET["Public Subnet: app-subnet"]
            EC2["EC2 Ubuntu Instance<br/>app-server"]
            subgraph DOCKER["Docker Compose"]
                WEB["Flask Web Container<br/>Host 80 → Container 5000"]
                DB["PostgreSQL Container<br/>Port 5432 - Internal"]
                VOL[("Docker Named Volume<br/>PostgreSQL Data")]
                WEB --> DB
                DB --> VOL
            end
        end
    end

    U --> IGW
    IGW --> SG
    SG --> EC2
    EC2 --> DOCKER

    EC2 --> ROLE["IAM Role<br/>S3 Read-Only Access"]
    ROLE --> S3["Amazon S3 Bucket"]

    EC2 --> CW["Amazon CloudWatch<br/>EC2 CPUUtilization"]
    CW --> ALARM["CloudWatch Alarm<br/>CPU > 70%"]
    ALARM --> SNS["Amazon SNS Topic"]
    SNS --> EMAIL["Email Notification"]

Technology Stack

Technology| Purpose
Python| Application programming
Flask| Web framework
PostgreSQL| Relational database
Docker| Application containerization
Docker Compose| Managing multiple containers
Docker Hub| Container image registry
AWS EC2| Application hosting
AWS VPC| Network isolation
Security Groups| Instance-level traffic control
AWS IAM Role| Secure AWS service permissions
Amazon S3| Object storage and access testing
Amazon CloudWatch| EC2 metrics and alarm monitoring
Amazon SNS| Email notifications
Ubuntu| EC2 operating system

Application Features

- Add new notes through the web interface.
- Store notes in a PostgreSQL database.
- View previously saved notes.
- Run the application and database in separate containers.
- Persist database records using a Docker named volume.
- Access the application from different devices through the EC2 public endpoint.

AWS Infrastructure

1. VPC and Networking

- Created a custom VPC named "app-vpc".
- Created a public subnet named "app-subnet".
- Attached an Internet Gateway.
- Configured a route table for internet connectivity.
- Deployed the EC2 instance in the public subnet.

2. EC2 Instance

- Operating System: Ubuntu 24.04
- Instance Type: t3.micro
- Hosting platform for the Dockerized application.

3. Security Group

Configured inbound access:

Type| Port| Source
HTTP| 80| 0.0.0.0/0
SSH| 22| Restricted personal IP
EC2 Instance Connect| 22| AWS regional prefix list

PostgreSQL port 5432 is not exposed through the EC2 Security Group.

4. IAM Role and S3

- Attached an IAM Role to the EC2 instance.
- Used the "AmazonS3ReadOnlyAccess" managed policy.
- Verified AWS identity using AWS CLI.
- Tested S3 bucket listing and object download.
- Tested object upload and verified that the read-only role denied the operation.

5. CloudWatch and SNS

- Configured a CloudWatch alarm for EC2 CPU utilization.
- Metric: "CPUUtilization"
- Statistic: Average
- Period: 5 minutes
- Threshold: Greater than 70%
- Evaluation: 1 out of 1 datapoints
- Created an SNS Standard Topic named "app-server-alerts".
- Configured and confirmed an email subscription.
- Connected the SNS topic to the CloudWatch alarm.

When the configured CPU threshold is breached, CloudWatch can send an alert through SNS.

Docker Architecture

The application uses two main services:

Flask Web Container

- Runs the Python Flask application.
- Handles incoming HTTP requests.
- Accessible through host port 80, mapped to container port 5000.

PostgreSQL Container

- Uses the "postgres:16-alpine" image.
- Stores application notes in PostgreSQL.
- Uses a Docker named volume for persistent database storage.
- Its database port is not publicly exposed on the EC2 instance.

Data Persistence

PostgreSQL data is stored in a Docker named volume.

This allows database records to persist when containers are stopped or recreated, provided the named volume is retained.

Docker Hub Image

Application image:

"aman1030/aman-notes-app:v1"

Docker Hub: https://hub.docker.com/r/aman1030/aman-notes-app

Deployment

Prerequisites

- AWS account
- EC2 Ubuntu instance
- Docker Engine
- Docker Compose plugin
- Git
- Docker Hub image

1. Clone the Repository

git clone https://github.com/aman-pandey-devops/Docker-projects.git

2. Navigate to the Application Directory

cd Docker-projects/Flask-notes-app

3. Configure Environment Variables

Create the ".env" file according to the application's database configuration.

nano .env

Add the required database configuration values.

Important: Never commit ".env" files, passwords, AWS credentials, or private keys to GitHub.

4. Start the Application

docker compose up -d --build

5. Verify Running Containers

docker compose ps

6. Check Application Logs

docker compose logs web

7. Access the Application

Open the following URL in a browser:

http://<EC2-PUBLIC-IP>

Verification

The following checks were performed during deployment:

- Application accessed from laptop and mobile.
- Notes added through the application.
- Notes persisted and appeared across different devices.
- Flask and PostgreSQL containers verified as running.
- Database records verified in PostgreSQL.
- S3 object read access verified.
- S3 upload denied by the read-only IAM permissions.
- CloudWatch CPU alarm created.
- SNS email subscription confirmed.

Project Screenshots

Screenshots will be added in the "screenshots/" directory.

Screenshot| Description
"application-running-ss.png"| Application running in browser
"note-added-ss.png"| Note added through the application
"container-running-ss.png"| Docker containers running
"database-record-ss.png"| Notes stored in PostgreSQL
"ec2-instance-ss.png"| EC2 instance details
"vpc-architecture-ss.png"| VPC and networking resources
"security-group-ss.png"| Security Group inbound rules
"s3-read-access-ss.png"| Successful S3 object read
"s3-write-denied-ss.png"| S3 upload denied
"cloudwatch-alarm-ss.png"| CloudWatch alarm configuration
"sns-confirmed-ss.png"| Confirmed SNS subscription

Key Learning Outcomes

Through this project, I gained practical experience with:

- Building and running Docker containers.
- Managing a multi-container application using Docker Compose.
- Connecting a Flask application with PostgreSQL.
- Persistent database storage using Docker volumes.
- Deploying a containerized application on AWS EC2.
- Configuring VPC, public subnet, Internet Gateway, and Security Groups.
- Using IAM Roles for AWS access without storing long-term credentials on EC2.
- Testing S3 read-only permissions using AWS CLI.
- Monitoring EC2 CPU utilization with CloudWatch.
- Configuring SNS email notifications.

Author

Aman Pandey

GitHub: https://github.com/aman-pandey-devops

Project Repository: https://github.com/aman-pandey-devops/Docker-projects
