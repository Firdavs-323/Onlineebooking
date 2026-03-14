from flask import render_template
from app.chat import bp

@bp.route('/<int:appointment_id>')
def chat_room(appointment_id):
    return render_template('chat/room.html', appointment_id=appointment_id)
