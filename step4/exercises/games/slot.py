import random

BET = 100


def roll_numbers():
    # TODO R: for と append() で1〜6の数字を3個集めて返す。 / Collect and return three numbers using for and append().
    return None


def count_numbers(numbers):
    # TODO C: for・count()・append() で個数のリストを返す。 / Return a list of counts using for, count() and append().
    return None


def judge_numbers(numbers):
    # TODO 1: count_numbers(numbers) を呼び、counts の max() を求める。 / Call count_numbers(numbers), then find max(counts).
    max_count = 0

    # TODO 2: 最大個数に応じて payout を500・150・0にする。 / TODO 2: Set payout to 500, 150 or 0 based on the largest count.
    payout = 0

    # TODO 3: payout から BET を引いて net を計算する。 / TODO 3: Calculate net by subtracting BET from payout.
    net = 0

    # TODO 4: game・bet・outcome・payout・net を持つ辞書を返す。 / TODO 4: Return a dictionary containing game, bet, outcome, payout and net.
    # outcome は払い出しがあれば "win"、なければ "lose"。 / outcome is "win" when there is a payout, otherwise "lose".
    # 未完成の間は None を返し、commands.py 側ではチップを更新しない。 / Until complete, return None so commands.py leaves chips unchanged.
    return None


def play_slot():
    numbers = roll_numbers()
    # 未完成でも移動・終了を続けられる。 / Allow movement and quitting while unfinished.
    if numbers is None:
        return None
    print("スロット:", " ".join(str(number) for number in numbers))
    return judge_numbers(numbers)
