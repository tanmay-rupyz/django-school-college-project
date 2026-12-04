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

        @classMethod (static method==> common to class)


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
        

AUTHENTICATION IN DJANGO

    We'll use:
    - Normal Django User model (no AbstractUser).
    - Django REST Framework APIView only.
    - JWT access token only.
    - Access token validity: 1 hour.
    - Three roles: ADMIN, COURSE_MANAGER, STUDENT.
    - Separate Course and Student apps.
    - Common Register and Login APIs.

1. Overall architecture
    project/
    │
    ├── core/
    │   ├── settings.py
    │   └── urls.py
    │
    ├── accounts/
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   ├── authentication.py
    │   ├── permissions.py
    │   └── urls.py
    │
    ├── course/
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   └── urls.py
    │
    └── student/
        ├── models.py
        ├── serializers.py
        ├── views.py
        └── urls.py

2. Registration flow
    Client sends registration request

    POST /api/auth/register/

    Username + Password
    RegisterView (APIView)

    Receives request data
    RegisterSerializer

    Validates username and password
    User.objects.create + password hashing

    Saves user in database
    Registration successful

    Default role: STUDENT
    Registration request
    POST /api/auth/register/
    {
        "username": "rahul",
        "password": "Rahul@12345"
    }

    The user is saved with the default role STUDENT.

    Important: Do not accept the role directly from a public registration request. Otherwise, someone could register as ADMIN.

3. Login flow
    Client sends login request

    POST /api/auth/login/

    Username + Password
    LoginView (APIView)

    Calls LoginSerializer
    LoginSerializer

    Finds user and checks hashed password
    Generate JWT Access Token

    Contains user_id, username, role and expiry
    Return Access Token

    Valid for 1 hour
    Login request
    POST /api/auth/login/
    {
        "username": "rahul",
        "password": "Rahul@12345"
    }
    Login response
    {
        "access": "YOUR_JWT_ACCESS_TOKEN",
        "username": "rahul",
        "role": "STUDENT"
    }
    We are not generating a refresh token.

4. Authentication vs Authorization
    These are two different concepts. Understand this distinction carefully.
    Concept	Meaning	Example
    Authentication	Who are you?	Is this Rahul?
    Authorization	What can you access?	Can Rahul create a course?
    Authentication verifies identity. Authorization checks permissions.

5. How JWT authentication works on every API request
    Suppose Rahul wants to access:
    GET /api/courses/
    He sends this header:
    Authorization: Bearer YOUR_ACCESS_TOKEN
    The request goes through this process:
    Client sends JWT

    CustomJWTAuthentication

    Verifies token signature and expiration

    Reads user_id from token

    Fetches user from User table

    Sets request.user

    Permission class checks user's role
    Allowed
    View executes
    If the token is invalid or expired, the request gets 401 Unauthorized.

    If the user is authenticated but doesn't have the required role, the request gets 403 Forbidden.

6. Role-based authorization at view level
    This is where we control which role can access a particular API.

    Create accounts/permissions.py:
    from rest_framework.permissions import BasePermissionclass HasRole(BasePermission):    allowed_roles = []    def has_permission(self, request, view):        return (            request.user.is_authenticated            and request.user.role in self.allowed_roles        )class IsAdmin(HasRole):    allowed_roles = ['ADMIN']class IsCourseManager(HasRole):    allowed_roles = ['ADMIN', 'COURSE_MANAGER']class IsStudent(HasRole):    allowed_roles = ['ADMIN', 'STUDENT']
    Example: Course views
    course/views.py
    from rest_framework.views import APIViewfrom rest_framework.response import Responsefrom accounts.permissions import IsCourseManagerclass CourseView(APIView):    permission_classes = [IsCourseManager]    def get(self, request):        return Response({            'message': 'Course list'        })    def post(self, request):        return Response({            'message': 'Course created'        })
    Here:
    permission_classes = [IsCourseManager]
    means only ADMIN and COURSE_MANAGER can access this view.
    Example: Student views
    student/views.py
    from rest_framework.views import APIViewfrom rest_framework.response import Responsefrom accounts.permissions import IsStudentclass StudentView(APIView):    permission_classes = [IsStudent]    def get(self, request):        return Response({            'message': 'Student list'        })
    Only ADMIN and STUDENT can access this view.

7. Role-based authorization at URL level (global level)
    You asked about applying role-based authentication globally through urls.py.

    There is an important distinction:

    Django URL configuration does not have a built-in permission_classes setting. You normally apply permissions through views or DRF settings.

    For global authentication, use settings.py.
    settings.py
    REST_FRAMEWORK = {    'DEFAULT_AUTHENTICATION_CLASSES': [        'accounts.authentication.CustomJWTAuthentication',    ],    'DEFAULT_PERMISSION_CLASSES': [        'rest_framework.permissions.IsAuthenticated',    ],}
    This makes all DRF API views require a valid JWT by default.

    You can override it for public views:
    permission_classes = [AllowAny]
    For example, registration and login.
    Can we apply role restrictions globally?
    Yes, using a custom default permission class.

    For example, if every API in the Course app should require ADMIN or COURSE_MANAGER, you can create a permission class and apply it to each view.

    But settings.py applies defaults across the whole project, not separately to each URL prefix.

    For different role rules per app, view-level permissions are generally the clearer approach.

8. Example role permission matrix
    Here is one possible permission design for your project:
    API	ADMIN	COURSE_MANAGER	STUDENT
    Register	Yes	Yes	Yes
    Login	Yes	Yes	Yes
    View Courses	Yes	Yes	Yes
    Create Course	Yes	Yes	No
    Update Course	Yes	Yes	No
    Delete Course	Yes	No	No
    View Students	Yes	Yes	Yes
    Create Student	Yes	No	No
    This is an example policy. We can adjust it to your actual business requirements.

9. URL structure
    Your core/urls.py:
    from django.urls import path, includeurlpatterns = [    path('api/auth/', include('accounts.urls')),    path('api/courses/', include('course.urls')),    path('api/students/', include('student.urls')),]
    Your routes remain separated by responsibility.
    URL	Purpose
    /api/auth/register/	Common registration
    /api/auth/login/	Common login
    /api/courses/	Course APIs
    /api/students/	Student APIs
10. Important security points
    1. Never store raw passwords. Use make_password() and check_password().
    2. Never allow public registration to choose ADMIN role.
    3. Validate the JWT signature and expiration on every protected request.
    4. Check the user's current account status before allowing access.
    5. Use HTTPS in production.
    6. A one-hour JWT remains valid until expiry unless you implement token revocation or another invalidation mechanism.
    One extra point about your plain User model: Your custom authentication class must return a user object with is_authenticated, is_active, and other properties required by your permission checks. Your current implementation should also check that the user is active before returning it.
11. Test your understanding
    1. A user sends a valid JWT but has the STUDENT role. The endpoint only allows ADMIN. What response should they receive?
    200 OK
    401 Unauthorized
    403 Forbidden

    2. Where should the default JWT authentication class be configured?
    settings.py
    models.py
    urls.py

    3. What does request.user represent after successful JWT authentication?
    The JWT string
    The authenticated user object
    The serializer

    Submit answers
    The main idea to remember: JWT authentication identifies the user, and role-based permissions decide what that user can do. Keep authentication common in accounts, and apply the appropriate permissions to Course and Student views.







from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError

from accounts.models import User


class TestJWTView(APIView):

    # We are handling JWT manually in this view.
    authentication_classes = []
    permission_classes = []

    def get(self, request):

        # Step 1: Extract Authorization header
        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return Response(
                {'error': 'Authorization header missing'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Step 2: Extract token
        parts = auth_header.split()

        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return Response(
                {'error': 'Invalid Authorization header'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        token = parts[1]

        try:
            # Step 3: Validate JWT
            access_token = AccessToken(token)

            # Step 4: Extract claims
            user_id = access_token.get('user_id')

            if user_id is None:
                return Response(
                    {'error': 'User ID missing from token'},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            # Step 5: Retrieve user from database
            user = User.objects.get(id=user_id)

            # Step 6: Return user information
            return Response({
                'id': user.id,
                'username': user.username,
                'role': user.role
            })

        except TokenError:
            return Response(
                {'error': 'Invalid or expired token'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_401_UNAUTHORIZED
            )


Debugging in Django

    Start debugging
        1. Open the Run and Debug panel (Ctrl + Shift + D).
        2. Select Django Debugger.
        3. Press F5.
        4. Django development server starts in debug mode.


Routers in Django and Django REST Framework
In Django, routers are used to automatically generate URL patterns for API endpoints.

Routers are especially useful when working with Django REST Framework (DRF) ViewSets.

Let's understand what they are, why we need them, and how they work.
1. First, understand the problem without routers
Suppose you are developing a Student Management API.

You want to perform these operations:
HTTP Method	URL	Operation
GET	/students/	Get all students
POST	/students/	Create a student
GET	/students/1/	Get student by ID
PUT	/students/1/	Update student
PATCH	/students/1/	Partially update student
DELETE	/students/1/	Delete student

Without routers, you generally define URL patterns manually.

For example:

students/views.py
from rest_framework.views import APIViewfrom rest_framework.response import Responseclass StudentListAPIView(APIView):    def get(self, request):        return Response({"message": "Get all students"})    def post(self, request):        return Response({"message": "Create student"})class StudentDetailAPIView(APIView):    def get(self, request, pk):        return Response({"message": f"Get student {pk}"})    def put(self, request, pk):        return Response({"message": f"Update student {pk}"})    def delete(self, request, pk):        return Response({"message": f"Delete student {pk}"})



students/urls.py
from django.urls import pathfrom .views import StudentListAPIView, StudentDetailAPIViewurlpatterns = [    path(        'students/',        StudentListAPIView.as_view()    ),    path(        'students/<int:pk>/',        StudentDetailAPIView.as_view()    ),]



Here, we manually define URLs and connect them to views.

As the application grows, managing many API endpoints manually becomes repetitive.

This is where DRF routers become useful.

2. What is a router?
A router is a component in Django REST Framework that automatically generates URL patterns for ViewSets.

Instead of manually defining every URL, you register your ViewSet with a router.

The router automatically creates URLs for supported operations.
Without router
You manually define URL patterns
Connect URLs to views

With router
Register ViewSet with router
Router automatically generates URLs

3. What is a ViewSet?
Before understanding routers practically, you need to understand ViewSets.

In DRF, a ViewSet is a class that groups multiple related API operations into one class.

For example, instead of creating separate methods in different APIView classes, you can use one ModelViewSet.

students/views.py
from rest_framework.viewsets import ModelViewSetfrom .models import Studentfrom .serializers import StudentSerializerclass StudentViewSet(ModelViewSet):    queryset = Student.objects.all()    serializer_class = StudentSerializer



That's it!

ModelViewSet already provides implementations for:
Action	HTTP Method	Purpose
list()	GET	Get all students
create()	POST	Create student
retrieve()	GET	Get student by ID
update()	PUT	Update student
partial_update()	PATCH	Partially update student
destroy()	DELETE	Delete student

You don't need to write these methods yourself unless you want to customize their behavior.
4. How to use a router
Now let's connect the ViewSet with a router.

students/urls.py
from rest_framework.routers import DefaultRouterfrom .views import StudentViewSetrouter = DefaultRouter()router.register(    'students',    StudentViewSet,    basename='student')urlpatterns = router.urls



Let's understand each line.

Step 1: Import DefaultRouter
from rest_framework.routers import DefaultRouter



Imports the router provided by DRF.

Step 2: Create a router object
router = DefaultRouter()



Creates a router instance.

Step 3: Register your ViewSet
router.register(    'students',    StudentViewSet,    basename='student')



Three things are provided:
- 'students': URL prefix.
- StudentViewSet: ViewSet that handles requests.
- basename='student': Base name used for generating URL names.
Step 4: Generate URL patterns
urlpatterns = router.urls



The router generates URL patterns automatically.
5. What URLs will the router generate?
For the above registration:
router.register(    'students',    StudentViewSet,    basename='student')



The router generates:
Generated URL	HTTP Method	ViewSet action
/students/	GET	list()
/students/	POST	create()
/students/{pk}/	GET	retrieve()
/students/{pk}/	PUT	update()
/students/{pk}/	PATCH	partial_update()
/students/{pk}/	DELETE	destroy()

Notice something important:

You registered just one ViewSet, but the router generated multiple URL patterns.

That's the main benefit of routers.
6. How to connect app URLs with project URLs
Suppose your project structure is:
preparecollegeproject/
│
├── preparecollegeproject/
│   ├── settings.py
│   └── urls.py
│
├── students/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── courses/
│
└── manage.py


In your main project urls.py:
from django.urls import path, includeurlpatterns = [    path(        'api/',        include('students.urls')    ),]



Now your actual endpoints become:
GET     /api/students/
POST    /api/students/

GET     /api/students/1/
PUT     /api/students/1/
PATCH   /api/students/1/
DELETE  /api/students/1/


Complete request flow
Postman

GET /api/students/

Project urls.py

include('students.urls')

Students router

Matches /students/

StudentViewSet

Calls list()

StudentSerializer and Database

Fetch student records and return JSON.


7. Types of routers in DRF
DRF provides two commonly used routers.
1. SimpleRouter
from rest_framework.routers import SimpleRouterrouter = SimpleRouter()



- Automatically generates standard ViewSet URLs.
- Does not generate an API root page.

2. DefaultRouter
from rest_framework.routers import DefaultRouterrouter = DefaultRouter()



- Generates standard ViewSet URLs.
- Also generates an API root endpoint.
- Provides a browsable API root listing registered endpoints.









django-rest-framework.org


Which one should you use?

For most learning and development projects, DefaultRouter is a good choice.

8. Important: APIView vs ViewSet vs Router
This is something you should clearly understand.
Feature	APIView	ViewSet	Router
Purpose	Handle HTTP requests	Group related API actions	Generate URL patterns
Defines API logic	Yes	Yes	No
Handles GET/POST	Manually	Through actions	No
Generates URLs	No	No	Yes
Works without router	Yes	Yes, with manual URL mapping	N/A

Important distinction:
- APIView does not require a router.
- ViewSet can work without a router if you manually map its actions.
- Router is primarily used to automatically connect ViewSets to URLs.
9. Bonus: What if you want a custom API endpoint?
Suppose you want an additional endpoint:
GET /api/students/active/


You can use @action inside your ViewSet.
from rest_framework.decorators import actionfrom rest_framework.response import Responseclass StudentViewSet(ModelViewSet):    queryset = Student.objects.all()    serializer_class = StudentSerializer    @action(detail=False, methods=['get'])    def active(self, request):        students = self.queryset.filter(is_active=True)        serializer = self.get_serializer(students, many=True)        return Response(serializer.data)



Parsers in Django REST Framework (DRF)
    In Django REST Framework, parsers are responsible for converting incoming request data into Python data structures that your Django application can understand.

    In simple words:

    When a client (Postman, frontend, mobile app) sends data to your API, parsers help Django understand the format of that data.

    Renderers IN DRF

        In Django REST Framework, renderers are responsible for converting Python data into a format that can be sent as an HTTP response to the client.
        In simple words:
        - Parsers handle incoming request data.
        - Renderers handle outgoing response data.

        In Django REST Framework (DRF), parsers and renderers perform opposite jobs. A parser handles incoming data sent by the client to the server. When a client sends a request containing data in its body, such as JSON, form data, or a file, the parser reads that data and converts it into Python data structures so that the view can access it through request.data. For example, when Postman sends a JSON request with Content-Type: application/json, DRF uses JSONParser to convert the JSON into Python data.

        A renderer, on the other hand, handles outgoing data sent by the server to the client. After the view processes the request and creates a response using DRF's Response class, the renderer converts the Python data into a format that the client can understand. For example, if a view returns Response({"name": "Rahul"}), DRF uses JSONRenderer to convert that Python dictionary into a JSON response.

    Types of Renderer:
        Types of renderers in DRF
            1. JSONRenderer
                JSONRenderer converts Python data, such as dictionaries and lists, into JSON format. It is the most commonly used renderer when developing REST APIs because JSON is lightweight, easy to understand, and supported by almost all frontend applications and mobile applications.
            2. BrowsableAPIRenderer
                BrowsableAPIRenderer displays API responses in a user-friendly HTML interface directly in the browser. It provides an interactive interface where developers can view API responses and, depending on the endpoint, submit requests using forms.
            
            3. TemplateHTMLRenderer
                TemplateHTMLRenderer renders the response using a Django HTML template. Instead of returning JSON, it passes data to a template and generates an HTML page.
            
Serializer fields
    Each field in a Form class is responsible not only for validating data, but also for "cleaning" it — normalizing it to a consistent format.


Q. if we are defining own rules to define the fields, how will the validation occur at model level
    Notice something important:
        - Model allows username up to 150 characters.
        - Serializer allows username up to 100 characters.
        - Model allows any integer age.
        - Serializer allows age only from 18 onwards.
    
    What if we want model-level validation also?
        Django provides a method called full_clean().

        It performs:
        1. clean_fields() – validates individual model fields.
        2. clean() – runs custom model-level validation.
        3. validate_unique() – checks uniqueness rules.
        4. validate_constraints() – checks model constraints.
    
    In Django REST Framework, is_valid() is a method used to validate the incoming data provided by the client before saving it to the database. When we initialize a serializer using StudentSerializer(data=request.data), DRF receives the client's data and prepares to validate it according to the fields defined in the serializer. When we call serializer.is_valid(), DRF checks each field individually based on its data type, required status, maximum or minimum length, allowed values, and other validation rules. It also executes any custom field-level validators and object-level validation defined in the serializer.

    For example, suppose we have defined age = serializers.IntegerField(min_value=18). If the user sends age 19, DRF checks whether the value is an integer and whether it is greater than or equal to 18. Since both conditions are satisfied, the age field passes validation. Similarly, if we have defined username as a CharField(max_length=100), DRF checks whether the username is a string and whether its length is within 100 characters. If we have additional fields such as confirm_password that do not exist in the model, DRF validates those fields too because they are explicitly defined in the serializer.

    After validating all the fields successfully, DRF stores the validated values in serializer.validated_data. This dictionary contains all successfully validated writable fields, including extra serializer fields that do not exist in the model. If any field fails validation, is_valid() returns False, and the corresponding errors can be accessed using serializer.errors. If all fields pass validation, it returns True, which allows us to call serializer.save().

    One important thing to understand is that is_valid() primarily checks the validation rules defined in the serializer. Even if we have defined a minimum age of 20 at the model level using MinValueValidator(20), that model validator is not automatically executed by is_valid() merely because we are using a ModelSerializer. If the serializer defines min_value=18, a user entering age 19 will pass serializer validation. When we subsequently call serializer.save(), the default ModelSerializer implementation does not automatically call the model's full_clean() method either. Therefore, age 19 can be saved unless we explicitly execute model validation, for example by calling student.full_clean() before student.save() inside an overridden create() method.

    In simple words, is_valid() checks whether the incoming data follows the rules defined in the serializer, stores the validated data in validated_data, and returns either True or False. It does not save the data or automatically execute all model-level validations.


VALIDATORS:
    In Django, validators are used to check whether the value entered for a model field satisfies a particular condition. If the value does not satisfy the condition, Django raises a ValidationError.

    For example, suppose you want a student's age to be at least 20. You can use Django's MinValueValidator

    WHY WE NEED VALIDATORS:
        The main reason we need validators is to enforce additional conditions on the data, beyond simply defining the field's data type and basic properties.

    Q. Can we create serializer /dto without associating it with a model

        1. ModelSerializer vs Serializer
            ModelSerializer: Associated with a Django model. It can automatically generate serializer fields from model fields.

            Serializer: Not associated with any model. You manually define the fields, their data types, and validation rules.
        2. Example: Create a serializer without a model
            Suppose you want to create an API that accepts student registration details but doesn't directly save anything to the database.    



You want to use a regular serializers.Serializer as a DTO, validate and manipulate the incoming data, and then manually create or update a Django model object.

    Let's implement this using your Student model.
    1. Overall flow
        Client / Postman

        Sends JSON request


        Regular Serializer (DTO)

        Validates and manipulates data


        serializer.validated_data

        Contains validated and transformed data


        View

        Creates a model object and assigns fields manually


        Create

        student.save()


        Update

        student.save()

    2. Model
        students/models.py
        from django.db import modelsclass Student(models.Model):    username = models.CharField(        max_length=150,        unique=True    )    student_Name = models.CharField(max_length=150)    age = models.IntegerField()    email = models.EmailField()    def __str__(self):        return self.username



    3. Create a separate serializer (DTO)
        students/serializers.py
        from rest_framework import serializersclass StudentDTO(serializers.Serializer):    username = serializers.CharField(max_length=150)    student_Name = serializers.CharField(max_length=150)    age = serializers.IntegerField(min_value=18)    email = serializers.EmailField()    confirm_password = serializers.CharField(        write_only=True    )    def validate(self, attrs):        if attrs['confirm_password'] != 'password123':            raise serializers.ValidationError(                "Invalid confirmation password."            )        return attrs    def to_internal_value(self, data):        validated_data = super().to_internal_value(data)        # Manipulate validated data        validated_data['username'] = (            validated_data['username'].lower()        )        validated_data['student_Name'] = (            validated_data['student_Name'].title()        )        return validated_data



        Here, StudentDTO is not associated with the Student model.

        It validates the incoming data and also transforms the username to lowercase and the student's name to title case.

        For clarity, to_internal_value() is where DRF converts and validates incoming primitive data into Python values. The overridden method performs the additional transformations after the normal field validation succeeds.

    4. Create API (POST)
        students/views.py
        from rest_framework.views import APIViewfrom rest_framework.response import Responsefrom rest_framework import statusfrom .models import Studentfrom .serializers import StudentDTOclass StudentView(APIView):    def post(self, request):        # Step 1: Initialize DTO        serializer = StudentDTO(data=request.data)        # Step 2: Validate data        if serializer.is_valid():            # Step 3: Get validated and manipulated data            data = serializer.validated_data            # Step 4: Create an empty model object            student = Student()            # Step 5: Assign values manually            student.username = data['username']            student.student_Name = data['student_Name']            student.age = data['age']            student.email = data['email']            # Step 6: Save object            student.save()            return Response(                {                    "message": "Student created successfully",                    "id": student.id,                    "username": student.username                },                status=status.HTTP_201_CREATED            )        return Response(            serializer.errors,            status=status.HTTP_400_BAD_REQUEST        )



        Notice that we never pass confirm_password to the Student model because it is not a model field.
        5. Update API (PUT)
        For updating, we first retrieve the existing Student object and then manually assign the validated values.

        Add this method to the same StudentView:
        def put(self, request, student_id):    # Step 1: Get existing student    try:        student = Student.objects.get(id=student_id)    except Student.DoesNotExist:        return Response(            {"error": "Student not found"},            status=status.HTTP_404_NOT_FOUND        )    # Step 2: Initialize DTO    serializer = StudentDTO(data=request.data)    # Step 3: Validate data    if serializer.is_valid():        data = serializer.validated_data        # Step 4: Assign updated values manually        student.username = data['username']        student.student_Name = data['student_Name']        student.age = data['age']        student.email = data['email']        # Step 5: Save updated object        student.save()        return Response(            {                "message": "Student updated successfully",                "id": student.id,                "username": student.username            },            status=status.HTTP_200_OK



        This example implements full updates: all required DTO fields must be supplied. For partial updates, use StudentDTO(data=request.data, partial=True) and assign only fields present in data.
        6. URLs
        students/urls.py
        from django.urls import pathfrom .views import StudentViewurlpatterns = [    path('students/', StudentView.as_view()),    path('students/<int:student_id>/', StudentView.as_view()),]



        7. Example POST payload
        {
            "username": "TANMAY123",
            "student_Name": "tanmay gupta",
            "age": 21,
            "email": "tanmay@example.com",
            "confirm_password": "password123"
        }


        After validation and manipulation, the data will look like:
        {    'username': 'tanmay123',    'student_Name': 'Tanmay Gupta',    'age': 21,    'email': 'tanmay@example.com',    'confirm_password': 'password123'}



        Only the four model fields are assigned to the Student object.

        8. Important concepts to understand
        Operation	Responsibility
        StudentDTO	Defines the request data structure
        is_valid()	Validates incoming data
        validated_data	Provides validated and manipulated data
        Student()	Creates an unsaved model object
        Manual assignment	Assigns values to model fields
        student.save()	Inserts or updates the database record

        One important point: Your serializer's validation does not automatically enforce model validators. If you want model-level validation too, call student.full_clean() before student.save() and handle Django's ValidationError.

        Also, your model's unique=True constraint will still be enforced by the database when saving, but you may want to check for duplicate usernames earlier and return a clean API error.

        The architecture you are building is:

        Request → DTO Serializer → Validation → Data Manipulation → Model Object → Manual Assignment → Save

        This separates API data validation from database model creation and gives you full control over both operations.


how to use access modifiers in django

    1. public: value()
    2. protected: _value()
    3. private: __value()

PERMISSIONS IN DJANGO: 
    Authentication: The security guard checks your identity card and confirms that you are an employee.
    Authorization: Even though you are an employee, you may not be allowed to enter the manager's cabin or server room.

Caching in Django
    Caching is a technique used to store the result of an expensive operation temporarily so that the next time the same data is requested, Django can return the stored result instead of performing the operation again.

    Let's understand this using your Student Management System.

    Suppose you have an API that returns 10,000 student records. Every time someone calls this API, Django performs a database query, retrieves the records, processes them and returns the response.

    If 100 users call the same API, Django may repeat the same work 100 times.

    Instead, we can cache the result of the first request. The next requests can retrieve the result from the cache, avoiding repeated database queries and processing.

    from django.core.cache import cache

    from rest_framework.views import APIView
    from rest_framework.response import Response

    from .models import Student


    class StudentView(APIView):

        def get(self, request):

            # Step 1: Define cache key
            cache_key = 'all_students'

            # Step 2: Check cache
            cached_data = cache.get(cache_key)

            if cached_data is not None:

                return Response({
                    'source': 'cache',
                    'data': cached_data
                })

            # Step 3: Cache miss - fetch from database
            students = Student.objects.all()

            # Step 4: Convert queryset into Python data
            data = list(
                students.values(
                    'id',
                    'username',
                    'student_Name',
                    'age',
                    'email'
                )
            )

            # Step 5: Store result in cache
            cache.set(cache_key, data, timeout=300)

            # Step 6: Return response
            return Response({
                'source': 'database',
                'data': data
            })



Common caching decorators in Django
    @cache_page()	Caches the complete view response
    @never_cache	Prevents response caching
    @cache_control()	Controls HTTP caching headers
    @vary_on_headers()	Separates cached responses based on headers
    @vary_on_cookie()	Separates cached responses based on cookies


Filtering in DRF
    The root QuerySet provided by the Manager describes all objects in the database table. Usually, though, you'll need to select only a subset of the complete set of objects.

Error and Exception Handling in Django and Django REST Framework (DRF)
    Error handling is the process of detecting errors, managing exceptions, and returning meaningful responses instead of allowing an application to crash.

    In Django and DRF, you can handle errors at two levels:
        1. Local-level exception handling: Handle errors inside a particular view, function, or method.
        2. Global-level exception handling: Handle exceptions centrally so that multiple views follow a common error-handling strategy.
    
    1. Local-level exception handling
        A. Using try-except
            Suppose you want to fetch a student using their ID.
    
            class StudentDetailAPIView(APIView):

                def get(self, request, student_id):

                    try:
                        student = Student.objects.get(id=student_id)

                        return Response({
                            'message': 'Student found',
                            'student_name': student.student_Name
                        })

                    except Student.DoesNotExist:
                        return Response(
                            {'error': 'Student not found'},
                            status=status.HTTP_404_NOT_FOUND
                        )

                    except Exception:
                        return Response(
                            {'error': 'Something went wrong'},
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR
                        )
        
        B. Using get_object_or_404()

            student = get_object_or_404(
                Student,
                id=student_id
            )
        
        C. Using serializer validation exceptions
        
        D. Raising your own exceptions

            from rest_framework.exceptions import ValidationError

            class StudentAPIView(APIView):

                def post(self, request):

                    age = request.data.get('age')

                    if age and int(age) < 18:
                        raise ValidationError(
                            {'age': 'Student must be at least 18 years old.'}
                        )

                    return Response({'message': 'Valid student'})
                
            
    2. Global-level exception handling
        Step 1. Create a custom exception handler: Inside your app, create a file named exception_handler.py.

            from rest_framework.views import exception_handler


            def custom_exception_handler(exc, context):

                # Call DRF's default exception handler
                response = exception_handler(exc, context)

                # If DRF handled the exception
                if response is not None:

                    custom_response = {
                        'success': False,
                        'status_code': response.status_code,
                        'message': response.data
                    }

                    response.data = custom_response

                return response

        Step 2. Configure it in settings.py:
            REST_FRAMEWORK = {

                'DEFAULT_AUTHENTICATION_CLASSES': [
                    'accounts.authentication.CustomJWTAuthentication',
                ],

                'DEFAULT_PERMISSION_CLASSES': [
                    'rest_framework.permissions.IsAuthenticated',
                ],

                'EXCEPTION_HANDLER':
                    'students.exception_handler.custom_exception_handler',
            }

        STEP 3: Use it in the API: 
            You don't need to call the custom exception handler manually.

            from django.shortcuts import get_object_or_404
            from rest_framework.views import APIView
            from rest_framework.response import Response

            from .models import Student


            class StudentProfileAPIView(APIView):

                def get(self, request):

                    student = get_object_or_404(
                        Student,
                        username=request.user.username
                    )

                    return Response({
                        'student_name': student.student_Name
                    })

    5. Creating custom exceptions globally:
        Create exceptions.py:
            from rest_framework.exceptions import APIException
            from rest_framework import status


            class CourseUnavailable(APIException):

                status_code = status.HTTP_503_SERVICE_UNAVAILABLE

                default_detail = 'This course is currently unavailable.'

                default_code = 'course_unavailable'
    


            class StudentAPIView(APIView):

                def post(self, request):

                    course_available = False

                    if not course_available:
                        raise CourseUnavailable()

                    return Response({
                        'message': 'Student enrolled successfully'
                    })