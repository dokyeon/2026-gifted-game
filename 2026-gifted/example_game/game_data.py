from __future__ import annotations
import pygame
import time
pygame.init()
GAME_TITLE = "서점의 비밀"
BGM_1 = r"C:\Users\User\Downloads\ElevenLabs_The_Clockwork_Detective.mp3"
BGM_2 = r"C:\Users\User\Downloads\2020-10-26_-_Ghost_Stories_-_www.FesliyanStudios.com_Steve_Oxen.mp3"
BGM_3 = r"C:\Users\User\Downloads\2022-10-10_-_Right_Behind_You_-_www.FesliyanStudios.com.mp3"
BGM_4 = r"C:\Users\User\Downloads\2022-10-19_-_No_Way_Out_-_www.FesliyanStudios.com.mp3"
BGM_5 = r"C:\Users\User\Downloads\2018-02-24_-_Monster_In_The_Field_-_David_Fesliyan.mp3"
BGM_6 = r"C:\Users\User\Downloads\artmylife-powerful-dramatic-trailer-514242.mp3"
BGM = {
    "카운터": BGM_1,
    "진열대": BGM_2,
    "창고": BGM_3,
    "입구": BGM_4,
    "화장실": BGM_5,
    "숨겨진 방": BGM_6,
}
background_image = pygame.image.load(r"C:\Users\User\Pictures\background.jpg")
picture = {
    "카운터": r
}
def play_room_bgm(room_name: str):
    if room_name in BGM:
        pygame.mixer.music.stop()
        pygame.mixer.music.load(BGM[room_name])
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.5)

START_STATE = {
    "player": {"name": "피해자", "hp": 70, "max_hp": 100, "level": 1, "xp": 0},
    "location": "카운터",
    "inventory": ["금속 열쇠", "사과 파이"],
    "flags": {"시아 만나기": False, "시계 고치기": False, "rune_answered": False, "보스 열기": False},
    "affection": {"민수": 0, "지민": 0, "민기": 0},
    "battle": None,
    "journal": ["새벽 2시, 살인사건이 일어나 폐업한 서점에 들어왔다"],
    "character_history": {"민수": [], "지민": [], "민기": []},
    "turn": 0,
}

MAP = {
    "카운터": {
        "name": "카운터",
        "level": 1,
        "description": "천장에는 멈춘 시계가 걸려 있고, 바닥의 핏자국은 화장실로 이어진다.",
        "exits": {"서": "창고", "동": "진열대","남": "화장실","북": "입구"},
        "items": ["성냥갑"],
        "characters": ["민수"],
        "battle": "paper_moth",
        "puzzle": None,
    },
    "진열대": {
        "name": "진열대",
        "level": 1,
        "description": "젖은 책들이 바닥에 뒹굴고 있다.불쾌한 냄새가 난다",
        "exits": {"서": "카운터"},
        "items": ["끈끈이 장난감"],
        "characters": ["민수"],
        "battle": "paper_moth",
        "puzzle": None,
    },
    "창고": {
        "name": "창고",
        "level": 2,
        "description": "창고에서 불쾌한 냄새가 난다",
        "exits": {"서": "숨겨진 방", "동": "카운터"},
        "items": [],
        "characters": [],
         "battle": "forgotten_scribe",
        "puzzle": "시계고치기",
    },
    "입구": {
        "name": "입구",
        "level": 2,
        "description": "밖이 나무판자로 막혀있다",
        "exits": {"북": "카운터"},
        "items": ["선풍기"],
        "characters": ["지민"],
        "puzzle": None,
    },
    "화장실": {
        "name": "화장실",
        "level": 3,
        "description": "시체가 종이에 감겨있다. 매우 불쾌하다",
        "exits": {"남": "카운터"},
        "items": [],
        "characters": ["민수"],
        "battle": "forgotten_scribe",
        "puzzle": "rune_door",
    },
    "숨겨진 방": {
        "name": "숨겨진 방",
        "level": 4,
        "description": "장난감과 의자가 많이 있다.중간중간 하얀 곰팡이들이 있다",
        "exits": {"동": "창고"},
        "items": ["오리 삑삑이"],
        "characters": [],
        "puzzle": None,
        "battle": "forgotten_scribe",
    },
}

CHARACTERS = {
    "민수": {
        "name": "민수",
        "role": "살인의 트라우마으로 인해 사람을 극도로 경계하는 사람",
        "emoji": "🕯️",
        "accent": "#d8f3ff",
        "personality": "조심스럽지만 진실 앞에서는 무모할 정도로 용감하다.",
        "context": "살인마의 이름을 알고 있을지 모른다. 신뢰가 높아지면 봉인문의 힌트를 준다.",
        "dialogue": {
            "default": "제 이름은 민수예요. 이 서점은 사람에게 영원한 트라우마를 남기죠.",
            "hint": "거울문은 잃어버린 것을 묻지 않아요. 끝까지 남는 것을 묻죠. 답은 '기억'에 가까워요.",
            "bond": "당신을 보면… 잊은 줄 알았던 이름이 혀끝에서 맴돌아요. 함께라면 끝까지 갈 수 있을 것 같아요.",
        },
    },
    "지민": {
        "name": "지민",
        "role": "옆에서 가끔씩 힌트를 알려주는 사람",
        "emoji": "🌙",
        "accent": "#bda7ff",
        "personality": "농담을 섞어 긴장을 풀어 주지만 관찰력이 날카롭다.",
        "context": "전투 중 달빛 물약을 만들 수 있다. 호감도가 높으면 회복 아이템을 준다.",
        "dialogue": {
            "default": "그를 조심하세요.",
            "gift": "당신 표정이 너무 창백해요.물약 하나 가져가요.",
            "bond": "좀 있으면 나갈수 있을거예요.",
        },
    },
    "민기": {
        "name": "민기",
        "role": "가끔씩 나오는 사람",
        "emoji": "📇",
        "accent": "#e7bc68",
        "personality": "건방진 말투지만 규칙과 지도에는 누구보다 정확하다.",
        "context": "지도, 퍼즐 조건, 전투 약점을 알려 주는 지원 캐릭터.",
        "dialogue": {
            "default": "흠. 또 길 잃은 인간인가. 좋아, 이번엔 순서대로 설명해 주지.",
            "weakness": "조심해.",
            "bond": "…너 같은 인간은 항목에 없었어. 새 항목을 만들어 주지. '믿을 만한 자' 라고.",
        },
    },
}

# examine 도구가 사용하는 사물·장소·인물의 묘사. 게임 세계를 더 풍성하게 한다.
LORE = {
    "금속 열쇠": "서점과 똑같은 무늬가 새겨져 있다. 입구에 맞을 것이다.",
    "사과 파이": "사과에 절인 파이. 입에 물면 상처가 천천히 아문다.",
    "성냥갑": "축축한데도 불이 잘 붙는다. 종이로 된 적에게 특히 효과가 있을 것 같다.",
    "끈끈아 장난감": "젖은 책을 빼는 데 효과적일 것 같다.",
}

PUZZLES = {
    "문 열기": {
        "name": "젖은 도서",
        "description": "끈끈이를 이용해 젖은 도서를 모두 빼내야한다",
        "required_item": "끈끈이",
        "reward_items": ["강력한 몽둥이"],
        "flag": "도서 모두 빼기 완료",
        "journal": "젖은 도서를 빼내자, 숨겨져있던 문이 들러났다 ",
    },
    "rune_door": {
        "name": "창고",
        "description": "뭉동이가 필요합니다라고 말한다",
        "required_flag": "문 열기",
        "reward_items": ["다이아몬드"],
        "flag": "rune_answered",
        "opens_flag": "boss_open",
        "journal": "몽둥이",
    },
}

ENEMIES = {
    "paper_moth": {
        "name": "종이 나방",
        "hp": 30,
        "attack": 8,
        "xp": 13,
        "weakness": "성냥갑",
        "loot": ["찢어진 종이"],
    },
    "forgotten_scribe": {
        "name": "올리아",
        "hp": 50,
        "attack": 12,
        "xp": 20,
        "weakness": "유리 조각",
        "loot": ["해머"],
    },
}

