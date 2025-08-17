from workplaces.models import Workplace

for workplace in Workplace.objects.all():
    if not workplace.group_number:
        workplace.group_number = 1  # Или генерируйте уникальные номера
        workplace.save()