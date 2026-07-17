from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role', 'phone')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role Info', {'fields': ('role', 'phone')}),
    )
    list_display = ('username', 'email', 'role', 'is_staff')


admin.site.register(User, CustomUserAdmin)

def get_app_list(self, request, app_label=None):
    app_dict = self._build_app_dict(request, app_label)
    order = ['students', 'teachers', 'attendance', 'grades', 'fees', 'courses', 'accounts', 'auth']
    app_list = sorted(
        app_dict.values(),
        key=lambda x: order.index(x['app_label']) if x['app_label'] in order else len(order)
    )
    return app_list

admin.AdminSite.get_app_list = get_app_list