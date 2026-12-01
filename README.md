Project Flow

Create Environment Variable: 
    python3 -m venv venv
    source venv/bin/activate
Install Django
    pip install django
Create project and apps: 
    django-admin startproject preparecollegeproject .
    python manage.py startapp app_name

    after installing app, register it under settings.py (installed apps)
Run the project
    first we run the project and run migration commands,
    initially we running migration commands because django have some default tables
        - django_admin_log , auth_user, auth_group, django_content_type, django_session

    MAKE MIGRATION
        python manage.py makemigrations 
        ==> Detects changes in your Django models and generates migration files.
    MIGRATE
        python manage.py migrate
        ==>Applies the generated migration files to your actual database.


PROJECT ARCHITECTURE


    Models 
        Students: id, createdAt, updatedAt, student_Name, enrollmentDate ,batch, enrollmentNumber, courseId
        Course: id, createdAt, updatedAt, course_name