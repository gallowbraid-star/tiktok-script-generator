"""
TikTok台本ジェネレーター
対象: 日本人の20代〜30代の会社員
テーマ: 「頑張ってるのに、なんか虚しい」というキャリア不安
構成: フック（冒頭3秒）・本編・CTA（コメント誘導）
"""

import random
from dataclasses import dataclass


@dataclass
class TikTokScript:
    hook: str
    main_content: list[str]
    cta: str

    def display(self):
        separator = "=" * 50
        print(separator)
        print("【フック｜冒頭3秒】")
        print(separator)
        print(self.hook)
        print()
        print(separator)
        print("【本編】")
        print(separator)
        for i, line in enumerate(self.main_content, 1):
            print(f"{i}. {line}")
        print()
        print(separator)
        print("【CTA｜コメント誘導】")
        print(separator)
        print(self.cta)
        print(separator)


# ---- フックのバリエーション ----
HOOKS = [
    "「毎日ちゃんと働いてるのに、なんか…満たされない」\nそれ、あなただけじゃないです。",

    "残業して、成果も出してる。\nなのになんで、こんなに空っぽな気持ちになるんだろう。",

    "「頑張ってる自分」と「虚しい自分」が\n同時に存在してる、その矛盾の話をします。",

    "仕事、ちゃんとしてる。\n給料も上がった。\nなのに日曜夜になると、泣きたくなるのはなぜ？",

    "努力が報われてる気がしない——\nその感覚、キャリアの黄信号かもしれません。",
]

# ---- 本編のシナリオパーツ ----
MAIN_PARTS = {
    "共感_導入": [
        "朝起きて「また今日も同じ一日が始まる」って思ったことありませんか？",
        "「この仕事、本当に自分がやりたかったことだっけ？」ってふと考えてしまう瞬間。",
        "成果を褒められても「ありがとうございます」って言いながら、心は無反応。",
    ],
    "問題の言語化": [
        "これ、「燃え尽き症候群」じゃなくて『目的喪失』のサインなんです。",
        "頑張れば頑張るほど、「何のために？」という問いが大きくなっていく。",
        "努力の方向と、自分が本当に求めているものがズレているとき、虚しさが生まれます。",
    ],
    "具体例": [
        "たとえば、昇進したのに全然嬉しくなかった。そんな経験はありませんか？",
        "休日に仕事のことが頭から離れなくて、でも仕事が好きなわけでもない。",
        "「5年後の自分」を想像しようとしても、何も浮かんでこない。",
    ],
    "視点の転換": [
        "虚しさは弱さじゃない。自分の本音に気づき始めたサインです。",
        "「頑張ること」を目的にしてきた人ほど、この感覚に陥りやすい。",
        "消耗しながら続けるより、一度立ち止まって『何が満たされていないか』を考える方が、ずっと勇気がいる。",
    ],
    "提案・行動": [
        "まず今日、『自分が最後にワクワクしたのはいつ？』と紙に書いてみてください。",
        "転職より先にやること——今の仕事で何が嫌で、何が好きか、箇条書きにする。",
        "週に1回だけ、評価や結果を気にせず「やってみたいこと」に時間を使ってみて。",
    ],
}

# ---- CTAのバリエーション ----
CTAS = [
    "あなたも「頑張ってるのに虚しい」って感じたことある？\nコメントで教えてください👇",

    "このモヤモヤに名前をつけるとしたら何ですか？\n「わかる」「私もです」だけでも教えて👇",

    "今の仕事、10点満点で何点ですか？\n正直な点数をコメントに書いてみて👇",

    "「虚しさ」を感じた瞬間、どんなときでしたか？\n話してみると少し楽になるよ👇",

    "もし今の仕事を「続ける」か「変える」かを明日決めなきゃいけないとしたら？\nコメントで教えて👇",
]


def generate_script(seed: int | None = None) -> TikTokScript:
    """
    ランダムな組み合わせでTikTok台本を1本生成する。

    Args:
        seed: 再現性のための乱数シード（省略可）

    Returns:
        TikTokScript オブジェクト
    """
    if seed is not None:
        random.seed(seed)

    hook = random.choice(HOOKS)

    # 本編：5つのパートから各1文をランダムに選んで組み合わせる
    main_content = [
        random.choice(MAIN_PARTS["共感_導入"]),
        random.choice(MAIN_PARTS["問題の言語化"]),
        random.choice(MAIN_PARTS["具体例"]),
        random.choice(MAIN_PARTS["視点の転換"]),
        random.choice(MAIN_PARTS["提案・行動"]),
    ]

    cta = random.choice(CTAS)

    return TikTokScript(hook=hook, main_content=main_content, cta=cta)


def generate_multiple_scripts(count: int = 3) -> list[TikTokScript]:
    """
    複数パターンの台本を生成する。

    Args:
        count: 生成する台本の本数

    Returns:
        TikTokScript のリスト
    """
    return [generate_script() for _ in range(count)]


if __name__ == "__main__":
    print("\n" + "★" * 50)
    print("  TikTok台本ジェネレーター")
    print("  テーマ：頑張ってるのに、なんか虚しい")
    print("  対象：20代〜30代の会社員")
    print("★" * 50 + "\n")

    scripts = generate_multiple_scripts(count=3)

    for i, script in enumerate(scripts, 1):
        print(f"\n{'━' * 50}")
        print(f"  パターン {i}")
        print(f"{'━' * 50}")
        script.display()
