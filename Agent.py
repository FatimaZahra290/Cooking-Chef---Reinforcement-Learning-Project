import numpy as np
import random
import policy

class agent:

    def __init__(self, environment):
        self.environment = environment
        self.Q = {}
        self.actions = environment.action_space
        grid_rows = environment.grid_size[1]
        grid_cols = environment.grid_size[0]

        for row in range(1, grid_rows+1):  
            for col in range(1, grid_cols+1):  
                for has_egg_beater in [True, False]:  
                    state = ((col, row), has_egg_beater)
                    for action in self.actions:
                        self.Q[(state, action)] = 0

    def q_learning(self, num_episodes=1000, alpha=0.1, gamma=0.9, epsilon=0.1):
        for episode in range(num_episodes):
            state = self.environment.reset()
            done = False

            while not done:
                if random.uniform(0, 1) < epsilon:
                    action = random.choice(self.environment.get_valid_actions(state))  # explore
                else:
                    action = max(self.environment.get_valid_actions(state), key=lambda a: self.Q[(state, a)])  # exploit

                next_state, reward, done = self.environment.step(action)

                best_next_action = max(self.environment.get_valid_actions(next_state), key=lambda a: self.Q[(next_state, a)])
                self.Q[(state, action)] += alpha * (reward + gamma * self.Q[(next_state, best_next_action)] - self.Q[(state, action)])

                state = next_state
                # print(self.environment.get_valid_actions(next_state))

        self.policy = {}
        grid_rows = self.environment.grid_size[1]
        grid_cols = self.environment.grid_size[0]
        for row in range(1, grid_rows+1):
            for col in range(1, grid_cols+1):
                if col == 5 or (col, row) in self.environment.goal_positions:
                    continue
                for has_egg_beater in [True, False]:
                    if (col, row) in self.environment.egg_beater_positions and not has_egg_beater:
                        continue
                    state = ((col, row), has_egg_beater)
                    best_action = max(self.environment.get_valid_actions(state), key=lambda a: self.Q[(state, a)])
                    self.policy[state] = best_action

        return self.policy


    def display_policy(self):
        policy.visualize_policy(self.environment, self.policy)