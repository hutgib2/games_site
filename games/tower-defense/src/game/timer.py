import math

import pygame

# THIS IS NOT THE SAME AS UTILS.TIMER

class Timer:
    def __init__(self, duration, func=None, repeat=1, autostart=False):
        self.duration = duration
        self.func = func
        self.repeat = repeat  # total number of runs, math.inf = forever
        if repeat is True:
            self.repeat = math.inf # TODO: # backwards compatibility: old Timer used repeat=True for "forever"
        elif repeat is None: 
            self.repeat = 1
        self.runs = 0
        self.start_time = 0
        self.active = False
        self.paused_at = None

        if autostart:
            self.activate()

    def __bool__(self):
        return self.active

    def activate(self):
        # fresh start, so the run count resets
        self.runs = 0
        self.active = True
        self.paused_at = None
        self.start_time = pygame.time.get_ticks()

    def deactivate(self):
        # cancel completely, never restarts
        self.active = False
        self.paused_at = None

    def pause(self):
        if self.active and self.paused_at is None:
            self.paused_at = pygame.time.get_ticks()

    def resume(self):
        if self.paused_at is not None:
            # shift the start forward by the time spent paused
            self.start_time += pygame.time.get_ticks() - self.paused_at
            self.paused_at = None

    def get_progress(self):
        if not self.active:
            return 0
        now = pygame.time.get_ticks() if self.paused_at is None else self.paused_at
        return min((now - self.start_time) / self.duration, 1)

    def update(self):
        if not self.active or self.paused_at is not None:
            return

        now = pygame.time.get_ticks()
        if now - self.start_time < self.duration:
            return

        # count the run even if there's no func
        self.runs += 1
        if self.runs < self.repeat:
            self.start_time = now
        else:
            self.active = False

        # called last, so func can safely restart or cancel this timer
        if self.func:
            self.func()
