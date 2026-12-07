def create_player():
    return {
        "name": "プレイヤー",
        "x": 1,
        "y": 1,
        "chips": 1000,
        "turn": 0,
        "focus": 50,
        "stamina": 50,
    }


def show_player(player):
    print(f"名前: {player['name']}")
    print(f"所持チップ: {player['chips']}")
    print(f"位置: x={player['x']}, y={player['y']}")
    print(f"ターン: {player['turn']}")
    print(f"集中力: {player['focus']}/100")
    print(f"体力: {player['stamina']}/100")


def get_move(command):
    """入力を (x の変化量, y の変化量) に変換する。 / Convert input to (change in x, change in y)."""
    moves = {
        "w": (0, -1),
        "a": (-1, 0),
        "s": (0, 1),
        "d": (1, 0),
    }
    return moves.get(command)


def can_move(casino_map, x, y):
    # 負の添字は末尾を参照するため、必ず先に範囲を確認する。 / Check bounds first because negative indices access elements from the end.
    if not (0 <= y < len(casino_map)):
        return False
    if not (0 <= x < len(casino_map[y])):
        return False
    return casino_map[y][x] != "#"


def move_player(casino_map, player, movement):
    dx, dy = movement
    next_x = player["x"] + dx
    next_y = player["y"] + dy
    if (dx == 0 and dy == 0) or not can_move(casino_map, next_x, next_y):
        return False
    player["x"] = next_x
    player["y"] = next_y
    player["turn"] += 1
    return True
