from dataclasses import dataclass
from typing import List
from .character import Character


@dataclass
class Card:
    name: str
    attack: int
    defense: int


class BattleSystem:
    """간단한 카드 기반 전투 시스템."""

    def __init__(self, deck: List[Card]):
        self.deck = deck

    def attack(self, attacker: Character, defender: Character, card: Card) -> str:
        damage = max(0, card.attack - card.defense)
        defender.health -= damage
        if defender.health <= 0:
            return f"{attacker.name}는 {card.name}으로 {defender.name}을(를) 쓰러뜨렸습니다!"
        return f"{attacker.name}는 {defender.name}에게 {damage}의 피해를 입혔습니다."

