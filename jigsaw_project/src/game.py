"""Core game loop and state management.

`Game` orchestrates initialization of Pygame (when available), the
main loop (events, update, draw), and holds high-level game state.
"""
from time import time
from typing import Optional

try:
    import pygame
    PYGAME_AVAILABLE = True
except Exception:
    pygame = None
    PYGAME_AVAILABLE = False

from ..config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BG_COLOR
from .board import Board
from .ui import UI


class Game:
    STATES = ("MENU", "PLAYING", "WON")

    def __init__(self, rows: int = 4, cols: int = 4, image_path: Optional[str] = None):
        self.screen = None
        self.clock = None
        self.rows = rows
        self.cols = cols
        self.board = Board(rows=self.rows, cols=self.cols)
        self.ui = UI()
        self.is_running = False
        self.state = "MENU"
        self._start_time = None
        self.image_path = image_path

    def run(self):
        self.is_running = True
        self._start_time = time()
        self.ui.start_time = self._start_time

        if PYGAME_AVAILABLE:
            self._run_pygame()
        else:
            self._run_text_loop()

    def _run_text_loop(self):
        print("pygame not available — running text-mode loop. Press Ctrl+C to exit.")
        try:
            # Basic text-mode: generate a board and show simple status
            if self.image_path:
                try:
                    self.board.generate_pieces(self.image_path)
                    self.board.shuffle()
                    self.state = "PLAYING"
                except NotImplementedError:
                    print("Image slicing unavailable in text mode.")
            while self.is_running:
                elapsed = int(time() - self._start_time)
                print(f"Time: {elapsed}s — Moves: {self.board.move_count} — Solved: {self.board.check_win()}")
                # text loop ticks once per second
                from time import sleep

                sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def _run_pygame(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Jigsaw Puzzle")
        self.clock = pygame.time.Clock()

        # Load image and build board pieces if an image path was provided
        if self.image_path:
            try:
                self.board.generate_pieces(self.image_path, SCREEN_WIDTH, SCREEN_HEIGHT)
                self.board.shuffle()
                self.state = "PLAYING"
            except Exception:
                # Fallback to empty board
                self.state = "MENU"

        while self.is_running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()

    def handle_events(self):
        if not PYGAME_AVAILABLE:
            return
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.stop()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.state == "PLAYING":
                    self.board.handle_mouse_down(event.pos)
            elif event.type == pygame.MOUSEMOTION:
                if self.state == "PLAYING":
                    self.board.handle_mouse_motion(event.pos)
            elif event.type == pygame.MOUSEBUTTONUP:
                if self.state == "PLAYING":
                    self.board.handle_mouse_up(event.pos)

    def update(self):
        # Update UI state and board animations if needed
        if self.state == "PLAYING":
            # advance board animations and state
            self.board.update()
            if self.board.check_win():
                self.state = "WON"

    def draw(self):
        if not PYGAME_AVAILABLE:
            return
        self.screen.fill(BG_COLOR)
        # Let board draw pieces
        self.board.draw(self.screen)
        # Draw HUD
        elapsed = int(time() - self._start_time) if self._start_time else 0
        self.ui.draw(self.screen, elapsed, self.board.move_count)
        pygame.display.flip()

    def stop(self):
        self.is_running = False

    def elapsed_seconds(self) -> int:
        if not self._start_time:
            return 0
        return int(time() - self._start_time)
