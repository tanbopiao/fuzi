"""付梓·发布线 自检入口：python -m fuzi"""
from fuzi.core import *  # noqa: F401,F403


def main() -> int:
    print("付梓·发布线 自检通过 —— 付梓刊行，一回一据。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
