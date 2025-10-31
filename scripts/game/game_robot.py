# -*- coding: utf-8 -*-
import json

import tictactoe
from real_robot import RealRobot

# Definindo variáveis globais
# robot_ip_address = "127.0.0.1"
robot_ip_address = "169.254.200.200"
robot_piece_color = ""
board = None
plays_counter = 0
plays_counter = 0
robot = RealRobot(robot_ip_address)


# Definir os arquivos de posição do tabuleiro e peças pelo IP
def get_positions_from_json(piece_color):
    relative_path = "gazebo_" if robot_ip_address == "127.0.0.1" else "real_"

    with open(f"scripts/game/utils/{relative_path}squares_positions.json", "r") as f:
        tic_tac_toe_poses = json.load(f)

    with open(f"scripts/game/utils/{relative_path}pieces_positions.json", "r") as f:
        pieces_poses = json.load(f)
    return tic_tac_toe_poses, pieces_poses


# Definir a posição de captura da peça pelo IP
def get_key_from_gazebo_pieces(piece_color, piece_num):
    return (
        "{}_piece_{}".format(piece_color, piece_num)
        if robot_ip_address == "127.0.0.1"
        else "catch_piece_position"
    )


def generate_pick_place_poses(move, piece_color):
    """Gera a pick_pos e place_pos para ser passada para o robô"""
    global plays_counter
    piece_num = plays_counter
    plays_counter += 1

    # Pegar as posições das peças e das casas do tabuleiro nos arquivos JSON
    tic_tac_toe_poses, pieces_poses = get_positions_from_json(piece_color)

    key_from_gazebo_pieces = get_key_from_gazebo_pieces(piece_color, piece_num)

    pick_pos = pieces_poses[key_from_gazebo_pieces]

    place_pos = tic_tac_toe_poses[move[0]][move[1]]

    return pick_pos, place_pos


def play_game(board, robot_piece_color):
    """Função principal que executa o laço do jogo."""

    print("--- TIC TAC TOE ---")
    print("As coordenadas do jogo são:\n")
    tictactoe.print_board(tictactoe.SAMPLE_BOARD)

    while True:
        print("\n" + "==" * 10)
        print("Rodada: {}".format(tictactoe.round_count))
        tictactoe.print_board(board)

        if tictactoe.current_player == 1:
            print("\nSua vez, Jogador (X)!")
            valid, new_board, move = tictactoe.get_player_move(board)
        else:
            print("\nVez do Robô (O)...")
            valid, new_board, move = tictactoe.get_robot_move(board)

        if valid:
            print(move)
            tictactoe.register_play(move)
            board = new_board  # Atualiza o tabuleiro

            if tictactoe.current_player != 1:
                pick_pos, place_pos = generate_pick_place_poses(move, robot_piece_color)
                print(pick_pos, place_pos)
                robot.pick_n_place(robot.connection, pick_pos, place_pos)

            winner = tictactoe.check_for_winner()
            if winner:
                print(
                    "\nFIM DE JOGO! O Jogador {} ({}) venceu!".format(
                        winner, tictactoe.MARKS[winner]
                    )
                )
                tictactoe.print_board(board)
                # Animação caso o Robô ganhe a partida
                if winner == 2:
                    robot.winner_animation(robot.connection)
                    robot.connection.close_connection()
                break

            if not tictactoe.available_moves:
                print("\nFIM DE JOGO! Deu velha!")
                tictactoe.print_board(board)
                robot.lose_animation(robot.connection)
                robot.connection.close_connection()
                break

            tictactoe.next_player()  # alterna o jogador

def main():
    robot_piece_color, board = tictactoe.initialize_game(robot_ip_address)
    play_game(board, robot_piece_color)


if __name__ == "__main__":
    main()
