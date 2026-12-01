from __future__ import annotations

import time


class GameTimer:
    
    def __init__(self, root, on_tick):
        self._root = root
        self._on_tick = on_tick
        self._start_time = None
        self._running = False
        self._after_id = None

    def start(self):
        if self._running:
            return
        self._running = True
        self._start_time = time.monotonic()
        self._schedule_tick()

    def stop(self):
        self._running = False
        if self._after_id is not None:
            self._root.after_cancel(self._after_id)
            self._after_id = None

    def reset(self):
        self.stop()
        self._start_time = None
        self._on_tick(0)

    def _schedule_tick(self):
        self._after_id = self._root.after(1000, self._tick)

    def _tick(self):
        if not self._running:
            return
        elapsed = int(time.monotonic() - self._start_time)
        self._on_tick(elapsed)
        self._schedule_tick()