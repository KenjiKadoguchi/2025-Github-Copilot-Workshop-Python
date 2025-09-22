
# ポモドーロタイマー状態管理クラス（仮実装）
import time



class PomodoroTimer:
	DURATION = 25 * 60  # 25分

	def __init__(self, session_obj=None):
		self.session = session_obj if session_obj is not None else {}
		self._data = self.session.get('timer', {'status': 'stopped', 'start_time': None, 'time_left': self.DURATION})

	@property
	def status(self):
		return self._data.get('status', 'stopped')

	@property
	def time_left(self):
		self.update()
		return self._data.get('time_left', self.DURATION)

	def start(self):
		if self._data['status'] != 'running':
			self._data['status'] = 'running'
			self._data['start_time'] = time.time()

	def reset(self):
		self._data['status'] = 'stopped'
		self._data['time_left'] = self.DURATION
		self._data['start_time'] = None

	def update(self):
		if self._data['status'] == 'running' and self._data['start_time']:
			elapsed = int(time.time() - self._data['start_time'])
			self._data['time_left'] = max(self.DURATION - elapsed, 0)
			if self._data['time_left'] == 0:
				self._data['status'] = 'stopped'

class ProgressManager:
	def __init__(self, session_obj=None):
		self.session = session_obj if session_obj is not None else {}
		self._data = self.session.get('progress', {'completed_count': 0, 'focus_seconds': 0})

	def add_session(self, seconds):
		self._data['completed_count'] += 1
		self._data['focus_seconds'] += seconds

	def get_progress(self):
		h = self._data['focus_seconds'] // 3600
		m = (self._data['focus_seconds'] % 3600) // 60
		return {
			'completed_count': self._data['completed_count'],
			'focus_time_str': f'{h}時間{m}分'
		}
