"""Represents one jigsaw piece: image, grid coords, rect and drawing."""
from typing import Optional, Tuple
from time import time

try:
    import pygame
    PYGAME = True
except Exception:
    pygame = None
    PYGAME = False


class Piece:
    def __init__(self, image=None, current_pos=(0, 0), correct_pos=(0, 0), tile_size: Tuple[int, int] = (0, 0)):
        self.image = image
        self.current_pos = current_pos
        self.correct_pos = correct_pos
        self.tile_size = tile_size
        self.is_dragging = False
        self.rect = None
        if PYGAME and self.image is not None:
            self.rect = self.image.get_rect()
            self.snap_to_grid()
        self.drag_offset = (0, 0)
        # Animation state
        self.animating = False
        self._anim_start = 0.0
        self._anim_duration = 0.0
        self._anim_start_pos = (0, 0)
        self._anim_end_pos = (0, 0)
        self.target_grid_pos = None

    def draw(self, surface):
        if not PYGAME or not self.image:
            return
        surface.blit(self.image, self.rect.topleft)

    def update_position(self, x: int, y: int):
        if not PYGAME or not self.rect:
            return
        self.rect.topleft = (int(x), int(y))

    def start_animation(self, end_pos: Tuple[int, int], duration: float = 0.25, target_grid_pos: Optional[Tuple[int, int]] = None):
        if not PYGAME or not self.rect:
            # Immediate set if no pygame
            if target_grid_pos is not None:
                self.current_pos = target_grid_pos
            return
        self.animating = True
        self._anim_start = time()
        self._anim_duration = max(duration, 0.001)
        self._anim_start_pos = self.rect.topleft
        self._anim_end_pos = (int(end_pos[0]), int(end_pos[1]))
        self.target_grid_pos = target_grid_pos

    def update(self):
        if not PYGAME:
            return
        if not self.animating:
            return
        now = time()
        t = (now - self._anim_start) / self._anim_duration
        if t >= 1.0:
            self.rect.topleft = self._anim_end_pos
            self.animating = False
            if self.target_grid_pos is not None:
                self.current_pos = self.target_grid_pos
                self.target_grid_pos = None
        else:
            sx, sy = self._anim_start_pos
            ex, ey = self._anim_end_pos
            nx = int(sx + (ex - sx) * t)
            ny = int(sy + (ey - sy) * t)
            self.rect.topleft = (nx, ny)

    def snap_to_grid(self):
        if not PYGAME or not self.rect:
            return
        row, col = self.current_pos
        tile_w, tile_h = self.tile_size
        self.rect.topleft = (col * tile_w, row * tile_h)

    def is_in_place(self) -> bool:
        return self.current_pos == self.correct_pos
