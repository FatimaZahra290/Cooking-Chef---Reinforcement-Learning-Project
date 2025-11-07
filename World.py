import numpy as np
import random


class world:

    def __init__(self):
        self.grid_size = (9, 4)  
        self.action_space = ['up', 'down', 'left', 'right', 'use_gate']
        self.start_position = (4, 3)  
        self.state = self.build_state(self.start_position, False)  
        self.goal_positions = [(1, 4), (8, 4)]  
        self.egg_beater_positions = [(1, 3), (8, 3)]  
        self.special_gates = [(4, 2), (9, 3)]  
        self.walls = self.get_walls() 

    def get_walls(self):
        walls = [
            ((1, 1), (1, 2)), ((2, 1), (2, 2)), ((3, 1), (3, 2)),
            ((1, 3), (1, 4)), ((2, 2), (2, 3)), ((3, 2), (3, 3)),
            ((8, 1), (8, 2)), ((8, 3), (8, 4)), ((9, 3), (9, 4)),
            ((1, 3), (2, 3)),
            ((7, 2), (8, 2)), ((7, 3), (8, 3)),
            ((4, 1), (5, 1)), ((4, 2), (5, 2)), ((4, 3), (5, 3)), ((4, 4), (5, 4)),
            ((5, 1), (6, 1)), ((5, 2), (6, 2)), ((5, 3), (6, 3)), ((5, 4), (6, 4))

        ]
        return walls

    def build_state(self, position, has_egg_beater):
        return (position, has_egg_beater)
    
    def reset(self):
        x=5
        y=0
        while x==5 or (x,y) in self.goal_positions:
            x = random.randint(1, self.grid_size[0])
            y = random.randint(1, self.grid_size[1])
        
        self.start_position = (x, y)
        self.state = self.build_state(self.start_position, (x, y) in self.egg_beater_positions)
        return self.state
    
    def is_valid_move(self, current_pos, new_pos):
        x, y = current_pos
        new_x, new_y = new_pos
        grid_rows = self.grid_size[1]
        grid_cols = self.grid_size[0]
        if not (1 <= new_y <= grid_rows and 1 <= new_x <= grid_cols): 
            return False

        for wall in self.walls:
            if wall == ((x, y), (new_x, new_y)) or wall == ((new_x, new_y), (x, y)):
                return False
        
        return True

    def get_valid_actions(self, state):
        actions = []

        position, has_egg_beater = state
        x, y = position

        if (x, y) in self.special_gates:
            actions.append('use_gate')

        if self.is_valid_move(position, (x, y + 1)):
            actions.append('up')
        if self.is_valid_move(position, (x, y - 1)):
            actions.append('down')
        if self.is_valid_move(position, (x + 1, y)):
            actions.append('right')
        if self.is_valid_move(position, (x - 1, y)):
            actions.append('left')
        return actions

    def step(self, action):
        current_position, has_egg_beater = self.state
        x, y = current_position

        new_position = current_position

        if action == 'up':
            new_position = (x, y + 1)
        elif action == 'down':
            new_position = (x, y - 1)
        elif action == 'right':
            new_position = (x + 1, y)
        elif action == 'left':
            new_position = (x - 1, y)

        elif action == 'use_gate':
            if (x, y) == self.special_gates[0]:
                new_position = self.special_gates[1]
            elif (x, y) == self.special_gates[1]:
                new_position = self.special_gates[0]

        if new_position in self.egg_beater_positions:
            has_egg_beater = True
        #define rewards
        if not has_egg_beater and new_position in self.egg_beater_positions:
            has_egg_beater = True #collect a tool
            reward = 100   

        if not self.is_valid_move(current_position, new_position):
           reward = -10  # Penalty for hitting a wall
           return self.state, reward, False

        if new_position in self.goal_positions and has_egg_beater:
            reward = 100 #Reach the goal with the tool
            done = True
        else:
            reward = -1 #Penalty for each step taken
            done = False

        self.state = self.build_state(new_position, has_egg_beater)
        return self.state, reward, done

