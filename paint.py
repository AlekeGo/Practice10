import pygame
import math

def main():
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 18)

    canvas = pygame.Surface((640, 480))
    canvas.fill((0, 0, 0))

    radius = 15
    mode = 'blue'
    tool = 'brush'

    drawing = False
    start_pos = None
    last_pos = None

    while True:
        pressed = pygame.key.get_pressed()

        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and ctrl_held:
                    pygame.quit()
                    return
                if event.key == pygame.K_F4 and alt_held:
                    pygame.quit()
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return

                if event.key == pygame.K_r:
                    mode = 'red'
                elif event.key == pygame.K_g:
                    mode = 'green'
                elif event.key == pygame.K_b:
                    mode = 'blue'
                elif event.key == pygame.K_y:
                    mode = 'yellow'
                elif event.key == pygame.K_w:
                    mode = 'white'

                elif event.key == pygame.K_1:
                    tool = 'brush'
                elif event.key == pygame.K_2:
                    tool = 'rect'
                elif event.key == pygame.K_3:
                    tool = 'circle'
                elif event.key == pygame.K_4:
                    tool = 'eraser'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    drawing = True
                    start_pos = event.pos
                    last_pos = event.pos

                    if tool == 'brush':
                        pygame.draw.circle(canvas, get_color(mode), event.pos, radius)
                    elif tool == 'eraser':
                        pygame.draw.circle(canvas, (0, 0, 0), event.pos, radius)

                elif event.button == 3:
                    radius = max(1, radius - 1)

            if event.type == pygame.MOUSEMOTION:
                if drawing:
                    if tool == 'brush':
                        draw_line(canvas, get_color(mode), last_pos, event.pos, radius)
                        last_pos = event.pos
                    elif tool == 'eraser':
                        draw_line(canvas, (0, 0, 0), last_pos, event.pos, radius)
                        last_pos = event.pos

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and drawing:
                    end_pos = event.pos

                    if tool == 'rect':
                        pygame.draw.rect(canvas, get_color(mode), get_rect(start_pos, end_pos), 2)

                    elif tool == 'circle':
                        r = get_radius(start_pos, end_pos)
                        pygame.draw.circle(canvas, get_color(mode), start_pos, r, 2)

                    drawing = False
                    start_pos = None
                    last_pos = None

        screen.blit(canvas, (0, 0))

        if drawing and tool == 'rect' and start_pos:
            temp_screen = canvas.copy()
            pygame.draw.rect(temp_screen, get_color(mode), get_rect(start_pos, pygame.mouse.get_pos()), 2)
            screen.blit(temp_screen, (0, 0))

        elif drawing and tool == 'circle' and start_pos:
            temp_screen = canvas.copy()
            r = get_radius(start_pos, pygame.mouse.get_pos())
            pygame.draw.circle(temp_screen, get_color(mode), start_pos, r, 2)
            screen.blit(temp_screen, (0, 0))

        info = [
            "TOOLS: 1-Brush  2-Rect  3-Circle  4-Eraser",
            "COLORS: R-Red  G-Green  B-Blue  Y-Yellow  W-White",
            f"Current tool: {tool}   Color: {mode}   Size: {radius}"
        ]

        y = 10
        for line in info:
            text = font.render(line, True, (255, 255, 255))
            screen.blit(text, (10, y))
            y += 20

        pygame.display.flip()
        clock.tick(60)

def get_color(mode):
    if mode == 'blue':
        return (0, 0, 255)
    elif mode == 'red':
        return (255, 0, 0)
    elif mode == 'green':
        return (0, 255, 0)
    elif mode == 'yellow':
        return (255, 255, 0)
    elif mode == 'white':
        return (255, 255, 255)
    return (0, 0, 255)

def get_rect(start, end):
    x1 = min(start[0], end[0])
    y1 = min(start[1], end[1])
    x2 = max(start[0], end[0])
    y2 = max(start[1], end[1])
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)

def get_radius(start, end):
    return int(math.sqrt((start[0] - end[0]) ** 2 + (start[1] - end[1]) ** 2))

def draw_line(surface, color, start, end, width):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    steps = max(abs(dx), abs(dy))

    if steps == 0:
        pygame.draw.circle(surface, color, start, width)
        return

    for i in range(steps + 1):
        x = int(start[0] + dx * i / steps)
        y = int(start[1] + dy * i / steps)
        pygame.draw.circle(surface, color, (x, y), width)

main()