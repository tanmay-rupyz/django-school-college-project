# Project Setup Guide

This guide explains how to configure and run the Django application using Docker and PostgreSQL for the first time.

## Prerequisites

Make sure the following software is installed:

- Git
- Docker
- Docker Compose (Docker Compose V2)

## Step 1: Clone the Repository

Clone the project repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd <PROJECT_DIRECTORY>
```

## Step 2: Configure Environment Variables

Create your `.env` file using the provided example:

```bash
cp .env.example .env
```

Open `.env` and configure your Django and PostgreSQL settings.

```env
# Django settings
SECRET_KEY=your-django-secret-key
DEBUG=True

# Backend settings
BACKEND_PORT=8000
BACKEND_CONTAINER_PORT=8000

# PostgreSQL settings
POSTGRES_IMAGE=postgres:17
DB_NAME=studentdb
DB_USER=admin
DB_PASSWORD=admin123
DB_HOST=db
DB_PORT=5432

# Docker image settings
BACKEND_IMAGE=college-project:latest

# PostgreSQL health check settings
DB_HEALTHCHECK_INTERVAL=5s
DB_HEALTHCHECK_TIMEOUT=5s
DB_HEALTHCHECK_RETRIES=5
```

## Step 3: Build the Django Docker Image

Make sure you are in the project root directory, where the Dockerfile is located.

Execute:

```bash
docker build -t college-project:latest .
```

This command builds the Django application image locally using the Dockerfile.

The image will be named `college-project:latest`.

Verify the image:

```bash
docker images
```

## Step 4: Start Docker Compose

Execute:

```bash
docker compose up -d
```

Docker Compose will:

1. Pull the PostgreSQL image if it is not available locally.
2. Create the PostgreSQL container.
3. Create the persistent PostgreSQL volume.
4. Wait for PostgreSQL to become healthy.
5. Create the Django backend container using your locally built image.
6. Apply Django migrations.
7. Start the Django development server.

## Step 5: Verify Containers

Check running containers:

```bash
docker compose ps
```

## Step 6: Access the Application

Open your browser:

```text
http://localhost:8000
```

If you configured a different `BACKEND_PORT` in `.env`, use that port instead.

Example:

```text
http://localhost:9000
```

## Setup Complete

Your Django application and PostgreSQL database are now configured and running through Docker Compose.

For subsequent executions, refer to `run.md`.