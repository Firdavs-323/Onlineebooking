from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Iltimos, avval tizimga kiring.', 'warning')
                return redirect(url_for('auth.login'))
            if current_user.role not in roles:
                flash('Sizda bu sahifaga kirish uchun ruxsat yo\'q.', 'danger')
                return redirect(url_for('main.index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def doctor_required(f):
    return role_required('doctor', 'admin')(f)

def patient_required(f):
    return role_required('patient', 'admin')(f)

def admin_required(f):
    return role_required('admin')(f)