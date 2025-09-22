const TIMER_DURATION = 25 * 60; // 25分
let timeLeft = TIMER_DURATION;
let timerInterval = null;

const timerText = typeof document !== 'undefined' ? document.getElementById('timer-text') : null;
const progressCircle = typeof document !== 'undefined' ? document.getElementById('progress') : null;
const startBtn = typeof document !== 'undefined' ? document.getElementById('start-btn') : null;
const resetBtn = typeof document !== 'undefined' ? document.getElementById('reset-btn') : null;

// 時間表示（mm:ss）変換関数
function formatTime(sec) {
  const min = Math.floor(sec / 60).toString().padStart(2, '0');
  const s = (sec % 60).toString().padStart(2, '0');
  return `${min}:${s}`;
}

// 円グラフ進捗のstroke-dashoffset計算
function calcDashoffset(timeLeft, duration = TIMER_DURATION) {
  const percent = (duration - timeLeft) / duration;
  return 502 * (1 - percent);
}

function updateTimerDisplay() {
  if (!timerText || !progressCircle) return;
  timerText.textContent = formatTime(timeLeft);
  const dashoffset = calcDashoffset(timeLeft);
  progressCircle.setAttribute('stroke-dashoffset', dashoffset);
}

function startTimer() {
  if (timerInterval) return;
  timerInterval = setInterval(() => {
    if (timeLeft > 0) {
      timeLeft--;
      updateTimerDisplay();
    } else {
      clearInterval(timerInterval);
      timerInterval = null;
      // タイマー終了時の処理（アラート等）
      if (timerText) timerText.textContent = '00:00';
    }
  }, 1000);
}

function resetTimer() {
  clearInterval(timerInterval);
  timerInterval = null;
  timeLeft = TIMER_DURATION;
  updateTimerDisplay();
}

if (startBtn && resetBtn) {
  startBtn.addEventListener('click', startTimer);
  resetBtn.addEventListener('click', resetTimer);
}

// 初期表示
if (typeof document !== 'undefined') {
  updateTimerDisplay();
}

// テスト用エクスポート
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { formatTime, calcDashoffset, TIMER_DURATION };
}
