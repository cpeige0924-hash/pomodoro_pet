# core/timer.py
import time
from threading import Thread

class PomodoroTimer:
    def __init__(self, duration_minutes=25):
        self.duration = int(duration_minutes * 60)   # 秒
        self.remaining = self.duration
        self.running = False   # 正在倒计时
        self.paused = False    # 处于暂停态
        self._thread = None

        # 回调（UI 传入）
        self._on_tick = None
        self._on_finish = None

    def set_duration(self, minutes: int):
        """可选：重新设置总时长（秒），并重置剩余时间。"""
        was_running = self.running
        self.stop()
        self.duration = int(minutes * 60)
        self.remaining = self.duration
        # 不自动重启；由 UI 再次调用 start()

    def start(self, on_tick=None, on_finish=None):
        """
        开始或从暂停恢复。如果已经在运行则不重复启动。
        on_tick(remaining_seconds) 每秒回调
        on_finish() 结束回调
        """
        self._on_tick = on_tick or self._on_tick
        self._on_finish = on_finish or self._on_finish

        if self.running:
            return  # 已在运行

        # 从暂停恢复或全新开始
        self.running = True
        self.paused = False

        def _run():
            while self.running and self.remaining > 0:
                time.sleep(1)
                # 若在这 1s 内被暂停或停止，就跳出/继续判定
                if not self.running or self.paused:
                    break
                self.remaining -= 1
                if self._on_tick:
                    self._on_tick(self.remaining)

            # 倒计时自然结束
            if self.remaining <= 0 and self._on_finish:
                self.running = False
                self._on_finish()

        # 线程不存在或已结束时再创建
        if not self._thread or not self._thread.is_alive():
            self._thread = Thread(target=_run, daemon=True)
            self._thread.start()

    def pause(self):
        """暂停：保留剩余时间，不清零。再次 start() 会从剩余时间继续。"""
        if not self.running:
            return
        self.paused = True
        self.running = False  # 让主循环停下（保留 remaining）

    def stop(self):
        """彻底停止并重置到初始时长（相当于放弃本次番茄钟）。"""
        self.running = False
        self.paused = False
        self.remaining = self.duration

    def reset(self):
        """重置到起点（不自动启动）。"""
        self.stop()
        self.remaining = self.duration


