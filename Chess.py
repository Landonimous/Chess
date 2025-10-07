import abc
from random import randint


def get_poss_moves(cords, position):  # функция для плучения возможных ходов конкретной фигуры
    y, x = cords  # координаты фигуры
    piece = position[y][x]  # фигура
    ans = []  # массив с итоговыми возможными ходами
    """ Функция для пешки"""
    if piece[-1] == 'p':
        if piece[0] == 'w':  # разбиваем на 2 случая (белая и чёрная)
            if x != 0:  # если пешка не у левого края доски
                if position[y + 1][x - 1] not in empty_spot:  # пешка может есть наискосок
                    if position[y + 1][x - 1][0] != 'w':  # если фигура другого цвета
                        ans.append([y + 1, x - 1, ['w', 'p']])  # добавляем ход
            if x != 7:  # если пешка не у правого края доски
                if position[y + 1][x + 1] not in empty_spot:
                    if position[y + 1][x + 1][0] != 'w':  # если фигура другого цвета
                        ans.append([y + 1, x + 1, ['w', 'p']])  # добавляем ход
            if y != 1:  # отдельно позже рассмотрим случай, когда пешка на начальной позиции
                if y != 6:  # если пешка не на предпоследней полосе
                    if position[y + 1][x] in empty_spot:  # если спереди ничего нет ход возможен
                        ans.append([y + 1, x, ['w', 'p']])
                else:  # превращаем в ферзя если можем
                    if position[7][x] in empty_spot:
                        ans.append([7, x, ['w', 'q']])
            if y == 1:  # с первой позиции может быть сразу 2 хода вперёд
                if position[2][x] in empty_spot:
                    ans.append([2, x, ['w', 'p']])
                    if position[3][x] in empty_spot:
                        ans.append([3, x, ['w', 'p']])
        else:  # то же самое для чёрной пешки
            if x != 0:
                if position[y - 1][x - 1] not in empty_spot:
                    if position[y - 1][x - 1][0] != 'b':
                        ans.append([y - 1, x - 1, ['b', 'p']])
            if x != 7:
                if position[y - 1][x + 1] not in empty_spot:
                    if position[y - 1][x + 1][0] != 'b':
                        ans.append([y - 1, x + 1, ['b', 'p']])
            if y != 6:
                if y != 1:
                    if position[y - 1][x] in empty_spot:
                        ans.append([y - 1, x, ['b', 'p']])
                else:
                    if position[0][x] in empty_spot:
                        ans.append([0, x, ['b', 'q']])
            else:
                if position[5][x] in empty_spot:
                    ans.append([5, x, ['b', 'p']])
                    if position[4][x] in empty_spot:
                        ans.append([4, x, ['b', 'p']])

    if piece[-1] == 'r':  # ладья

        for r_ind in range(x + 1, 8):  # идём вправо, пока можем
            if position[y][r_ind] == '--':
                ans.append([y, r_ind, piece])
                continue
            elif position[y][r_ind][0] != piece[0]:  # реализуем взятие
                ans.append([y, r_ind, piece])
                break
            break  # если врезаемся в нашу фигуру - дальше идти нельзя

        for r_ind2 in range(x - 1, -1, -1):  # идём влево, пока можем
            if position[y][r_ind2] == '--':
                ans.append([y, r_ind2, piece])
                continue
            elif position[y][r_ind2][0] != piece[0]:
                ans.append([y, r_ind2, piece])
                break
            break

        for r_ind3 in range(y + 1, 8):  # идём вверх, пока можем
            if position[r_ind3][x] == '--':
                ans.append([r_ind3, x, piece])
                continue
            elif position[r_ind3][x][0] != piece[0]:
                ans.append([r_ind3, x, piece])
                break
            break
        for r_ind4 in range(y - 1, -1, -1):  # идём вниз, пока можем
            if position[r_ind4][x] == '--':
                ans.append([r_ind4, x, piece])
                continue
            elif position[r_ind4][x][0] != piece[0]:
                ans.append([r_ind4, x, piece])
                break
            break

    if piece[-1] == 'b':  # слон
        b_gor, b_ver = y, x
        while True:  # идём направо наверх, пока можем
            b_gor += 1
            b_ver += 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём налево наверх, пока можем
            b_gor -= 1
            b_ver += 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём налево вниз, пока можем
            b_gor -= 1
            b_ver -= 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём направо вниз, пока можем
            b_gor += 1
            b_ver -= 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

    if piece[-1] == 'k':  # конь
        if x + 1 <= 7 and y + 2 <= 7:
            if position[y + 2][x + 1] == '--' or position[y + 2][x + 1][0] != piece[0]:
                ans.append([y + 2, x + 1, piece])

        if x - 1 >= 0 and y + 2 <= 7:
            if position[y + 2][x - 1] == '--' or position[y + 2][x - 1][0] != piece[0]:
                ans.append([y + 2, x - 1, piece])

        if x - 1 >= 0 and y - 2 >= 0:
            if position[y - 2][x - 1] == '--' or position[y - 2][x - 1][0] != piece[0]:
                ans.append([y - 2, x - 1, piece])

        if x + 1 <= 7 and y - 2 >= 0:
            if position[y - 2][x + 1] == '--' or position[y - 2][x + 1][0] != piece[0]:
                ans.append([y - 2, x + 1, piece])
#
#
        if x + 2 <= 7 and y + 1 <= 7:
            if position[y + 1][x + 2] == '--' or position[y + 1][x + 2][0] != piece[0]:
                ans.append([y + 1, x + 2, piece])

        if x - 2 >= 0 and y + 1 <= 7:
            if position[y + 1][x - 2] == '--' or position[y + 1][x - 2][0] != piece[0]:
                ans.append([y + 1, x - 2, piece])

        if x - 2 >= 0 and y - 1 >= 0:
            if position[y - 1][x - 2] == '--' or position[y - 1][x - 2][0] != piece[0]:
                ans.append([y - 1, x - 2, piece])

        if x + 2 <= 7 and y - 1 >= 0:
            if position[y - 1][x + 2] == '--' or position[y - 1][x + 2][0] != piece[0]:
                ans.append([y - 1, x + 2, piece])

    if piece[1] == 'q':  # ферзь
        """ сначала делаем такие же ходы, как у слона"""
        b_gor, b_ver = y, x
        while True:  # идём направо наверх, пока можем
            b_gor += 1
            b_ver += 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (
                    position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём налево наверх, пока можем
            b_gor -= 1
            b_ver += 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём налево вниз, пока можем
            b_gor -= 1
            b_ver -= 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (
                    position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        b_gor, b_ver = y, x
        while True:  # идём направо вниз, пока можем
            b_gor += 1
            b_ver -= 1
            if b_gor > 7 or b_ver > 7 or b_gor < 0 or b_ver < 0:
                break
            if position[b_gor][b_ver] == '--' or (
                    position[b_gor][b_ver][0] != 'w' and position[b_gor][b_ver][0] != 'b'):
                ans.append([b_gor, b_ver, piece])
            else:
                if position[b_gor][b_ver][0] != piece[0]:
                    ans.append([b_gor, b_ver, piece])
                break

        """ дальше такие же ходы, как у ладьи """

        for r_ind in range(x + 1, 8):  # идём вправо, пока можем
            if position[y][r_ind] == '--':
                ans.append([y, r_ind, piece])
                continue
            elif position[y][r_ind][0] != piece[0]:  # реализуем взятие
                ans.append([y, r_ind, piece])
                break
            break  # если врезаемся в нашу фигуру - дальше идти нельзя

        for r_ind2 in range(x - 1, -1, -1):  # идём влево, пока можем
            if position[y][r_ind2] == '--':
                ans.append([y, r_ind2, piece])
                continue
            elif position[y][r_ind2][0] != piece[0]:
                ans.append([y, r_ind2, piece])
                break
            break

        for r_ind3 in range(y + 1, 8):  # идём вверх, пока можем
            if position[r_ind3][x] == '--':
                ans.append([r_ind3, x, piece])
                continue
            elif position[r_ind3][x][0] != piece[0]:
                ans.append([r_ind3, x, piece])
                break
            break
        for r_ind4 in range(y - 1, -1, -1):  # идём вниз, пока можем
            if position[r_ind4][x] == '--':
                ans.append([r_ind4, x, piece])
                continue
            elif position[r_ind4][x][0] != piece[0]:
                ans.append([r_ind4, x, piece])
                break
            break

    if piece[1] == 'K':  # король
        per = x
        x = y
        y = per
        if x + 1 <= 7 and y + 1 <= 7:
            if position[x + 1][y + 1] == '--' or position[x + 1][y + 1][0] != piece[0]:
                ans.append([x + 1, y + 1, piece])

        if x - 1 >= 0 and y + 1 <= 7:
            if position[x - 1][y + 1] == '--' or position[x - 1][y + 1][0] != piece[0]:
                ans.append([x - 1, y + 1, piece])

        if x - 1 >= 0 and y - 1 >= 0:
            if position[x - 1][y - 1] == '--' or position[x - 1][y - 1][0] != piece[0]:
                ans.append([x - 1, y - 1, piece])

        if x + 1 <= 7 and y - 1 >= 0:
            if position[x + 1][y - 1] == '--' or position[x + 1][y - 1][0] != piece[0]:
                ans.append([x + 1, y - 1, piece])
#
#
        if x + 1 <= 7:
            if position[x + 1][y] == '--' or position[x + 1][y][0] != piece[0]:
                ans.append([x + 1, y, piece])

        if x - 1 >= 0:
            if position[x - 1][y] == '--' or position[x - 1][y][0] != piece[0]:
                ans.append([x - 1, y, piece])

        if y - 1 >= 0:
            if position[x][y - 1] == '--' or position[x][y - 1][0] != piece[0]:
                ans.append([x, y - 1, piece])

        if y + 1 <= 7:
            if position[x][y + 1] == '--' or position[x][y + 1][0] != piece[0]:
                ans.append([x, y + 1, piece])
    return ans


def is_mate(possible_moves_mate_edition, position):
    index_for_mate = -1
    for move_mate in possible_moves_mate_edition:
        index_for_mate += 1
        x_mate, y_mate = move_mate[0], move_mate[1]
        if position[x_mate][y_mate][1] == 'K':  # если мы можем сходить в короля, то это мат
            return True
    return False


def is_check(which_move, position):  # потом реализую, а то пока сложно, играем без шахов - не заметил шах - проиграл
    # global n_move
    # which_move = n_move
    # global position
    # if which_move % 2 == 0:
    #     for gor_check in range(8):
    #         for ver_check in range(8):
    #             piece_check = position[gor_check][ver_check]
    #             if piece_check[1] == 'K':  # король
    #                 if gor_check + 1 <= 7 and ver_check + 1 <= 7:
    #                     if position[gor_check + 1][ver_check + 1][0] == 'b':
    #                         return True
    #
    #                 if gor_check - 1 >= 0 and ver_check + 1 <= 7:
    #                     if position[gor_check - 1][ver_check + 1][0] == 'b':
    #                         return True
    #
    #                 if gor_check - 1 >= 0 and ver_check - 1 >= 0:
    #                     if position[gor_check - 1][ver_check - 1][0] == 'b':
    #                         return True
    #
    #                 if gor_check + 1 <= 7 and ver_check - 1 >= 0:
    #                     if position[gor_check + 1][ver_check - 1][0] == 'b':
    #                         return True
    #                 #
    #                 #
    #                 if gor_check + 1 <= 7:
    #                     if position[gor_check + 1][ver_check][0] == 'b':
    #                         return True
    #
    #                 if gor_check - 1 >= 0:
    #                     if position[gor_check - 1][ver_check][0] == 'b':
    #                         return True
    #
    #                 if ver_check - 1 >= 0:
    #                     if position[gor_check][ver_check - 1][0] == 'b':
    #                         return True
    #
    #                 if ver_check + 1 <= 7:
    #                     if position[gor_check][ver_check + 1][0] == 'b':
    #                         return True
    #     return False
    # else:
    #     for gor_check in range(8):
    #         for ver_check in range(8):
    #             piece_check = position[gor_check][ver_check]
    #             if piece_check[1] == 'K':  # король
    #                 if gor_check + 1 <= 7 and ver_check + 1 <= 7:
    #                     if position[gor_check + 1][ver_check + 1][0] == 'w':
    #                         return True
    #
    #                 if gor_check - 1 >= 0 and ver_check + 1 <= 7:
    #                     if position[gor_check - 1][ver_check + 1][0] == 'w':
    #                         return True
    #
    #                 if gor_check - 1 >= 0 and ver_check - 1 >= 0:
    #                     if position[gor_check - 1][ver_check - 1][0] == 'w':
    #                         return True
    #
    #                 if gor_check + 1 <= 7 and ver_check - 1 >= 0:
    #                     if position[gor_check + 1][ver_check - 1][0] == 'w':
    #                         return True
    #                 #
    #                 #
    #                 if gor_check + 1 <= 7:
    #                     if position[gor_check + 1][ver_check][0] == 'w':
    #                         return True
    #
    #                 if gor_check - 1 >= 0:
    #                     if position[gor_check - 1][ver_check][0] == 'w':
    #                         return True
    #
    #                 if ver_check - 1 >= 0:
    #                     if position[gor_check][ver_check - 1][0] == 'w':
    #                         return True
    #
    #                 if ver_check + 1 <= 7:
    #                     if position[gor_check][ver_check + 1][0] == 'w':
    #                         return True
    return False


def get_check_moves(cords, position):  # тоже потом реализую, пока лень
    return []


def get_possible_moves_if_checked(which_move_now, position):
    ans_checked = []
    if which_move_now % 2 == 0:
        char_which_move = 'w'
    else:
        char_which_move = 'b'
    for gor_check in range(8):
        for ver_check in range(8):
            if position[gor_check][ver_check][0] == char_which_move and position[gor_check][ver_check][1] == 'K':  # король нашего цвета
                if gor_check + 1 <= 7 and ver_check + 1 <= 7:
                    if position[gor_check + 1][ver_check + 1] == '--' or position[gor_check + 1][ver_check + 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check + 1, ver_check + 1, position[gor_check][ver_check]])

                if gor_check - 1 >= 0 and ver_check + 1 <= 7:
                    if position[gor_check - 1][ver_check + 1] == '--' or position[gor_check - 1][ver_check + 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check - 1, ver_check + 1, position[gor_check][ver_check]])

                if gor_check - 1 >= 0 and ver_check - 1 >= 0:
                    if position[gor_check - 1][ver_check - 1] == '--' or position[gor_check - 1][ver_check - 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check - 1, ver_check - 1, position[gor_check][ver_check]])

                if gor_check + 1 <= 7 and ver_check - 1 >= 0:
                    if position[gor_check + 1][ver_check - 1] == '--' or position[gor_check + 1][ver_check - 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check + 1, ver_check - 1, position[gor_check][ver_check]])
                #
                #
                if gor_check + 1 <= 7:
                    if position[gor_check + 1][ver_check] == '--' or position[gor_check + 1][ver_check][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check + 1, ver_check, position[gor_check][ver_check]])

                if gor_check - 1 >= 0:
                    if position[gor_check - 1][ver_check] == '--' or position[gor_check - 1][ver_check][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check - 1, ver_check, position[gor_check][ver_check]])

                if ver_check - 1 >= 0:
                    if position[gor_check][ver_check - 1] == '--' or position[gor_check][ver_check - 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check, ver_check - 1, position[gor_check][ver_check]])

                if ver_check + 1 <= 7:
                    if position[gor_check][ver_check + 1] == '--' or position[gor_check][ver_check + 1][0] != \
                            position[gor_check][ver_check][0]:
                        ans_checked.append([gor_check, ver_check + 1, position[gor_check][ver_check]])

                return ans_checked


def print_position(numb_of_move, position):

    print(f'Ход № {n_move // 2 + 1}. Позиция сейчас выглядит так')
    print('--------------------------------------------------')

    show_position = position[:]

    if numb_of_move % 2 != 0:
        for horizontal_lines in range(8):
            for vertical_lines in range(8):
                piece_name = show_position[horizontal_lines][vertical_lines][0] + show_position[horizontal_lines][vertical_lines][1]
                show_position[horizontal_lines][vertical_lines] = piece_name

        for horizontal_lines in range(8):
            print(show_position[horizontal_lines])

    else:
        for horizontal_lines in range(8):
            for vertical_lines in range(8):
                piece_name = show_position[horizontal_lines][vertical_lines][0] + show_position[horizontal_lines][vertical_lines][1]
                show_position[horizontal_lines][vertical_lines] = piece_name

        for horizontal_lines in range(7, -1, -1):
            print(show_position[horizontal_lines][::-1])

    print('--------------------------------------------------')


def change_position(y_old, x_old, y_new, x_new):
    mvd_piece = position_actual[y_old][x_old]
    position_change_edition = position_actual[:]
    position_change_edition[y_new][x_new] = mvd_piece
    position_change_edition[y_old][x_old] = ['-', '-']
    print(position_change_edition)
    return position_change_edition


empty_spot = [['-', '-'], '--']

position_actual = [[['w', 'r'], ['w', 'k'], ['w', 'b'], ['w', 'K'], ['w', 'q'], ['w', 'b'], ['w', 'k'], ['w', 'r']],
            [['w', 'p'], ['w', 'p'], ['w', 'p'], ['w', 'p'], ['w', 'p'], ['w', 'p'], ['w', 'p'], ['w', 'p']],
            [['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-']],
            [['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-']],
            [['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-']],
            [['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-'], ['-', '-']],
            [['b', 'p'], ['b', 'p'], ['b', 'p'], ['b', 'p'], ['b', 'p'], ['b', 'p'], ['b', 'p'], ['b', 'p']],
            [['b', 'r'], ['b', 'k'], ['b', 'b'], ['b', 'K'], ['b', 'q'], ['b', 'b'], ['b', 'k'], ['b', 'r']]]

n_move = 0

amount_moves_without_taking_or_moving_pawns = 0

prev_positions = [position_actual]
if __name__ == "__main__":
    n_move = 0
    while True:

        if n_move % 2 == 0:

            print_position(n_move, position_actual)
            print('Ход белых')
            numb = 0
            fig = []
            for i in range(8):
                for j in range(8):
                    if position_actual[j][i][0] == 'w':
                        numb += 1
                        fig.append([j, i])
                        print(f'№ {numb}. Фигура {position_actual[j][i]}. Координаты: ({j + 1}; {i + 1}).')

            while True:
                picked_p = int(input('Выберите фигуру (введите её №): '))
                po_mo = get_poss_moves(fig[picked_p - 1], position_actual)
                if po_mo == []:
                    print('Нет возможных ходов, выберете заново')
                    continue
                break

            if is_check(n_move, position_actual):
                po_mo = get_check_moves(fig[picked_p - 1], position_actual)
                if po_mo == []:
                    exit('Пат')

            if is_mate(po_mo, position_actual):
                if n_move % 2 == 0:
                    exit('Выиграли белые')
                exit('Выиграли чёрные')

            p_mos = []
            for ind, move in enumerate(po_mo):
                ind_y_move, ind_x_move, piece_move = move
                print(f'№ {ind + 1}. Ход: ({ind_y_move + 1}, {ind_x_move + 1})')
                p_mos.append(move)

            p_mv = int(input('Введите ход (его №): '))

            n_move += 1

            cor_y, cor_x, moved_pc = po_mo[p_mv - 1]

            if moved_pc[1] == 'p' or position_actual[cor_y][cor_x] != ['-', '-']:
                amount_moves_without_taking_or_moving_pawns = 0
            else:
                amount_moves_without_taking_or_moving_pawns += 1

            if amount_moves_without_taking_or_moving_pawns >= 100:
                exit('Пат')

            position_actual = change_position(fig[picked_p - 1][0], fig[picked_p - 1][1], cor_y, cor_x)

            prev_positions.append(position_actual)

            if len(prev_positions) >= 6:
                if position_actual[-1] == position_actual[-2] == position_actual[-3] == position_actual[-4] == position_actual[-5] == position_actual[-6]:
                    exit('Пат')

        if n_move % 2 != 0:

            print_position(n_move, position_actual)
            print('Ход чёрных')
            numb = 0
            fig = []
            for i in range(8):
                for j in range(8):
                    if position_actual[j][i][0] == 'b':
                        numb += 1
                        fig.append([j, i])
                        print(f'№ {numb}. Фигура {position_actual[j][i]}. Координаты: ({j + 1}; {i + 1}).')

            while True:
                picked_p = int(input('Выберите фигуру (введите её №): '))
                po_mo = get_poss_moves(fig[picked_p - 1], position_actual)
                if po_mo == []:
                    print('Нет возможных ходов, выберете заново')
                    continue
                break

            if is_check(n_move, position_actual):
                po_mo = get_check_moves(fig[picked_p - 1], position_actual)
                if po_mo == []:
                    exit('Пат')

            if is_mate(po_mo, position_actual):
                if n_move % 2 == 0:
                    exit('Выиграли белые')
                exit('Выиграли чёрные')

            p_mos = []
            for ind, move in enumerate(po_mo):
                ind_y_move, ind_x_move, piece_move = move
                print(f'№ {ind + 1}. Ход: ({ind_y_move + 1}, {ind_x_move + 1})')
                p_mos.append(move)

            p_mv = int(input('Введите ход (его №): '))

            n_move += 1

            cor_y, cor_x, moved_pc = po_mo[p_mv - 1]

            if moved_pc[1] == 'p' or position_actual[cor_y][cor_x] != ['-', '-']:
                amount_moves_without_taking_or_moving_pawns = 0
            else:
                amount_moves_without_taking_or_moving_pawns += 1

            if amount_moves_without_taking_or_moving_pawns >= 100:
                exit('Пат')

            position_actual = change_position(fig[picked_p - 1][0], fig[picked_p - 1][1], cor_y, cor_x)

            prev_positions.append(position_actual)

            if len(prev_positions) >= 6:
                if position_actual[-1] == position_actual[-2] == position_actual[-3] == position_actual[-4] == position_actual[-5] == position_actual[-6]:
                    exit('Пат')
