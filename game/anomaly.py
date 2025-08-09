from dataclasses import dataclass, field
import random
from .character import Character, STAT_NAMES


@dataclass
class Anomaly:
    """캐릭터에 영향을 주는 환상체."""

    name: str
    risk_level: int  # 1-5
    effect: str
    reward: int = 10
    required_stat: str = "wisdom"
    difficulty: int = 10
    stat_preferences: dict[str, str] = field(default_factory=dict)
    known_preferences: set[str] = field(default_factory=set)

    def interact(self, character: Character) -> str:
        """캐릭터에게 이 환상체의 효과를 적용하고 스탯을 향상시킵니다."""
        stat_value = getattr(character, self.required_stat)
        if stat_value >= self.difficulty:
            character.adjust_mood(10)
            character.increase_stat(self.required_stat, 1)
            stat_name = STAT_NAMES[self.required_stat]
            return f"{character.name}는 {self.name}을(를) 관리해 {stat_name}이(가) 향상되었습니다."
        character.adjust_sanity(-20)
        return f"{character.name}는 {self.name} 관리에 실패해 정신력을 잃습니다!"


@dataclass
class OpenWelch(Anomaly):
    """뚜껑 따인 웰치어스.

    작업 시 강제로 웰치어스를 마셔 배고픔이 조금 줄어들며, 용기와 지혜를
    선호합니다. 관리 결과에 따라 보상이나 패널티가 달라집니다."""

    send_to_great_lake: bool = False

    def __init__(self) -> None:  # type: ignore[override]
        super().__init__("뚜껑 따인 웰치어스", 1, "달콤한 음료")
        self.stat_preferences = {
            "courage": "like",
            "wisdom": "like",
            "temperance": "neutral",
            "justice": "neutral",
        }

    def interact(self, character: Character) -> str:  # type: ignore[override]
        character.adjust_hunger(-10)
        drink_msg = " 웰치어스를 마셔 배고픔이 조금 줄었습니다."
        bonus = (character.courage + character.wisdom) // 20
        reward = min(10, random.randint(0, 10) + bonus)
        self.reward = reward
        self.send_to_great_lake = reward <= 4
        if self.send_to_great_lake:
            message = (
                f"{character.name}는 {self.name} 관리에 실패해 대호수로 이동합니다! 나쁨" + drink_msg
            )
        elif reward <= 7:
            message = f"{character.name}는 {self.name} 관리가 보통이었습니다." + drink_msg
        else:
            character.increase_stat("courage", 1)
            character.increase_stat("wisdom", 1)
            message = f"{character.name}는 {self.name} 관리에 성공했습니다! 좋음" + drink_msg

        if random.random() < 0.05:
            character.add_special_card("바다")
            message += " 특수 카드 '바다'를 얻었습니다."
        return message

