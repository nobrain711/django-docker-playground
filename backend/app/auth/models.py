from django.db import models


class LoginLog(models.Model):
    username = models.CharField(max_length=150, db_index=True)
    user_id = models.PositiveBigIntegerField(
        null=True,
        blank=True,
        db_index=True,
        help_text='Primary key of the authenticated SQL user at login time.',
    )
    success = models.BooleanField(default=False, db_index=True)
    failure_reason = models.CharField(max_length=255, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        status = 'success' if self.success else 'failure'
        return f'{self.username} login {status} at {self.created_at}'
