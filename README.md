# Docker-Compose-App

## Project Goal
A multi-container app with a frontend (Nginx), backend (Flask), and MySQL database orchestrated via Docker Compose.

## Folder Structure
```
Docker-Compose-App/
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── db/
│   └── data.sql
├── frontend/
│   ├── Dockerfile
│   └── index.html
└── docker-compose.yml
```

## Step-by-step Setup
1. Install Docker Desktop.
2. From the project root, run:
   ```
   docker-compose up --build
   ```
3. Wait for MySQL to initialize (it uses `db/data.sql` to create DB and data).
4. Visit:
   - Frontend: http://localhost:8080
   - Backend: http://localhost:5000

## Troubleshooting
- Backend can't connect to DB -> ensure hostname is `db` (service name), not `localhost`.
- MySQL init scripts not executed -> check that `db/data.sql` is mounted under `/docker-entrypoint-initdb.d`.
- Port conflicts -> change host ports in `docker-compose.yml`.

## Interview Questions
1. Explain how Docker Compose networking works.
2. What does `depends_on` do and what does it not guarantee?
3. How would you add environment-specific configuration (dev/prod) to Compose?
4. How do you persist database data across restarts?
