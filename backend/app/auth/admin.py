from django.contrib import admin

from .models import LoginLog


@admin.register(LoginLog)
class LoginLogAdmin(admin.ModelAdmin):
    list_display = ('username', 'user_id', 'success', 'ip_address', 'created_at')
    list_filter = ('success', 'created_at')
    search_fields = ('username', 'user_id', 'ip_address', 'user_agent')
    readonly_fields = (
        'username',
        'user_id',
        'success',
        'failure_reason',
        'ip_address',
        'user_agent',
        'created_at',
    )
