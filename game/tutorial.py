from __future__ import annotations

"""간단한 튜토리얼 스크립트."""

from .character import Character
from .anomaly import Anomaly, OpenWelch
from .battle import BattleSystem, Card
from .game import Game
from . import print_disclaimer


def run_tutorial() -> None:
    """게임 시스템의 기본 흐름을 안내합니다."""
    print_disclaimer()
    print("튜토리얼에 오신 것을 환영합니다!")
    game = Game(money=55, beds=1)
    alice = Character("초보 직원")
    game.add_character(alice)
    anomaly = Anomaly("순한 토끼", 1, "기분이 좋아짐", reward=15, required_stat="temperance", difficulty=8)
    game.add_anomaly(anomaly)

    # 하루 관리 예시
    print("\n[관리 단계]")
    print(f"초보 직원의 절제: {alice.temperance}")
    for log in game.run_day():
        print(log)
    print(f"관리 후 절제: {alice.temperance}")

    # 생리적 욕구 관리
    print("\n[기본 욕구]")
    alice.adjust_hunger(30)
    print(game.feed_character(alice, 20, 5))
    alice.adjust_energy(-20)
    print(alice.sleep(30))
    alice.adjust_bladder(40)
    print(alice.use_bathroom())

    # 직원 고용
    print("\n[직원 고용]")
    print(game.hire_character("둘째 직원", 20, 30))

    # 스탯 개조
    print("\n[스탯 개조]")
    print(game.enhance_character(alice, "wisdom", 10, 3))
    print(f"개조 후 지혜: {alice.wisdom}")

    # 정보 구매
    print("\n[정보 구매]")
    welch = OpenWelch()
    print(game.buy_preference_info(welch, "wisdom"))
    print(f"잔액: {game.money}원")

    # 전투 예시
    print("\n[전투 단계]")
    deck = [Card("찌르기", 5, 1)]
    battle = BattleSystem(deck)
    dummy = Character("훈련용 허수아비", health=5)
    print(battle.attack(alice, dummy, deck[0]))
    print(f"허수아비 생존 여부: {dummy.is_alive()}")


if __name__ == "__main__":
    run_tutorial()
