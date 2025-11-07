import pandas as pd
from World import world  
def save_transition_and_reward_functions(env):
    transitions = []
    rewards = []

    for x in range(1, env.grid_size[0] + 1):  # Loop over grid rows
        for y in range(1, env.grid_size[1] + 1):  # Loop over grid columns
            for has_egg_beater in [False, True]:  # Include both states of egg beater possession
                state = ((x, y), has_egg_beater)
                actions = env.get_valid_actions(state)  # Get valid actions for the state

                for action in actions:
                    env.state = ((x, y), has_egg_beater)  # Set environment state
                    next_state, reward, done = env.step(action)  # Perform the action

                    # Transition data
                    transition = {
                        "current_state": state,
                        "action": action,
                        "next_state": next_state,
                        "is_terminal": done,
                    }
                    transitions.append(transition)

                    # Reward data
                    reward_data = {
                        "current_state": state,
                        "action": action,
                        "reward": reward,
                        "next_state": next_state,
                    }
                    rewards.append(reward_data)

    # Save transition and reward data to Excel files
    transition_df = pd.DataFrame(transitions)
    reward_df = pd.DataFrame(rewards)

    transition_df.to_excel("transition_function.xlsx", index=False)
    reward_df.to_excel("reward_function.xlsx", index=False)

    print("Transition function saved to 'transition_function.xlsx'")
    print("Reward function saved to 'reward_function.xlsx'")

if __name__ == "__main__":
    
    env = world()  
    save_transition_and_reward_functions(env)
