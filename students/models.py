from django.db import models

class Student(models.Model):
    # Basic & Class Info
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=20)
    section = models.CharField(max_length=20)

    # Personal Info
    gender = models.CharField(max_length=15)
    birth_date = models.DateField()
    email = models.EmailField()
    contact_number = models.CharField(max_length=20)
    address = models.TextField()

    # Background Info
    previous_school = models.CharField(max_length=150)
    guardian_name = models.CharField(max_length=100)
    guardian_contact = models.CharField(max_length=20)
    enrollment_status = models.CharField(
        max_length=20,
        choices=[('Enrolled', 'Enrolled'), ('Pending', 'Pending')],
        default='Enrolled'
    )

    def __str__(self):
        return f"{self.student_id} - {self.last_name}, {self.first_name}"