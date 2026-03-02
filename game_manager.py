from Game import Board


def main():
    board = Board()
    board.display()
    board.make_move(1, 1, 'X')
    print('Ход сделан!')
    board.display()


if __name__ == '__main__':
    main()
    print(print.__doc__)