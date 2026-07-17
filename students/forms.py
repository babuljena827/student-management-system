from django import forms
from django.contrib.auth.hashers import make_password
from accounts.models import User
from .models import Student

class StudentCreationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(required=False)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Student
        fields = ['roll_number', 'course', 'year', 'date_of_birth', 'address']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

    def save(self, commit=True):
        user = User(
            username=self.cleaned_data['username'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name'],
            email=self.cleaned_data['email'],
            role='student',
            password=make_password(self.cleaned_data['password']),
        )
        if commit:
            user.save()

        student = super().save(commit=False)
        student.user = user
        if commit:
            student.save()
        return student