"""간단한 2D UI를 제공하는 Pygame 기반 화면.

화면에 캐릭터의 기본 욕구를 표시하고 키보드 입력으로 행동을
선택할 수 있습니다.

Controls:
  ←/→ : 캐릭터 선택
  F : 식사 제공 (5원 소모)
  S : 잠 재우기
  T : 화장실 보내기
"""

from __future__ import annotations

import argparse

try:  # pragma: no cover - pygame이 없는 환경을 위한 방어 코드
    import pygame
except Exception:  # pragma: no cover - pygame 미설치 시
    pygame = None

from .game import Game
from .character import Character
from . import print_disclaimer, DISCLAIMER


def run_text_mode() -> None:
    """pygame이 없을 때 텍스트 기반으로 간단히 실행합니다."""
    game = Game()
    game.add_character(Character("앨리스"))
    for line in game.run_day():
        print(line)
    print("텍스트 모드로 실행되었습니다.")


def run(max_frames: int = 300) -> None:
    """Pygame 창을 열어 캐릭터 상태를 시각화합니다.

    ``max_frames`` 만큼 루프를 돌며, 테스트 환경에서 빠르게 종료할 수
    있도록 프레임 수를 지정할 수 있습니다. pygame이 설치되어 있지 않으면
    텍스트 모드로 대체됩니다.
    """

    print_disclaimer()
    if pygame is None:  # pragma: no cover - pygame 미설치 시 메시지
        run_text_mode()
        return

    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("스팀펑크 RPG")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 24)

    game = Game()
    game.money = 100
    game.add_character(Character("앨리스"))
    game.add_character(Character("밥"))
    selected = 0
    info = DISCLAIMER

    frames = 0
    running = True
    while running and frames < max_frames:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if not game.characters:
                    if event.key in (
                        pygame.K_RIGHT,
                        pygame.K_LEFT,
                        pygame.K_f,
                        pygame.K_s,
                        pygame.K_t,
                    ):
                        info = "조작할 캐릭터가 없습니다."
                else:
                    if event.key == pygame.K_RIGHT:
                        selected = (selected + 1) % len(game.characters)
                    elif event.key == pygame.K_LEFT:
                        selected = (selected - 1) % len(game.characters)
                    elif event.key == pygame.K_f:
                        game.feed_character(game.characters[selected], 20, 5)
                    elif event.key == pygame.K_s:
                        game.characters[selected].sleep(20)
                    elif event.key == pygame.K_t:
                        game.characters[selected].use_bathroom()

        screen.fill((30, 30, 30))

        money = font.render(f"자금: {game.money}원", True, (255, 255, 0))
        screen.blit(money, (10, 10))

        if not game.characters:
            no_char = font.render(
                "캐릭터가 없습니다. 고용해 주세요.", True, (255, 0, 0)
            )
            screen.blit(no_char, (10, 50))
        else:
            for idx, char in enumerate(game.characters):
                x = 50 + idx * 150
                color = (0, 255, 0) if idx == selected else (255, 255, 255)
                pygame.draw.rect(screen, color, (x, 100, 100, 100), 2)
                name = font.render(char.name, True, color)
                screen.blit(name, (x, 80))
                hunger = font.render(f"배고픔: {char.hunger}", True, color)
                energy = font.render(f"피로: {char.energy}", True, color)
                bladder = font.render(f"배설: {char.bladder}", True, color)
                screen.blit(hunger, (x, 210))
                screen.blit(energy, (x, 230))
                screen.blit(bladder, (x, 250))

        if info:
            warn = font.render(info, True, (255, 0, 0))
            screen.blit(warn, (10, 560))

        pygame.display.flip()
        clock.tick(30)
        frames += 1

    pygame.quit()


if __name__ == "__main__":  # pragma: no cover - CLI 실행 시
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", type=int, default=300)
    args = parser.parse_args()
    run(max_frames=args.frames)

