const WORK_TIME = 25 * 60;

let timeLeft = WORK_TIME;
let timerId = null;

const timeDisplay = document.getElementById('time-display');
const startBtn = document.getElementById('start');
const pauseBtn = document.getElementById('stop');
const resetBtn = document.getElementById('reset');

function updateDisplay() {
    const minutes = Math.floor(timeLeft / 60);
    const seconds = timeLeft % 60;
    const formattedTime = `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
    timeDisplay.textContent = formattedTime;
}

// タイマースタート
function startTimer() {
    if (timerId !== null || timeLeft <= 0) return; // 二重起動防止

    timerId = setInterval(() => {
        timeLeft--;
        updateDisplay();

        if (timeLeft <= 0) {
            clearInterval(timerId);
            timerId = null;
            timeDisplay.classList.add("time-up");
        }
    }, 1000);
}
// 一時停止
function pauseTimer() {
    clearInterval(timerId);
    timerId = null;
}
// リセット
function resetTimer() {
    timeDisplay.classList.remove("time-up");
    pauseTimer();
    timeLeft = WORK_TIME;
    updateDisplay();
}

startBtn.addEventListener('click', startTimer);
pauseBtn.addEventListener('click', pauseTimer);
resetBtn.addEventListener('click', resetTimer);

updateDisplay();