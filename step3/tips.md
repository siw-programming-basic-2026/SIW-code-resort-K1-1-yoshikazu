# STEP 3 Tips：コマンド・変数・名前の読み方

[STEP 3の課題ガイド](README.md)に出てくる用語を確認するための資料です。

## 起動時のコマンドとゲーム中の入力

リポジトリのルートで、次のコマンドを実行します。

```sh
python python-casino/step3/exercises/main.py
```

`python` はPythonを起動するコマンド、続くパスは実行するファイルです。
起動時に動作を指定したい場合は、ファイル名の後ろにオプションを付けます。

| 起動コマンドの末尾 | 動作 |
| --- | --- |
| `main.py` | マップや状態を下に追加して表示する |
| `main.py --redraw` | 同じ端末画面を消去して描き直す |
| `main.py --help` | オプションの説明を表示して終了する |

`--redraw` は起動時に指定します。ゲームが始まってから入力する `w`・`a`・`s`・`d` や `q` は、
ゲーム中の `input()` で受け取るコマンドです。

## parser・args・redrawの意味

| 名前 | 意味 | このコードでの役割 |
| --- | --- | --- |
| `parser` | パーサー。入力を解析するもの。動詞 `parse`（解析する）から来た言葉 | 起動時の引数を読み取るためのオブジェクトを入れる変数 |
| `args` | `arguments`（引数）の略 | 読み取った引数の結果を入れる変数 |
| `redraw` | 再描画する | 画面を描き直すかどうかを表す名前 |

これらは、役割が分かるようにプログラムを書く人が付けた名前です。
**`parser` や `args` という変数名にしなければならない決まりはありません。**

`--redraw` もPythonの組み込みオプションではなく、このプログラムで定義した引数（オプション）です。
名前は自由に決められます。ここでは「再描画する」という意味で `redraw` と名付けています。
どんな名前でも構いませんが、動作を想像できる名前にすると読みやすくなります。

## argparseで引数を読み取る

`argparse` は、起動時の引数を扱うPython標準ライブラリです。
`main.py` の末尾の処理を、読み取り結果を変数に入れる形で書くと次のようになります。

```python
parser = argparse.ArgumentParser()
parser.add_argument("--redraw", action="store_true", help="移動ごとに画面を描き直す")
args = parser.parse_args()
main(redraw=args.redraw)
```

1. `ArgumentParser()` で、引数を解析するオブジェクトを作ります。
2. `add_argument()` で、受け付ける `--redraw` を登録します。
3. `parse_args()` で、実際に指定された引数を読み取ります。
4. `args.redraw` の値を `main()` に渡します。

`action="store_true"` は「オプションが付いていれば `True` を保存する」という指定です。
この設定では、付いていなければ `False` になります。
`--redraw True` と書く必要はなく、`--redraw` だけで指定できます。

`help` に書いた説明は、`--help` を付けて起動すると表示されます。
`--help`（短縮形は `-h`）は、`ArgumentParser()` が標準で自動登録するオプションです。

## 自分で決める名前とライブラリで決まっている名前

| 種類 | 例 | 名前を変えるときの注意 |
| --- | --- | --- |
| 自分で決める変数名 | `parser`、`args` | その変数を使う箇所も同じ名前にそろえる |
| 自分で登録するオプション名 | `--redraw` | 標準の設定では、読み取る属性も `args.redraw` になる |
| 自分で定義する関数の引数名 | `def main(redraw=False)` の `redraw` | 関数内の参照と、キーワード引数で呼ぶ箇所もそろえる |
| ライブラリで決まっている名前・指定値 | `ArgumentParser`、`add_argument`、`parse_args`、`action`、`"store_true"` | ライブラリの仕様に従って書く |

たとえば、オプション名を `--refresh` に変える場合は、次のように書けます。

```python
parser = argparse.ArgumentParser()
parser.add_argument("--refresh", action="store_true")
args = parser.parse_args()
main(redraw=args.refresh)
```

起動時には `--refresh` を指定します。
`main()` の引数名は `redraw` のままでも構いません。オプション名と関数の引数名は、別々に決められます。

## 値の流れを読む

```text
起動時に --redraw を付ける
    ↓
parse_args() が読み取る
    ↓
args.redraw が True になる
    ↓
main(redraw=args.redraw) で渡す
    ↓
main() の中で redraw が True になる
    ↓
if redraw: の処理が実行される
```

`main(redraw=args.redraw)` の左側の `redraw` は、渡し先の関数の引数名です。
右側の `args.redraw` は、読み取った値です。

サンプルの `main(redraw=parser.parse_args().redraw)` は、
`args = parser.parse_args()` と `main(redraw=args.redraw)` を1行にまとめた書き方です。

## main.pyの末尾で実行する理由

```python
if __name__ == "__main__":
```

この条件の中の処理は、`main.py` を直接実行したときに動きます。
別のファイルから `import` したときには動かないので、読み込んだだけで引数の解析やゲームの起動が始まるのを防げます。
