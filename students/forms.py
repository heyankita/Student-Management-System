from django import forms
from .models import Student, Attendance

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "email", "course", "semester", "phone"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter full name"}),
            "roll_number": forms.TextInput(attrs={"placeholder": "e.g. 24CSE001"}),
            "email": forms.EmailInput(attrs={"placeholder": "student@example.com"}),
            "course": forms.TextInput(attrs={"placeholder": "e.g. B.Tech CSE"}),
            "semester": forms.NumberInput(attrs={"min": 1, "max": 12}),
            "phone": forms.TextInput(attrs={"placeholder": "Optional"}),
        }


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["student", "date", "status"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }
