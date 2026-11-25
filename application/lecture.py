from flask import (
    Blueprint, flash, g, jsonify, redirect, render_template, request, url_for
)

from werkzeug.exceptions import abort

from application import questions_db as q_db
from application.auth import login_required
from . import transcript

import threading

bp = Blueprint('lecture', __name__)

@bp.route('/')
def index():
    
    # return render_template('lecture/index.html', questions=questions)
    return redirect(url_for('lecture.student'))

@bp.route('/student')
def student():
    if request.method == 'POST':
        question_text = request.form['question-input']

        db = q_db.get_db()
        error = None

        if not question_text:
            error = 'Question text is required.'

        if error is None:
            db.execute(
                'INSERT INTO questions (question_text) VALUE (?)',
                (question_text),
            )
            db.commit()

    return render_template('lecture/student.html')

    # #when the start button is called
    # transcript.start()

    # #when the stop button is called
    # transcript.stop()

    # return render_template('lecture/student.html')

    # Transcription Stuff
transcript_lines = []
transcript_lock = threading.Lock()

def save_transcription(text):
    #print("TRANSCRIPTION RECEIVED:", text)
    
    with transcript_lock:
        transcript_lines.append(text)

@bp.route("/start-captions", methods=["POST"])
def start_captions():
    try:
        with transcript_lock:
            transcript_lines.clear()

        transcript.start(on_transcription=save_transcription)

        return jsonify({"status": "started"})

    except Exception as error:
        return jsonify({"error": str(error)}), 500


@bp.route("/stop-captions", methods=["POST"])
def stop_captions():
    try:
        transcript.stop()
        return jsonify({"status": "stopped"})

    except Exception as error:
        return jsonify({"error": str(error)}), 500


@bp.route("/transcript", methods=["GET"])
def get_transcript():
    with transcript_lock:
        return jsonify({"lines": transcript_lines.copy()})


@bp.route('/questions', methods=['GET'])
def get_questions():
    db = q_db.get_db()

    questions = db.execute(
        'SELECT body FROM question ORDER BY rowid ASC'
    ).fetchall()

    return jsonify({
        'questions': [question['body'] for question in questions]
    })
