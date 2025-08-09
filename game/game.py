from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .character import Character, STAT_NAMES
from .anomaly import Anomaly, OpenWelch
from .battle import BattleSystem, Card
from . import print_disclaimer

# Story text used for the special "Great Lake" event. When a character uses
# the '바다' special card – typically obtained from managing Open Welch – this
# narrative is shown to describe their sudden trip outside the facility and
# encounter with the fishing boat captain "바다".
GREAT_LAKE_STORY = """
처음 스토리) 뚜껑 따인 웰치스를 먹었는데 묘하게 잠이 온다....
나는 결국 잠을 이기지 못하고 환상체 앞에서 잠이 들었다.
눈을 뜨니 대호수의 바다소리와 갈매기 소리가 들린다.
우리 회사에 이런 소리는 안 날텐데...?
.....
비몽사몽하게 {name}가 깨어난다.
뭐지...?
........눈을 뜨니 이상한 관경이 보인다.
눈앞에 있는 바다....
그리고 주변에 있는 s사 로고...
부산하게 잡고 있는 고기잡이 배,
여기서 특수 스킬 바다가 없으면
....난 여기서 아무것도 할 수 없었다
아무래도 회사가 아닌듯하니 뭔가 회사로 갈 대책을 찾아보자

해금 행동: ?사 둘러보기

여기서 특수 스킬 바다가 있으면 
...갑자기 어떤 고기잡이 배의 선장이 나에게로 다가온다.
어이~형씨 여기 있을 사람은 아인것(아닌것) 같은데....
어쩌다 여기로 왔소?
#만남 바다
1선택지
용기가 40이상일때만 선택가능
그냥 어쩌다 보니 왔어요.

2선택지
지혜가 15일때만 선택가능
전 로보토미사에서 환상체라는것을 관리하다가 여기 왔어요.

3선택지
절제가 5이상일때만 선택 가능
....(침묵한다)

4선택지
정의100
그럼 니 놈은 누구냐!

5선택지
어....음....(비몽사몽한 표정으로)
#만남 바다
#만약#만남 바다 1선택지면
....뭐 갸 말 못할 사정이 있는가보구먼
세상 돌아가는 꼴을 보면 뭐...이해하오
거 일거리는 있소?
#만남 바다1

1선택지
없어요.

2선택지 (용기 45이상 선택가능)
있어요.

3선택지 (절제 20이상 선택가능)
왜요?

4선택지 (지혜 30이상 선택가능)
딱~ 보니까 일자리 없으면 우리 배에 타서 일해라 이거죠?

5선택지 (정의 20이상 + 미친상태면 선택 가능)
응~ ...내가 거지로 보여? 꺼져!

#참고로 미친상태는 환상체 작업 나쁨이 연속으로 3번 뜨거나 {name}에게 3번 뜨면 {name}에게 적용됨
패닉상태 (정신력이 다 떨어지면 발동) #정신력은 추후 추가 예정
에서 돌아올때 10분동안 미친 상태가 적용됨

#미친 상태에서는 환상체 작업 불가능
시설 교육팀을 돈으로 해금하고 교육팀 기능중 정신치료 기능을 돈으로 산 다음 돈으로 치료가능
하지만 정보팀을 개방하지 않았으면 개방할수 없음
정보팀도 돈으로 개방가능

#만약#만남 바다1 1선택지라면
허허...그거 안타갑게 되었군...
곱게 자란 양반처럼 보이는데....
혹시 괜찮다면 이 일이라도 하지 않겠소?
#만남 바다2

1선택지
네
2 선택지
아니요...
3 선택지 (용기 43이상만 선택가능)
아~ 뭐부터 하면 될깝쇼?
4 선택지 (지혜 40이상)
연봉협상

#만약 #만남 바다2 1 선택지라면
좋소! 우리와 함께 가도록 하오
얘들아~ 신참 받아라~
선원들이 우르르 나온다.
선원:어이~ 신참 어쩌다 오게 되었는지는 모르겠지만 우리 잘해보오!
참! 우리 선장님이 착하셔서 봉급도 많이 나오니까~ 돈 걱정은 하지말고~

만약 실제 시간으로 밤이라면
선원:자 타세~
해금 행동: 배타기 (밤에만 가능), 바다와 친목 다지기, 선원과 친목 다지기, ?사 둘러보기
#장면1로 이동

실제 시간으로 밤이 아니라면
선원:우리는 밤에 일하니 밤에 갑세
해금 행동: 배타기 (밤에만 가능), 바다와 친목 다지기, 선원과 친목 다지기, ?사 둘러보기

#장면1 #이 붙은 메세지는 유저에게 보이지 않게 처리해줘
선원:준비는 되었는가?
1선택지
네

2선택지
아니요

1선택지를 만약했다면
우왕~ 개발자가 아직 구연을 안 했다 1인 개발자니까 조금만 참던가 아님 개발자의 디코에 문자를 보내보자!
개발자의 메세지-힘드니까 제발 후자는 참아주세요... 진짜 재미있으면 굴려요....
아니면....하지마!!!!

2선택지를 만약했다면
선원:그려~ 자네도 마음에 준비가 필요하겠지.

1선택지
돌아간다

2선택지 (용기 50이상)
아닌데??? 준비 안 필요한데?

만약 1선택지를 했다면
?사로 돌아간다

만약 2선택지를 했다면....
선원:...그럼 타세...
#장면1로 돌아간다

#장면1로 돌아간다를 3번 연속 했으면 #장면1 대신에 새로운 이벤트가 뜬다

선원:......
선원:......미쳤군

잠금 행동: 배타기 (밤에만 가능), 바다와 친목 다지기, 선원과 친목 다지기
특성- ?사에 4가지를 얻었다!
#특성 S사에 4가지를 {name}에게 준다

#만남 바다 2선택지를 골랐다면
로보..토미? 그...요즘 뜨는 날개의 에너지 회사 아니오?
..믿을수 없군
그런 사람이 여기에 올리가 없지않는가?
#미친

1선택지
아...음....
(듣고 보니 말이 안되기는 한다.)

2선택지 (용기 45이상만 가능)
...뭐 그럴수도 있더라고요 믿기지 않으면 믿지마세요.
저도 안 믿겨요.

3선택지(지혜 40이상)
사원증이요.

4선택지(젤제 30이상)
그러네요 안녕히계세요

#만남 바다 3선택지라면
.....그거 참 그리 경계하지 않아도 괜안소 (괜찮소)
난 바다라고하오 이 배의 선장이네
그리고 지금 인력이 없어서 배의 선원을 찾고 있네
#선원

1선택지(직원 등급 5이상 가능)
박제가 되어버린 로보토미사 직원을 알고있소?

2선택지(절제 15이상 가능)
....(여전히 경계한다)

3선택지(용기 50이상)
제가 그 선원 해도되나요?

4선택지
...그래서요?

#선원의 3선택지이라면 #만남 바다2로 이동

#만남 바다 4선택지라면
특성- ?사에 4가지를 얻었다!
#특성 S사에 4가지를 {name}에게 준다
허허....난 일개 선장이오.
그나저나 자네.....아...아니오....
+4 용기 획득 기분 -10 (찜찜함)
해금 행동: ?사 둘러보기

#만남 바다 5선택지라면
#만약#만남 바다 1선택지면으로 이동
"""


@dataclass
class Game:
    """관리와 전투를 결합한 메인 게임 컨트롤러."""

    characters: List[Character] = field(default_factory=list)
    anomalies: List[Anomaly] = field(default_factory=list)
    money: int = 0
    beds: int = 0

    def add_character(self, character: Character) -> None:
        self.characters.append(character)

    def add_anomaly(self, anomaly: Anomaly) -> None:
        self.anomalies.append(anomaly)

    def run_day(self) -> List[str]:
        """시설에서의 하루를 시뮬레이션합니다."""
        logs: List[str] = []
        remaining_chars: List[Character] = []
        for char, anomaly in zip(self.characters, self.anomalies):
            logs.append(anomaly.interact(char))
            self.money += anomaly.reward
            logs.append(f"{anomaly.reward}원을 획득했습니다.")
            if getattr(anomaly, "send_to_great_lake", False):
                logs.append(f"{char.name}는 대호수로 사라졌습니다.")
            else:
                remaining_chars.append(char)
        self.characters = remaining_chars
        return logs

    def buy_preference_info(self, anomaly: Anomaly, stat: str, cost: int = 5) -> str:
        """자금을 지불해 환상체의 스탯 선호 정보를 구매합니다."""
        if stat not in STAT_NAMES:
            return "알 수 없는 스탯입니다."
        if self.money < cost:
            return "자금이 부족해 정보를 살 수 없습니다."
        if stat in anomaly.known_preferences:
            return "이미 정보를 알고 있습니다."
        self.money -= cost
        anomaly.known_preferences.add(stat)
        pref = anomaly.stat_preferences.get(stat, "neutral")
        text_map = {
            "like": "좋아합니다",
            "dislike": "싫어합니다",
            "neutral": "보통으로 여깁니다",
        }
        return f"{anomaly.name}는 {STAT_NAMES[stat]} 작업을 {text_map[pref]}"

    def feed_character(self, character: Character, amount: int, cost: int) -> str:
        """식사를 제공하고 비용을 지불합니다."""
        if self.money < cost:
            return "자금이 부족해 식사를 제공할 수 없습니다."
        self.money -= cost
        character.adjust_hunger(-amount)
        return f"{character.name}가 식사를 하여 {cost}원을 지불했습니다."

    def enhance_character(self, character: Character, stat: str, cost: int, amount: int) -> str:
        """돈을 지불해 캐릭터의 스탯을 올립니다."""
        if self.money < cost:
            return "자금이 부족해 개조할 수 없습니다."
        if stat not in STAT_NAMES:
            return "알 수 없는 스탯입니다."
        self.money -= cost
        character.increase_stat(stat, amount)
        return f"{character.name}의 {STAT_NAMES[stat]}이(가) {amount}만큼 증가했습니다."

    def hire_character(self, name: str, hire_cost: int, bed_cost: int) -> str:
        """새 직원을 고용하고 필요 시 침대를 구매합니다."""
        total_cost = hire_cost
        if self.beds <= len(self.characters):
            total_cost += bed_cost
        if self.money < total_cost:
            return "자금이 부족해 직원을 고용할 수 없습니다."
        self.money -= total_cost
        if self.beds <= len(self.characters):
            self.beds += 1
        new_char = Character(name)
        self.characters.append(new_char)
        return f"{name}를 고용했습니다."

    def use_special_card(self, character: Character, card: str) -> str:
        """캐릭터가 보유한 특수 카드를 사용합니다.

        '바다' 카드를 사용하면 대호수 이벤트가 발생합니다.
        """
        if card not in character.special_cards:
            return "특수 카드를 가지고 있지 않습니다."
        character.remove_special_card(card)
        if card == "바다":
            return GREAT_LAKE_STORY.format(name=character.name)
        return "아무 일도 일어나지 않았습니다."


def demo_gameplay() -> None:
    """시스템의 간단한 데모를 실행합니다."""
    print_disclaimer()
    game = Game()
    alice = Character("앨리스")
    bob = Character("밥")
    game.add_character(alice)
    game.add_character(bob)

    anomaly = OpenWelch()
    game.add_anomaly(anomaly)

    logs = game.run_day()
    for line in logs:
        print(line)

    deck = [Card("베기", 10, 2)]
    battle = BattleSystem(deck)
    print(battle.attack(alice, bob, deck[0]))

    game.money = 100
    print(game.feed_character(alice, 20, 5))
    print(game.hire_character("찰리", 30, 40))
    print(f"잔액: {game.money}원, 침대: {game.beds}")


if __name__ == "__main__":
    demo_gameplay()

