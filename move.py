# движение влево
def move_left(list_cells) :
    need_to_draw = False
    x , y = 0 , -1
    for i in list_cells :
        y += 1
        if list_cells[y][x] == 0 and (list_cells[y][x + 1] != 0 or list_cells[y][x + 2] != 0 or
                                      list_cells[y][x + 3] != 0) :
            need_to_draw = True
        if list_cells[y][x + 1] == 0 and (list_cells[y][x + 2] != 0 or list_cells[y][x + 3] != 0) :
            need_to_draw = True
        if list_cells[y][x + 2] == 0 and list_cells[y][x + 3] != 0 :
            need_to_draw = True
        if list_cells[y][x] == 0 :
            for i in range(4) :
                if list_cells[y][x] == 0 :
                    list_cells[y][x] = list_cells[y][x + 1]
                    list_cells[y][x + 1] = list_cells[y][x + 2]
                    list_cells[y][x + 2] = list_cells[y][x + 3]
                    list_cells[y][x + 3] = 0
                else :
                    break
        if list_cells[y][x + 1] == 0 :
            for i in range(3) :
                if list_cells[y][x + 1] == 0 :
                    list_cells[y][x + 1] = list_cells[y][x + 2]
                    list_cells[y][x + 2] = list_cells[y][x + 3]
                    list_cells[y][x + 3] = 0
                else :
                    break
        if list_cells[y][x + 2] == 0 :
            for i in range(2) :
                if list_cells[y][x + 2] == 0 :
                    list_cells[y][x + 2] = list_cells[y][x + 3]
                    list_cells[y][x + 3] = 0
                else :
                    break
        if list_cells[y][x] == list_cells[y][x + 1] and list_cells[y][x] != 0 :
            if list_cells[y][x + 2] == list_cells[y][x + 3] and list_cells[y][x] != 0 :
                list_cells[y][x] += list_cells[y][x + 1]
                list_cells[y][x + 2] += list_cells[y][x + 3]
                list_cells[y][x + 1] = list_cells[y][x + 2]
                list_cells[y][x + 2] = 0
                list_cells[y][x + 3] = 0
                need_to_draw = True
            else :
                list_cells[y][x] += list_cells[y][x + 1]
                list_cells[y][x + 1] = list_cells[y][x + 2]
                list_cells[y][x + 2] = list_cells[y][x + 3]
                list_cells[y][x + 3] = 0
        elif list_cells[y][x + 1] == list_cells[y][x + 2] and list_cells[y][x + 1] != 0 :
            list_cells[y][x + 1] += list_cells[y][x + 2]
            list_cells[y][x + 2] = list_cells[y][x + 3]
            list_cells[y][x + 3] = 0
            need_to_draw = True
        elif list_cells[y][x + 2] == list_cells[y][x + 3] and list_cells[y][x + 2] != 0 :
            list_cells[y][x + 2] += list_cells[y][x + 3]
            list_cells[y][x + 3] = 0
            need_to_draw = True
    return need_to_draw


# движение вправо
def move_right(list_cells) :
    need_to_draw = False
    x , y = 3 , -1
    for i in list_cells :
        y += 1
        if list_cells[y][x] == 0 and (list_cells[y][x - 1] != 0 or list_cells[y][x - 2] != 0 or
                                      list_cells[y][x - 3] != 0) :
            need_to_draw = True
        if list_cells[y][x - 1] == 0 and (list_cells[y][x - 2] != 0 or list_cells[y][x - 3] != 0) :
            need_to_draw = True
        if list_cells[y][x - 2] == 0 and list_cells[y][x - 3] != 0 :
            need_to_draw = True
        if list_cells[y][x] == 0 :
            for i in range(4) :
                if list_cells[y][x] == 0 :
                    list_cells[y][x] = list_cells[y][x - 1]
                    list_cells[y][x - 1] = list_cells[y][x - 2]
                    list_cells[y][x - 2] = list_cells[y][x - 3]
                    list_cells[y][x - 3] = 0
                else :
                    break
        if list_cells[y][x - 1] == 0 :
            for i in range(3) :
                if list_cells[y][x - 1] == 0 :
                    list_cells[y][x - 1] = list_cells[y][x - 2]
                    list_cells[y][x - 2] = list_cells[y][x - 3]
                    list_cells[y][x - 3] = 0
                else :
                    break
        if list_cells[y][x - 2] == 0 :
            for i in range(2) :
                if list_cells[y][x - 2] == 0 :
                    list_cells[y][x - 2] = list_cells[y][x - 3]
                    list_cells[y][x - 3] = 0
                else :
                    break
        if list_cells[y][x] == list_cells[y][x - 1] and list_cells[y][x] != 0 :
            if list_cells[y][x - 2] == list_cells[y][x - 3] and list_cells[y][x] != 0 :
                list_cells[y][x] += list_cells[y][x - 1]
                list_cells[y][x - 2] += list_cells[y][x - 3]
                list_cells[y][x - 1] = list_cells[y][x - 2]
                list_cells[y][x - 2] = 0
                list_cells[y][x - 3] = 0
                need_to_draw = True
            elif list_cells[y][x - 2] != list_cells[y][x - 3] :
                list_cells[y][x] += list_cells[y][x - 1]
                list_cells[y][x - 1] = list_cells[y][x - 2]
                list_cells[y][x - 2] = list_cells[y][x - 3]
                list_cells[y][x - 3] = 0
        elif list_cells[y][x - 1] == list_cells[y][x - 2] and list_cells[y][x - 1] != 0 :
            list_cells[y][x - 1] += list_cells[y][x - 2]
            list_cells[y][x - 2] = list_cells[y][x - 3]
            list_cells[y][x - 3] = 0
            need_to_draw = True
        elif list_cells[y][x - 2] == list_cells[y][x - 3] and list_cells[y][x - 2] != 0 :
            list_cells[y][x - 2] += list_cells[y][x - 3]
            list_cells[y][x - 3] = 0
            need_to_draw = True
    return need_to_draw


# движение вниз
def move_down(list_cells) :
    need_to_draw = False
    x , y = -1 , 3
    for i in list_cells :
        x += 1
        if list_cells[y][x] == 0 and (list_cells[y - 1][x] != 0 or list_cells[y - 2][x] != 0 or
                                      list_cells[y - 3][x] != 0) :
            need_to_draw = True
        if list_cells[y - 1][x] == 0 and (list_cells[y - 2][x] != 0 or list_cells[y - 3][x] != 0) :
            need_to_draw = True
        if list_cells[y - 2][x] == 0 and list_cells[y - 3][x] != 0 :
            need_to_draw = True
        if list_cells[y][x] == 0 :
            for i in range(4) :
                if list_cells[y][x] == 0 :
                    list_cells[y][x] = list_cells[y - 1][x]
                    list_cells[y - 1][x] = list_cells[y - 2][x]
                    list_cells[y - 2][x] = list_cells[y - 3][x]
                    list_cells[y - 3][x] = 0
                else :
                    break
        if list_cells[y - 1][x] == 0 :
            for i in range(3) :
                if list_cells[y - 1][x] == 0 :
                    list_cells[y - 1][x] = list_cells[y - 2][x]
                    list_cells[y - 2][x] = list_cells[y - 3][x]
                    list_cells[y - 3][x] = 0
                else :
                    break
        if list_cells[y - 2][x] == 0 :
            for i in range(2) :
                if list_cells[y - 2][x] == 0 :
                    list_cells[y - 2][x] = list_cells[y - 3][x]
                    list_cells[y - 3][x] = 0
                else :
                    break
        if list_cells[y][x] == list_cells[y - 1][x] and list_cells[y][x] != 0 :
            if list_cells[y - 2][x] == list_cells[y - 3][x] and list_cells[y][x] != 0 :
                list_cells[y][x] += list_cells[y - 1][x]
                list_cells[y - 2][x] += list_cells[y - 3][x]
                list_cells[y - 1][x] = list_cells[y - 2][x]
                list_cells[y - 2][x] = 0
                list_cells[y - 3][x] = 0
                need_to_draw = True
            elif list_cells[y - 2][x] != list_cells[y - 3][x] :
                list_cells[y][x] += list_cells[y - 1][x]
                list_cells[y - 1][x] = list_cells[y - 2][x]
                list_cells[y - 2][x] = list_cells[y - 3][x]
                list_cells[y - 3][x] = 0
        elif list_cells[y - 1][x] == list_cells[y - 2][x] and list_cells[y - 1][x] != 0 :
            list_cells[y - 1][x] += list_cells[y - 2][x]
            list_cells[y - 2][x] = list_cells[y - 3][x]
            list_cells[y - 3][x] = 0
            need_to_draw = True
        elif list_cells[y - 2][x] == list_cells[y - 3][x] and list_cells[y - 2][x] != 0 :
            list_cells[y - 2][x] += list_cells[y - 3][x]
            list_cells[y - 3][x] = 0
            need_to_draw = True
    return need_to_draw


# движение вверх
def move_up(list_cells) :
    need_to_draw = False
    x , y = -1 , 0
    for i in list_cells :
        x += 1
        if list_cells[y][x] == 0 and (list_cells[y + 1][x] != 0 or list_cells[y + 2][x] != 0 or
                                      list_cells[y + 3][x] != 0) :
            need_to_draw = True
        if list_cells[y + 1][x] == 0 and (list_cells[y + 2][x] != 0 or list_cells[y + 3][x] != 0) :
            need_to_draw = True
        if list_cells[y + 2][x] == 0 and list_cells[y + 3][x] != 0 :
            need_to_draw = True
        if list_cells[y][x] == 0 :
            for i in range(4) :
                if list_cells[y][x] == 0 :
                    list_cells[y][x] = list_cells[y + 1][x]
                    list_cells[y + 1][x] = list_cells[y + 2][x]
                    list_cells[y + 2][x] = list_cells[y + 3][x]
                    list_cells[y + 3][x] = 0
                else :
                    break
        if list_cells[y + 1][x] == 0 :
            for i in range(3) :
                if list_cells[y + 1][x] == 0 :
                    list_cells[y + 1][x] = list_cells[y + 2][x]
                    list_cells[y + 2][x] = list_cells[y + 3][x]
                    list_cells[y + 3][x] = 0
                else :
                    break
        if list_cells[y + 2][x] == 0 :
            for i in range(2) :
                if list_cells[y + 2][x] == 0 :
                    list_cells[y + 2][x] = list_cells[y + 3][x]
                    list_cells[y + 3][x] = 0
                else :
                    break
        if list_cells[y][x] == list_cells[y + 1][x] and list_cells[y][x] != 0 :
            if list_cells[y + 2][x] == list_cells[y + 3][x] and list_cells[y][x] != 0 :
                list_cells[y][x] += list_cells[y + 1][x]
                list_cells[y + 2][x] += list_cells[y + 3][x]
                list_cells[y + 1][x] = list_cells[y + 2][x]
                list_cells[y + 2][x] = 0
                list_cells[y + 3][x] = 0
                need_to_draw = True
            elif list_cells[y + 2][x] != list_cells[y + 3][x] :
                list_cells[y][x] += list_cells[y + 1][x]
                list_cells[y + 1][x] = list_cells[y + 2][x]
                list_cells[y + 2][x] = list_cells[y + 3][x]
                list_cells[y + 3][x] = 0
        elif list_cells[y + 1][x] == list_cells[y + 2][x] and list_cells[y + 1][x] != 0 :
            list_cells[y + 1][x] += list_cells[y + 2][x]
            list_cells[y + 2][x] = list_cells[y + 3][x]
            list_cells[y + 3][x] = 0
            need_to_draw = True
        elif list_cells[y + 2][x] == list_cells[y + 3][x] and list_cells[y + 2][x] != 0 :
            list_cells[y + 2][x] += list_cells[y + 3][x]
            list_cells[y + 3][x] = 0
            need_to_draw = True
    return need_to_draw
