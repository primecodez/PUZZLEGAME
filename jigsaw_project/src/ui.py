"""HUD rendering: timer and move counter.

`UI` provides a simple drawable HUD using pygame fonts when available.
"""
from time import time

try:
    import pygame
    PYGAME = True
except Exception:
    pygame = None
    PYGAME = False


class UI:
    def __init__(self, font_name: str = None, font_size: int = 24):
        self.start_time = None
        self.move_count = 0
        self.font = None
        if PYGAME:
            pygame.font.init()
            try:
                self.font = pygame.font.SysFont(font_name, font_size)
            except Exception:
                self.font = pygame.font.Font(None, font_size)

    def update_timer(self):
        if not self.start_time:
            return 0
        return int(time() - self.start_time)

    def draw(self, surface, time_elapsed: int, moves: int):
        if not PYGAME or not self.font:
            return
        time_surf = self.font.render(f"Time: {time_elapsed//60:02d}:{time_elapsed%60:02d}", True, (240, 240, 240))
        moves_surf = self.font.render(f"Moves: {moves}", True, (240, 240, 240))
        surface.blit(time_surf, (10, 10))
        surface.blit(moves_surf, (10, 40))
