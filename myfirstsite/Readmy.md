1. Создать Django проект. 2. В нем создать два приложения для хранения информации о рабочих местах, и хранения информации о сотрудниках. Название приложения VectorEnergy. 1. В приложении «персонал» создать модели для хранения информации о сотруднике и расширить ими типовую пользовательскую модель. • пол • имя, фамилия, отчество (при наличии) • навыки (фронтенд, бэкенд, тестирование, управление проектами ). У каждого сотрудника может быть три навыка. • уровень освоения навыка по шкале (от 1 до 10) описание. Дополнительно подключить WYSIWYG-редактор. 2. В приложении «рабочие места» создать модели для хранения информации о рабочем месте. • номер группы • номер поста 3. Создать связь между рабочим местом и сотрудником. 4. Создать миграции таблицы в базе данных. 5. Зарегистрировать модели в панели администрирования таким образом, чтобы изменять данные во всех созданных моделях. Сохранить зависимости проекта в файле requirements.txt Проект разработать в стиле coding style Django Использовать форматтер Black, сортировщик импорта Isort

1. Установка Django
bash
pip install django
python -m venv venv
venv\Scripts\activate.bat
2. Создание проекта VectorEnergy
bash
django-admin startproject VectorEnergy
cd VectorEnergy
3. Создание приложений
bash
python manage.py startapp workplaces
python manage.py startapp staff
4. Установка зависимостей
bash
pip install django django-ckeditor==6.3.0
pip install black isort
pip freeze > requirements.txt

5. Регистрация приложений в settings.py
Файл: VectorEnergy/settings.py

python
INSTALLED_APPS = [
    # ...
    'workplaces',
    'staff',
]

AUTH_USER_MODEL = 'staff.Employee'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

CKEDITOR5_CONFIGS = {
    'default': {
        'toolbar': ['heading', '|', 'bold', 'italic', 'link', 'bulletedList', 'numberedList', 'blockQuote'],
        'language': 'ru',
        'height': '300px',
        'width': '100%',
    }
}
6. Модели данных
# staff/models.py
python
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
    
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    patronymic = models.CharField(max_length=30, blank=True)
    workplace = models.ForeignKey('workplaces.Workplace', on_delete=models.SET_NULL, null=True, blank=True)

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


# workplaces/models.py

python
from django.db import models
from staff.models import Employee

class Workplace(models.Model):
    group_number = models.PositiveIntegerField()
    post_number = models.PositiveIntegerField()
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Group {self.group_number}, Post {self.post_number}"

7. Регистрация моделей в админке
# staff/admin.py

python
from django.contrib import admin
from .models import Workplace

@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    list_display = ('group_number', 'post_number', 'employee')
    list_display = ('employee', 'skill_type', 'level')

# workplaces/admin.py

python
from django.contrib import admin
from .models import Workplace

admin.site.register(Workplace)
staff/admin.py
python
from django.contrib import admin
from .models import Employee

admin.site.register(Employee)
8. Миграции и запуск
bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # Создайте суперпользователя для доступа к админке
python manage.py runserver        # Запустите сервер

Откройте браузер по адресу http://127.0.0.1:8000/admin, войдите как суперпользователь и начните добавлять:

Рабочие места (например: "Изобретатели")
Сотрудников, указывая их должности из списка рабочих мест.

9. Сохранение зависимостей
bash
pip freeze > requirements.txt
Пример содержимого requirements.txt
Django==4.2.5
sqlparse==0.4.3
tzdata==2023.3

10. Форматирование кода
bash
black .
isort .
====================================================================
# Работа над ошибками
====================================================================

python manage.py shell
from workplaces.models import Workplace
Workplace.objects.create(name= 'Рабочии профессии')
Workplace.objects.all()

====================================================================
3. Создайте и примените миграции
bash
python manage.py makemigrations
python manage.py migrate
4. Если база данных повреждена (крайний случай)
Если ошибка сохраняется, удалите базу данных и пересоздайте её:

a) Удалите файл базы данных:
bash
rm db.sqlite3
b) Пересоздайте миграции и примените их:
bash
python manage.py makemigrations
python manage.py migrate