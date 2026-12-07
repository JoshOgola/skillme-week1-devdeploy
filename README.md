# DevDeploy – Notes API

A simple REST API built with Python and Flask as part of the SkillMe Week 1 DevOps Internship assignment.

This project demonstrates fundamental DevOps practices, including Git version control, Flask application development, Docker containerization, and deploying a web application using Gunicorn.

## Project Overview

DevDeploy is a lightweight Notes API that allows users to retrieve a welcome message, access a list of sample notes, and check application health through HTTP endpoints.

The application is containerized using Docker to ensure consistent execution across different environments.

## Project Objectives

- Build a simple web application using Python and Flask.
- Practise Git version control and GitHub repository management.
- Understand Docker images and containers.
- Create a Dockerfile to package an application.
- Deploy a containerized application.
- Understand port mapping and container networking.
- Use Gunicorn as a production-oriented WSGI server.
- Document the application setup and deployment process.

## Features

- Welcome endpoint.
- Retrieve a list of notes.
- Application health-check endpoint.
- In-memory sample notes storage.
- Dockerized application deployment.
- Gunicorn application server.
- Container logging and management.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| Flask | Web application framework |
| Gunicorn | WSGI application server |
| Docker | Application containerization |
| Git | Version control |
| GitHub | Source code hosting |

## Project Structure

```text
skillme-week1-devdeploy/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

### File Descriptions

- `app.py` – Contains the Flask application and API endpoints.
- `requirements.txt` – Lists the Python dependencies.
- `Dockerfile` – Defines the instructions for building the Docker image.
- `.dockerignore` – Specifies files and directories excluded from the Docker build context.
- `.gitignore` – Specifies files and directories Git should ignore.
- `README.md` – Provides project documentation and deployment instructions.

## API Endpoints

The application provides three HTTP GET endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/notes` | Returns the list of notes |
| GET | `/health` | Checks application health |

### Sample API Responses

**1. Welcome Endpoint**

Request:

```http
GET /
```

Response:

```json
{
  "message": "Welcome to DevDeploy Notes API!",
  "project": "SkillMe Week 1 DevOps Internship"
}
```

**2. Notes Endpoint**

Request:

```http
GET /notes
```

Response:

```json
[
  {
    "content": "Learn Git basics",
    "id": 1
  },
  {
    "content": "Build my first Docker container",
    "id": 2
  },
  {
    "content": "Complete SkillMe Week 1 assignment",
    "id": 3
  }
]
```

**3. Health Endpoint**

Request:

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

All three endpoints have been tested successfully and returned HTTP `200 OK`.

## Getting Started

### Prerequisites

Ensure the following tools are installed:

- Python 3
- pip
- Git
- Docker Desktop or Docker Engine

### 1. Clone the Repository

```bash
git clone https://github.com/JoshOgola/skillme-week1-devdeploy.git
```

Navigate into the project directory:

```bash
cd skillme-week1-devdeploy
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application Locally

```bash
python app.py
```

The application will be accessible at:

`http://localhost:8000`

Test the endpoints using your browser or curl:

```bash
curl http://localhost:8000/
curl http://localhost:8000/notes
curl http://localhost:8000/health
```

## Running with Docker

### 1. Build the Docker Image

From the project root directory, run:

```bash
docker build -t devdeploy .
```

### 2. Run the Docker Container

```bash
docker run -d -p 8000:8000 --name devdeploy devdeploy
```

The application will be accessible at:

`http://localhost:8000`

### 3. Verify the Running Container

```bash
docker ps
```

### 4. View Container Logs

```bash
docker logs devdeploy
```

### 5. Test the Containerized Application

```bash
curl http://localhost:8000/
curl http://localhost:8000/notes
curl http://localhost:8000/health
```

All three endpoints should return HTTP `200 OK`.

### 6. Stop the Container

```bash
docker stop devdeploy
```

### 7. Remove the Container

```bash
docker rm devdeploy
```

## Docker Configuration

The application uses Gunicorn as its WSGI server when running inside Docker.

Gunicorn is configured to listen on:

```text
0.0.0.0:8000
```

This allows the application to accept incoming connections through Docker's port mapping.

The Docker container uses port `8000`, mapped to port `8000` on the host machine.

## Verification and Testing

The following tests have been performed successfully:

- Docker image built successfully using `docker build`.
- Docker container started successfully.
- Gunicorn started successfully inside the container.
- Application confirmed listening on `0.0.0.0:8000`.
- Welcome endpoint (`GET /`) returned HTTP 200.
- Notes endpoint (`GET /notes`) returned HTTP 200.
- Health endpoint (`GET /health`) returned HTTP 200.
- Container logs confirmed successful Gunicorn startup.

## Notes and Limitations

- Notes are stored in memory.
- The sample notes are not permanently stored.
- Notes reset whenever the application restarts.
- No external database is configured.
- The project focuses on basic application development, version control, containerization, and deployment.

## What I Learned

Through this project, I gained practical experience in:

- Creating and managing Git repositories.
- Writing meaningful Git commit messages.
- Building a REST API with Flask.
- Managing Python application dependencies.
- Understanding Docker images and containers.
- Writing a Dockerfile and using a `.dockerignore` file.
- Building and running Docker containers.
- Mapping container ports to host ports.
- Reading container logs and verifying application behaviour.
- Running a Flask application using Gunicorn.

## Author

**Joshua Ogola**

SkillMe Week 1 DevOps Internship Project.

GitHub: https://github.com/JoshOgola

---

*Built as part of the SkillMe Week 1 DevOps Internship assignment.*
