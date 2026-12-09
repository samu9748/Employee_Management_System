
from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'name',
        'email',
        'phone',
        'department',
        'designation',
        'salary',
    )

    search_fields = ('employee_id', 'name', 'email')

    list_filter = ('department',)

    ordering = ('employee_id',)
