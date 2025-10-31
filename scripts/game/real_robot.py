# -*- coding: utf-8 -*-

import time

from pyniryo import *


class RealRobot:
    def __init__(self, ip):
        self.__ip = ip
        self.robot_name = "Zeta Robot"
        self.connection = NiryoRobot(ip_address=ip)

    # Função para pegar o Robô pegar a peça e levar para a
    def pick_n_place(self, connection, pick_pos, place_pos):
        """Move a peça de uma posição para outra"""

        print(
            "O {} está pegando a peça da posição {} para a posição {}".format(
                self.robot_name, pick_pos, place_pos
            )
        )

        connection.calibrate_auto()

        connection.open_gripper(200)

        connection.move_to_home_pose()

        # Mover o Robô para um ponto de captura seguro
        # (20cm acima do verdadeiro)
        safe_pick_pos = pick_pos.copy()
        safe_pick_pos[2] += 0.2

        connection.move_pose(safe_pick_pos)

        connection.move_pose(pick_pos)

        connection.close_gripper(150)

        # Adicionar um tempo de meio segundo entre pegar a peça e levá-la
        # para o tabuleiro
        time.sleep(0.5)

        after_pick_pos = connection.get_joints()
        after_pick_pos[1] = 0

        connection.move_joints(after_pick_pos)

        # Girar o Robô em 90 graus
        after_pick_pos[0] += 1.5708

        connection.move_joints(after_pick_pos)

        connection.move_pose(place_pos)

        connection.open_gripper(200)

        after_place_pos = connection.get_joints()
        after_place_pos[1] = 0

        connection.move_joints(after_place_pos)
     #animação de vitoria  
    def winner_animation(self, connection):

        # o robo volta para a posição inicial
        connection.move_to_home_pose()

        move_animation = connection.get_joints()

        # posição inicial
        move_animation[2] = 0
        move_animation[4] = 0.94

        connection.move_joints(move_animation)

        # a junta 4 gira 1.25
        move_animation[3] = 0.95
        connection.move_joints(move_animation)
        # a junta 4 gira -1.25
        move_animation[3] = -0.95
        connection.move_joints(move_animation)
        # a junta 4 gira 1.25
        move_animation[3] = 0.95
        connection.move_joints(move_animation)

        # a junta 4 volta para 0
        move_animation[3] = 0
        connection.move_joints(move_animation)

        # a junta 5 gira -1.45
        move_animation[4] = -0.95
        connection.move_joints(move_animation)
        # a junta 5 gira 1.45
        move_animation[4] = 0.95
        connection.move_joints(move_animation)
        # a junta 5 gira -1.45
        move_animation[4] = -0.95
        connection.move_joints(move_animation)
    
    def lose_animation (self, connection):
        # o robo volta para a posição inicial
        connection.move_to_home_pose()

        move_animation = connection.get_joints()

        # posição inicial
        move_animation[2] = 0
        move_animation[4] = 0.94
    
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.57
        connection.move_joints(move_animation)
        #gira o eixo 2 abaixando 
        connection.move_joints(move_animation)
        move_animation[1] = -0.20
        connection.move_joints(move_animation)
        # girar o eixo 3 
        move_animation[2] = -1.24
        # girar o eixo 1 
        move_animation[0] = 1.40
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.8
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.57
        connection.move_joints(move_animation)
         # girar o eixo 1 
        move_animation[0] = 1.40
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.8
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.57
        connection.move_joints(move_animation)
         # girar o eixo 1 
        move_animation[0] = 1.40
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.8
        connection.move_joints(move_animation)
        # girar o eixo 1 
        move_animation[0] = 1.57
        connection.move_joints(move_animation)


