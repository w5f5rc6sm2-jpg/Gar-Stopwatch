import webview

class Api:
    def __init__(self):
        self.window = None
        self.on_top = False

    def toggle_top(self):
        self.on_top = not self.on_top
        if self.window:
            try:
                self.window.on_top = self.on_top
            except Exception:
                pass
        return self.on_top

HTML_CONTENT = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; user-select: none; }
  body { background-color: #18181b; color: #f4f4f5; display: flex; flex-direction: column; height: 100vh; padding: 16px 20px; overflow: hidden; }
  .header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
  .tabs { display: flex; background: #27272a; padding: 3px; border-radius: 8px; gap: 4px; }
  .tab { padding: 6px 14px; font-size: 13px; font-weight: 600; border-radius: 6px; cursor: pointer; color: #a1a1aa; transition: 0.15s; }
  .tab.active { background: #3f3f46; color: #ffffff; }
  .pin-btn { background: #27272a; color: #a1a1aa; border: 1px solid #3f3f46; padding: 6px 10px; border-radius: 8px; font-size: 12px; font-weight: 600; cursor: pointer; transition: 0.15s; }
  .pin-btn.active { background: #0284c7; color: #ffffff; border-color: #38bdf8; }
  .display-area { text-align: center; padding: 18px 0 12px; }
  #timeDisplay { font-size: 54px; font-weight: 600; font-variant-numeric: tabular-nums; letter-spacing: 1px; color: #ffffff; }
  .ms { font-size: 30px; color: #38bdf8; }
  .timer-setup { display: none; justify-content: center; align-items: center; gap: 8px; margin-top: 10px; }
  .timer-setup.show { display: flex; }
  .preset-btn { background: #27272a; color: #e4e4e7; border: 1px solid #3f3f46; padding: 4px 10px; border-radius: 6px; font-size: 12px; cursor: pointer; }
  .preset-btn:hover { background: #3f3f46; }
  .custom-input { width: 65px; background: #27272a; border: 1px solid #3f3f46; color: #fff; padding: 4px 8px; border-radius: 6px; text-align: center; font-size: 13px; }
  .controls { display: flex; justify-content: center; gap: 10px; margin: 14px 0; }
  .btn { padding: 10px 20px; font-size: 14px; font-weight: 600; border: none; border-radius: 8px; cursor: pointer; transition: 0.15s; }
  .btn:active { transform: scale(0.97); }
  #mainBtn { background: #0284c7; color: #fff; min-width: 118px; }
  #mainBtn.running { background: #d97706; }
  #lapBtn { background: #27272a; color: #e4e4e7; }
  #lapBtn:hover { background: #3f3f46; }
  #resetBtn { background: #27272a; color: #f87171; }
  #resetBtn:hover { background: #3f3f46; }
  .hint { text-align: center; font-size: 12px; color: #71717a; margin-bottom: 12px; }
  kbd { background: #27272a; border: 1px solid #3f3f46; border-radius: 4px; padding: 1px 5px; color: #d4d4d8; }
  .laps { flex: 1; overflow-y: auto; border-top: 1px solid #27272a; padding-top: 8px; }
  .laps::-webkit-scrollbar { width: 5px; }
  .laps::-webkit-scrollbar-thumb { background: #3f3f46; border-radius: 4px; }
  .lap-row { display: flex; justify-content: space-between; padding: 8px 12px; border-radius: 6px; font-size: 13px; font-variant-numeric: tabular-nums; }
  .lap-row:nth-child(odd) { background: #202024; }
  .lap-idx { color: #a1a1aa; }
  .lap-diff { color: #38bdf8; }
</style>
</head>
<body>
  <div class="header">
    <div class="tabs">
      <div class="tab active" id="tabStopwatch" onclick="switchMode('stopwatch')">Bấm giờ</div>
      <div class="tab" id="tabTimer" onclick="switchMode('timer')">Đếm ngược</div>
    </div>
    <button class="pin-btn" id="pinBtn" onclick="togglePin()">Ghim nổi</button>
  </div>
  <div class="display-area">
    <div id="timeDisplay">00:00<span class="ms">.00</span></div>
    <div class="timer-setup" id="timerSetup">
      <button class="preset-btn" onclick="setCountdown(60)">1p</button>
      <button class="preset-btn" onclick="setCountdown(300)">5p</button>
      <button class="preset-btn" onclick="setCountdown(900)">15p</button>
      <button class="preset-btn" onclick="setCountdown(1500)">25p</button>
      <input type="number" id="customMin" class="custom-input" min="1" max="999" placeholder="Phút" oninput="setCustomMinutes()" onchange="setCustomMinutes()">
    </div>
  </div>
  <div class="controls">
    <button class="btn" id="mainBtn" onclick="toggleRun()">Bắt đầu</button>
    <button class="btn" id="lapBtn" onclick="recordLap()">Vòng (Lap)</button>
    <button class="btn" id="resetBtn" onclick="resetAll()">Đặt lại</button>
  </div>
  <div class="hint"><kbd>Space</kbd> Bắt đầu/Tạm dừng • <kbd>L</kbd> Ghi vòng • <kbd>R</kbd> Đặt lại</div>
  <div class="laps" id="lapsBox"></div>
<script>
  let mode = 'stopwatch';
  let running = false;
  let startTime = 0;
  let elapsed = 0;
  let countdownTotal = 300000;
  let remaining = 300000;
  let rafId = null;
  let bgCheckId = null;
  let laps = [];

  const timeDisplay = document.getElementById('timeDisplay');
  const mainBtn = document.getElementById('mainBtn');
  const lapBtn = document.getElementById('lapBtn');
  const lapsBox = document.getElementById('lapsBox');
  const timerSetup = document.getElementById('timerSetup');

  function playBeep() {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      const ctx = new AudioCtx();
      if (ctx.state === 'suspended') ctx.resume();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(880, ctx.currentTime);
      gain.gain.setValueAtTime(0.25, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.6);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.6);
      setTimeout(() => { ctx.close().catch(() => {}); }, 800);
    } catch (e) {}
  }

  function formatMs(ms, showMs) {
    if (ms < 0) ms = 0;
    const totalSec = Math.floor(ms / 1000);
    const hrs = Math.floor(totalSec / 3600);
    const mins = String(Math.floor((totalSec % 3600) / 60)).padStart(2, '0');
    const secs = String(totalSec % 60).padStart(2, '0');
    const centi = String(Math.floor((ms % 1000) / 10)).padStart(2, '0');
    const prefix = hrs > 0 ? String(hrs).padStart(2, '0') + ':' : '';
    return showMs ? prefix + mins + ':' + secs + '<span class="ms">.' + centi + '</span>' : prefix + mins + ':' + secs;
  }

  function finishTimer() {
    if (!running) return;
    running = false;
    cancelAnimationFrame(rafId);
    clearInterval(bgCheckId);
    remaining = 0;
    timeDisplay.innerHTML = formatMs(0, true);
    mainBtn.textContent = 'Bắt đầu';
    mainBtn.classList.remove('running');
    playBeep();
  }

  function render() {
    if (!running) return;
    if (mode === 'stopwatch') {
      const now = elapsed + (performance.now() - startTime);
      timeDisplay.innerHTML = formatMs(now, true);
    } else {
      const left = remaining - (performance.now() - startTime);
      if (left <= 0) { finishTimer(); return; }
      timeDisplay.innerHTML = formatMs(left, true);
    }
    rafId = requestAnimationFrame(render);
  }

  function toggleRun() {
    if (!running) {
      if (mode === 'timer' && remaining <= 0) remaining = countdownTotal;
      running = true;
      startTime = performance.now();
      mainBtn.textContent = 'Tạm dừng';
      mainBtn.classList.add('running');
      rafId = requestAnimationFrame(render);
      clearInterval(bgCheckId);
      if (mode === 'timer') {
        bgCheckId = setInterval(() => {
          if (running && mode === 'timer' && remaining - (performance.now() - startTime) <= 0) finishTimer();
        }, 200);
      }
    } else {
      running = false;
      cancelAnimationFrame(rafId);
      clearInterval(bgCheckId);
      if (mode === 'stopwatch') elapsed += performance.now() - startTime;
      else remaining = Math.max(0, remaining - (performance.now() - startTime));
      mainBtn.textContent = 'Tiếp tục';
      mainBtn.classList.remove('running');
    }
  }

  function resetAll() {
    running = false;
    cancelAnimationFrame(rafId);
    clearInterval(bgCheckId);
    mainBtn.textContent = 'Bắt đầu';
    mainBtn.classList.remove('running');
    if (mode === 'stopwatch') {
      elapsed = 0; laps = []; lapsBox.innerHTML = '';
      timeDisplay.innerHTML = formatMs(0, true);
    } else {
      remaining = countdownTotal;
      timeDisplay.innerHTML = formatMs(remaining, true);
    }
  }
  function recordLap() {
    if (mode !== 'stopwatch') return;
    const current = running ? elapsed + (performance.now() - startTime) : elapsed;
    if (current === 0) return;
    const prevTotal = laps.length > 0 ? laps[laps.length - 1] : 0;
    const diff = current - prevTotal;
    laps.push(current);
    const row = document.createElement('div');
    row.className = 'lap-row';
    const diffText = formatMs(diff, true).replace(/<[^>]*>/g, '');
    const curText = formatMs(current, true).replace(/<[^>]*>/g, '');
    row.innerHTML = '<span class="lap-idx">Vòng ' + laps.length + '</span><span class="lap-diff">+' + diffText + '</span><span>' + curText + '</span>';
    lapsBox.prepend(row);
  }

  function switchMode(newMode) {
    if (mode === newMode) return;
    running = false;
    cancelAnimationFrame(rafId);
    clearInterval(bgCheckId);
    mode = newMode;
    document.getElementById('tabStopwatch').classList.toggle('active', mode === 'stopwatch');
    document.getElementById('tabTimer').classList.toggle('active', mode === 'timer');
    timerSetup.classList.toggle('show', mode === 'timer');
    lapBtn.style.display = mode === 'stopwatch' ? 'inline-block' : 'none';
    lapsBox.style.display = mode === 'stopwatch' ? 'block' : 'none';
    resetAll();
  }

  function setCountdown(sec) {
    countdownTotal = sec * 1000;
    remaining = countdownTotal;
    resetAll();
  }

  function setCustomMinutes() {
    const val = parseInt(document.getElementById('customMin').value);
    if (val > 0) setCountdown(val * 60);
  }

  async function togglePin() {
    if (window.pywebview) {
      const state = await window.pywebview.api.toggle_top();
      document.getElementById('pinBtn').classList.toggle('active', state);
    }
  }

  document.addEventListener('keydown', function(e) {
    if (document.activeElement.tagName === 'INPUT') return;
    if (e.code === 'Space') { e.preventDefault(); toggleRun(); }
    else if (e.key.toLowerCase() === 'r') { resetAll(); }
    else if (e.key.toLowerCase() === 'l') { recordLap(); }
  });
</script>
</body>
</html>
"""

if __name__ == '__main__':
    api = Api()
    win = webview.create_window('Gar Stopwatch', html=HTML_CONTENT, js_api=api, width=430, height=500, resizable=False)
    api.window = win
    webview.start()
