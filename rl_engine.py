# rl_engine.py v2

import json
import os
from collections import defaultdict

class RLAgent:
    def __init__(self, q_table_file="q_table.json", reward_history_file="reward_log.json"):
        self.q_table_file = q_table_file
        self.reward_history_file = reward_history_file
        self.q_table = self.load_q_table()
        self.reward_log = self.load_reward_log()
        self.rewards = {
            "win": 5,
            "lose": -2
        }

    def load_q_table(self):
        if os.path.exists(self.q_table_file):
            with open(self.q_table_file, "r") as f:
                return json.load(f)
        return {}

    def load_reward_log(self):
        if os.path.exists(self.reward_history_file):
            with open(self.reward_history_file, "r") as f:
                return json.load(f)
        return {"Red": [], "Blue": []}

    def save_all(self):
        with open(self.q_table_file, "w") as f:
            json.dump(self.q_table, f, indent=4)
        with open(self.reward_history_file, "w") as f:
            json.dump(self.reward_log, f, indent=4)

    def update(self, team, outcome):
        key = f"{team}_{outcome}"
        reward = self.rewards.get(outcome, 0)
        self.q_table[key] = self.q_table.get(key, 0) + reward
        self.reward_log[team].append(reward)
        self.save_all()

    def get_stats(self):
        return self.q_table

    def get_score(self, team):
        return sum(self.reward_log[team])
