from django.db import models


class Course(models.Model):
    course_name = models.CharField(
        max_length=150,
        unique=True
    )

    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name

    class Meta:
        ordering = ['course_name']
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'