import sys
import os

# Add src to pythonpath
sys.path.append(os.getcwd())

from src.core.bot_logic import BotLogic

def run_simulation():
    bot = BotLogic()
    user_id = "test_user"

    print("--- Starting Simulation ---")
    
    # Step 1: User says Hi
    print("\n[User]: Hi")
    response = bot.process_message("Hi", user_id)
    print(f"[Bot]:\n{response}")
    
    # Verify Menu contains expected items
    assert "Financial Security" in response
    assert "Health & Life Insurance" in response

    # Step 2: User selects 1 (Financial)
    print("\n[User]: 1")
    response = bot.process_message("1", user_id)
    print(f"[Bot]:\n{response}")

    # Verify content
    assert "Indira Gandhi" in response
    assert "Pension" in response

    # Step 3: User selects 2 (Insurance)
    print("\n[User]: 2")
    response = bot.process_message("2", user_id)
    print(f"[Bot]:\n{response}")
    
    assert "PMJJBY" in response
    assert "Life cover" in response

    print("\n--- Simulation Passed ---")

if __name__ == "__main__":
    run_simulation()
