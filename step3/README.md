# Python Casino：第10回 STEP 3 — 場所とイベント

[STEP 2](../step2/README.md) の移動・5×5表示を引き継ぎ、到着した場所に応じたイベントを作ります。
ゲーム本体は後のSTEPで実装します。STEP 3では施設の案内とドリンク・フードの購入を扱います。

## 学習目標

- 二次元リストと座標から現在地を取得する。
- 辞書と条件分岐で場所に応じた処理を選ぶ。
- 関数に辞書を渡し、同じプレイヤーの状態を更新する。
- 戻り値を使って、移動・到着・確認・購入を複数ファイルでつなぐ。

## 構成と実行

`exercises/` のTODOを実装して課題を進めます。
Python 3.10以上、追加ライブラリ不要です。リポジトリのルートで実行します。

```sh
python python-casino/step3/exercises/main.py
```

`main.py` は初期化と表示・入力ループ、`commands.py` は入力判定と到着イベントの呼び出し、
`events.py` は場所別のイベントを担当します。マップ・移動・表示はSTEP 2の完成済み処理です。
初期状態は money=1000、focus=50、stamina=50です。

## 場所ごとのイベント

座標は `(x, y)`、マップの参照は `casino_map[y][x]` です。

| マス・座標 | 到着イベント |
| --- | --- |
| B (2,2) | ブラックジャックの説明と、後のSTEPで遊べることを案内 |
| P (5,2) | ポーカーの説明と同じ案内 |
| S (2,4) | スロットの説明と同じ案内 |
| R (5,4) | ルーレットの説明と同じ案内 |
| C (2,6) | 20チップで集中力を20回復するか確認 |
| F (5,6) | 30チップで体力を30回復するか確認 |
| . | イベントなし |
| #・マップ外 | 移動できず、イベントなし |

移動に成功したときだけイベントを1回呼びます。不正入力・終了・表示し直しでは呼びません。
施設から出て入り直すと再発生します。到着前に座標とturnの更新が完了しています。
案内・購入・辞退・確認の入力し直しではturnは増えません。

購入確認は空白と大文字を吸収し、yならTrue、nならFalse、その他なら再確認します。
確認中はy/nで回答し、移動入力に戻ってからqで終了します。
所持金が価格と等しい場合も購入可能です。不足・辞退時にはプレイヤーを変更しません。
回復上限は100です。既に100でも購入すれば代金を支払い、値は100のままです。
移動による集中力・体力の減少はありません。

## 学生用TODOと進め方

| TODO | 場所 | 実装内容 |
| --- | --- | --- |
| 1 | events.py / handle_arrival | 現在地の取得、B/P/S/Rの案内と「このゲームは次のステップ以降で遊べます。」の表示 |
| 2 | events.py / handle_arrival | C/Fの施設取得、確認・購入の呼び出し、辞退表示。通路は何もしない |
| 3 | events.py / confirm_purchase | y/n入力と再確認、真偽値の戻り値 |
| 4 | events.py / purchase | 所持金不足の判定 |
| 5 | events.py / purchase | 回復量の加算と上限100の処理 |
| 6 | events.py / purchase | 所持金と回復対象の辞書更新 |
| 7 | commands.py / handle_command | 移動成功の分岐でhandle_arrivalを呼ぶ |

最初にTODO 1を実装し、TODO 7をつないでB/P/S/Rと通路の動作を確認します。
続いてTODO 2〜6を実装してC/Fを確認します。未完成でも移動と終了はできますが、
初期状態ではイベントは発生しません。購入処理単体もTODO 4の仮条件によりすべて拒否します。

`GAME_GUIDES` と `FACILITIES`、初期状態、表示文のひな形は用意済みです。
`facility["stat"]` はCなら `"focus"`、Fなら `"stamina"` なので、`player[stat]` で対象を更新できます。
同じplayer辞書を渡すため、purchase内の変更はmainの次の表示にも反映されます。
purchaseは成功時True、失敗時Falseを返し、辞書を返して代入し直す必要はありません。
購入で変更するのはmoneyと対象の能力値だけです。元のマップと設定辞書は変更しません。

## ノートブックで実装・確認

[practice.ipynb](practice.ipynb) で実装し、予想を書いて確認セルを実行します。
完成した関数を指定の `.py` へコピーし、main.pyで全体を確認してください。
ノートブックの実行にはPythonカーネルが必要です。

## 動作確認

各経路は初期位置から、再起動して試します。

| 操作・準備 | 確認する結果 |
| --- | --- |
| d → s | Bの案内が1回、money=1000、turn=2 |
| dを4回 → s | Pの案内が1回 |
| d → sを3回 | 途中でB、最後にSの案内 |
| dを4回 → sを3回 | 途中でP、最後にRの案内 |
| d → sを5回 → y | Cでmoney=980、focus=70、stamina=50、turn=6 |
| dを4回 → sを5回 → y | Fでmoney=970、stamina=80、focus=50、turn=9 |
| B到着 → xyz → 空入力 | 案内の再表示なし、turnは変わらない |
| B到着 → a → d | 再到着で案内をもう1回表示 |
| 初期位置でw、a、xyz、q | イベントなし。終了できる |
| C到着 → n | 状態変更なし |
| C到着 → xyz → 空入力 → 空白付きの大文字Y | 再確認後、購入は1回 |
| C到着 → y → a → d → y | money=960、focus=90、turn=8 |
| money=19 / 20でC購入 | 19なら変更なし、20ならmoney=0、focus=70 |
| money=29 / 30でF購入 | 29なら変更なし、30ならmoney=0、stamina=80 |
| 対象値90 / 100で購入 | 対象値は100、代金は支払う |

初期値を一時変更した場合は、確認後money=1000、focus=50、stamina=50に戻します。

## 出力例

```text
移動しました。
ブラックジャック：カードの合計を21に近づけるゲームです。
このゲームは次のステップ以降で遊べます。
```

```text
ドリンクを利用しますか？（20チップ、集中力+20） y/n > y
ドリンクを購入しました。
所持金: 1000 → 980
集中力: 50 → 70
```

## Gitで段階的に記録

案内イベント、購入イベントのまとまりごとに動作確認して記録します。

```sh
git diff
git add python-casino/step3/exercises/events.py python-casino/step3/exercises/commands.py
git commit -m "STEP 3: Add location events"
```

## アドバンス：その場で画面を描き直す

通常表示では、操作するたびにマップと状態が下に追加されます。
`--redraw` を付けると、同じ端末画面を消去して描き直せます。
`exercises/main.py` に動作するサンプルを用意しています。

```sh
python python-casino/step3/exercises/main.py --redraw
```

VS Codeの統合ターミナルで実行してください。ノートブックや出力パネルではなく、
`python main.py --redraw` を端末から実行します。移動キーは従来どおりEnterで確定します。
`--redraw` を付けなければ、比較やデバッグに使える従来の履歴表示です。
出力をファイルに保存する場合も、画面消去は行いません。

### parserで起動時のオプションを受け取る

コマンドや変数名の意味、自分で決められる名前については、[コマンド・変数のTips](tips.md)も参照してください。

`main.py` の末尾にある `parser` は、プログラムを起動するときに指定したオプションを読み取るための変数です。
Python標準ライブラリの `argparse` を使って作ります。ゲーム中の `input()` で受け取る移動コマンドとは別に、
起動時に `--redraw` が付いているかを調べます。

`--redraw` はPythonの組み込みオプションではなく、このプログラムで定義した引数（オプション）です。
名前は自由に決められます。ここでは「再描画する」という意味の英単語 `redraw` を使っています。
たとえば `--refresh` という名前にしても構いません。その場合は、登録する名前と読み取る属性を
それぞれ `"--refresh"`、`args.refresh` にそろえます。

```python
parser = argparse.ArgumentParser()
parser.add_argument("--redraw", action="store_true", help="移動ごとに画面を描き直す")
args = parser.parse_args()
main(redraw=args.redraw)
```

- `argparse.ArgumentParser()`：起動時のオプションを読み取るオブジェクトを作ります。`parser` は自分で付けた変数名です。
- `add_argument()`：受け付けるオプションを登録します。ここでは `--redraw` を登録しています。
- `action="store_true"`：`--redraw` を付けたら `True`、付けなければ `False` にします。後ろに値を書く必要はありません。
- `help`：`--help` を付けて起動したときに表示する説明です。
- `parse_args()`：実際に指定されたオプションを読み取り、結果を返します。`args.redraw` で真偽値を取り出せます。
- `main(redraw=args.redraw)`：読み取った真偽値を `main()` に渡し、画面を描き直すかを切り替えます。

サンプルの `main(redraw=parser.parse_args().redraw)` は、上の最後の2行を1行で書いたものです。

```sh
python python-casino/step3/exercises/main.py          # redraw=False：履歴表示
python python-casino/step3/exercises/main.py --redraw # redraw=True：再描画
python python-casino/step3/exercises/main.py --help   # オプションの説明を表示
```

これらの処理は `if __name__ == "__main__":` の中にあるため、`main.py` を直接実行したときに動きます。
別のファイルから `import` したときには実行されません。

### 実装課題

基本課題を終えてから、main.pyのサンプルを読み、次の動作を自分で組み立ててください。
練習時はmain.pyをコピーして取り組めます。

1. `clear_screen()` を作る。`os.name` でWindowsか判定し、Windowsなら `cls`、それ以外なら `clear` を `os.system()` で実行する。
2. `sys.stdout.isatty()` を調べ、端末への出力時だけ画面を消す。
3. `main(redraw=False)` の引数で、履歴表示と再描画を切り替える。
4. 初回表示と、コマンドを読み取った直後に画面を消し、見出しを表示する。その後、コマンド処理と次のマップ・状態表示へ進む。
5. `argparse` で `--redraw` を受け取り、mainに渡す。

**消すタイミングを考えることが課題です。** ループの先頭で毎回消すと、直前の購入結果や案内も
すぐに消えてしまいます。サンプルは「入力 → 消去 → コマンド処理 → 次のマップ表示」の順です。
そのため、イベントの案内・購入結果・エラーは次のコマンドを入力するまで残ります。
購入確認中は画面を消さず、不正なy/nの再確認も読めるようにします。

### 確認すること

- 通常の移動で以前のマップが画面に積み重ならない。
- B/P/S/Rの案内、壁・不正入力のメッセージが次の入力まで残る。
- C/Fではy/nの確認が見え、購入・辞退の結果と最新の状態を確認できる。
- qで終了でき、通常表示と再描画で所持金・座標・turnが同じになる。

画面消去を使うため、端末によって多少ちらつくことがあります。
この課題ではカーソル位置の細かな制御や、Enter不要のキー入力は扱いません。

## English — Location events

Extend STEP 2 with arrival events. B/P/S/R show game descriptions and a notice that the games
will be playable in later steps. C offers 20 focus for 20 chips; F offers 30 stamina for 30 chips.
Passage tiles do nothing. Call events once after successful movement, never on blocked moves,
invalid commands, quitting or redisplay. Leaving and reentering triggers another event.

Implement TODOs 1–2 in handle_arrival (read the tile, dispatch guides or purchases), TODO 3 in
confirm_purchase (normalized y/n input with retry), TODOs 4–6 in purchase (funds check, cap at 100,
dictionary updates), and TODO 7 in commands.py (call after successful movement).
Start with TODOs 1 and 7, then complete purchases. The starter supports movement and quitting
but has no active events. Player defaults are money=1000, focus=50, stamina=50.

Exact funds are sufficient. Insufficient funds or declining changes nothing. Buying at the cap
still charges money. Purchases change only money and the target stat, not turns, map or settings.
Movement does not reduce stats. Use practice.ipynb, copy finished functions into exercises/,
then run main.py. A Python kernel is required for the notebook.
Check every facility, passages, invalid and blocked moves, reentry, invalid y/n input, exact and
insufficient funds, and recovery at/above the cap using the Japanese table above.

### Advanced: redraw in place

Run exercises/main.py with `--redraw` in the VS Code integrated terminal. The supplied working
sample clears the terminal after reading a command and before processing it, leaving event
results visible until the next command. Purchase prompts remain visible. Without this flag,
the original scrolling display remains available. Redirected output is never cleared.
Reimplement clear_screen, terminal detection, the redraw argument and argparse option as an
advanced exercise. Compare movement, errors, guides, purchases and quitting in both modes.
