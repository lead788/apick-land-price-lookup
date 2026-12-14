#!/usr/bin/env python3
"""토지 특성·공시지가 조회 — 주소로 지목·면적·용도지역·이용상황과 최근 공시지가를 한 표로 모아 토지 검토 자료를 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
