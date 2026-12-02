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
        Users: id, username, password, role (USER, ADMIN)
    APIs:
        CommonAPIs: register, login
        Protected APIs: admin and user apis

DJANGO BASICS:
    Creating virtual environment:
        A virtual environment in Django is an isolated, self-contained directory that holds a specific Python version and all the third-party libraries (like Django itself) needed for a single project.

        first we create virtual environment and  then we activate the virtual environment.

        create: python3 -m venv venv
        activate: source venv/bin/activate

        save installed packages to a file: 
            pip freeze > requirements.txt

        install packages from a file: 
            pip install -r requirements.txt
        Create a new Django project:
            django-admin startproject project_name . (project location, . for root directory)
        LIST of packages in the project: 
            pip freeze
        Create a new app inside the project:
            python manage.py startapp api

        Run the local development server:
            python manage.py runserver

        Database & Migrations: 
            python manage.py makemigrations
            python manage.py migrate

Django REST FRAMEWORK
    Django is a full-stack web framework that renders complete HTML pages for web browsers, while Django REST Framework (DRF) is an add-on toolkit built on top of Django to output raw data (usually JSON) for APIs.

    
    Why use DRF when we already have Django?
        While you can build a basic API using pure Django (by manually parsing requests and returning JsonResponse), it quickly becomes repetitive and error-prone as your app grows. DRF solves four major headaches:

        1. Effortless Serialization: Database models in Python cannot be sent directly over the internet. DRF provides Serializers that automatically translate complex Django ORM querysets into clean JSON—and validate incoming JSON before saving it to your database—with just a few lines of code.
        
        2. Modern Authentication: Standard Django relies heavily on browser cookies and CSRF tokens, which do not work well for native mobile apps. DRF natively supports stateless authentication methods like Token Authentication and easily integrates with JWT (JSON Web Tokens).
        
        3. Less Boilerplate Code: In standard Django, writing endpoints for Creating, Reading, Updating, and Deleting (CRUD) data requires writing multiple views and URL patterns. DRF offers ViewSets and Routers that automatically generate all standard API endpoints from a single class.
        
        4. Built-in API Features: DRF includes out-of-the-box tools that pure Django lacks for APIs, such as pagination (splitting 10,000 records into pages of 20), rate limiting (throttling), filtering, and an interactive Browsable API so you can test your endpoints directly in Chrome or Firefox without needing Postman.
        
    Serializers for GET and POST the data
        @api_view(['GET', 'POST'])
        def book_list(request):
            # --- GET: Fetch from DB -> Convert to JSON ---
            if request.method == 'GET':
                books = Book.objects.all()
                # Pass the queryset as the first argument; many=True is required for a list
                serializer = BookSerializer(books, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)

            # --- POST: Validate incoming JSON -> Save to DB ---
            elif request.method == 'POST':
                # Pass incoming JSON using the `data=` keyword argument
                serializer = BookSerializer(data=request.data)

                if serializer.is_valid():
                    serializer.save()  # Creates the new Book record in the db
                    return Response(serializer.data, status=status.HTTP_201_CREATED)

                # Returns automatic error messages (e.g., {"title": ["This field is required."]})
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        Q. is_valid checks from models by default or they have their own validation rules ? 

            Both—when you use ModelSerializer, it automatically copies most rules from your Django model, and then layers DRF's own serializer validation rules on top of them.

    
        UPDATE OPERATION (PUT/PATCH)

            from rest_framework import status
            from rest_framework.decorators import api_view
            from rest_framework.response import Response
            from .models import Book
            from .serializers import BookSerializer


            @api_view(['GET', 'PUT', 'PATCH'])
            def book_detail(request, pk):
                # 1. Fetch the existing object from the database
                try:
                    book = Book.objects.get(pk=pk)
                except Book.DoesNotExist:
                    return Response(
                        {'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND
                    )

                # --- GET: Retrieve single book ---
                if request.method == 'GET':
                    serializer = BookSerializer(book)
                    return Response(serializer.data)

                # --- PUT: Full Update (all fields required) ---
                elif request.method == 'PUT':
                    serializer = BookSerializer(book, data=request.data)
                    if serializer.is_valid():
                        serializer.save()  # Calls serializer.update() automatically
                        return Response(serializer.data)
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

                # --- PATCH: Partial Update (only changed fields required) ---
                elif request.method == 'PATCH':
                    # Notice `partial=True`
                    serializer = BookSerializer(book, data=request.data, partial=True)
                    if serializer.is_valid():
                        serializer.save()  # Updates only the provided fields
                        return Response(serializer.data)
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

            from rest_framework import serializers
            from .models import Book


            class BookSerializer(serializers.ModelSerializer):

                class Meta:
                    model = Book
                    fields = ['id', 'title', 'author', 'published_year']

                # Overriding update() for manual control when serializer.save() is called
                def update(self, instance, validated_data):
                    # 1. Update each field: use new value if provided, otherwise keep old `instance` value
                    # (Using .get() with fallback is essential so PATCH requests don't break!)
                    instance.title = validated_data.get('title', instance.title)
                    instance.author = validated_data.get('author', instance.author)
                    instance.published_year = validated_data.get(
                        'published_year', instance.published_year
                    )

                    # 2. Add any custom manual logic here
                    # Example: automatically capitalize the title on every update
                    instance.title = instance.title.title()

                    # 3. Save the updated instance to the database and return it
                    instance.save()
                    return instance

Serialization (translators):
    it refers to Converting complex python objects to JSON, because we cant directly send python complex objects to response.

    we can use manual serializers / serializers to serialize the data.

    def studentView(request):
        students=Student.objects.all()
        student_list=list(students.values()) //manually seralized data 
        return JsonResponse(student_list, safe=false);

    on returning anything, django expects a dictionary, but when we send something else, "safe=false" must be true.

    Django-Rest-Framework-Serializers:
         class BookSerializer(serializers.ModelSerializer):
            class Meta:
                model = Book
                fields = ['id', 'title', 'author', 'published_year']

    renaming the old fields:
        from rest_framework import serializers
        from .models import Book


        class BookSerializer(serializers.ModelSerializer):
            # New JSON key name = FieldType(source='actual_model_attribute')
            book_title = serializers.CharField(source='title')
            written_by = serializers.CharField(source='author')

            class Meta:
                model = Book
                # List the NEW field names here instead of the old ones
                fields = ['id', 'book_title', 'written_by']

Deserialization:
    Json == > QuerySet / python objects

Commonly used Decorators in python:

    1. Function-Based API View Decorators

        When writing APIs using regular functions instead of classes, you use these decorators from rest_framework.decorators:

        • @api_view(['GET', 'POST']): The core DRF decorator. It turns a regular Django function into a DRF API view, giving you access to request.data (parsed JSON), Response(...), automatic HTTP 405 Method Not Allowed handling, and the interactive Browsable API UI.
        
        • @permission_classes([IsAuthenticated]): Restricts who can access the endpoint (e.g., logged-in users only, admins only, or read-only for guests).
        
        • @authentication_classes([TokenAuthentication]): Specifies how DRF should identify the user for that specific endpoint (e.g., Token, JWT, or Session authentication).
        
        • @throttle_classes([UserRateThrottle]): Applies rate limiting to prevent abuse (e.g., limiting a user to 100 requests per hour on that endpoint).
        
        • @parser_classes([JSONParser]): Controls what incoming data formats the view accepts (such as JSON, form data, or file uploads).


    2. Class-Based ViewSet Decorator (@action)

        When using DRF's ModelViewSet, standard CRUD endpoints (list, create, retrieve, update, destroy) are generated automatically. When you need a custom endpoint inside a ViewSet, you use @action:

        • @action(detail=True, methods=['post']): Adds a custom route to a ViewSet.
        • detail=True creates a URL for a single object (e.g., /books/5/publish/).
        • detail=False creates a URL for the whole collection (e.g., /books/recent/).


APIVIEW in Django
    from rest_framework import status
    from rest_framework.permissions import IsAuthenticatedOrReadOnly
    from rest_framework.response import Response
    from rest_framework.views import APIView
    from .models import Book
    from .serializers import BookSerializer


    # 1. Collection Endpoint: /books/
    class BookListCreateAPIView(APIView):
        # Optional: Set permissions directly as class attributes
        permission_classes = [IsAuthenticatedOrReadOnly]

        def get(self, request):
            books = Book.objects.all()
            serializer = BookSerializer(books, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        def post(self, request):
            serializer = BookSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # 2. Single-Object Endpoint: /books/<int:pk>/
    class BookDetailAPIView(APIView):
        # Helper method to avoid repeating try/except in every method
        def get_object(self, pk):
            try:
                return Book.objects.get(pk=pk)
            except Book.DoesNotExist:
                return None

        def get(self, request, pk):
            book = self.get_object(pk)
            if not book:
                return Response(
                    {'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = BookSerializer(book)
            return Response(serializer.data)

        def put(self, request, pk):
            book = self.get_object(pk)
            if not book:
                return Response(
                    {'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = BookSerializer(book, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        def patch(self, request, pk):
            book = self.get_object(pk)
            if not book:
                return Response(
                    {'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = BookSerializer(book, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        def delete(self, request, pk):
            book = self.get_object(pk)
            if not book:
                return Response(
                    {'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND
                )

            book.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

Create Indexing in Django
    from django.db import models


    class Book(models.Model):
        title = models.CharField(max_length=100)
        author = models.CharField(max_length=100)
        published_year = models.IntegerField()
        is_published = models.BooleanField(default=True)

        class Meta:
            indexes = [
                # 1. Single-field index with a custom name
                models.Index(fields=['title'], name='book_title_idx'),
                # 2. Composite index (speeds up queries filtering by BOTH author and year)
                models.Index(
                    fields=['author', 'published_year'], name='author_year_idx'
                ),
                # 3. Descending index (speeds up `Book.objects.order_by('-published_year')`)
                models.Index(fields=['-published_year'], name='year_desc_idx'),
                # 4. Partial/Conditional index (only indexes active/published books to save space)
                models.Index(
                    fields=['title'],
                    name='published_books_idx',
                    condition=models.Q(is_published=True),
                ),
            ]
Meta Class in Models:
    The Meta class inside a Django model is an inner configuration class used to define model-level metadata—everything about the database table as a whole rather than individual columns.

    from django.db import models


    class Book(models.Model):
        # --- Database Columns (Fields) ---
        title = models.CharField(max_length=100)
        author = models.CharField(max_length=100)
        published_year = models.IntegerField()

        # --- Table-Level Settings (Metadata) ---
        class Meta:
            db_table = 'library_books'  # Custom SQL table name
            ordering = ['-published_year', 'title']  # Default sort order
            verbose_name = 'Book'  # Singular name in Django Admin
            verbose_name_plural = 'Books'  # Plural name in Django Admin
            indexes = [
                models.Index(fields=['author']),  # Database indexes
            ]
            constraints = [
                models.UniqueConstraint(
                    fields=['title', 'author'], name='unique_book_author'
                )
            ]

What is SQLite?
    SQLite is a lightweight database system.

    It stores your database in a single file on your computer.


MIXINS in DRF:
    mixins are reusable code in OOPS

    adds CRUD to VIEWS:
        LIstmodelmixin, createModelMixin,RetrieveMOdel mixin, destroyMOdelMixin

    create class based view and extend mixins
        class Employees (mixins,generics.GenericAPIview)

What a Generic is
    Generic View is a ready-made Python class that already knows how to perform certain API operations.

    See all courses.
    See one course.
    Create a course.
    Update a course.
    Delete a course.

    from rest_framework.generics import (
        ListCreateAPIView,
        RetrieveUpdateDestroyAPIView
    )

    from .models import Course
    from .serializers import CourseSerializer


    class CourseListCreateView(ListCreateAPIView):

        queryset = Course.objects.all()

        serializer_class = CourseSerializer


    class CourseDetailView(RetrieveUpdateDestroyAPIView):

        queryset = Course.objects.all()

        serializer_class = CourseSerializer

NESTED SERIALIZERS:
    
    class Course(models.Model):
        course_name = models.CharField(max_length=150)
    
    class Student(models.Model):
        student_Name = models.CharField(max_length=100)

        course = models.ForeignKey(
            Course,
            on_delete=models.CASCADE,
            related_name='students'
        )

    
    Use an already-defined CourseSerializer

        class CourseSerializer(serializers.ModelSerializer):

            class Meta:
                model = Course
                fields = ['id', 'course_name']


        class StudentSerializer(serializers.ModelSerializer):

            course = CourseSerializer(read_only=True)

            class Meta:
                model = Student
                fields = [
                    'id',
                    'student_Name',
                    'course'
                ]
        
    Define CourseSerializer inside StudentSerializer

        class StudentSerializer(serializers.ModelSerializer):

            class CourseNestedSerializer(serializers.ModelSerializer):

                class Meta:
                    model = Course
                    fields = ['id', 'course_name']

            course = CourseNestedSerializer(read_only=True)

            class Meta:
                model = Student
                fields = [
                    'id',
                    'student_Name',
                    'course'
                ]
        
        