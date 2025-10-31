# -*- coding: utf-8 -*-
from random import choice

# --- Constantes do Jogo ---
# Mapeia a entrada do teclado (1-9) para as coordenadas (linha, coluna) do tabuleiro.
BOARD_MAP = {
    1: (2, 0),
    2: (2, 1),
    3: (2, 2),
    4: (1, 0),
    5: (1, 1),
    6: (1, 2),
    7: (0, 0),
    8: (0, 1),
    9: (0, 2),
}

# Todas as combinações de coordenadas que resultam em uma vitória.
WINNING_COMBINATIONS = [
    # Colunas
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    # Linhas
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    # Diagonais
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]

PRE_WINNING_COMBONATIONS = {
    # Diagonal principal
    (1, 2): [(0, 0), (2, 2)],
    # Diagonal secundário
    (1, 0): [(0, 2), (2, 0)],
    # Combinações de L
    (0, 0): [(0, 1), (1, 0), (0, 2), (2, 0)],
    (2, 0): [(1, 0), (2, 1), (0, 0), (2, 2)],
    (2, 2): [(2, 1), (1, 2), (2, 0), (0, 2)],
    (0, 2): [(1, 2), (0, 1), (2, 2), (0, 0)],
}

# Tabuleiro de exemplo para mostrar as posições ao jogador.
SAMPLE_BOARD = [
    [7, 8, 9],
    [4, 5, 6],
    [1, 2, 3],
]

# Marcadores dos jogadores. 0 é espaço vazio, 1 é 'X', 2 é 'O'.
MARKS = [" ", "X", "O"]

# Variáveis que armazenam o estado atual do jogo.
player_moves = None
available_moves = None
round_count = None
current_player = None


# --- Funções do Jogo ---


def initialize_game(ip_adress):
    """Iinicia ou reseta o estado do jogo para começar uma nova partida."""
    global board, player_moves, available_moves, round_count, current_player

    board = [[" " for _ in range(3)] for _ in range(3)]
    player_moves = {1: [], 2: []}
    available_moves = BOARD_MAP.copy()
    round_count = 1
    current_player = 1  # O jogador 1 sempre começa

    if ip_adress == "127.0.0.1":
        robot_color = str(
            input(
                "Qual a cor das peças que o robô jogará? \n [0] para vermelho \n [1] para verde"
            )
        )
    else:
        robot_color = ""
    input_loop = True

    while input_loop and ip_adress == "127.0.0.1":
        if robot_color == "0":
            robot_color = "red"
            input_loop = False
        elif robot_color == "1":
            robot_color = "green"
            input_loop = False
        else:
            robot_color = input(
                "Qual a cor das peças que o robô jogará? \n [0] para vermelho \n [1] para verde"
            )
    print(board)
    return robot_color, board


def win_or_draw_robot(current_board):
    player_marks = [
        (i, j)
        for i in range(len(current_board))
        for j in range(len(current_board))
        if current_board[i][j] == "X"
    ]
    robot_marks = [
        (i, j)
        for i in range(len(current_board))
        for j in range(len(current_board))
        if current_board[i][j] == "O"
    ]
    without_cross_circle_list = [
        (i, j)
        for i in range(len(current_board))
        for j in range(len(current_board))
        if current_board[i][j] == " "
    ]

    # Definir o primeiro movimento do Robô
    if len(player_marks) == 1:
        if current_board[1][1] == "X":
            return (0, 0)
        else:
            return (1, 1)
    # Verificação do campo para analisar se usuário irá ganhar na sua
    # próxima rodada
    elif len(player_marks) == 2:
        set_player_marks = set(player_marks)
        for key, values in PRE_WINNING_COMBONATIONS.items():
            if set_player_marks.issubset(set(values)):
                return key

    # Verificação para o Robô vencer nessa rodada
    winning_combinations_robot_aux = []
    for combinations in WINNING_COMBINATIONS:
        for combination in combinations:
            if combination in robot_marks:
                winning_combinations_robot_aux.append(combination)
        difference_win = tuple(
            set(combinations).difference(winning_combinations_robot_aux)
        )[0]
        if (
            len(winning_combinations_robot_aux) == 2
            and difference_win not in player_marks
        ):
            return difference_win

        winning_combinations_robot_aux.clear()

    # Verificação para o Robô não perder nessa rodada
    winning_combinations_player_aux = []
    for combinations in WINNING_COMBINATIONS:
        for combination in combinations:
            if combination in player_marks:
                winning_combinations_player_aux.append(combination)
        difference_draw = tuple(
            set(combinations).difference(winning_combinations_player_aux)
        )[0]
        if (
            len(winning_combinations_player_aux) == 2
            and difference_draw not in robot_marks
        ):
            return difference_draw

        winning_combinations_player_aux.clear()

    # Retornar o primeiro par das combinações de vitória que esta ' '
    for combinations in WINNING_COMBINATIONS:
        for combination in combinations:
            if combination in without_cross_circle_list:
                return combination


def print_board(current_board):
    """Imprime o tabuleiro formatado no console."""
    print(
        " {} | {} | {} ".format(
            current_board[0][0], current_board[0][1], current_board[0][2]
        )
    )
    print("---+---+---")
    print(
        " {} | {} | {} ".format(
            current_board[1][0], current_board[1][1], current_board[1][2]
        )
    )
    print("---+---+---")
    print(
        " {} | {} | {} ".format(
            current_board[2][0], current_board[2][1], current_board[2][2]
        )
    )


def next_player():
    """Avança a rodada e alterna o jogador."""
    global round_count, current_player
    round_count += 1
    current_player = 2 if current_player == 1 else 1


def get_move_key(move_coords):
    """Encontra a chave numérica (1-9) para uma dada coordenada."""
    for key, value in BOARD_MAP.items():
        if value == move_coords:
            return key
    return None


def register_play(move_coords):
    """Registra a jogada do jogador atual e a remove das jogadas disponíveis."""
    global player_moves, available_moves
    player_moves[current_player].append(move_coords)
    key = get_move_key(move_coords)
    if key in available_moves:
        available_moves.pop(key)


def get_player_move(board):
    """Pede a jogada ao jogador humano, valida e atualiza o tabuleiro."""
    player_mark = MARKS[current_player]
    # Cria uma cópia do tabuleiro para modificação
    new_board = [row[:] for row in board]
    try:
        play = int(input("Digite sua jogada (1-9): "))
        if play not in BOARD_MAP:
            raise ValueError

        i, j = BOARD_MAP[play]

        # Verifica se a posição já está ocupada
        if new_board[i][j] != " ":
            print("Posição já ocupada!")
            return (False, board, None)

        new_board[i][j] = player_mark
        return (True, new_board, (i, j))
    except (ValueError, KeyError):
        print("Jogada Inválida. Digite um número de 1 a 9.")
        return (False, board, None)


def robot_play(play_key, piece_color):
    """Retorna a jogada do robô"""
    return play_key, piece_color


def get_robot_move(board):
    """Escolhe uma jogada aleatória para o robô e atualiza o tabuleiro."""
    player_mark = MARKS[current_player]
    new_board = [row[:] for row in board]

    # Escolhe uma das jogadas disponíveis aleatoriamente
    # play_key = choice(list(available_moves.keys()))
    # i, j = available_moves[play_key]
    i, j = win_or_draw_robot(board)

    new_board[i][j] = player_mark
    return (True, new_board, (i, j))


def check_for_winner():
    """Verifica se o último jogador a mover venceu."""
    last_player = 1 if current_player == 1 else 2

    for combination in WINNING_COMBINATIONS:
        # Verifica se todas as posições de uma combinação vencedora foram jogadas pelo último jogador
        if all(pos in player_moves[last_player] for pos in combination):
            return last_player  # Retorna o número do jogador vencedor
    return 0  # Retorna 0 se não houver vencedor
