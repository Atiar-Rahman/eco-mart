from django.contrib import admin
from users.models import User,Role, Permission
from django.contrib.auth.admin import UserAdmin


class CustomUserAdmin(UserAdmin):

    model = User

    list_display = ('email','first_name','last_name','is_active')
    list_filter = ('is_staff','is_active')

    fieldsets = (
        (None, {'fields': ('email','password')}),

        ('Personal Info', {
            'fields': ('first_name','last_name','address')
        }),

        ('Permissions', {
            'fields': ('is_staff','is_active','is_superuser','roles','groups','user_permissions')
        }),

        ('Important Dates', {
            'fields': ('last_login','date_joined')
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email','password1','password2','is_staff','is_active',)
        }),
    )

    search_fields = ('email','first_name','last_name')
    ordering = ('email',)


admin.site.register(User, CustomUserAdmin)
admin.site.register(Role)
admin.site.register(Permission)