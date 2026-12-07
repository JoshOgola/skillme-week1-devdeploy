# DevDeploy Notes API

A simple REST API built with Python and Flask as part of the SkillMe Week 1 DevOps Internship assignment.

The project demonstrates basic Git version control, Flask application development, and Docker containerization.

## Features

- Welcome endpoint
- Retrieve a list of notes
- Application health-check endpoint
- Dockerized application deployment using Gunicorn

## Technologies Used

- Python
- Flask
- Gunicorn
- Docker
- Git and GitHub

## Project Structure

```text
skillme-week1-devdeploy-notes/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/notes` | Returns the list of notes |
| GET | `/health` | Checks application health |

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/JoshOgola/skillme-week1-devdeploy-notes-.git
cd skillme-week1-devdeploy-notes-
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

The application will be available at:

`http://localhost:8000`

## Running with Docker

### 1. Build the Docker image

```bash
docker build -t devdeploy .
```

### 2. Run the container

```bash
docker run -p 8000:8000 devdeploy
```

The API will be accessible at:

`http://localhost:8000`

## Testing the API

Use the following commands to test the endpoints:

```bash
curl http://localhost:8000/
curl http://localhost:8000/notes
curl http://localhost:8000/health
```

Expected health-check response:

```json
{
  "status": "ok"
}
```

## Notes

The notes are stored in memory. They are sample data and will reset whenever the application restarts.

## Author

Joshua Ogola

**SkillMe Week 1 DevOps Internship Project**
