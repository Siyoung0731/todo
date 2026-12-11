# 할 일(Todo) 프로그램

터미널에서 메뉴 번호를 골라 할 일을 관리하는 파이썬 프로그램이에요.
할 일을 추가하고, 완료 표시하고, 지우고, 검색할 수 있어요.
목록은 `rich` 패키지로 보기 좋은 표로 보여 주고, 할 일은 `todos.json` 파일에 저장되어 프로그램을 껐다 켜도 그대로 남아 있어요.

## 기능

| 메뉴 | 하는 일 |
| --- | --- |
| 1. 목록 보기 | 할 일 전체를 표(번호 / 상태 / 할 일)로 보여 줘요. 완료한 할 일은 초록색 배경으로 표시돼요. |
| 2. 추가 | 제목을 입력해서 새 할 일을 추가해요. 빈 제목은 추가하지 않아요. |
| 3. 완료 | 번호를 골라 그 할 일을 완료로 바꿔요. |
| 4. 삭제 | 번호를 골라 그 할 일을 목록에서 지워요. |
| 5. 검색 | 검색어가 제목에 들어간 할 일만 골라서 표로 보여 줘요. |
| 6. 종료 | 프로그램을 끝내요. |

- 추가·완료·삭제를 할 때마다 `todos.json`에 바로 저장돼요.
- 숫자가 아니거나 없는 번호를 입력하면 안내 메시지를 보여 줘요.

## 설치 방법

이 프로그램은 [uv](https://docs.astral.sh/uv/)로 만든 프로젝트예요. 파이썬 3.15 이상이 필요해요.

1. uv를 설치해요. (이미 있다면 건너뛰어도 돼요.)

   ```powershell
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. 저장소를 내려받고 폴더로 들어가요.

   ```powershell
   git clone https://github.com/Siyoung0731/todo.git
   cd todo
   ```

3. 필요한 패키지(`rich`)를 설치해요. `uv`가 `.venv` 가상 환경을 만들고 그 안에 설치해 줘요.

   ```powershell
   uv sync
   ```

## 실행 방법

```powershell
uv run main.py
```

실행하면 아래처럼 메뉴가 나와요. 번호를 입력하고 Enter를 누르면 돼요.

```
===== 할 일 관리 =====
1. 목록 보기
2. 추가
3. 완료
4. 삭제
5. 검색
6. 종료
메뉴 번호를 고르세요:
```

## 파일 구조

```
todo/
├── main.py           # 프로그램 전체
├── todos.json        # 할 일 저장 파일 (프로그램이 자동으로 만들어요)
├── pyproject.toml    # 프로젝트 정보와 필요한 패키지
├── uv.lock           # 설치된 패키지 버전 기록
└── .python-version   # 사용하는 파이썬 버전
```
