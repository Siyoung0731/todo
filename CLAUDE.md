# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 폴더는 무엇인가요

`vibe-coding` 연습 폴더 안에 있는 할 일(todo) 프로그램 프로젝트예요. 상위 폴더의 다른 파일들과 달리, 이 폴더는 `uv`로 만든 하나의 파이썬 프로젝트예요(`pyproject.toml`, `uv.lock`, `.venv` 사용). 터미널에서 메뉴 번호를 골라 할 일을 관리하는 프로그램이에요.

상위 폴더의 `CLAUDE.md`에 있는 코드 작성 규칙(쉬운 한국어 주석, 짧은 함수, `if __name__ == "__main__":` 아래에서 `main()` 실행)을 여기서도 똑같이 따라요.

## 기능

`main()`이 5번(종료)을 고를 때까지 메뉴를 반복해서 보여 줘요. 메뉴마다 함수가 하나씩 있어요.

| 메뉴 | 함수 | 하는 일 |
| --- | --- | --- |
| 1. 목록 보기 | `show_todos` | `rich` 표(번호 / 상태 / 할 일)로 보여 줘요. 완료한 줄은 `black on green` 배경으로 칠해요. |
| 2. 추가 | `add_todo` | 제목을 입력받아 추가해요. 빈 제목은 추가하지 않아요. |
| 3. 완료 | `complete_todo` | 번호를 골라 `done`을 `True`로 바꿔요. |
| 4. 삭제 | `delete_todo` | 번호를 골라 목록에서 지워요. |
| 5. 종료 | `main` | 반복을 끝내요. |
| 6. 검색 | `search_todo` | 검색어를 입력받아, 제목에 검색어가 들어간 할 일만 표로 보여 줘요. 번호는 전체 목록의 번호 그대로예요. |

- 표 그리기는 `print_table(표 제목, (번호, 할 일) 묶음들)`이 같이 맡아요. 목록 보기와 검색이 둘 다 이 함수를 써요.

- 번호 입력은 `ask_number`가 같이 처리해요. 숫자가 아니거나 없는 번호면 `None`을 돌려주고, 맞으면 리스트 위치(0부터)를 돌려줘요.
- 제목은 `escape()`로 감싸서 출력해요. 제목 속 `[ ]`가 `rich` 색 지정으로 오해받지 않게 하려고요.

## 파일 구조

```
todo/
├── main.py           # 프로그램 전체 (함수들 + main)
├── todos.json        # 할 일 저장 파일 (프로그램이 자동으로 만들고 고쳐요)
├── pyproject.toml    # 프로젝트 정보와 의존성 (rich)
├── uv.lock           # 설치된 패키지 버전 기록 (직접 고치지 않아요)
├── .python-version   # 파이썬 버전 (3.15)
├── README.md
└── CLAUDE.md
```

- 사용하는 외부 패키지는 `rich` 하나예요(표와 색 출력용).

## 데이터 저장 방식 (todos.json)

할 일 하나는 `{"title": 제목, "done": 완료 여부}` 딕셔너리이고, 전체 목록은 이 딕셔너리들의 리스트예요.

```json
[
  {
    "title": "저녁 밥 먹기",
    "done": false
  }
]
```

- 파일 위치는 `Path(__file__).parent / "todos.json"`이에요. 어느 폴더에서 실행해도 `main.py` 옆의 파일을 써요.
- `load_todos()`: 프로그램을 시작할 때 한 번 불러와요. 파일이 없으면 빈 리스트로 시작해요.
- `save_todos()`: 추가·완료·삭제할 때마다 바로 저장해요. `ensure_ascii=False`(한글 그대로), `indent=2`(읽기 쉽게 줄 맞춤), `encoding="utf-8"`을 써요.
- 할 일의 번호는 따로 저장하지 않아요. 화면에 보이는 번호는 리스트 순서(1부터)예요.

## 실행 방법

```powershell
uv run main.py          # .venv 안의 파이썬으로 실행
uv add <패키지이름>      # 패키지 추가 (pyproject.toml과 uv.lock이 같이 바뀜)
```

- 파이썬 버전은 3.15예요(`.python-version`, `requires-python = ">=3.15"`).
- 패키지는 `pip install` 대신 `uv add`로 추가해요. 그래야 `pyproject.toml`과 `uv.lock`에 기록돼요.
- 빌드, 린트, 테스트 설정은 아직 없어요.

## 작업 규칙

- 사용자는 코딩 초보자예요. 설명은 쉬운 한국어로 해요.
- 코드에는 한국어 주석을 달아요.
- 새 패키지를 설치하기 전에, 왜 필요한지 먼저 사용자에게 알려요.
- 파이썬 실행은 `uv run`을, 패키지 설치는 `uv add`를 사용해요(`python`, `pip install`은 쓰지 않아요).
- 사용자 입력(`input()`)을 받는 프로그램은 직접 실행하지 않아요. 대신 사용자가 터미널에서 실행할 명령만 알려 줘요.
- 커밋 메시지는 한국어로, 무엇을 했는지 한 줄로 써요.
- 기능이 완성되고 동작을 확인하면, 커밋할지 사용자에게 먼저 물어봐요. 묻지 않고 커밋하지 않아요.
