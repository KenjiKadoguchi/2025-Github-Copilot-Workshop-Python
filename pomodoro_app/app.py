
from flask import Flask, render_template, jsonify, request, session
import os
from models import PomodoroTimer, ProgressManager

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'pomodoro_secret_key'  # セッション用



# タイマー・進捗をセッションごとに管理
def get_timer():
    if 'timer' not in session:
        session['timer'] = {'status': 'stopped', 'start_time': None, 'time_left': PomodoroTimer.DURATION}
    return PomodoroTimer(session)

def get_progress():
    if 'progress' not in session:
        session['progress'] = {'completed_count': 0, 'focus_seconds': 0}
    return ProgressManager(session)

@app.route('/')
def index():
    return render_template('index.html')


# タイマー開始API

@app.route('/api/start', methods=['POST'])
def api_start():
    timer = get_timer()
    timer.start()
    session.modified = True
    return jsonify({'status': 'started', 'time_left': timer.time_left})

# タイマーリセットAPI

@app.route('/api/reset', methods=['POST'])
def api_reset():
    timer = get_timer()
    timer.reset()
    session.modified = True
    return jsonify({'status': 'reset', 'time_left': timer.time_left})

# タイマー状態取得API

@app.route('/api/status', methods=['GET'])
def api_status():
    timer = get_timer()
    return jsonify({'status': timer.status, 'time_left': timer.time_left})

# 進捗取得API

@app.route('/api/progress', methods=['GET'])
def api_progress():
    progress = get_progress()
    return jsonify(progress.get_progress())

# タイマー終了時に進捗加算API（本来は自動で呼ばれる想定）
@app.route('/api/complete', methods=['POST'])
def api_complete():
    progress = get_progress()
    timer = get_timer()
    focus_time = PomodoroTimer.DURATION - timer.time_left
    progress.add_session(focus_time)
    timer.reset()
    session.modified = True
    return jsonify(progress.get_progress())

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
