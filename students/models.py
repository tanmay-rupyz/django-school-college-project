from django.db import models
from courses.models import Course


class Student(models.Model):

    student_Name = models.CharField(max_length=150)
    username = models.CharField(
        max_length=150,
        unique=True
    )
    enrollmentDate = models.DateField()

    batch = models.CharField(max_length=50)

    enrollmentNumber = models.CharField(
        max_length=50,
        unique=True
    )
    
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )

    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.student_Name

    class Meta:
        ordering = ['student_Name']
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
        