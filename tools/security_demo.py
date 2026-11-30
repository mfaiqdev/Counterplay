"""
security_demo.py - Shows the Security AI work in the terminal.

Run it from the project folder:
    python -m tools.security_demo
"""

from ai.security_state import get_security_state, describe_state
from environment.game import (
    Game, ACTION_WAIT, ALERT_NAMES, SECURITY_ACTION_NAMES, ALERT_ALARM,
    SECURITY_WAIT, SECURITY_RAISE_ALERT, SECURITY_LOWER_ALERT,
)


def show_alert_actions():
    """Security takes some actions while the thief stands still."""
    game = Game()
    actions = [SECURITY_WAIT, SECURITY_RAISE_ALERT, SECURITY_RAISE_ALERT,
               SECURITY_LOWER_ALERT, SECURITY_LOWER_ALERT]

    print("Security alert actions")
    print("Start: alert is", ALERT_NAMES[game.alert_level])
    for action in actions:
        game.step(ACTION_WAIT, action)
        print(f"Step {game.tick}: {SECURITY_ACTION_NAMES[action]:12}"
              f" -> alert is {ALERT_NAMES[game.alert_level]}")


def show_security_state():
    """What security knows, before and after the thief is seen."""
    game = Game()

    print("Security state")
    state = get_security_state(game)
    print("At the start:", state)
    print("  ", describe_state(state))

    # For the demo only: pretend a camera has just seen the thief here
    game.last_known_pos = (20, 4)
    game.alert_level = ALERT_ALARM
    state = get_security_state(game)
    print("Thief seen at (20, 4):", state)
    print("  ", describe_state(state))


if __name__ == "__main__":
    show_alert_actions()
    print()
    show_security_state()
