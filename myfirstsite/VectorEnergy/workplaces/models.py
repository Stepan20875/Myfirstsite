# from django.db import models
#
# class Workplace(models.Model):
#     name = models.CharField('Название', max_length=255,)  # Название профессии
#     description = models.TextField()        # Описание обязанностей
#     requirements = models.TextField()       # Требования к квалификации
#     department = models.CharField(max_length=255)  # Цех/отдел (например: "Бюро строителей")
#
#     def __str__(self):
#         return self.name

from django.db import models

from staff.models import Employee


class Workplace(models.Model):
    group_number = models.PositiveIntegerField(null=False, blank=False)
    post_number = models.PositiveIntegerField()
    employee = models.ForeignKey('staff.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='workplaces')

    def __str__(self):
        return f"Group {self.group_number}, Post {self.post_number}"