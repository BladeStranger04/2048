# проверка проигрыша
def check_for_game_over(list_cells) :
    for i in range(4):
        for j in range(4):
            cell = list_cells[i][j]

            # проверка на ноль
            if cell == 0:
                return True

            # сюда кладем соседей
            neighbors = [] 
            if i > 0:
                neighbors.append(list_cells[i - 1][j])
            if j > 0:
                neighbors.append(list_cells[i][j - 1])
            if j < 3:
                neighbors.append(list_cells[i][j + 1])
            if i < 3: 
                neighbors.append(list_cells[i + 1][j])

            # на выходе получаем 2-3-4 соседей, проверяем их на равенство
            for neighbor in neighbors:
                if cell == neighbor:
                    return True
