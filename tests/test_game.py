from game.character import Character
from game.anomaly import Anomaly, OpenWelch
from game.battle import BattleSystem, Card
from game.game import Game


def test_run_day_rewards_money() -> None:
    game = Game()
    game.add_character(Character("앨리스"))
    game.add_anomaly(Anomaly("거울", 3, "기분을 북돋움", reward=20))
    logs = game.run_day()
    assert "관리해" in logs[0]
    assert "원을 획득했습니다" in logs[1]
    assert game.money == 20


def test_battle_attack() -> None:
    alice = Character("앨리스")
    bob = Character("밥")
    deck = [Card("베기", 10, 2)]
    battle = BattleSystem(deck)
    result = battle.attack(alice, bob, deck[0])
    assert "피해를 입혔습니다" in result
    assert bob.health < 100


def test_battle_lethal_attack() -> None:
    attacker = Character("앨리스")
    defender = Character("밥", health=5)
    card = Card("강타", 10, 0)
    battle = BattleSystem([card])
    result = battle.attack(attacker, defender, card)
    assert "쓰러뜨렸습니다" in result
    assert not defender.is_alive()


def test_character_basic_needs_with_costs() -> None:
    char = Character("앨리스")
    char.adjust_hunger(30)
    game = Game(money=10)
    msg = game.feed_character(char, 50, 5)
    assert "지불했습니다" in msg
    assert char.hunger == 30
    assert game.money == 5

    char.adjust_energy(-20)
    msg = char.sleep(30)
    assert "피로가 회복되었습니다" in msg
    assert char.energy == 60

    char.adjust_bladder(40)
    msg = char.use_bathroom()
    assert "화장실" in msg
    assert char.bladder == 0


def test_hire_character_cost_and_bed() -> None:
    game = Game(money=200, beds=1)
    game.add_character(Character("기존"))
    result = game.hire_character("새 직원", 30, 40)
    assert "고용했습니다" in result
    assert game.money == 130
    assert game.beds == 2
    assert len(game.characters) == 2


def test_enhance_character() -> None:
    game = Game(money=50)
    char = Character("연구원")
    msg = game.enhance_character(char, "wisdom", 20, 5)
    assert "증가했습니다" in msg
    assert game.money == 30
    assert char.wisdom == 15


def test_anomaly_increases_stat() -> None:
    game = Game()
    char = Character("실험자", temperance=8)
    anomaly = Anomaly("안정된 구슬", 1, "훈련", required_stat="temperance", difficulty=8)
    game.add_character(char)
    game.add_anomaly(anomaly)
    game.run_day()
    assert char.temperance == 9


def test_open_welch_bad_outcome_sends_to_lake(monkeypatch) -> None:
    game = Game()
    char = Character("직원")
    game.add_character(char)
    anomaly = OpenWelch()
    game.add_anomaly(anomaly)

    monkeypatch.setattr("random.randint", lambda a, b: 2)
    logs = game.run_day()
    assert any("대호수" in log for log in logs)
    assert char not in game.characters
    assert char.hunger == 40


def test_open_welch_good_outcome_rewards_money(monkeypatch) -> None:
    game = Game()
    char = Character("직원")
    game.add_character(char)
    anomaly = OpenWelch()
    game.add_anomaly(anomaly)

    monkeypatch.setattr("random.randint", lambda a, b: 9)
    logs = game.run_day()
    assert game.money >= 8
    assert char in game.characters
    assert any("성공" in log for log in logs)
    assert char.hunger == 40


def test_open_welch_interact_always_reduces_hunger(monkeypatch) -> None:
    outcomes = [
        (2, "나쁨", True),
        (5, "보통", False),
        (10, "성공", False),
    ]
    for roll, keyword, sent in outcomes:
        char = Character("직원")
        anomaly = OpenWelch()
        monkeypatch.setattr("random.randint", lambda a, b, r=roll: r)
        message = anomaly.interact(char)
        assert keyword in message
        assert char.hunger == 40
        assert anomaly.send_to_great_lake is sent


def test_buy_anomaly_preference_info() -> None:
    game = Game(money=10)
    anomaly = OpenWelch()
    msg = game.buy_preference_info(anomaly, "courage")
    assert "용기 작업을 좋아합니다" in msg
    assert game.money == 5
    assert "courage" in anomaly.known_preferences
    msg2 = game.buy_preference_info(anomaly, "temperance")
    assert "절제 작업을 보통으로 여깁니다" in msg2


def test_special_card_from_open_welch(monkeypatch) -> None:
    char = Character("직원")
    anomaly = OpenWelch()
    monkeypatch.setattr("random.randint", lambda a, b: 8)
    monkeypatch.setattr("random.random", lambda: 0.01)
    message = anomaly.interact(char)
    assert "특수 카드" in message
    assert "바다" in char.special_cards
    game = Game()
    game.add_character(char)
    use_msg = game.use_special_card(char, "바다")
    assert "대호수" in use_msg
    assert "바다" not in char.special_cards

