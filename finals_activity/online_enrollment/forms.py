from django import forms
from .models import User, StudentInfo, Contact, Subjects, Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = '__all__'

class StudentInfoForm(forms.ModelForm):
    class Meta:
        model = StudentInfo
        fields = ['age', 'fname', 'lname', 'mname']  # address handled separately

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

class UserForm(forms.ModelForm):
    subjects = forms.ModelMultipleChoiceField(
        queryset=Subjects.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = User
        fields = ['student_id', 'password', 'course', 'section', 'subjects']
        widgets = {
            'password': forms.PasswordInput()
        }
