from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'course', 'grade']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }