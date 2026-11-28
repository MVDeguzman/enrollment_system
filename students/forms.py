from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'student_id', 'first_name', 'last_name',
            'course', 'year_level', 'section',
            'gender', 'birth_date', 'email', 'contact_number', 'address',
            'previous_school', 'guardian_name', 'guardian_contact',
            'enrollment_status'
        ]
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }