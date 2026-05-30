"""Utility helpers for loading and slicing images.

These functions use `pygame` surfaces when available. They raise
`NotImplementedError` if the environment lacks the required image APIs.
"""
from typing import List, Tuple

try:
    import pygame
    PYGAME = True
except Exception:
    pygame = None
    PYGAME = False


def load_image(path: str):
    if not PYGAME:
        raise NotImplementedError("load_image requires pygame to be installed")
    return pygame.image.load(path).convert()


def slice_image(image, rows: int, cols: int) -> List[object]:
    if not PYGAME:
        raise NotImplementedError("slice_image requires pygame to be installed")
    w, h = image.get_size()
    tile_w = w // cols
    tile_h = h // rows
    slices = []
    for r in range(rows):
        for c in range(cols):
            rect = (c * tile_w, r * tile_h, tile_w, tile_h)
            sub = image.subsurface(rect).copy()
            slices.append(sub)
    return slices


def load_font(path: str, size: int):
    if not PYGAME:
        raise NotImplementedError("load_font requires pygame to be installed")
    try:
        return pygame.font.Font(path, size)
    except Exception:
        return pygame.font.Font(None, size)
