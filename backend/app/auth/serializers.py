import logging

from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken, TokenError

from .models import LoginLog

logger = logging.getLogger(__name__)


def get_client_ip(request):
    forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR') if request else None
    if forwarded_for:
        return forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR') if request else None


def get_user_agent(request):
    return request.META.get('HTTP_USER_AGENT', '') if request else ''


def write_login_log(request, username, success, user=None, failure_reason=''):
    try:
        LoginLog.objects.create(
            username=username or '',
            user_id=user.pk if user else None,
            success=success,
            failure_reason=failure_reason[:255],
            ip_address=get_client_ip(request),
            user_agent=get_user_agent(request),
        )
    except Exception:
        logger.exception('Failed to write login log')


class LoginSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        request = self.context.get('request')
        username = attrs.get(self.username_field, '')

        try:
            data = super().validate(attrs)
        except Exception as exc:
            user = get_user_model().objects.filter(**{self.username_field: username}).first()
            write_login_log(request, username, False, user=user, failure_reason=str(exc))
            raise

        write_login_log(request, username, True, user=self.user)
        return data


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs

    def save(self, **kwargs):
        try:
            RefreshToken(self.token).blacklist()
        except TokenError as exc:
            raise serializers.ValidationError({'refresh': 'Invalid or expired refresh token.'}) from exc
