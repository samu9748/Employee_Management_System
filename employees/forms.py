
from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            'employee_id',
            'name',
            'email',
            'phone',
            'department',
            'designation',
            'salary',
        ]

        widgets = {
            'employee_id': forms.TextInput(attrs={
                'class': 'form-control',
                'readonly': 'readonly',
                'id': 'id_employee_id',
            }),

            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'department': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_department'
            }),

            'designation': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_designation'
            }),

            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'id_salary',
                'readonly': 'readonly'
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        return phone
