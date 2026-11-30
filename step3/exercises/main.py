import argparse
import os
import sys

from commands import read_command, handle_command
from map_data import create_map
from map_view import show_map
from player import create_player, show_player


def clear_screen():
    """端末だけ消去する。リダイレクト時はログを残す。 / Clear only an interactive terminal."""
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def show_heading(redraw):
    if redraw:
        clear_screen()
    print("=== Python Casino / STEP 3 ===")


def main(redraw=False):
    casino_map = create_map()
    player = create_player()
    show_heading(redraw)

    while True:
        show_map(casino_map, player)
        show_player(player)
        command = read_command()
        # 入力後・処理前に消すと、イベントの結果は次の入力まで残る。
        # Clear before handling the command so its result remains until the next input.
        if redraw:
            show_heading(redraw)
        if not handle_command(casino_map, player, command):
            break


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="移動ごとに画面を描き直す")
    main(redraw=parser.parse_args().refresh)
