import pygame
from pixel_map import Map


CELL_SIZE = 5          # Size of each map cell in pixels
FPS = 60


def value_to_color(value: float) -> tuple[int, int, int]:
    """
    Maps a normalized value in [0, 1] to a grayscale color.
    """
    v = int(max(0, min(1, value)) * 255)
    return (v, v, v)


def draw_map(screen: pygame.Surface, world_map: Map):
    """
    Draws the map grid onto the screen.
    """
    for y in range(world_map.height):
        for x in range(world_map.width):
            point = world_map.map[y][x]
            color = value_to_color(point.value)
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
            pygame.draw.rect(screen, color, rect)


def run_visualization(world_map: Map):
    pygame.init()

    screen_width = world_map.width * CELL_SIZE
    screen_height = world_map.height * CELL_SIZE
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Map Visualization")

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))
        draw_map(screen, world_map)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
