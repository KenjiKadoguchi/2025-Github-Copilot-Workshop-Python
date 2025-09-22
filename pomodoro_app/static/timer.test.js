const { formatTime, calcDashoffset, TIMER_DURATION } = require('./timer');

describe('formatTime', () => {
  test('0秒→00:00', () => {
    expect(formatTime(0)).toBe('00:00');
  });
  test('59秒→00:59', () => {
    expect(formatTime(59)).toBe('00:59');
  });
  test('60秒→01:00', () => {
    expect(formatTime(60)).toBe('01:00');
  });
  test('1500秒→25:00', () => {
    expect(formatTime(1500)).toBe('25:00');
  });
});

describe('calcDashoffset', () => {
  test('初期値（残り25分）→全円', () => {
    expect(calcDashoffset(TIMER_DURATION)).toBeCloseTo(502);
  });
  test('半分（残り12分30秒）→半円', () => {
    expect(calcDashoffset(TIMER_DURATION / 2)).toBeCloseTo(251);
  });
  test('終了（残り0秒）→0', () => {
    expect(calcDashoffset(0)).toBeCloseTo(0);
  });
});
