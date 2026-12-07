from events import handle_arrival
from games.slot import BET, play_slot
from map_data import create_map
from map_view import show_map
from player import create_player, get_move, move_player


def read_command():
    return input("移動 w/a/s/d、終了 q > ").strip().lower()


def confirm_slot():
    while True:
        answer = input(f"スロットで遊びますか？（{BET}チップ） y/n > ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("y または n を入力してください。")


def handle_slot(player):
    if player["chips"] < BET:
        print("チップが不足しています。スロットには100チップ必要です。")
        return
    
    #遊ばない場合はここがTrueになります。
    if not confirm_slot():
        print("遊びませんでした。")
        return

    result = play_slot() #ここがslotの起点になります。

    if result is None:
        print("スロットのTODOが未完成です。チップは変更しません。")
        return
    before_chips = player["chips"]
    player["chips"] += result["net"]
    print(f"結果: {result}")
    print(f"所持チップ: {before_chips} → {player['chips']}")

    #再帰的に実行する
    handle_slot(player)

def handle_command(casino_map, player, command):
    """続ける場合は True、終了する場合は False を返す。 / Return True to continue, or False to quit."""
    if command == "q":
        print("終了します。")
        return False

    movement = get_move(command)
    if movement is None:
        print("w/a/s/d または q を入力してください。")
    elif move_player(casino_map, player, movement):
        print("移動しました。")
        handle_arrival(casino_map, player)
        if casino_map[player["y"]][player["x"]] == "S":
            handle_slot(player)
    else:
        print("壁またはマップ外には移動できません。")
    return True
