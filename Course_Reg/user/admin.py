from django.contrib import admin
from .models import Student, StudentProfile, Course, Lecturer, Enrollment, TeachingAssignment, Department
# Register your models here.
admin.site.register(Student)
admin.site.register(StudentProfile)
admin.site.register(Course)
admin.site.register(Lecturer)
admin.site.register(Enrollment)
admin.site.register(TeachingAssignment)
admin.site.register(Department)