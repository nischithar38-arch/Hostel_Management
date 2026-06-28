from django.shortcuts import render, redirect
from .models import MealTimetable, MealToken
from students.models import Student
import random
import string
import datetime

DAY_ORDER = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

def generate_token_number():
    while True:
        token = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        if not MealToken.objects.filter(token_number=token).exists():
            return token


# ── Admin/Warden Views ──────────────────────────────────────

def manage_timetable(request):
    timetable = {t.day: t for t in MealTimetable.objects.all()}

    if request.method == 'POST':
        for day in DAY_ORDER:
            obj, _ = MealTimetable.objects.get_or_create(day=day)
            obj.breakfast = request.POST.get(f'breakfast_{day}', '')
            obj.breakfast_time = request.POST.get(f'breakfast_time_{day}', '07:30')
            obj.lunch = request.POST.get(f'lunch_{day}', '')
            obj.lunch_time = request.POST.get(f'lunch_time_{day}', '12:30')
            obj.dinner = request.POST.get(f'dinner_{day}', '')
            obj.dinner_time = request.POST.get(f'dinner_time_{day}', '19:30')
            obj.save()
        return redirect('manage_timetable')

    timetable_rows = [(day, timetable.get(day)) for day in DAY_ORDER]
    return render(request, 'manage_timetable.html', {'timetable_rows': timetable_rows})


def issue_token(request):
    students = Student.objects.all()

    if request.method == 'POST':
        student = Student.objects.get(id=request.POST.get('student'))
        meal_type = request.POST.get('meal_type')
        date = datetime.date.fromisoformat(request.POST.get('date'))
        token_number = generate_token_number()

        MealToken.objects.create(
            student=student,
            meal_type=meal_type,
            date=date,
            token_number=token_number,
            status='Active',
        )
        return redirect('view_tokens')

    return render(request, 'issue_token.html', {
        'students': students,
        'today': datetime.date.today().isoformat(),
    })


def view_tokens(request):
    tokens = MealToken.objects.select_related('student').all()

    date_filter = request.GET.get('date', '')
    meal_filter = request.GET.get('meal_type', '')
    status_filter = request.GET.get('status', '')

    if date_filter:
        tokens = tokens.filter(date=date_filter)
    if meal_filter:
        tokens = tokens.filter(meal_type=meal_filter)
    if status_filter:
        tokens = tokens.filter(status=status_filter)

    return render(request, 'view_tokens.html', {
        'tokens': tokens,
        'date_filter': date_filter,
        'meal_filter': meal_filter,
        'status_filter': status_filter,
    })


def mark_token_used(request, token_id):
    token = MealToken.objects.get(id=token_id)
    token.status = 'Used'
    token.save()
    return redirect('view_tokens')


def cancel_token(request, token_id):
    token = MealToken.objects.get(id=token_id)
    token.status = 'Cancelled'
    token.save()
    return redirect('view_tokens')


# ── Student Views ────────────────────────────────────────────

def student_timetable(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')

    student = Student.objects.get(id=student_id)
    timetable = sorted(MealTimetable.objects.all(), key=lambda t: DAY_ORDER.index(t.day))

    return render(request, 'student_timetable.html', {
        'student': student,
        'timetable': timetable,
    })


def student_tokens(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')

    student = Student.objects.get(id=student_id)
    tokens = MealToken.objects.filter(student=student).order_by('-date')

    return render(request, 'student_tokens.html', {
        'student': student,
        'tokens': tokens,
    })