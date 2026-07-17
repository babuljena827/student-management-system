from django import forms
from django.contrib.auth.hashers import make_password
from accounts.models import User
from .models import Teacher

class TeacherCreationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(required=False)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Teacher
        fields = ['employee_id', 'subjects', 'department']

    def save(self, commit=True):
        user = User(
            username=self.cleaned_data['username'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name'],
            email=self.cleaned_data['email'],
            role='teacher',
            password=make_password(self.cleaned_data['password']),
        )
        if commit:
            user.save()

        teacher = super().save(commit=False)
        teacher.user = user
        if commit:
            teacher.save()
            self.save_m2m()  # needed because 'subjects' is a ManyToMany field
        return teacher