# Python Casino：第11回 STEP 4

[STEP 3](../step3/README.md) のマップ・移動・ドリンク・フードを引き継ぎ、スロットを追加します。

## 最初に全体を見る

1〜6の数字をランダムに3個作り、揃い方に応じて払い戻します。プレイには100チップ以上必要です。

**チップ確認 → 数字3個 → 揃い方の判定 → 結果辞書 → チップ更新・表示**

| 揃い方 | 例 | 掛け金 | 払い戻し | 実質増減 |
| --- | --- | --- | --- | --- |
| 3個 | [2, 2, 2] | 100 | 500 | +400 |
| 2個 | [2, 5, 2] | 100 | 150 | +50 |
| なし | [2, 3, 5] | 100 | 0 | -100 |

離れた位置でも2個揃いです。`net = payout - BET`。チップ更新は `commands.handle_slot()` が net を1回だけ加算します。

学習順は **random → count() → max() → count_numbers() → judge_numbers() → printで比較 → 任意のassert → ゲームへコピー** です。
詳しいヒントは [STEP 4 Tips](tips.md)。

## 学習目標

- randomで乱数を生成する
- 関数の戻り値を受け取る
- 辞書を使って共通の結果形式を作る
- ファイル間で値を受け渡す

## 構成と実行方法

`solutions/` は教員用完成版、`exercises/` は学生用TODO版です。
それぞれ次の構成です。Python 3.11 以上を使い、追加ライブラリは不要です。

```text
main.py
map_data.py
map_view.py
player.py
events.py
commands.py
games/
    __init__.py
    slot.py
README.md
```

リポジトリのルートから実行します。

```sh
python python-casino/step4/solutions/main.py
python python-casino/step4/exercises/main.py
```

STEP 4 では所持チップのキーを `money` から **`chips`** に統一しました。
初期値は1000です。player.py・commands.py・events.pyは同じキーを使用します。
STEP 1〜3 のファイルは変更しません。

## スロットのルール

S の座標は `(2, 4)` です。移動成功で到着したときだけ利用を確認します。
y でプレイ、n で辞退します。不正な回答は再確認します。
所持チップが100未満なら、確認・乱数生成・チップ更新を行いません。
100ちょうどなら遊べます。施設から出て再到着すれば、もう一度遊べます。
施設上で不正な移動入力をしても再プレイは発生しません。

`random.randint(1, 6)` を3回呼び、両端を含む1〜6の数字を生成します。

| 数字の例 | 同じ数字の最大個数 | payout | net | outcome |
| --- | --- | --- | --- | --- |
| 4 4 4 | 3 | 500 | 400 | win |
| 2 5 2 | 2 | 150 | 50 | win |
| 1 3 6 | 1 | 0 | -100 | lose |

`payout` は払い出し総額、`net` は料金を含む収支です。**net = payout - bet** です。
commands.py は net を1回加算するので、別途100チップを引く必要はありません。
focus・stamina・turn はスロットでは変わりません。移動成功時のturn加算は引き継ぎます。

## 戻り値とファイル間の受け渡し

```python
{
    "game": "slot",
    "bet": 100,
    "outcome": "win",
    "payout": 500,
    "net": 400,
}
```

| 関数 | 引数 | 戻り値・役割 |
| --- | --- | --- |
| games/slot.py：roll_numbers() | なし | 数字3個のリスト |
| games/slot.py：count_numbers(numbers) | 数字3個のリスト | 各位置の数字の出現個数のリスト |
| games/slot.py：judge_numbers(numbers) | 数字3個のリスト | 上記5キーを持つ結果辞書 |
| games/slot.py：play_slot() | なし | 数字を生成・表示し、判定結果の辞書を返す |
| commands.py：handle_slot(player) | プレイヤー辞書 | 残高と選択を確認し、結果をチップへ反映 |

`slot.py` は player を受け取らず、チップも変更しません。
`commands.py` が `result = play_slot()` で結果を受け取り、
`player["chips"] += result["net"]` を実行します。
例えば1000チップで3個揃うと1400、2個なら1050、すべて違うと900になります。
ゲームを追加するときも同じ5キーの辞書を返せば、収支の反映方法をそろえられます。

C/Fの購入はSTEP 3の処理を引き継ぎ、所持チップの参照・更新だけchipsに変更しています。

## 学生用TODO

STEP 3の移動・購入処理は配布版で完成済みです。`practice.ipynb` で部品を試してから `exercises/games/slot.py` を実装します。

1. TODO R：for と append() で `roll_numbers()` を作る。
2. TODO C：各数字の個数を返す `count_numbers(numbers)` を作る。
3. TODO 1：補助関数を呼び、countsの最大値を調べる。
4. TODO 2〜4：配当、net、5キーの結果辞書を作る。

未完成の関数はNoneを返します。乱数生成または判定が未完成なら、ゲームは案内してチップ更新を省略します。
配布時は `exercises/`、このREADME、`tips.md`、`practice.ipynb` を同じSTEP 4構成で渡します。解答は教員用です。

## 模範出力（到着部分の抜粋）

初期位置から `d → s → s → s` でSに到着し、yを選択します。
数字が4・4・4だった場合の例です。数字は実行ごとに変わります。

```text
移動しました。
スロットで遊びますか？（100チップ） y/n > y
スロット: 4 4 4
結果: {'game': 'slot', 'bet': 100, 'outcome': 'win', 'payout': 500, 'net': 400}
所持チップ: 1000 → 1400
#.B..
#....
#.@..
#....
#.C..
名前: プレイヤー
所持チップ: 1400
位置: x=2, y=4
ターン: 4
集中力: 50/100
体力: 50/100
```

## テスト操作例

各例は再起動して確認します。初期値を変更した場合は確認後に戻してください。

| 操作・準備 | 確認すること |
| --- | --- |
| d → sを3回 → y | 数字が3個出て、結果辞書のnetだけチップが増減する |
| d → sを3回 → n | 数字は生成せず、chips=1000、turn=4 |
| S到着 → xyz → 空入力 → Y | y/nを再確認し、1回だけプレイする |
| Sで辞退 → xyz → 空入力 → q | 再確認せず終了できる |
| Sでプレイ → a → d → y | 再到着で2回目のプレイ。turn=6 |
| chipsの初期値99でS到着 | 不足を表示し、プレイできず99のまま |
| chipsの初期値100でS到着 → y | プレイでき、結果により500・150・0になる |
| CまたはFへ到着 → y | chipsが20または30減り、回復が上限100で動作する |

偶然の数字を待たず判定を確認するには、完成版フォルダでPythonを起動して次を実行します。

```python
from games.slot import judge_numbers

# まず返り値を見て予想と比較する。
print(judge_numbers([2, 2, 2]))
print(judge_numbers([2, 5, 2]))
print(judge_numbers([2, 3, 5]))

# 比較・修正後の任意の自動確認。
assert judge_numbers([4, 4, 4]) == {
    "game": "slot", "bet": 100, "outcome": "win", "payout": 500, "net": 400,
}
assert judge_numbers([2, 5, 2])["net"] == 50
assert judge_numbers([5, 2, 2])["payout"] == 150
assert judge_numbers([2, 2, 5])["payout"] == 150
assert judge_numbers([1, 3, 6])["net"] == -100
```

## Gitで段階的に記録

各TODOの完成・確認後にリポジトリのルートで記録します。

```sh
git diff
git add python-casino/step4/exercises/games/slot.py
git commit -m "STEP 4: Count matching slot numbers"
```

TODO 2〜4も実装ごとに変更を確認し、内容がわかるメッセージでコミットしてください。

## main.pyとcommands.pyの役割

`main.py` は初期化と表示・入力・処理のループを担当します。入力の取得やコマンド判定などの関数は `commands.py` にまとめています。

## ノートブックで実装・確認

[practice.ipynb](practice.ipynb) のセルで関数を実装し、確認してから指定の `.py` へコピーしてください。コピー後は `main.py` で全体を確認します。Pythonカーネルが必要です。

## データの見取り図

| 名前 | 意味・型・例 | 作成 → 使用 |
| --- | --- | --- |
| BET | 掛け金、int、100 | games/slot.py → judge_numbers、commandsの残高確認 |
| numbers | 数字3個、list、[2,5,2] | roll_numbers → play_slot → judge_numbers → count_numbers |
| counts | 各位置の数字の出現個数、list、[2,1,2] | count_numbers → judge_numbers |
| max_count | 最大個数、int、2 | judge_numbersのmax(counts) → 配当分岐 |
| payout | 払い戻し総額、int、150 | judge_numbers → net、結果辞書 |
| net | 掛け金込みの増減、int、50 | judge_numbers → result → handle_slot |
| result | 5キーの辞書、dict | handle_slotがplay_slotの返り値を受け取る → 表示・chips更新 |
| player["chips"] | 所持チップ、int、初期値1000 | player.create_player → commands、events、player.show_player |

| 関数 | 入力 | 処理 → 出力 | 実装ファイル | 呼び出し元 |
| --- | --- | --- | --- | --- |
| roll_numbers() | なし | 乱数3個を生成 → list | games/slot.py | play_slot |
| count_numbers(numbers) | 数字3個 | 各数字を数える → list | games/slot.py | judge_numbers |
| judge_numbers(numbers) | 数字3個 | counts、max、配当判定 → dict | games/slot.py | play_slot |
| play_slot() | なし | 生成・表示・判定 → dict | games/slot.py | commands.handle_slot |
| confirm_slot() | なし | y/n確認 → bool | commands.py | handle_slot |
| handle_slot(player) | player辞書 | 残高確認・net加算・表示 → None | commands.py | handle_command |
| handle_command(casino_map, player, command) | マップ・状態・入力 | 移動・到着処理 → bool | commands.py | main.main |
| create_player() | なし | 初期状態 → dict | player.py | main.main |
| handle_arrival(casino_map, player) | マップ・状態 | C/F購入処理 → None | events.py | handle_command |

上記のgames/slot.pyは学生用ではexercises/配下、完成例ではsolutions/配下です。

| 結果キー | 意味と値 | 読み手 |
| --- | --- | --- |
| game | 識別名、"slot" | handle_slotの結果表示 |
| bet | 掛け金、100 | 結果表示 |
| outcome | 配当あり"win"、なし"lose" | 結果表示 |
| payout | 総額、500・150・0 | 結果表示 |
| net | payout - BET、400, 50, -100 | handle_slotのchips更新と表示 |

`judge_numbers()` の入力は1〜6の整数3個です。`count_numbers()` の返り値から `max()` を取り、分岐を考えます。乱数生成、表示、player更新はここでは行いません。完成辞書の例は上記「戻り値」にあります。

## STEP 3を育てるとき

実コードではSTEP 3はmoney、STEP 4はchipsです。自分のSTEP 3を別の作業フォルダへコピーして保管し、STEP 4教材で完成コードを上書きしないでください。
自分の作業版でplayerの作成・表示、eventsの購入、commandsの参照・更新とテストを検索し、chipsにそろえます。両キーを別残高として残さず、初期値1000を引き継ぎます。配布済みSTEP 4は整合済みです。別STEPのファイル自体は変更しません。

## 発展課題：所持金とチップの両替（任意）

基本課題ができたら、`money` を財布の所持金、`chips` をカジノ内のチップとして、別々の残高で管理してみましょう。基本課題でのキーの置き換えとは別の、追加の仕組みです。

ルール案は「1対1で交換し、両替するたびに2％をカジノの手数料として引く」です。所持金からチップへ、チップから所持金へ、どちらも対象にします。

| 方向 | 渡す額 | 手数料 | 受け取る額 |
| --- | --- | --- | --- |
| money → chips | 1000 | 20 | 980 |
| chips → money | 1000 | 20 | 980 |

整数で扱う案では、受取額を `amount * 98 // 100` で求め、小数部分を切り捨てます。手数料は「渡す額 − 受取額」です。例えば100を往復両替すると100 → 98 → 96となります。少額では実効的な手数料率が2％より大きくなるので、端数の扱いもルールとして説明してください。

まず交換方向・渡す額・期待する両残高を紙に書き、両替前後を表示して比較します。0・負数・整数以外・残高不足は受け付けず、両残高を変更しない方針にしましょう。正常時は渡す側から全額を引き、受け取る側へ手数料控除後の額を一度だけ加算します。

発展課題では、ゲームはチップでのみ遊べます。財布に十分なmoneyがあっても、chipsが掛け金未満なら、先に両替する必要があります。ゲームの払い戻しもchipsで受け取り、スロットの結果のnetはchipsへ一度だけ反映します。

ドリンク・食事（C/F）はmoneyとchipsのどちらでも購入でき、購入時に支払い方法を選びます。選んだ残高だけから代金を引きます。両方から二重に引かず、選んだ残高が不足していたら支払い方法を選び直すか購入をやめます。購入自体には両替の2％手数料をかけません。

財布とチップの初期配分、両替場所や操作方法は先に決めます。財布を追加するときに初期資金を二重に与えないよう注意してください。単独の両替プログラムから始めても構いません。

---

## English — Lesson 11, STEP 4

Extend [STEP 3](../step3/README.md)'s map, movement, drinks and food with a slot game.

### Start with the whole game

Generate three random numbers from 1 through 6 and pay out according to matches. Playing requires at least 100 chips.

**Check chips → generate three numbers → judge matches → return a result dictionary → update/display chips**

| Matches | Example | bet | payout | net |
| --- | --- | --- | --- | --- |
| Triple | [2, 2, 2] | 100 | 500 | +400 |
| Pair | [2, 5, 2] | 100 | 150 | +50 |
| None | [2, 3, 5] | 100 | 0 | -100 |

A separated pair also matches. `net = payout - BET`. Only `commands.handle_slot()` updates chips, adding net once.

Learn in this order: **random → count() → max() → count_numbers() → judge_numbers() → compare printed results → optional assertions → copy into the game**.
See [STEP 4 Tips](tips.md) for hints.

### Learning goals

- Generate random numbers with random.
- Receive function return values.
- Use a dictionary for a common result format.
- Pass values between files.

### Files and execution

`solutions/` is the teacher reference; `exercises/` contains student TODOs. Both contain `main.py`, `commands.py`, `map_data.py`, `map_view.py`, `player.py`, `events.py`, `games/__init__.py`, `games/slot.py` and `README.md`. Use Python 3.11 or later without extra libraries. Run the following commands from the parent repository root:

```sh
python python-casino/step4/solutions/main.py
python python-casino/step4/exercises/main.py
```

STEP 4 standardizes the balance key as **`chips`**, replacing `money`. The initial value is 1000; player.py, commands.py and events.py use the same key. STEP 1–3 files remain unchanged.

### Slot rules

S is at `(2,4)`. Ask about playing only after successfully moving onto it. y plays; n declines; invalid answers repeat the prompt. With fewer than 100 chips, do not ask, generate numbers or change chips. Exactly 100 chips is enough. Leaving and reentering permits another game; invalid movement input while standing on S does not.

Call `random.randint(1, 6)` three times to generate three integers from 1 through 6, inclusive.

| Numbers | Largest matching count | payout | net | outcome |
| --- | --- | --- | --- | --- |
| 4 4 4 | 3 | 500 | 400 | win |
| 2 5 2 | 2 | 150 | 50 | win |
| 1 3 6 | 1 | 0 | -100 | lose |

payout is the total payout; net includes the cost: **net = payout - bet**. commands.py adds net once, so do not separately deduct 100 chips. Slots do not change focus, stamina or turn; successful movement still increases turn.

### Return values and passing data between files

The result dictionary has five keys: `game`, `bet`, `outcome`, `payout` and `net`. The example below is a slot win with bet=100, payout=500 and net=400.

```python
{
    "game": "slot",
    "bet": 100,
    "outcome": "win",
    "payout": 500,
    "net": 400,
}
```

| Function | Arguments | Return value / role |
| --- | --- | --- |
| games/slot.py: roll_numbers() | None | List of three numbers |
| games/slot.py: count_numbers(numbers) | List of three numbers | Occurrence count for each position's number |
| games/slot.py: judge_numbers(numbers) | List of three numbers | Result dictionary with the five keys |
| games/slot.py: play_slot() | None | Generate/display numbers and return the judged result |
| commands.py: handle_slot(player) | Player dictionary | Check balance and choice, then apply the result to chips |

slot.py does not receive player or change chips. commands.py receives `result = play_slot()` and applies `player["chips"] += result["net"]`. From 1000 chips, three matches give 1400, two give 1050, and no matches give 900. Returning the same five keys from future games allows the same balance update logic.

C/F purchases retain STEP 3 behavior, using chips for balance access and updates.

### Student TODOs

Movement and purchases are provided. Try the components in `practice.ipynb`, then implement `exercises/games/slot.py`.

1. Build `roll_numbers()` using for and append().
2. Build `count_numbers(numbers)` to return occurrence counts.
3. Call the helper and find the maximum of counts.
4. Determine payout, net and the five-key result dictionary.

Unfinished functions return None. If rolling or judging is unfinished, the game displays guidance and skips chip updates.
Distribute `exercises/`, this README, `tips.md` and `practice.ipynb` together under STEP 4. Keep answers for teachers.

### Expected output: arrival

The Japanese transcript above enters d then s three times from the initial position, reaches S and answers y. The example rolls 4 4 4; actual numbers vary. It displays the result dictionary, chips 1000→1400, the neighborhood map and player state: position `(2,4)`, turn=4, focus=50/100 and stamina=50/100. Labels mean slot (`スロット`), result (`結果`), chips (`所持チップ`), name (`名前`), position (`位置`), turn (`ターン`), focus (`集中力`) and stamina (`体力`).

### Manual checks

Restart for each example and restore any temporary initial-state changes afterward.

| Action / setup | Expected result |
| --- | --- |
| d → s three times → y | Three numbers appear; chips change by result net |
| d → s three times → n | No numbers generated; chips=1000, turn=4 |
| Arrive at S → xyz → empty input → Y | Repeat y/n prompt; play once |
| Decline at S → xyz → empty input → q | No repeated play prompt; can quit |
| Play at S → a → d → y | Second game on reentry; turn=6 |
| Initial chips=99, arrive at S | Insufficient balance; no play; chips remain 99 |
| Initial chips=100, arrive at S → y | Play; final chips are 500, 150 or 0 |
| Arrive at C or F → y | Deduct 20 or 30 chips; recovery caps at 100 |

To check judging without waiting for random rolls, start Python in the completed version's folder. First print return values and compare them with your predictions. After correcting differences, optionally run the assertions below to automate the complete three-match dictionary, every pair placement and a no-match loss.

```python
from games.slot import judge_numbers

# First inspect results and compare predictions.
print(judge_numbers([2, 2, 2]))
print(judge_numbers([2, 5, 2]))
print(judge_numbers([2, 3, 5]))

# Optional automation after comparison and correction.
assert judge_numbers([4, 4, 4]) == {
    "game": "slot", "bet": 100, "outcome": "win", "payout": 500, "net": 400,
}
assert judge_numbers([2, 5, 2])["net"] == 50
assert judge_numbers([5, 2, 2])["payout"] == 150
assert judge_numbers([2, 2, 5])["payout"] == 150
assert judge_numbers([1, 3, 6])["net"] == -100
```

### Record progress with Git

After completing and checking each TODO, inspect the diff and commit at the parent repository root using these commands:

```sh
git diff
git add python-casino/step4/exercises/games/slot.py
git commit -m "STEP 4: Count matching slot numbers"
```
 For TODOs 2–4, review each implementation and use a commit message describing the change.

### Roles of main.py and commands.py

`main.py` handles initialization and the display/input/processing loop. `commands.py` contains input and command-handling functions.

### Implement and check in a notebook

Implement functions in [practice.ipynb](practice.ipynb), check them, then copy them to the specified `.py` files. Run main.py afterward to check integration. A Python kernel is required.

### Data reference

| Name | Meaning, type, example | Created → used |
| --- | --- | --- |
| BET | wager, int, 100 | games/slot.py → judge_numbers and the commands balance check |
| numbers | three integers, list, [2,5,2] | roll_numbers → play_slot → judge_numbers → count_numbers |
| counts | occurrence counts by position, list, [2,1,2] | count_numbers → judge_numbers |
| max_count | largest count, int, 2 | max(counts) in judge_numbers → payout branches |
| payout | total payout, int, 150 | judge_numbers → net and result |
| net | change after wager, int, 50 | judge_numbers → result → handle_slot |
| result | five-key dict | handle_slot receives play_slot() return value → display and chips update |
| player["chips"] | balance, int, initially 1000 | player.create_player → commands, events, player.show_player |

| Function | Input | Work → return | File | Caller |
| --- | --- | --- | --- | --- |
| roll_numbers() | none | generate three integers → list | games/slot.py | play_slot |
| count_numbers(numbers) | three integers | count each number → list | games/slot.py | judge_numbers |
| judge_numbers(numbers) | three integers | counts, max, payout → dict | games/slot.py | play_slot |
| play_slot() | none | roll, display, judge → dict | games/slot.py | commands.handle_slot |
| confirm_slot() | none | ask y/n → bool | commands.py | handle_slot |
| handle_slot(player) | dict | check, apply net, display → None | commands.py | handle_command |
| handle_command(casino_map, player, command) | map, state, input | movement, arrival → bool | commands.py | main.main |
| create_player() | none | initial state → dict | player.py | main.main |
| handle_arrival(casino_map, player) | map, state | C/F purchases → None | events.py | handle_command |

The slot file is under exercises/ for students and solutions/ for the reference.

| Result key | Meaning and values | Consumer |
| --- | --- | --- |
| game | identifier, "slot" | result display |
| bet | wager, 100 | result display |
| outcome | "win" with payout, otherwise "lose" | result display |
| payout | total, 500, 150, 0 | result display |
| net | payout - BET, 400, 50, -100 | handle_slot balance update and display |

`judge_numbers()` accepts three integers in 1–6. Find max() of the helper's returned counts, then decide the payout. It does not roll, print or update player. See the result example above.

### Extending your STEP 3

The actual STEP 3 code uses money; STEP 4 uses chips. Preserve your STEP 3 in a separate working copy; do not overwrite it with STEP 4 materials.
In your working copy, find balance creation/display in player, purchases in events, access/updates in commands and related tests. Use chips consistently, retaining initial balance 1000; avoid two independent balance keys. The supplied STEP 4 is already consistent. Leave earlier STEP files intact.

### Optional extension: exchange money and chips

After completing the core exercise, use `money` for wallet funds and `chips` for casino chips, with separate balances. This adds a new feature beyond the core balance-key migration.

A suggested rule is a 1:1 exchange with a 2% casino fee on every conversion, in both directions.

| Direction | Amount given | Fee | Amount received |
| --- | --- | --- | --- |
| money → chips | 1000 | 20 | 980 |
| chips → money | 1000 | 20 | 980 |

For integer balances, one rule is to calculate the received amount as `amount * 98 // 100`, rounding down. The fee is the amount given minus the amount received. A round trip of 100 gives 100 → 98 → 96. Rounding makes the effective fee larger than 2% for some small amounts; explain the rounding rule explicitly.

First predict the direction, amount and both final balances on paper, then display and compare balances before and after exchanging. Reject zero, negative, non-integer and insufficient amounts without changing either balance. For a valid exchange, subtract the full amount from the source and add the amount after fees to the destination exactly once.

In this extension, games accept chips only. Even with enough money in the wallet, a player with fewer chips than the wager must exchange first. Game payouts also go to chips; apply slot result net to chips exactly once.

Drinks and food (C/F) accept either money or chips. Let the player choose the payment method and deduct the price from that balance only. Never charge both balances. If the chosen balance is insufficient, let the player choose again or cancel. The 2% exchange fee does not apply to purchases themselves.

Decide the initial wallet/chip allocation and the exchange location or command before implementing. Avoid duplicating initial funds when adding the wallet. Starting with a standalone exchange program is fine.
