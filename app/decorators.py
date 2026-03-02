from functools import wraps
from flask import abort
from flask_login import current_user


def admin_required(f):
    """装饰器: 要求管理员权限"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(401)
        if not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def owner_required(model, owner_field='author'):
    """装饰器: 要求资源所有者权限

    Args:
        model: SQLAlchemy模型类
        owner_field: 所有者字段名，默认为'author'
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)

            # 获取资源
            resource_id = kwargs.get(f'{model.__name__.lower()}_id') or kwargs.get('id')
            if resource_id is None:
                abort(404)

            resource = model.query.get(resource_id)
            if resource is None:
                abort(404)

            # 检查所有权
            owner = getattr(resource, owner_field, None)
            if owner is None:
                abort(403)

            # 管理员可以编辑所有资源
            if owner.id != current_user.id and not current_user.is_admin:
                abort(403)

            return f(*args, **kwargs)
        return decorated_function
    return decorator


def permission_required(permission):
    """装饰器: 要求特定权限"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)
            # 暂时简单实现，后续可扩展权限系统
            return f(*args, **kwargs)
        return decorated_function
    return decorator
