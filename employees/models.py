
from django.db import models


class Employee(models.Model):

    DEPARTMENT_CHOICES = [
        ('IT', 'IT'),
        ('HR', 'Human Resources'),
        ('Finance', 'Finance'),
        ('Marketing', 'Marketing'),
        ('Sales', 'Sales'),
        ('Operations', 'Operations'),
    ]

    DESIGNATION_CHOICES = [
        ('Python Developer', 'Python Developer'),
        ('Django Developer', 'Django Developer'),
        ('Backend Developer', 'Backend Developer'),
        ('Frontend Developer', 'Frontend Developer'),
        ('Full Stack Developer', 'Full Stack Developer'),
        ('Software Engineer', 'Software Engineer'),
        ('HR Executive', 'HR Executive'),
        ('HR Manager', 'HR Manager'),
        ('Recruiter', 'Recruiter'),
        ('Accountant', 'Accountant'),
        ('Finance Manager', 'Finance Manager'),
        ('Auditor', 'Auditor'),
        ('Marketing Executive', 'Marketing Executive'),
        ('SEO Specialist', 'SEO Specialist'),
        ('Marketing Manager', 'Marketing Manager'),
        ('Sales Executive', 'Sales Executive'),
        ('Sales Manager', 'Sales Manager'),
        ('Operations Executive', 'Operations Executive'),
        ('Operations Manager', 'Operations Manager'),
    ]

    employee_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)

    department = models.CharField(
        max_length=50,
        choices=DEPARTMENT_CHOICES
    )

    designation = models.CharField(
        max_length=100,
        choices=DESIGNATION_CHOICES
    )

    salary = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee_id} - {self.name}"
