from functools import wraps

# Undefined for now, will be passed from main or managed via session state in a real app context
# For this simulation, we'll assume the caller handles checking roles via auth_manager and this module provides policy definitions.

def can_access(user_role, action):
    """
    Returns True if user_role is allowed to perform action.
    """
    permissions = {
        'ADMIN': ['register_user', 'delete_user', 'encrypt', 'decrypt', 'view_logs'],
        'USER': ['encrypt', 'decrypt']
    }

    return action in permissions.get(user_role, [])

def require_role(required_role):
    """
    Decorator to enforce role requirements. (Example usage, might not fit CLI flow perfectly)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(user_role, *args, **kwargs):
            if user_role == required_role or user_role == 'ADMIN': # Admin superuser
                return func(user_role, *args, **kwargs)
            else:
                return f"Access Denied: Requires {required_role} role."
        return wrapper
    return decorator
