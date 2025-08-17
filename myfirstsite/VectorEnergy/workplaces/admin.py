# from django.contrib import admin
# from .models import Workplace
#
# admin.site.register(Workplace)

from django.contrib import admin

from .models import Workplace


@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    list_display = ('group_number', 'post_number', 'employee')
