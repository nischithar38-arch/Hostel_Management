from django.db import models
from students.models import Student


class MealTimetable(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    day = models.CharField(max_length=20, choices=DAY_CHOICES)
    breakfast = models.CharField(max_length=200)
    breakfast_time = models.TimeField(default='07:30')
    lunch = models.CharField(max_length=200)
    lunch_time = models.TimeField(default='12:30')
    dinner = models.CharField(max_length=200)
    dinner_time = models.TimeField(default='19:30')

    class Meta:
        unique_together = ('day',)

    def __str__(self):
        return self.day


class MealToken(models.Model):
    MEAL_CHOICES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    ]
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Used', 'Used'),
        ('Cancelled', 'Cancelled'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    meal_type = models.CharField(max_length=20, choices=MEAL_CHOICES)
    date = models.DateField()
    token_number = models.CharField(max_length=20, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    issued_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.token_number} - {self.student.name}"