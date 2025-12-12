from django.contrib import admin
from .models import User, Company
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + ((None, {'fields': ('company','phone','country','is_vendor')}),)
