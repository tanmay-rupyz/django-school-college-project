from django.urls import path
from .views import (
    CourseListCreateAPIView,
    CourseDetailAPIView,
    StudentCourseListAPIView
)

urlpatterns = [

    path(
        'admin/',
        CourseListCreateAPIView.as_view(),
        name='course-list-create'
    ),

    path(
        'admin/<int:pk>/',
        CourseDetailAPIView.as_view(),
        name='course-detail'
    ),
    path('student/',StudentCourseListAPIView.as_view()),

]