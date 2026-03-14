from flask import render_template
from app.doctor import bp

@bp.route('/dashboard')
def dashboard():
    return render_template('doctor/dashboard.html')
