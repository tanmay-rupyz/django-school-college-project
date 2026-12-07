# Project Run Guide

This guide explains how to execute and manage the already configured Django application using Docker Compose.

**Prerequisite:** Complete the initial project configuration by following `setup.md` before executing these commands.

Make sure you are inside the project root directory, where `docker-compose.yml` is located.

## Step 1: Start the Application

Execute the following command to start the Django backend and PostgreSQL containers:

```bash
docker compose up -d
```

Docker Compose will:
- Start the PostgreSQL container.
- Check PostgreSQL health.
- Start the Django backend after PostgreSQL becomes healthy.
- Apply pending Django migrations.
- Start the Django development server.

## Step 2: Verify Running Containers

Check the status of the containers:

```bash
docker compose ps
```

Both `db` and `backend` services should be running.

## Step 3: Access the Application

Open your browser:

```text
http://localhost:8000
```

If you configured a different `BACKEND_PORT` in `.env`, use that port instead.

For example:

```text
http://localhost:9000
```

## Step 4: View Application Logs

To view Django backend logs:

```bash
docker compose logs -f backend
```

To view PostgreSQL logs:

```bash
docker compose logs -f db
```

Press `Ctrl + C` to stop following the logs. The containers will continue running.

## Step 5: Stop the Application

To stop the application and remove its containers:

```bash
docker compose down
```

**Note:** This does not delete the PostgreSQL volume. Your database data remains persistent.

## Step 6: Restart the Application

To restart the existing containers:

```bash
docker compose restart
```

## Step 7: Check Container Status

```bash
docker compose ps -a
```

## Step 8: Access PostgreSQL

Open the PostgreSQL interactive terminal:

```bash
docker compose exec db psql -U admin -d studentdb
```

Useful PostgreSQL commands:

```sql
\l       -- List databases
\dt      -- List tables
\du      -- List users
\q       -- Exit PostgreSQL
```

Replace `admin` and `studentdb` with your configured database username and database name if you changed them in `.env`.

## Step 9: Execute Django Management Commands

Create a Django superuser:

```bash
docker compose exec backend python manage.py createsuperuser
```

Check migration status:

```bash
docker compose exec backend python manage.py showmigrations
```

Apply migrations manually:

```bash
docker compose exec backend python manage.py migrate
```

## Important Notes

- Execute `docker compose up -d` whenever you want to run the project.
- You do not need to rebuild the Docker image every time.
- The PostgreSQL database data is preserved when containers are stopped or removed using `docker compose down`.
- Do not use `docker compose down -v` unless you intentionally want to delete the database volume and all its stored data.
- If you modify the Django source code, Dockerfile, or dependencies, rebuild the backend image and recreate the backend container.