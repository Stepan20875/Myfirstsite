# from django.db import models
# from django.contrib.auth.models import User
# from ckeditor.fields import RichTextField

# SKILL_CHOICES = [
#     ('frontend', 'Frontend'),
#     ('backend', 'Backend'),
#     ('testing', 'Testing'),
#     ('project_management', 'Project Management'),
# ]

# class Employee(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     gender = models.CharField(max_length=10, choices=[('male', 'Мужской'), ('female', 'Женский')])
#     middle_name = models.CharField(max_length=100, blank=True, null=True)
#     skills = models.ManyToManyField('Skill', related_name='employees')

#     def __str__(self):
#         return f"{self.user.first_name} {self.user.last_name}"

# class Skill(models.Model):
#     name = models.CharField(max_length=50, choices=SKILL_CHOICES, unique=True)
#     level = models.IntegerField(choices=[(i, i) for i in range(1, 11)])
#     description = RichTextField(blank=True, null=True)

#     def __str__(self):
#         return f"{self.get_name_display()} ({self.level})"


# from django.db import models
# from workplaces.models import Workplace

# class Employee(models.Model):
#     full_name = models.CharField(max_length=150)
#     position = models.ForeignKey(Workplace, on_delete=models.CASCADE)  # Связь с рабочим местом
#     experience_years = models.PositiveIntegerField(default=0)
#     is_active = models.BooleanField(default=True)
#
#     def __str__(self):
#         return self.full_name
from django.contrib.auth.models import AbstractUser
from django.db import models
from ckeditor.fields import RichTextField
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator

class Employee(AbstractUser):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='U')
    # gender = models.CharField(max_length=1, choices=[('male', 'М'), ('female', 'Ж')])
    first_name = models.CharField(max_length=30, default="Имя")
    last_name = models.CharField(max_length=30, default="Фамилия")
    patronymic = models.CharField(max_length=30, blank=True)
    workplace = models.ForeignKey('workplaces.Workplace', on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')
    group_number = models.IntegerField(default=0)
    last_login = models.DateTimeField(null=True, blank=True)
    username = models.CharField(max_length=150, unique=True, default='unknown_user')
    password = models.CharField(max_length=128, default='default_password')

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Skill(models.Model):
    SKILL_CHOICES = [
        ('FRONTEND', 'Frontend'),
        ('BACKEND', 'Backend'),
        ('TESTING', 'Testing'),
        ('PROJECT_MANAGEMENT', 'Project Management'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    skill_type = models.CharField(max_length=20, choices=SKILL_CHOICES)
    level = models.PositiveIntegerField(default=1, validators=[MaxValueValidator(10)])
    description = RichTextField()

    class Meta:
        unique_together = ['employee', 'skill_type']

    def __str__(self):
        return f"{self.employee.username} - {self.get_skill_type_display()}"

    def clean(self):
        if self.employee.skill_set.count() >= 3 and not self.pk:
            raise ValidationError("Максимум 3 навыка на пользователя.")
