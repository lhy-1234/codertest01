class Timer {
    constructor() {
        this.seconds = 0;
        this.interval = null;
        this.isRunning = false;
        
        // 获取DOM元素
        this.display = document.getElementById('display');
        this.startBtn = document.getElementById('startBtn');
        this.pauseBtn = document.getElementById('pauseBtn');
        this.resetBtn = document.getElementById('resetBtn');
        this.setBtn = document.getElementById('setBtn');
        this.minutesInput = document.getElementById('minutes');
        
        // 绑定事件监听器
        this.startBtn.addEventListener('click', () => this.start());
        this.pauseBtn.addEventListener('click', () => this.pause());
        this.resetBtn.addEventListener('click', () => this.reset());
        this.setBtn.addEventListener('click', () => this.setMinutes());
    }
    
    // 格式化时间显示
    formatTime(seconds) {
        const hrs = Math.floor(seconds / 3600);
        const mins = Math.floor((seconds % 3600) / 60);
        const secs = seconds % 60;
        
        return `${hrs.toString().padStart(2, '0')}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }
    
    // 更新显示
    updateDisplay() {
        this.display.textContent = this.formatTime(this.seconds);
    }
    
    // 计时器核心逻辑
    tick() {
        if (this.seconds > 0) {
            this.seconds--;
            this.updateDisplay();
        } else {
            this.complete();
        }
    }
    
    // 开始计时
    start() {
        if (!this.isRunning && this.seconds > 0) {
            this.isRunning = true;
            this.interval = setInterval(() => this.tick(), 1000);
        }
    }
    
    // 暂停计时
    pause() {
        if (this.isRunning) {
            this.isRunning = false;
            clearInterval(this.interval);
        }
    }
    
    // 重置计时器
    reset() {
        this.pause();
        this.seconds = 0;
        this.updateDisplay();
    }
    
    // 设置分钟数
    setMinutes() {
        const minutes = parseInt(this.minutesInput.value) || 0;
        if (minutes >= 0 && minutes <= 59) {
            this.pause();
            this.seconds = minutes * 60;
            this.updateDisplay();
        } else {
            alert('请输入0-59之间的分钟数');
        }
    }
    
    // 计时完成
    complete() {
        this.pause();
        this.display.textContent = '时间到！';
        // 播放提示音（如果浏览器支持）
        if ('vibrate' in navigator) {
            navigator.vibrate([500, 300, 500]);
        }
        alert('时间到！');
    }
}

// 初始化计时器
document.addEventListener('DOMContentLoaded', () => {
    new Timer();
});