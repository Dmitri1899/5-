st.markdown(
    """
    <style>
    .stApp {
        background: #f7f3e9;
    }
    .main .block-container {
        max-width: 1050px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    h1, h2, h3, p, div {
        font-family: sans-serif;
    }
    .game-board {
        background: #dfbd70;
        border: 2px solid #76552e;
        border-radius: 3px;
        padding: 8px;
    }
    div[data-testid="stButton"] > button {
        min-height: 34px;
        height: 34px;
        padding: 0 !important;
        border-radius: 0 !important;
        border: 1px solid #73552f !important;
        background: #dfbd70 !important;
        color: #241b12 !important;
        font-size: 23px !important;
        line-height: 1 !important;
        box-shadow: none !important;
    }
    div[data-testid="stButton"] > button:hover {
        border: 1px solid #241b12 !important;
        background: #edcf88 !important;
    }
    div[data-testid="stButton"] > button:disabled {
        opacity: 1 !important;
        cursor: default !important;
    }
    .status-card {
        background: #fffaf0;
        border: 1px solid #dfcfad;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 8px 0 16px 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⚫ 오목 게임")
st.caption("두 사람이 한 기기에서 번갈아 두는 15×15 오목입니다.")

# -----------------------------
# 게임 상태 표시
# -----------------------------
if st.session_state.winner:
    winner_name = "흑돌 (플레이어 1)" if st.session_state.winner == "B" else "백돌 (플레이어 2)"
    elapsed = st.session_state.finished_at - st.session_state.started_at
    st.success(f"🏆 {winner_name} 승리!  |  경기 시간: {format_duration(elapsed)}")
elif st.session_state.draw:
    elapsed = st.session_state.finished_at - st.session_state.started_at
    st.info(f"무승부입니다.  |  경기 시간: {format_duration(elapsed)}")
elif st.session_state.started_at is None:
    st.info("흑돌(플레이어 1)부터 시작하세요. 첫 번째 돌을 놓으면 시간이 측정됩니다.")
else:
    if st.session_state.current_player == "B":
        st.info("현재 차례: ⚫ 흑돌 (플레이어 1)")
    else:
        st.info("현재 차례: ⚪ 백돌 (플레이어 2)")

left, right = st.columns([1, 1])
with left:
    st.metric("놓은 돌", f'{st.session_state.move_count} / {BOARD_SIZE * BOARD_SIZE}')
with right:
    if st.session_state.winner:
        st.metric("승리", "플레이어 1" if st.session_state.winner == "B" else "플레이어 2")
    elif st.session_state.draw:
        st.metric("결과", "무승부")
    else:
        st.metric("다음 차례", "흑돌" if st.session_state.current_player == "B" else "백돌")

st.markdown("### 바둑판")
st.caption("원하는 교차점을 클릭해 돌을 놓으세요. 이미 돌이 놓인 곳은 선택할 수 없습니다.")

# Streamlit 버튼으로 격자 교차점을 구성한다.
# 한 줄씩 15개 열을 만들고, 각 칸의 버튼이 해당 좌표에 돌을 놓는다.
for r in range(BOARD_SIZE):
    cols = st.columns(BOARD_SIZE, gap="small")
    for c in range(BOARD_SIZE):
        stone = st.session_state.board[r][c]
        if stone == "B":
            label = "●"
        elif stone == "W":
            label = "○"
        else:
            label = " "

        disabled = (
            stone != ""
            or st.session_state.winner is not None
            or st.session_state.draw
        )
        with cols[c]:
            if st.button(
                label,
                key=f"cell_{r}_{c}",
                disabled=disabled,
                use_container_width=True,
                help=f"{r + 1}행 {c + 1}열",
            ):
                place_stone(r, c)
                st.rerun()

st.divider()
button_col, note_col = st.columns([1, 3])
with button_col:
    if st.button("🔄 새 게임", type="primary", use_container_width=True):
        new_game()
        st.rerun()
with note_col:
    st.caption("흑돌과 백돌이 번갈아 한 수씩 둡니다. 가로·세로·대각선으로 5개 이상 연결하면 승리합니다.")

st.caption("※ 이 게임은 같은 화면을 보며 두는 로컬 2인용 게임입니다. 새로고침하면 진행 중인 게임이 초기화될 수 있습니다.")

