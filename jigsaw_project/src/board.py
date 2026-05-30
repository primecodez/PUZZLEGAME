"""Board management: pieces, grid layout, input handling and win check."""
from typing import List, Optional, Tuple
from random import shuffle as _shuffle

try:
    import pygame
    PYGAME = True
except Exception:
    pygame = None
    PYGAME = False

from .piece import Piece
from . import utils


class Board:
    def __init__(self, rows: int = 4, cols: int = 4):
        self.rows = rows
        self.cols = cols
        self.pieces: List[Piece] = []
        self.move_count = 0
        self._selected: Optional[Piece] = None
        self.tile_size: Tuple[int, int] = (0, 0)
        self.highlight_pos: Optional[Tuple[int, int]] = None
        self._dragging: Optional[Piece] = None

    def generate_pieces(self, image_path: str, target_width: Optional[int] = None, target_height: Optional[int] = None):
        """Slice image into rows x cols pieces and create Piece instances.

        If Pygame is available `utils.slice_image` returns surfaces; otherwise
        a NotImplementedError is raised.
        """
        image = utils.load_image(image_path)
        slices = utils.slice_image(image, self.rows, self.cols)
        # determine tile size from first slice
        if PYGAME and slices:
            w, h = slices[0].get_size()
            self.tile_size = (w, h)
        self.pieces = []
        idx = 0
        for r in range(self.rows):
            for c in range(self.cols):
                surf = slices[idx]
                piece = Piece(image=surf, current_pos=(r, c), correct_pos=(r, c), tile_size=self.tile_size)
                self.pieces.append(piece)
                idx += 1

    def shuffle(self):
        _shuffle(self.pieces)
        # Update current positions to reflect the new order
        idx = 0
        for r in range(self.rows):
            for c in range(self.cols):
                p = self.pieces[idx]
                p.current_pos = (r, c)
                p.snap_to_grid()
                idx += 1
        self.move_count = 0

    def update(self):
        """Update animations and state for all pieces."""
        any_anim = False
        for p in self.pieces:
            p.update()
            if getattr(p, "animating", False):
                any_anim = True
        # If no animations are running, clear highlight if needed
        if not any_anim:
            # After animations finished, check for win
            pass

    def handle_click(self, mouse_pos: Tuple[int, int]):
        """Legacy click handler: kept for compatibility."""
        self.handle_mouse_down(mouse_pos)

    def handle_mouse_down(self, mouse_pos: Tuple[int, int]):
        """Begin dragging the piece under `mouse_pos` if any."""
        for p in self.pieces:
            if p.rect and p.rect.collidepoint(mouse_pos):
                self._dragging = p
                # store offset from piece top-left to cursor for smooth dragging
                mx, my = mouse_pos
                rx, ry = p.rect.topleft
                p.drag_offset = (mx - rx, my - ry)
                p.is_dragging = True
                # ensure dragging piece is drawn on top
                return

    def handle_mouse_motion(self, mouse_pos: Tuple[int, int]):
        """If a piece is being dragged, move its rect to follow the cursor."""
        dragging = getattr(self, "_dragging", None)
        if not dragging:
            # update highlight based on mouse over pieces
            self.highlight_pos = None
            for p in self.pieces:
                if p.rect and p.rect.collidepoint(mouse_pos):
                    self.highlight_pos = p.current_pos
                    break
            return
        mx, my = mouse_pos
        ox, oy = getattr(dragging, "drag_offset", (0, 0))
        new_x = mx - ox
        new_y = my - oy
        dragging.update_position(new_x, new_y)

    def handle_mouse_up(self, mouse_pos: Tuple[int, int]):
        """End drag: if dropped onto another piece, swap; otherwise snap back."""
        dragging = getattr(self, "_dragging", None)
        if not dragging:
            return
        # find piece under mouse excluding the dragging piece
        target = None
        for p in self.pieces:
            if p is dragging:
                continue
            if p.rect and p.rect.collidepoint(mouse_pos):
                target = p
                break

        if target:
            # swap grid positions
            self.swap_pieces(dragging, target)
            self.move_count += 1
        else:
            # snap back to grid position
            dragging.snap_to_grid()

        dragging.is_dragging = False
        dragging.drag_offset = (0, 0)
        self._dragging = None
        self.highlight_pos = None

    def swap_pieces(self, piece_a: Piece, piece_b: Piece):
        return self.swap_pieces_with_option(piece_a, piece_b, animate=True)

    def swap_pieces_with_option(self, piece_a: Piece, piece_b: Piece, animate: bool = True):
        a_pos = piece_a.current_pos
        b_pos = piece_b.current_pos
        tile_w, tile_h = self.tile_size
        # compute target pixel positions
        a_target_pixels = (b_pos[1] * tile_w, b_pos[0] * tile_h)
        b_target_pixels = (a_pos[1] * tile_w, a_pos[0] * tile_h)
        if not animate:
            piece_a.current_pos, piece_b.current_pos = b_pos, a_pos
            piece_a.snap_to_grid()
            piece_b.snap_to_grid()
            return
        # start animations
        piece_a.start_animation(a_target_pixels, duration=0.25, target_grid_pos=b_pos)
        piece_b.start_animation(b_target_pixels, duration=0.25, target_grid_pos=a_pos)

    def check_win(self) -> bool:
        return all(p.current_pos == p.correct_pos for p in self.pieces)

    def draw(self, surface):
        if not PYGAME:
            return
        # Draw highlight tile if present
        if self.highlight_pos and self.tile_size != (0, 0):
            tile_w, tile_h = self.tile_size
            r, c = self.highlight_pos
            # translucent overlay
            overlay = pygame.Surface((tile_w, tile_h), pygame.SRCALPHA)
            overlay.fill((255, 255, 0, 80))
            surface.blit(overlay, (c * tile_w, r * tile_h))

        # Draw non-dragging pieces first
        dragging = getattr(self, "_dragging", None)
        for p in self.pieces:
            if p is dragging:
                continue
            p.draw(surface)
        # draw dragging piece last so it appears on top
        if dragging:
            dragging.draw(surface)

    def __repr__(self):
        return f"Board({self.rows}x{self.cols}, moves={self.move_count})"
