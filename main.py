"""Taste of Home 参赛入口：菜名 + 一个让它像家的诀窍，一句话。"""
from pathlib import Path

LINE = (
    "Grandma's tomato-egg stir-fry: fry the eggs in smoking-hot oil until "
    "the edges lace, then fold them into jammy tomatoes with a pinch of "
    "sugar — the rice never stood a chance."
)


# 修订：诀窍具体化为蕾丝蛋边 + 糖提鲜，画面感优先。
def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
