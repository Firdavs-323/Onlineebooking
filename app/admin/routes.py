from flask import render_template
from app.admin import bp

@bp.route('/dashboard')
def dashboard():
    return render_template('admin/dashboard.html')
