import pygame, random


# функция отрисовки цифр белым цветом
def draw_numbers_white(screen, list_cells) :
    x1 , y1 , side = 0 , 0 , 100
    for i in range(4) :
        for j in range(4) :
            pygame.draw.rect(screen , (222 , 184 , 135) , ((x1 , y1) , (side , side)) , 0)
            pygame.draw.rect(screen , (255 , 255 , 255) , ((x1 , y1) , (side , side)) , 1)
            x1 += 100
        x1 = 0
        y1 += 100
        pygame.display.flip()
    x , y = 0 , 0
    for i in list_cells :
        y += 1
        for j in i :
            x += 1
            if j != 0 :
                if j == 2 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (255 , 255 , 255))
                    if x == 0 :
                        screen.blit(text , (40 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (40 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 4 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (175 , 238 , 238))
                    if x == 0 :
                        screen.blit(text , (40 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (40 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 8 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (95 , 158 , 160))
                    if x == 0 :
                        screen.blit(text , (40 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (40 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 16 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (210 , 105 , 30))
                    if x == 0 :
                        screen.blit(text , (35 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (35 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 32 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (70 , 130 , 180))
                    if x == 0 :
                        screen.blit(text , (35 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (35 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 64 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (220 , 20 , 60))
                    if x == 0 :
                        screen.blit(text , (35 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (35 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 128 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (255 , 219 , 90))
                    if x == 0 :
                        screen.blit(text , (25 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (25 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 256 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (229 , 200 , 70))
                    if x == 0 :
                        screen.blit(text , (25 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (25 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 512 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (229 , 180 , 50))
                    if x == 0 :
                        screen.blit(text , (25 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (25 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 1024 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (229 , 170 , 40))
                    if x == 0 :
                        screen.blit(text , (15 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (15 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                elif j == 2048 :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (229 , 160 , 20))
                    if x == 0 :
                        screen.blit(text , (15 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (15 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                else :
                    font = pygame.font.SysFont('verdana' , 32)
                    text = font.render(str(j) , 1 , (0 , 0 , 0))
                    if x == 0 :
                        screen.blit(text , (0 , 30 + (y * 100)))
                    else :
                        screen.blit(text , (0 + ((x - 1) * 100) , 30 + ((y - 1) * 100)))
                pygame.display.update()
        x = 0


# рисовка новой клетки
def draw_new_box(screen, list_cells) :
    DrawOrNot = False
    for i in list_cells :
        for j in i :
            if j == 0 :
                DrawOrNot = True
    if DrawOrNot :
        while DrawOrNot :
            random_cell = random.choice(range(16))
            x = random_cell % 4
            y = random_cell // 4
            if x == 0 :
                x = 4
            if list_cells[y][x - 1] == 0 :
                DrawOrNot = False
        draw_numbers_white(screen, list_cells)
        list_cells[y][x - 1] = 2
        font = pygame.font.SysFont('verdana' , 32)
        text = font.render('2' , 1 , (255 , 255 , 0))
        screen.blit(text , (40 + ((x - 1) * 100) , 30 + (y * 100)))
        pygame.display.update()


# отрисовка начального экрана
def draw_start_screen(screen, pos=None) :
    if pos is not None :
        if 120 < pos[0] < 270 and 150 < pos[1] < 200 :
            pygame.draw.rect(screen , (188 , 143 , 143) , (120 , 150 , 240 , 40))
            font = pygame.font.SysFont('verdana' , 40)
            text = font.render('Начать' , 1 , (255 , 215 , 0))
            screen.blit(text , (120 , 150))
            pygame.display.update()
        elif 110 < pos[0] < 290 and 250 < pos[1] < 300 :
            pygame.draw.rect(screen , (188 , 143 , 143) , (110 , 250 , 280 , 40))
            font = pygame.font.SysFont('verdana' , 40)
            text = font.render('Справка' , 1 , (255 , 215 , 0))
            screen.blit(text , (105 , 250))
            pygame.display.update()
        else :
            font = pygame.font.SysFont('verdana' , 40)
            text = font.render('Начать' , 0 , (255 , 255 , 255))
            screen.blit(text , (120 , 150))

            font = pygame.font.SysFont('verdana' , 40)
            text = font.render('Справка' , 0 , (255 , 255 , 255))
            screen.blit(text , (105 , 250))
            pygame.display.update()
    else :
        screen.fill((188 , 143 , 143))
        font = pygame.font.SysFont('verdana' , 72)
        text = font.render('2048' , 1 , (224 , 255 , 255))
        screen.blit(text , (100 , 10))

        font = pygame.font.SysFont('verdana' , 40)
        text = font.render('Начать' , 1 , (255 , 255 , 255))
        screen.blit(text , (120 , 150))

        font = pygame.font.SysFont('verdana' , 40)
        text = font.render('Справка' , 1 , (255 , 255 , 255))
        screen.blit(text , (105 , 250))
        pygame.display.update()