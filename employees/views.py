
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm


def generate_employee_id():
    employees = Employee.objects.filter(
        employee_id__startswith='EMP'
    )

    last_number = 0

    for employee in employees:
        suffix = employee.employee_id[3:]

        if suffix.isdigit():
            last_number = max(last_number, int(suffix))

    return f"EMP{last_number + 1:03d}"


def employee_list(request):
    employees = Employee.objects.all().order_by('-id')

    search_query = request.GET.get('search', '')
    department_filter = request.GET.get('department', '')

    if search_query:
        employees = employees.filter(
            name__icontains=search_query
        ) | employees.filter(
            employee_id__icontains=search_query
        )

    if department_filter:
        employees = employees.filter(department=department_filter)

    total_employees = employees.count()

    return render(request, 'employees/employee_list.html', {
        'employees': employees,
        'search_query': search_query,
        'department_filter': department_filter,
        'departments': Employee.DEPARTMENT_CHOICES,
        'total_employees': total_employees,
    })


def add_employee(request):
    if request.method == 'POST':
        data = request.POST.copy()

        # Generate Employee ID automatically
        data['employee_id'] = generate_employee_id()

        form = EmployeeForm(data)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm(initial={
            'employee_id': generate_employee_id()
        })

    return render(request, 'employees/add_employee.html', {
        'form': form
    })


def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/edit_employee.html', {
        'form': form,
        'employee': employee,
    })


def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employees/delete_employee.html', {
        'employee': employee,
    })
