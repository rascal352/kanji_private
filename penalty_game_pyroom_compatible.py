import random
import tkinter as tk


class PenaltyGame:
    def __init__(self, root):
        self.root = root
        self.root.title("KANJI's PK Game")
        self.root.geometry("600x700")

        # ゲームの点数や回数を0から始める
        self.player_score = 0
        self.keeper_saves = 0
        self.shot_count = 0

        # ゲームのタイトルを表示する
        self.title_label = tk.Label(
            root,
            text="寛治のサッカーゲーム",
            font=("Arial", 24, "bold"),
        )
        self.title_label.pack(pady=20)

        # プレイヤーへの説明を表示する
        self.instruction_label = tk.Label(
            root,
            text="シュート方向を選んでください",
            font=("Arial", 16),
        )
        self.instruction_label.pack(pady=10)

        # 3つのボタンをまとめて置くための場所を作る
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=20)

        # ボタンに表示する文字と、プログラム内で使う方向
        directions = [
            ("左へシュート", "left"),
            ("中央へシュート", "center"),
            ("右へシュート", "right"),
        ]

        # 左・中央・右のシュートボタンを作る
        for button_text, direction in directions:
            button = tk.Button(
                self.button_frame,
                text=button_text,
                width=15,
                font=("Arial", 12),
                command=lambda d=direction: self.shoot(d),
            )
            button.pack(side=tk.LEFT, padx=5)

        # ゴールやセーブの結果を表示する場所
        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 18, "bold"),
        )
        self.result_label.pack(pady=20)

        # 現在の点数を表示する場所
        self.score_label = tk.Label(
            root,
            text="ゴール: 0　セーブ: 0　シュート数: 0",
            font=("Arial", 14),
        )
        self.score_label.pack(pady=10)

        # ゲームを最初からやり直すボタン
        self.reset_button = tk.Button(
            root,
            text="ゲームをリセット",
            command=self.reset_game,
        )
        self.reset_button.pack(pady=30)

        # サッカー場を描くCanvas
        self.canvas = tk.Canvas(
            root,
            width=500,
            height=220,
            background="green",
        )
        self.canvas.pack()

        # ゴール
        self.canvas.create_rectangle(
            100, 30, 400, 190,
            outline="white",
            width=5,
        )

        # ゴールライン
        self.canvas.create_line(
            10, 190, 490, 190,
            fill="white",
            width=6,
        )

    def clear_game_objects(self):
        """前回描いたキーパー・顔・ボールだけを消す。"""

        # Pyroomとの互換性を高めるため、共通タグでまとめて削除する
        self.canvas.delete("game_object")

    def draw_keeper(self, keeper_direction):
        """キーパーを指定された方向に描く。"""

        if keeper_direction == "right":
            x1, x2 = 325, 355
        elif keeper_direction == "center":
            x1, x2 = 235, 265
        else:
            x1, x2 = 145, 175

        # キーパーの体
        self.canvas.create_oval(
            x1, 80, x2, 180,
            fill="red",
            tags=("keeper", "game_object"),
        )

        # キーパーの顔
        self.canvas.create_oval(
            x1, 50, x2, 80,
            fill="bisque",
            tags=("face", "game_object"),
        )

    def draw_ball(self, player_direction):
        """ボールを指定された方向に描く。"""

        if player_direction == "right":
            x1, x2 = 325, 355
        elif player_direction == "center":
            x1, x2 = 235, 265
        else:
            x1, x2 = 145, 175

        self.canvas.create_oval(
            x1, 150, x2, 180,
            fill="white",
            tags=("ball", "game_object"),
        )

    def shoot(self, player_direction):
        """シュートとキーパーの方向を決めて、結果を判定する。"""

        # まず前回のキーパーとボールを消す
        self.clear_game_objects()

        directions = ["left", "center", "right"]

        # キーパーの動く方向をランダムに1つ選ぶ
        keeper_direction = random.choice(directions)

        # シュートした回数を1増やす
        self.shot_count += 1

        # シュートとキーパーが同じ方向ならセーブ
        if player_direction == keeper_direction:
            self.keeper_saves += 1
            result = "セーブされました！"
        else:
            # 違う方向ならゴール
            self.player_score += 1
            result = "ゴール！"

        # 新しいキーパーとボールを描く
        self.draw_keeper(keeper_direction)
        self.draw_ball(player_direction)

        # 英語の方向を日本語で表示するための辞書
        direction_names = {
            "left": "左",
            "center": "中央",
            "right": "右",
        }

        # シュート方向、キーパー方向、結果を画面に表示する
        if self.shot_count >= 5:
            self.result_label.config(
                text=(
                    f"{result}\n"
                    f"シュート: {direction_names[player_direction]} / "
                    f"キーパー: {direction_names[keeper_direction]}\n\n"
                    f"{self.shot_count}回中{self.player_score}回せいこう！"
                )
            )
        else:
            self.result_label.config(
                text=(
                    f"{result}\n"
                    f"シュート: {direction_names[player_direction]} / "
                    f"キーパー: {direction_names[keeper_direction]}"
                )
            )

        # 点数表示を新しい数字に変える
        self.update_score()

    def update_score(self):
        """画面に表示する点数を更新する。"""

        self.score_label.config(
            text=(
                f"ゴール: {self.player_score}　"
                f"セーブ: {self.keeper_saves}　"
                f"シュート数: {self.shot_count}"
            )
        )

    def reset_game(self):
        """点数とシュート回数を0に戻す。"""

        # ゲームの記録をすべて0に戻す
        self.player_score = 0
        self.keeper_saves = 0
        self.shot_count = 0

        # Canvas上のキーパーとボールをまとめて消す
        self.clear_game_objects()

        # 結果の文字を消して、点数表示を更新する
        self.result_label.config(text="")
        self.update_score()


def main():
    # tkinterのウィンドウを作る
    root = tk.Tk()

    # PKゲームを作る
    PenaltyGame(root)

    # ウィンドウを表示し続ける
    root.mainloop()


# このファイルを直接実行したときだけmain関数を動かす
if __name__ == "__main__":
    main()
