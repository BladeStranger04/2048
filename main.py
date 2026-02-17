import pygame
from draw import draw_start_screen, draw_new_box, draw_numbers_white
from help import help
from start import start
from finish import check_for_game_over
from move import move_down, move_left, move_right, move_up

pygame.init()
size = 400 , 400
screen = pygame.display.set_mode(size)
list_cells = [[0] * 4 for i in range(4)]

# игровой цикл
running = True
STARTED = False
OVER = False
go_back = False
draw_start_screen(screen, None)
while running :
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            running = False
        elif event.type == pygame.MOUSEMOTION :
            if not OVER :
                if not STARTED :
                    draw_start_screen(screen, pygame.mouse.get_pos())
                if go_back :
                    help(screen, pygame.mouse.get_pos())
            else :
                if 150 < pygame.mouse.get_pos()[0] < 260 and 100 < pygame.mouse.get_pos()[1] < 130 :
                    font1 = pygame.font.SysFont('verdana' , 30)
                    text1 = font1.render('Повтор' , 1 , (255 , 215 , 0))
                    screen.blit(text1 , (150 , 100))
                    pygame.display.update()
                else :
                    font1 = pygame.font.SysFont('verdana' , 30)
                    text1 = font1.render('Повтор' , 1 , (224 , 255 , 255))
                    screen.blit(text1 , (150 , 100))
                    pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONDOWN :
            if not OVER :
                if go_back :
                    if 0 < pygame.mouse.get_pos()[0] < 120 and 350 < pygame.mouse.get_pos()[1] < 390 :
                        go_back = False
                        STARTED = False
                        draw_start_screen(screen)
                if not STARTED :
                    if 120 < pygame.mouse.get_pos()[0] < 270 and 150 < pygame.mouse.get_pos()[1] < 200 :
                        start(screen, list_cells)
                        pygame.mouse.set_visible(False)
                        STARTED = True
                    elif 110 < pygame.mouse.get_pos()[0] < 290 and 250 < pygame.mouse.get_pos()[1] < 300 :
                        help(screen)
                        go_back = True
                        STARTED = True
            else :
                if 150 < pygame.mouse.get_pos()[0] < 260 and 100 < pygame.mouse.get_pos()[1] < 130 :
                    OVER = False
                    list_cells = [[0] * 4 for i in range(4)]
                    start(screen, list_cells)
        elif event.type == pygame.KEYDOWN :
            if not OVER :
                if STARTED :
                    if check_for_game_over(list_cells) :
                        if event.key == pygame.K_LEFT :
                            if move_left(list_cells):
                                draw_new_box(screen, list_cells)
                            else :
                                draw_numbers_white(screen, list_cells)
                        elif event.key == pygame.K_RIGHT :
                            if move_right(list_cells):
                                draw_new_box(screen, list_cells)
                            else :
                                draw_numbers_white(screen, list_cells)
                        elif event.key == pygame.K_DOWN :
                            if move_down(list_cells):
                                draw_new_box(screen, list_cells)
                            else :
                                draw_numbers_white(screen, list_cells)
                        elif event.key == pygame.K_UP :
                            if move_up(list_cells):
                                draw_new_box(screen, list_cells)
                            else :
                                draw_numbers_white(screen, list_cells)
                    else :
                        OVER = True
                        pygame.mouse.set_visible(True)
                        screen.fill((188 , 143 , 143))
                        font = pygame.font.SysFont('verdana' , 56)
                        text = font.render('GAME OVER' , 1 , (224 , 255 , 255))
                        screen.blit(text , (30 , 30))
                        pygame.draw.rect(screen , (188 , 143 , 143) , (150 , 100 , 180 , 30))
                        font1 = pygame.font.SysFont('verdana' , 30)
                        text1 = font1.render('Повтор' , 1 , (224 , 255 , 255))
                        screen.blit(text1 , (150 , 100))
                        pygame.display.update()
