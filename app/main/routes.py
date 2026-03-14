from flask import render_template
from app.main import bp

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/doctors')
def doctors_list():
    doctors = [
        {'id': 1, 'name': 'Dr. Alisher Karimov', 'specialty': 'Kardiolog', 'experience': 10, 'rating': 4.9, 'patients': 1250, 'image': 'https://randomuser.me/api/portraits/men/32.jpg', 'fee': 150},
        {'id': 2, 'name': 'Dr. Nilufar Azimova', 'specialty': 'Pediatr', 'experience': 8, 'rating': 4.8, 'patients': 980, 'image': 'https://randomuser.me/api/portraits/women/44.jpg', 'fee': 120},
        {'id': 3, 'name': 'Dr. Botir Tursunov', 'specialty': 'Nevrolog', 'experience': 12, 'rating': 5.0, 'patients': 1560, 'image': 'https://randomuser.me/api/portraits/men/75.jpg', 'fee': 200},
        {'id': 4, 'name': 'Dr. Malika Sobirova', 'specialty': 'Dermatolog', 'experience': 6, 'rating': 4.7, 'patients': 750, 'image': 'https://randomuser.me/api/portraits/women/63.jpg', 'fee': 100},
        {'id': 5, 'name': 'Dr. Jahongir Aliyev', 'specialty': 'Ortoped', 'experience': 15, 'rating': 4.9, 'patients': 2100, 'image': 'https://randomuser.me/api/portraits/men/52.jpg', 'fee': 180},
        {'id': 6, 'name': 'Dr. Zulfiya Rustamova', 'specialty': 'Ginekolog', 'experience': 9, 'rating': 4.8, 'patients': 1450, 'image': 'https://randomuser.me/api/portraits/women/28.jpg', 'fee': 160},
    ]
    return render_template('doctors_list.html', doctors=doctors)

@bp.route('/doctor/<int:doctor_id>')
def doctor_detail(doctor_id):
    return render_template('doctor_detail.html', doctor_id=doctor_id)
