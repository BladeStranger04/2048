import pygame
from draw import draw_new_box


# начало игры
def start(screen, list_cells) :
    screen.fill((0 , 0 , 0))
    # рисовка поля
    x1 = 0
    y1 = 0
    side = 100
    for i in range(4) :
        for j in range(4) :
            pygame.draw.rect(screen , (222 , 184 , 135) , ((x1 , y1) , (side , side)) , 0)
            pygame.draw.rect(screen , (255 , 255 , 255) , ((x1 , y1) , (side , side)) , 1)
            x1 += 100
        x1 = 0
        y1 += 100
        pygame.display.flip()
    draw_new_box(screen, list_cells)
    draw_new_box(screen, list_cells)

