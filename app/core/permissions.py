from functools import wraps
from django.core.exceptions import PermissionDenied


def _is_master_user(user):
    return getattr(user, "username", "").strip().lower() == "diogo"

def can_delete_records(user):
    return bool(getattr(user, "is_authenticated", False) and _is_master_user(user))


def require_roles(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            user = request.user
            if not user.is_authenticated:
                raise PermissionDenied
            if _is_master_user(user):
                return view_func(request, *args, **kwargs)
            if user.role not in roles and not user.is_superuser:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator
