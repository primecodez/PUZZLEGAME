"""Entry point for the jigsaw puzzle game.

Ensures a sample image exists at `assets/images/sample.jpg` and passes
its path to `Game(image_path=...)` so the board can be generated.
"""
import os
from .src.game import Game


def ensure_sample_image(path: str):
    if os.path.exists(path):
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Try to create a simple sample image using pygame if available
    try:
        import pygame

        pygame.init()
        surf = pygame.Surface((400, 400))
        # draw a simple striped pattern
        for i in range(8):
            color = ((i * 32) % 256, (i * 64) % 256, (i * 128) % 256)
            pygame.draw.rect(surf, color, (i * 50, 0, 50, 400))
        pygame.image.save(surf, path)
        pygame.quit()
        return
    except Exception:
        # Fallback: write a simple ASCII PPM image (widely supported)
        w, h = 400, 400
        with open(path, "w") as f:
            f.write(f"P3\n{w} {h}\n255\n")
            for y in range(h):
                for x in range(w):
                    r = (x * 255) // w
                    g = (y * 255) // h
                    b = ((x + y) * 255) // (w + h)
                    f.write(f"{r} {g} {b} ")
                f.write("\n")


def main():
    base = os.path.dirname(__file__)
    sample_path = os.path.join(base, "assets", "images", "sample.jpg")
    ensure_sample_image(sample_path)
    game = Game(image_path=sample_path)
    game.run()


if __name__ == "__main__":
    main()
