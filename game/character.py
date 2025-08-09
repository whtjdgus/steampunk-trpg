from dataclasses import dataclass, field


STAT_NAMES = {
    "wisdom": "지혜",
    "courage": "용기",
    "temperance": "절제",
    "justice": "정의",
}


@dataclass
class Character:
    """시설의 직원을 나타냅니다."""

    name: str
    health: int = 100
    mood: int = 50
    sanity: int = 50
    hunger: int = 50
    energy: int = 50
    bladder: int = 50
    wisdom: int = 10
    courage: int = 10
    temperance: int = 10
    justice: int = 10
    special_cards: list[str] = field(default_factory=list)

    def adjust_mood(self, amount: int) -> None:
        """캐릭터의 기분을 ``amount`` 만큼 조정합니다.

        기분은 0에서 100 사이로 제한됩니다."""
        self.mood = max(0, min(100, self.mood + amount))

    def adjust_sanity(self, amount: int) -> None:
        """캐릭터의 정신력을 조정합니다.

        정신력은 0에서 100 사이로 제한됩니다."""
        self.sanity = max(0, min(100, self.sanity + amount))

    def adjust_hunger(self, amount: int) -> None:
        """배고픔을 조정합니다. 0은 포만감, 100은 극심한 배고픔을 의미합니다."""
        self.hunger = max(0, min(100, self.hunger + amount))

    def eat(self, amount: int) -> str:
        """``amount`` 만큼 음식을 먹어 배고픔을 줄입니다."""
        self.adjust_hunger(-amount)
        return f"{self.name}가 식사를 하여 배고픔이 줄어들었습니다."

    def adjust_energy(self, amount: int) -> None:
        """피로를 조정합니다. 0은 탈진, 100은 완전한 휴식을 의미합니다."""
        self.energy = max(0, min(100, self.energy + amount))

    def sleep(self, amount: int) -> str:
        """``amount`` 만큼 잠을 자 피로를 회복합니다."""
        self.adjust_energy(amount)
        return f"{self.name}가 잠을 자서 피로가 회복되었습니다."

    def adjust_bladder(self, amount: int) -> None:
        """배설 욕구를 조정합니다. 0은 비어 있음, 100은 임박함을 의미합니다."""
        self.bladder = max(0, min(100, self.bladder + amount))

    def use_bathroom(self) -> str:
        """화장실을 이용해 배설 욕구를 해소합니다."""
        self.bladder = 0
        return f"{self.name}가 화장실을 다녀와 속이 편해졌습니다."

    def is_alive(self) -> bool:
        return self.health > 0

    def increase_stat(self, stat: str, amount: int) -> None:
        """주어진 스탯을 ``amount`` 만큼 올립니다."""
        if stat not in STAT_NAMES:
            raise ValueError("알 수 없는 스탯입니다.")
        value = getattr(self, stat)
        setattr(self, stat, max(0, min(100, value + amount)))

    def add_special_card(self, card: str) -> None:
        """캐릭터에게 특수 카드를 추가합니다."""
        if card not in self.special_cards:
            self.special_cards.append(card)

    def remove_special_card(self, card: str) -> bool:
        """특수 카드를 사용하거나 삭제합니다."""
        if card in self.special_cards:
            self.special_cards.remove(card)
            return True
        return False

