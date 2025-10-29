# core/timer.py
import time
from threading import Thread

class PomodoroTimer:
    def __init__(self, duration_minutes=25):
        self.duration = int(duration_minutes * 60)
        self.remaining = self.duration
        self.running = False
        self.paused = False
        self._thread = None
        self._on_tick = None
        self._on_finish = None

    def start(self, on_tick=None, on_finish=None):
        """开始或恢复计时"""
        self._on_tick = on_tick or self._on_tick
        self._on_finish = on_finish or self._on_finish
        if self.running:
            return

        self.running = True
        self.paused = False

        def _run():
            while self.running and self.remaining > 0:
                time.sleep(1)
                if not self.running or self.paused:
                    break
                self.remaining -= 1
                if self._on_tick:
                    self._on_tick(self.remaining)

            if self.remaining <= 0 and self._on_finish:
                self.running = False
                self._on_finish()

        if not self._thread or not self._thread.is_alive():
            self._thread = Thread(target=_run, daemon=True)
            self._thread.start()

    def pause(self):
        """暂停计时"""
        if not self.running:
            return
        self.paused = True
        self.running = False

    def stop(self):
        """停止并重置"""
        self.running = False
        self.paused = False
        self.remaining = self.duration

    def quit(self):
        """放弃当前番茄钟"""
        self.stop()




