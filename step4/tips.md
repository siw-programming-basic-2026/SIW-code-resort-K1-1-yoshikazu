# STEP 4 Tips

[Japanese](#japanese) | [English](#english)

<a id="japanese"></a>

## 日本語版

[仕様](README.md) · [練習](practice.ipynb)

### 小さく確かめる

まずチップ確認→数字3個→判定→結果辞書→チップ更新の流れを説明しましょう。

各節で予想を書き、実行し、結果と理由を書きます。

1. random.randint(1,6) は両端を含みます。1個、3回、空リストとappend()の順に試し、roll_numbers()へまとめます。

2. [2,2,5]でcount(2)、count(5)、count(3)を比較します。[2,5,2]でも確認します。

3. max([2,1,2])を試します。[2,2,5]の最大の数字と、counts=[2,2,1]の最大の個数は違います。

4. forで数字を1個ずつ取り、count()の結果をappend()します。count_numbers([2,5,2])は[2,1,2]です。同じ数字を再び数えても最大個数は変わりません。

5. judge_numbers()からcount_numbers()を呼び、max(counts)で判定します。

まずprintで返り値を見て比較・修正し、その後に任意のassertへ進みます。関数の定義セルを変更したら再実行します。

### 仕様を探す

READMEの変数表・関数表・結果辞書表を参照します。掛け金100、3個揃いはpayout=500/net=400、2個は150/50、揃いなしは0/-100です。[2,5,2]も2個揃いです。

slot.pyはplayerを変更せず、commands.handle_slot()だけがnetを1回加算します。1000から2個揃いなら1050です。

### 困ったとき

- chipsのKeyError：STEP 3のmoneyが残っていないか作成・購入・表示・更新・テストを調べます。自分のSTEP 3を上書きせず別の作業版で直します。

- None：printとreturnを混同していませんか。TODO R、C、1〜4を確認します。

- 一部のペアだけ失敗：[2,5,2]、[5,2,2]、[2,2,5]を比較します。

- 残高が違う：掛け金を別途引いていませんか。

- 乱数：毎回3個、各値が1〜6ならよく、特定の数字や勝ちが出る必要はありません。

### 別の書き方（任意）

for・count()・append()・max()で値の流れを説明できてから読みましょう。必須ではありません。

```python
# リスト内包表記
numbers = [random.randint(1, 6) for _ in range(3)]
# ジェネレータ式
max_count = max(numbers.count(number) for number in numbers)
```

### 発展（基本の実装と確認の後、選択制）

- A：記号リストからrandom.choice()で選ぶ。選択肢の数を変えると揃う確率も変わります。

- B：「7」3個を特別配当にする。基本の1〜6に7は出ないので、先に生成対象を決め、特別役を一般の3個揃いより先に判定します。

- C：1個ずつ表示し、任意でtime.sleep()を使う。判定する最終リストを保ち、演出中の数字と混ぜず、表示と判定を分けます。

- D：ハイ＆ローなどを単独で作る。同点時の扱いを先に決めます。本体統合は任意です。

- E：moneyを財布、chipsをカジノの残高として分け、双方向に両替する。1対1の交換から毎回2％を手数料として引く案です。1000を渡すと980を受け取ります。整数の端数処理、初期配分、残高不足の扱いは[READMEの発展課題](README.md)を参考に先に決めます。基本課題のキー変更とは別の追加機能です。

  ゲームはchips専用で、払い戻しもchipsです。ドリンク・食事はmoneyかchipsを選んで支払い、選んだ残高だけを減らします。購入には両替手数料をかけません。

<a id="english"></a>

## English version

[Requirements](README.md) · [Practice](practice.ipynb)

### Try small components

Explain the flow: check chips → three numbers → judge → result dictionary → update chips.

In each section, predict, run, then record results and reasons.

1. randint includes both endpoints. Try one number, three iterations, then an empty list and append(), and build roll_numbers().

2. Compare count(2), count(5), count(3), then try a separated pair.

3. Try max([2,1,2]). The largest number in [2,2,5] differs from the largest occurrence count in [2,2,1].

4. Loop over the numbers and append each count. Recounting duplicates does not affect the maximum.

5. Call count_numbers() inside judge_numbers() and judge using max(counts).

Inspect printed return values, compare and correct, then optionally use assert. Rerun function cells after edits.

### Find the contract

Use the README variable, function and result tables. Bet=100; triple payout/net=500/400, pair=150/50, no match=0/-100. [2,5,2] is a pair.

slot.py does not change player; commands.handle_slot() alone adds net once. A pair changes 1000 to 1050.

### Troubleshooting

- For a chips KeyError, check creation, purchases, display, updates and tests for STEP 3's money. Work in a separate copy.

- For None, distinguish print from return and check TODOs R, C, 1–4.

- Compare all pair positions.

- For incorrect balance, check for an extra wager deduction.

- Random rolls need three values in 1–6; no particular number or win is required.

### Alternative syntax (optional)

Read these only after explaining the expanded flow. Neither syntax is required.

```python
# List comprehension
numbers = [random.randint(1, 6) for _ in range(3)]
# Generator expression
max_count = max(numbers.count(number) for number in numbers)
```

### Optional extensions after the core checks

- Select symbols with random.choice(); changing the number of choices changes match probabilities.

- Add a special triple-7 payout. Base rolls cannot produce 7: decide the new range first and check the special case before the general triple.

- Reveal one number at a time, optionally using time.sleep(). Preserve the final judged list separately from animation values.

- Build a standalone high/low game, deciding ties first. Integration is optional.

- E: Keep money as wallet funds and chips as the casino balance, then exchange in either direction. A suggested rule is 1:1 conversion minus a 2% fee on every exchange: give 1000 and receive 980. Decide integer rounding, initial allocation and insufficient-balance behavior first; see the [README extension](README.md). This is an additional feature beyond the core balance-key migration.

  Games accept and pay out chips only. Drinks and food accept either money or chips: choose one balance and deduct from it alone. Purchases do not incur the exchange fee.
