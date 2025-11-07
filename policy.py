import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import matplotlib.lines as mlines
import pandas as pd


def save_policy(agent, env):
    policy = []
    
    for state, action in agent.policy.items():
        policy_entry = {
            "state": state,         
            "best_action": action   
        }
        policy.append(policy_entry)
    
    policy_df = pd.DataFrame(policy)
    
    policy_df.to_excel("policy.xlsx", index=False)
    
    print("Policy saved to 'policy.xlsx'")
    


