"""
security_demo.py - Shows the Security AI work in the terminal.

Run it from the project folder:
    python -m tools.security_demo
"""

from environment.game import (
    Game, ACTION_WAIT, ALERT_NAMES, SECURITY_ACTION_NAMES,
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


if __name__ == "__main__":
    show_alert_actions()
