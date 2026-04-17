# battle_simulator.py

import random
import pandas as pd
from time import sleep
from red_team.auto_attack import simulate_attack, get_simulated_payload
from blue_team.responder import AutoResponder
from facie_core.qbrain import q_table, update_qtable
from facie_core.logger import log_event

blue_score = 0
red_score = 0

def run_battle(rounds=5):
    global blue_score, red_score

    for round_num in range(1, rounds + 1):
        log_event(f"\n⚔️  FACIE BATTLE ROUND {round_num}")

        # Simulate Red Team attack
        simulate_attack()

        # Generate attack payload
        payload, source_ip = get_simulated_payload()
        log_event(f"🎯 Payload from {source_ip}: {payload}")

        # Blue Team evaluates it
        model = AutoResponder().detector.model
        features_df = pd.DataFrame([payload])
        prediction = model.predict(features_df)[0]


        if prediction == 1:
            log_event(f"✅ Blue Team: Detected threat from {source_ip}")
            AutoResponder().handle_input(payload, source_ip)
            blue_score += 1
        else:
            log_event(f"❌ Blue Team: Missed detection from {source_ip}")
            red_score += 1

        # Update Q-table with reward
        current_state = list(payload.values())
        action = random.choice(["Defend", "Attack", "Evade"])  # Simulated action choice
        reward = 1 if prediction == 1 else -1
        update_qtable(action, current_state, reward)

        sleep(2)

    # Final results
    log_event(f"\n🏁 Simulation Complete")
    log_event(f"🟦 Blue Team Wins: {blue_score}")
    log_event(f"🔴 Red Team Wins: {red_score}")
    log_event("📈 FACIE AI LEARNING STATS")
    log_event(f"Red_win: {red_score}")
    log_event(f"Blue_lose: {red_score}")
    log_event(f"Blue_win: {blue_score}")
    log_event(f"Red_lose: {blue_score}")
    log_event(f"📊 Blue Score: {blue_score - red_score}")
    log_event(f"📊 Red Score: {red_score - blue_score}")

if __name__ == "__main__":
    run_battle()
