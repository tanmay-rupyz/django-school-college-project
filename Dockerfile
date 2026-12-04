
# Step 1: Select Python base image
FROM python:3.12-slim

# Step 2: Set working directory
WORKDIR /app

# Step 3: Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Step 4: Copy requirements file
COPY requirements.txt .

# Step 5: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 6: Copy Django project files
COPY . .

# Step 7: Expose Django port
EXPOSE 8000

# Step 8: Start Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
