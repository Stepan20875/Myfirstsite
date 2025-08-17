# from django.contrib import admin
# from .models import Employee
#
# admin.site.register(Employee)

from django.contrib import admin

from .models import Employee, Skill


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'gender', 'workplace')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Персональные данные', {'fields': ('first_name', 'last_name', 'patronymic', 'gender')}),
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('employee', 'skill_type', 'level')

#  