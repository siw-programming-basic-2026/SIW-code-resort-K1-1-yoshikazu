# ゲーム本体は後のSTEPで実装する。 / Implement the games in later steps.
GAME_GUIDES = {
    "B": "ブラックジャック：カードの合計を21に近づけるゲームです。",
    "P": "ポーカー：カードの組み合わせで役を作るゲームです。",
    "S": "スロット：絵柄をそろえるゲームです。",
    "R": "ルーレット：玉が入る場所を予想するゲームです。",
}


# 施設の設定辞書。購入時もこの辞書は変更しない。 / Facility settings; purchases do not modify this dictionary.
FACILITIES = {
    "C": {"name": "ドリンク", "price": 20, "stat": "focus", "label": "集中力", "recovery": 20},
    "F": {"name": "フード", "price": 30, "stat": "stamina", "label": "体力", "recovery": 30},
}


def handle_arrival(casino_map, player):
    """移動成功後、到着した場所のイベントを1回実行する。 / Run one arrival event after a successful move."""
    # TODO 1: playerのx/yで現在地のマスを取得し、B/P/S/Rなら案内を表示する。
    # Read casino_map[y][x]; show GAME_GUIDES[tile] and the later-step notice for B/P/S/R.
    tile=casino_map[player['y']][player['x']]
    if tile in GAME_GUIDES:
        print(GAME_GUIDES[tile])
        print("このゲームは次回以降で実装します")
        return
    facility = FACILITIES.get(tile)
    if facility is None:
        return
    if confirm_purchase(facility):
        purchase(player,facility)
    else:
        print("利用しませんでした")



def confirm_purchase(facility):
    while True:
        answer = input(
            f"{facility['name']}を利用しますか？"
            f"（{facility['price']}チップ、{facility['label']}+{facility['recovery']}） y/n > "
        ).strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("y または n を入力してください。")



def purchase(player, facility):
    """同じ player 辞書を更新し、購入成功時は True を返す。 / Update the same player dictionary and return True on a successful purchase."""
    price = facility["price"]
    stat = facility["stat"]
    before_money = player["money"]
    before_value = player[stat]

    # TODO 4: 所持金が価格より少ないか判定する。今は購入をすべて拒否する。 / TODO 4: Check whether money is less than the price. Currently all purchases are rejected.
    if player["money"] < price:
        print("チップが不足しています。購入できません。")
        print(f"所持金: {before_money} → {player['money']}")
        print(f"{facility['label']}: {before_value} → {player[stat]}")
        return False

    # TODO 5: 回復量を加え、100を超えない値を recovered に入れる。 / TODO 5: Add recovery, cap the value at 100 and store it in recovered.
    recovered = min(100, before_value + facility["recovery"])
    # TODO 6: 所持金から価格を引き、回復後の値も player 辞書に代入する。 / TODO 6: Deduct the price and store the recovered value in the player dictionary.
    # stat には "focus" または "stamina" が入っている。 / stat contains either "focus" or "stamina".
    player["money"] = before_money - price
    player[stat] = recovered
    print(f"{facility['name']}を購入しました。")
    print(f"所持金: {before_money} → {player['money']}")
    print(f"{facility['label']}: {before_value} → {player[stat]}")
    return True
