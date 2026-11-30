"""STEP 3 reference: arrival dispatch, purchase boundaries and movement integration."""
import io
from pathlib import Path
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'solutions'))
import commands
import events
import main
from map_data import create_map
from player import create_player


class ArrivalTests(unittest.TestCase):
    def test_clear_screen_only_for_terminal(self):
        for terminal in [True, False]:
            with patch.object(main.sys.stdout, 'isatty', return_value=terminal), patch.object(main.os, 'system') as clear:
                main.clear_screen()
                self.assertEqual(clear.call_count, int(terminal))
                if terminal:
                    clear.assert_called_with('cls' if main.os.name == 'nt' else 'clear')

    def test_redraw_preserves_event_until_next_command(self):
        order = []
        def command():
            order.append('input')
            return 'd' if order.count('input') == 1 else 'q'
        def handle(*args):
            order.append('event')
            return args[-1] != 'q'
        with patch.object(main, 'clear_screen', side_effect=lambda: order.append('clear')), patch.object(main, 'read_command', side_effect=command), patch.object(main, 'handle_command', side_effect=handle), patch.object(main, 'show_map', side_effect=lambda *args: order.append('map')), patch.object(main, 'show_player'), redirect_stdout(io.StringIO()):
            main.main(redraw=True)
        self.assertEqual(order, ['clear', 'map', 'input', 'clear', 'event', 'map', 'input', 'clear', 'event'])

    def test_redraw_cli_in_both_versions(self):
        for version in ['exercises', 'solutions']:
            result = subprocess.run([sys.executable, str(ROOT / version / 'main.py'), '--redraw'], input='d\ns\nq\n', text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('終了します。', result.stdout)

    def test_guides_and_passage(self):
        for tile in ['B', 'P', 'S', 'R', '.']:
            with self.subTest(tile=tile):
                board = [[tile]]
                player = dict(create_player(), x=0, y=0)
                before = deepcopy((board, player, events.GAME_GUIDES, events.FACILITIES))
                out = io.StringIO()
                with patch('builtins.input') as ask, redirect_stdout(out):
                    events.handle_arrival(board, player)
                ask.assert_not_called()
                if tile == '.':
                    self.assertEqual(out.getvalue(), '')
                else:
                    self.assertIn(events.GAME_GUIDES[tile], out.getvalue())
                    self.assertIn('このゲームは次のステップ以降で遊べます。', out.getvalue())
                self.assertEqual((board, player, events.GAME_GUIDES, events.FACILITIES), before)

    def test_purchase_boundaries(self):
        for tile, facility in events.FACILITIES.items():
            for money in [facility['price'] - 1, facility['price'], 1000]:
                for value in [50, 90, 100]:
                    with self.subTest(tile=tile, money=money, value=value):
                        p = create_player()
                        p['money'] = money
                        p[facility['stat']] = value
                        expected = p.copy()
                        settings = deepcopy(facility)
                        success = money >= facility['price']
                        if success:
                            expected['money'] -= facility['price']
                            expected[facility['stat']] = min(100, value + facility['recovery'])
                        with redirect_stdout(io.StringIO()):
                            self.assertIs(events.purchase(p, facility), success)
                        self.assertEqual(p, expected)
                        self.assertEqual(facility, settings)

    def test_confirmation_and_decline(self):
        for answer, result in [(' Y ', True), (' N ', False)]:
            with patch('builtins.input', side_effect=['xyz', '', answer]) as ask, redirect_stdout(io.StringIO()):
                self.assertIs(events.confirm_purchase(events.FACILITIES['C']), result)
                self.assertEqual(ask.call_count, 3)
        for tile in ['C', 'F']:
            p = dict(create_player(), x=0, y=0)
            before = p.copy()
            with patch('builtins.input', return_value='n'), redirect_stdout(io.StringIO()):
                events.handle_arrival([[tile]], p)
            self.assertEqual(p, before)

    def test_movement_trigger_and_reentry(self):
        board, p = create_map(), create_player()
        with patch.object(commands, 'handle_arrival') as arrival, redirect_stdout(io.StringIO()):
            for command in ['w', 'a', 'xyz', '']:
                self.assertTrue(commands.handle_command(board, p, command))
            arrival.assert_not_called()
            self.assertEqual(p['turn'], 0)
            for command in ['d', 's', 'a', 'd']:
                self.assertTrue(commands.handle_command(board, p, command))
            self.assertEqual(arrival.call_count, 4)
            self.assertEqual((p['x'], p['y'], p['turn']), (2, 2, 4))
            self.assertFalse(commands.handle_command(board, p, 'q'))
            self.assertEqual(arrival.call_count, 4)
        out = io.StringIO()
        p = create_player()
        with redirect_stdout(out):
            for command in ['d', 's', 'xyz', '', 'a', 'd']:
                commands.handle_command(board, p, command)
        self.assertEqual(out.getvalue().count(events.GAME_GUIDES['B']), 2)

    def test_routes_and_starter(self):
        for route, guide, money, focus, stamina in [
            ('ds', 'B', 1000, 50, 50),
            ('dddds', 'P', 1000, 50, 50),
            ('dsss', 'S', 1000, 50, 50),
            ('ddddsss', 'R', 1000, 50, 50),
            ('dsssss', None, 980, 70, 50),
            ('ddddsssss', None, 970, 50, 80),
        ]:
            p, board, out = create_player(), create_map(), io.StringIO()
            with patch('builtins.input', return_value='y'), redirect_stdout(out):
                for command in route:
                    commands.handle_command(board, p, command)
            self.assertEqual((p['money'], p['focus'], p['stamina'], p['turn']), (money, focus, stamina, len(route)))
            if guide:
                self.assertIn(events.GAME_GUIDES[guide], out.getvalue())
        result = subprocess.run([sys.executable, str(ROOT / 'exercises/main.py')], input='d\ns\nq\n', text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
