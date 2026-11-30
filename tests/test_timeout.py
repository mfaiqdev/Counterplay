"""Tests for the 5000-step limit and the "timeout" outcome."""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai import train_thief
from ai.thief_agent import ThiefAgent
from environment.game import (
    Game, ACTION_WAIT, STATUS_TIMEOUT, STATUS_PLAYING, STATUS_CAUGHT, STATUS_EXHAUSTED,
    MAX_EPISODE_STEPS,
)


class Waiter(ThiefAgent):
    """Always stands still."""

    def choose_action(self, state, explore=True):
        return ACTION_WAIT


class TestStepLimit(unittest.TestCase):
    def test_limit_is_5000_everywhere(self):
        self.assertEqual(MAX_EPISODE_STEPS, 5000)
        self.assertEqual(train_thief.MAX_STEPS, MAX_EPISODE_STEPS)

    def test_energy_runs_out_before_the_limit(self):
        game = Game(with_security=False)
        _reward, status = train_thief.play_one_game(game, Waiter())
        self.assertEqual(status, STATUS_EXHAUSTED)
        self.assertLess(game.tick, MAX_EPISODE_STEPS)

    @mock.patch.object(train_thief, "MAX_STEPS", 50)
    def test_training_stops_at_its_limit(self):
        game = Game(with_security=False)
        train_thief.play_one_game(game, Waiter())
        self.assertEqual(game.tick, 50)


class TestTimeout(unittest.TestCase):
    def test_finished_game_is_not_relabelled(self):
        game = Game()
        game.status = STATUS_CAUGHT
        game.mark_timeout()
        self.assertEqual(game.status, STATUS_CAUGHT)

    def test_running_game_can_be_cut_off(self):
        game = Game()
        self.assertEqual(game.status, STATUS_PLAYING)
        game.mark_timeout()
        self.assertEqual(game.status, STATUS_TIMEOUT)
        self.assertTrue(game.step(ACTION_WAIT)[2])


if __name__ == "__main__":
    unittest.main()
