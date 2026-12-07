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
git clone https://github.com/tanmay-rupyz/django-school-college-project.git
```

Navigate into the project directory:

```bash
cd django-school-college-project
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

## Step 7: Import Postman Collection and Configure Vault

The project includes a Postman collection containing API requests for testing the Django application.

### 1. Import the Postman Collection

1. Open Postman.
2. Click **Import**.
3. Select **Files**.
4. Navigate to the cloned project directory.
5. Open the `postman` folder.
6. Select `college-project.postman_collection.json`.
7. Click **Import**.

The project API collection will now appear in your Postman workspace.

### 2. Configure Postman Vault Variables

Two authentication tokens are required to test all the APIs:

| Vault variable | Purpose |
|---|---|
| `adminToken` | Authentication token for Admin APIs |
| `studentToken` | Authentication token for Student APIs |

You must obtain these tokens by logging in through the corresponding APIs.

**Generate the Admin token:**

1. Start the project using the instructions in `run.md`.
2. Open the imported Postman collection.
3. Find and execute the Admin Login API.
4. Enter the Admin login credentials.
5. Click **Send**.
6. Copy the authentication token from the response.

**Generate the Student token:**

1. Find and execute the Student Login API.
2. Enter the Student login credentials.
3. Click **Send**.
4. Copy the authentication token from the response.

### 3. Save Tokens in Postman Vault

Open Postman's **Vault** (Local Vault) and add these two secrets:

| Key | Value |
|---|---|
| `adminToken` | Token received from Admin Login |
| `studentToken` | Token received from Student Login |

Make sure the key names match exactly, including capitalization.

If the collection uses `{{vault:adminToken}}` and `{{vault:studentToken}}`, these secrets can be referenced directly in the requests.

If the collection instead uses `{{adminToken}}` and `{{studentToken}}`, open the collection's **Variables** section, mark the corresponding variables as **Secure**, and link each variable to its matching Vault secret.

**Important:** Do not put actual authentication tokens in the exported Postman collection or commit them to GitHub. Each user should generate and configure their own tokens.

### Setup Complete

The Postman collection is imported and the required authentication tokens are configured. You can now use the collection to test the project APIs.

## Setup Complete

Your Django application and PostgreSQL database are now configured and running through Docker Compose.

For subsequent executions, refer to `run.md`.