
import streamlit as st

st.set_page_config(
    page_title="온라인 오목 게임",
    page_icon="⚫",
    layout="wide"
)

SIZE = 15

# 게임 상태 초기화
if "board" not in st.session_state:
    st.session_state.board = [
        [0 for _ in range(SIZE)]
        for _ in range(SIZE)
    ]
    st.session_state.player = 1
    st.session_state.game_over = False
    st.session_state.winner = 0


def check_win(x, y, player):
    directions = [
        (1, 0), (0, 1),
        (1, 1), (1, -1)
    ]

    for dx, dy in directions:
        count = 1

        for direction in [1, -1]:
            nx = x + dx * direction
            ny = y + dy * direction

            while (
                0 <= nx < SIZE
                and 0 <= ny < SIZE
                and st.session_state.board[ny][nx] == player
            ):
                count += 1
                nx += dx * direction
                ny += dy * direction

        if count >= 5:
            return True

    return False


def put_stone(x, y):
    if st.session_state.game_over:
        return

    if st.session_state.board[y][x] != 0:
        return

    player = st.session_state.player
    st.session_state.board[y][x] = player

    if check_win(x, y, player):
        st.session_state.game_over = True
        st.session_state.winner = player

    elif all(
        cell != 0
        for row in st.session_state.board
        for cell in row
    ):
        st.session_state.game_over = True
        st.session_state.winner = 3

    else:
        st.session_state.player = 3 - player


def restart():
    st.session_state.board = [
        [0 for _ in range(SIZE)]
        for _ in range(SIZE)
    ]
    st.session_state.player = 1
    st.session_state.game_over = False
    st.session_state.winner = 0


# 화면
st.title("⚫ 온라인 오목 게임")
st.caption("15 × 15 오목판 | 두 사람이 번갈아 대결하세요!")

if st.session_state.game_over:
    if st.session_state.winner == 1:
        st.success("🏆 흑돌 승리!")
    elif st.session_state.winner == 2:
        st.success("🏆 백돌 승리!")
    else:
        st.info("무승부입니다!")

elif st.session_state.player == 1:
    st.subheader("⚫ 흑돌 차례")

else:
    st.subheader("⚪ 백돌 차례")


# 새 게임 버튼
st.button(
    "🔄 새 게임 시작",
    on_click=restart,
    use_container_width=True
)

st.divider()

# 오목판
for y in range(SIZE):
    cols = st.columns(SIZE, gap="small")

    for x in range(SIZE):
        value = st.session_state.board[y][x]

        if value == 1:
            label = "⚫"
        elif value == 2:
            label = "⚪"
        else:
            label = "·"

        cols[x].button(
            label,
            key=f"cell_{y}_{x}",
            on_click=put_stone,
            args=(x, y),
            disabled=(
                value != 0 or st.session_state.game_over
            ),
            use_container_width=True
        )

st.divider()
st.caption("흑돌과 백돌이 번갈아 두며, 먼저 5개 이상을 연속으로 놓으면 승리합니다.")
