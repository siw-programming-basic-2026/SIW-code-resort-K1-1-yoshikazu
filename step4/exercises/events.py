# 施設の設定辞書。購入時もこの辞書は変更しない。 / Facility settings; purchases do not modify this dictionary.
FACILITIES = {
    "C": {"name": "ドリンク", "price": 20, "stat": "focus", "label": "集中力", "recovery": 20},
    "F": {"name": "フード", "price": 30, "stat": "stamina", "label": "体力", "recovery": 30},
}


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
    before_chips = player["chips"]
    before_value = player[stat]

    if player["chips"] < price:
        print("チップが不足しています。購入できません。")
        print(f"所持チップ: {before_chips} → {player['chips']}")
        print(f"{facility['label']}: {before_value} → {player[stat]}")
        return False

    recovered = min(100, before_value + facility["recovery"])
    player["chips"] = before_chips - price
    player[stat] = recovered
    print(f"{facility['name']}を購入しました。")
    print(f"所持チップ: {before_chips} → {player['chips']}")
    print(f"{facility['label']}: {before_value} → {player[stat]}")
    return True


def handle_arrival(casino_map, player):
    """移動成功後だけ呼ぶ。現在地が C/F の場合に1回の利用確認を行う。 / Call only after a successful move; ask once about using C/F at the current location."""
    tile = casino_map[player["y"]][player["x"]]
    facility = FACILITIES.get(tile)
    if facility is None:
        return
    if confirm_purchase(facility):
        purchase(player, facility)
    else:
        print("利用しませんでした。")
