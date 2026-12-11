# 할 일 관리 프로그램
# 할 일 하나는 {"title": 제목, "done": 완료 여부} 모양의 딕셔너리로 저장해요.
# 할 일 목록은 todos.json 파일에 저장해서, 프로그램을 껐다 켜도 남아 있어요.

import json  # 파이썬 데이터를 JSON 글자로 바꾸거나 되돌리는 도구예요.
from pathlib import Path  # 파일 경로를 다루는 도구예요.

from rich.console import Console  # 글자에 색을 입혀 화면에 출력하는 도구예요.
from rich.markup import escape  # 글자 속 [ ]가 색 지정으로 오해받지 않게 해 줘요.
from rich.table import Table  # 표를 만드는 도구예요.

# 화면 출력을 담당하는 console을 하나 만들어 두고 같이 써요.
console = Console()

# 저장 파일은 main.py와 같은 폴더에 만들어요.
# 이렇게 하면 어느 폴더에서 실행해도 같은 파일을 써요.
TODO_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """todos.json에서 할 일 목록을 불러와요.
    파일이 없으면 빈 목록을 돌려줘요."""
    if not TODO_FILE.exists():
        return []

    with open(TODO_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_todos(todos):
    """할 일 목록을 todos.json에 저장해요."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False: 한글을 그대로 저장해요.
        # indent=2: 사람이 읽기 쉽게 줄을 맞춰요.
        json.dump(todos, file, ensure_ascii=False, indent=2)


def show_menu():
    """메뉴를 화면에 보여 줘요."""
    print()
    print("===== 할 일 관리 =====")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 검색")
    print("6. 종료")


def print_table(table_title, numbered_todos):
    """(번호, 할 일) 묶음들을 번호, 상태, 할 일 세 칸짜리 표로 보여 줘요.
    목록 보기와 검색이 이 함수를 같이 써요."""
    # 표를 만들고, 맨 위에 들어갈 칸 이름(열)을 정해요.
    table = Table(title=table_title)
    table.add_column("번호", justify="right")  # 번호는 오른쪽 정렬해요.
    table.add_column("상태", justify="center")  # 상태는 가운데 정렬해요.
    table.add_column("할 일")

    # numbered_todos에는 (번호, 할 일) 묶음이 들어 있어요.
    for number, todo in numbered_todos:
        # 완료했으면 줄 전체 배경을 초록색으로 칠해요.
        # "black on green"은 "초록 배경 위에 검은 글자"라는 뜻이에요.
        # 글자까지 초록색이면 배경에 묻혀서 안 보이니까 글자는 검은색으로 해요.
        # 아직 안 한 할 일은 style을 빈 글자("")로 둬서 원래 모양 그대로 보여 줘요.
        if todo["done"]:
            status = "완료"
            row_style = "black on green"
        else:
            status = "진행 중"
            row_style = ""
        # 표에 한 줄을 추가해요. 칸에는 글자만 넣을 수 있어서 번호는 str()로 바꿔요.
        # 제목에 [ ]가 들어 있어도 그대로 보이도록 escape()로 감싸요.
        # style=row_style을 넣으면 그 줄 전체에 색이 칠해져요.
        table.add_row(str(number), status, escape(todo["title"]), style=row_style)

    console.print(table)


def show_todos(todos):
    """할 일 목록 전체를 표로 보여 줘요."""
    if len(todos) == 0:
        print("할 일이 없어요.")
        return

    # enumerate(..., start=1)을 쓰면 번호가 1부터 시작해요.
    print_table("할 일 목록", enumerate(todos, start=1))


def search_todo(todos):
    """검색어를 입력받아, 제목에 검색어가 들어간 할 일만 보여 줘요."""
    keyword = input("검색어: ").strip()
    if keyword == "":
        print("검색어가 비어 있어요.")
        return

    # 검색어가 들어간 할 일만 골라 담아요.
    # 번호는 전체 목록에서의 번호를 그대로 써요.
    # 그래야 검색한 번호로 바로 완료(3번)나 삭제(4번)를 할 수 있어요.
    found = []
    for number, todo in enumerate(todos, start=1):
        # lower()로 둘 다 소문자로 바꿔서, 영어 대소문자를 구분하지 않고 찾아요.
        if keyword.lower() in todo["title"].lower():
            found.append((number, todo))

    if len(found) == 0:
        print(f"'{keyword}'이(가) 들어간 할 일이 없어요.")
        return

    print_table(f"'{escape(keyword)}' 검색 결과", found)


def add_todo(todos):
    """새 할 일을 입력받아 목록에 추가해요."""
    title = input("할 일 제목: ").strip()  # strip()은 앞뒤 공백을 지워요.
    if title == "":
        print("제목이 비어 있어요. 추가하지 않았어요.")
        return

    todos.append({"title": title, "done": False})
    save_todos(todos)  # 바뀐 목록을 바로 저장해요.
    print(f"'{title}'을(를) 추가했어요.")


def ask_number(todos):
    """목록을 보여 주고 번호를 입력받아요.
    올바른 번호면 리스트 위치(0부터 시작)를 돌려주고,
    잘못된 입력이면 None을 돌려줘요."""
    if len(todos) == 0:
        print("할 일이 없어요.")
        return None

    show_todos(todos)
    answer = input("번호를 입력하세요: ").strip()

    # 숫자가 아닌 글자를 넣었는지 확인해요.
    if not answer.isdigit():
        print("숫자로 입력해 주세요.")
        return None

    number = int(answer)
    if number < 1 or number > len(todos):
        print("없는 번호예요.")
        return None

    # 사용자는 1부터 세지만, 리스트는 0부터 세요.
    return number - 1


def complete_todo(todos):
    """고른 할 일을 완료로 표시해요."""
    index = ask_number(todos)
    if index is None:
        return

    todos[index]["done"] = True
    save_todos(todos)  # 바뀐 목록을 바로 저장해요.
    print(f"'{todos[index]['title']}'을(를) 완료했어요.")


def delete_todo(todos):
    """고른 할 일을 목록에서 지워요."""
    index = ask_number(todos)
    if index is None:
        return

    removed = todos.pop(index)  # pop은 꺼낸 항목을 돌려줘요.
    save_todos(todos)  # 바뀐 목록을 바로 저장해요.
    print(f"'{removed['title']}'을(를) 삭제했어요.")


def main():
    """5번(종료)을 고를 때까지 메뉴를 반복해서 보여 줘요."""
    todos = load_todos()  # 시작할 때 파일에서 할 일을 불러와요.

    while True:
        show_menu()
        choice = input("메뉴 번호를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            search_todo(todos)
        elif choice == "6":
            print("프로그램을 종료할게요. 안녕히 가세요!")
            break
        else:
            print("1~6 중에서 골라 주세요.")


if __name__ == "__main__":
    main()
