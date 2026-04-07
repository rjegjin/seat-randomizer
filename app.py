import streamlit as st
import random
import json
from pathlib import Path

# ─── 기본 학생 데이터 ─────────────────────────────────────────────────────────
DEFAULT_STUDENTS = [
    {"n": "강서우",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 1},
    {"n": "권민정",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 2},
    {"n": "김대현",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 3},
    {"n": "김서연",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 4},
    {"n": "김예준",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 5},
    {"n": "김율",    "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 6},
    {"n": "김이안",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 7},
    {"n": "김준서",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 8},
    {"n": "김태범",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 9},
    {"n": "노하랑",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 10},
    {"n": "문자하울","g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 11},
    {"n": "박진영",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 12},
    {"n": "박찬희",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 13},
    {"n": "변서인",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 14},
    {"n": "서윤호",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 15},
    {"n": "예서진",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 16},
    {"n": "오하준",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 17},
    {"n": "윤영민",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 18},
    {"n": "윤태희",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 19},
    {"n": "이준수",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 20},
    {"n": "이지훈",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 21},
    {"n": "이태윤",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 22},
    {"n": "이하연",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 23},
    {"n": "정건희",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 24},
    {"n": "최예준",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 25},
    {"n": "최주호",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 26},
    {"n": "한성일",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 27},
    {"n": "한소정",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 28},
    {"n": "홍수아",  "g": "여", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 29},
    {"n": "황서준",  "g": "남", "fixed_seat": None, "pref_v": "none", "pref_h": "none", "id": 30},
]

# ─── 페이지 설정 ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="좌석 배치도",
    page_icon="🪑",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── 글로벌 CSS (React 테마 이식) ─────────────────────────────────────────────
st.markdown("""
<style>
.stApp, [data-testid="stAppViewContainer"] {
    background-color: #1a2e1a !important;
}
[data-testid="stSidebar"] {
    background-color: #152515 !important;
    border-right: 2px solid #3d2b1f;
}
[data-testid="stSidebar"] * { color: #d0d0d0 !important; }
.stSelectbox > div > div,
.stSelectbox > div > div > div { background: #2d3b2d !important; color: #fff !important; }
.stNumberInput > div > div > input { background: #2d3b2d !important; color: #fff !important; border-color: #3d2b1f !important; }
div[data-testid="stMarkdownContainer"] p { color: #ccc; }

.badge-online  { background:rgba(16,185,129,.15); color:#34d399; border:1px solid rgba(16,185,129,.3); padding:1px 10px; border-radius:999px; font-size:.65rem; font-weight:700; }
.badge-offline { background:rgba(100,100,100,.12); color:#777;    border:1px solid rgba(120,120,120,.2); padding:1px 10px; border-radius:999px; font-size:.65rem; font-weight:700; }

.main-header { margin-bottom:36px; border-bottom:2px solid rgba(255,255,255,.12); padding-bottom:28px; }
.header-eyebrow { display:flex; align-items:center; gap:8px; color:rgba(250,204,21,.75); font-size:.7rem; font-weight:800; letter-spacing:.18em; text-transform:uppercase; margin-bottom:6px; }
.main-title { font-size:3.8rem; font-weight:900; letter-spacing:-.04em; color:#fff; line-height:1; }
.main-title span { color:#facc15; font-style:italic; }

.classroom-shell {
    position:relative; background:rgba(10,26,10,.4);
    border-radius:48px; border:8px solid #3d2b1f;
    padding:56px 48px 48px;
    box-shadow:0 50px 100px -20px rgba(0,0,0,.7),inset 0 0 0 1px rgba(255,255,255,.05);
}
.board-top {
    position:absolute; top:0; left:0; right:0;
    transform:translateY(-50%);
    display:flex; justify-content:space-between; align-items:center;
    padding:0 48px; pointer-events:none;
}
.side-label {
    background:#111; border:1px solid rgba(255,255,255,.08);
    color:rgba(255,255,255,.3); font-size:.7rem; font-weight:800;
    letter-spacing:.12em; text-transform:uppercase;
    padding:6px 16px; border-radius:999px;
}
.board-label {
    background:#111; border:4px solid #3d2b1f;
    color:rgba(255,255,255,.35); font-size:.8rem; font-weight:800;
    letter-spacing:.4em; text-transform:uppercase;
    padding:12px 64px; border-radius:999px;
    box-shadow:0 8px 24px rgba(0,0,0,.5);
}
.seat-grid { display:grid; gap:24px 20px; margin-top:8px; }
.seat-card {
    position:relative; border-radius:4px; padding:20px 12px 16px;
    min-height:120px; display:flex; flex-direction:column;
    align-items:center; justify-content:center;
    box-shadow:3px 6px 14px rgba(0,0,0,.55);
    transition:transform .2s,box-shadow .2s; cursor:default;
}
.seat-card:hover { transform:scale(1.1) translateY(-4px) !important; box-shadow:0 20px 40px rgba(0,0,0,.4) !important; z-index:50; }
.seat-card::before {
    content:''; position:absolute; top:-10px; left:50%;
    transform:translateX(-50%) rotate(-2deg);
    width:48px; height:22px;
    background:rgba(255,255,255,.22); backdrop-filter:blur(2px);
    border:1px solid rgba(255,255,255,.1); border-radius:2px;
}
.seat-card.male   { background:#e0f2fe; color:#1e3a5f; }
.seat-card.female { background:#fdf2f8; color:#6b1f4a; }
.seat-card.empty  { background:rgba(255,255,255,.03); border:1px dashed rgba(255,255,255,.12); box-shadow:none; }
.seat-card.empty::before { display:none; }
.seat-num  { font-size:.6rem; font-weight:800; opacity:.38; margin-bottom:10px; letter-spacing:.1em; }
.seat-name { font-size:1.35rem; font-weight:900; letter-spacing:-.03em; }
.seat-dots { display:flex; gap:4px; margin-top:8px; }
.dot { width:7px; height:7px; border-radius:50%; }
.dot-red    { background:#ef4444; }
.dot-yellow { background:#ca8a04; }
.dot-blue   { background:#3b82f6; }
.dot-green  { background:#10b981; }
.legend-bar { display:flex; gap:40px; justify-content:center; margin-top:40px; color:rgba(255,255,255,.25); font-size:.72rem; font-weight:700; }
.legend-item { display:flex; align-items:center; gap:8px; }
.legend-dot  { width:11px; height:11px; border-radius:50%; }
.footer-bar  { display:flex; justify-content:space-between; align-items:center; margin-top:32px; padding:0 8px; color:rgba(255,255,255,.3); font-size:.72rem; font-weight:700; }
.footer-score { display:flex; align-items:center; gap:8px; }
.dot-pulse { width:8px; height:8px; border-radius:50%; background:#10b981; box-shadow:0 0 0 2px rgba(16,185,129,.3); }
.footer-status { background:rgba(255,255,255,.05); border:1px solid rgba(255,255,255,.1); padding:6px 16px; border-radius:999px; font-style:italic; }
</style>
""", unsafe_allow_html=True)


# ─── 세션 상태 초기화 ─────────────────────────────────────────────────────────
if "students" not in st.session_state:
    st.session_state.students   = [dict(s) for s in DEFAULT_STUDENTS]
    st.session_state.seats      = [dict(s) for s in DEFAULT_STUDENTS]
    st.session_state.best_score = 0
    st.session_state.cols       = 6


# ─── 알고리즘 ─────────────────────────────────────────────────────────────────
def calculate_score(layout, columns):
    score = 0
    total_rows = (len(layout) + columns - 1) // columns
    for idx, s in enumerate(layout):
        if not s:
            continue
        row = idx // columns
        col = idx % columns
        if s.get("pref_v") == "front" and row <= 1:            score += 15
        if s.get("pref_v") == "back"  and row >= total_rows-2: score += 15
        if s.get("pref_h") == "center":
            if (col in (2, 3)) if columns == 6 else (col == 2): score += 10
    return score

def do_shuffle(students, cols):
    best_layout, max_score = None, -1
    for _ in range(2000):
        layout    = [None] * len(students)
        fixed     = [s for s in students if s.get("fixed_seat")]
        normal    = [s for s in students if not s.get("fixed_seat")]
        for s in fixed:
            if s["fixed_seat"] <= len(layout):
                layout[s["fixed_seat"] - 1] = s
        remaining = list(normal)
        if cols == 6:
            males   = [s for s in remaining if s["g"] == "남"]
            females = [s for s in remaining if s["g"] == "여"]
            random.shuffle(males);  random.shuffle(females)
            pairs = []
            for j in range(0, len(males),   2): pairs.append([males[j],   males[j+1]]   if j+1<len(males)   else [males[j]])
            for j in range(0, len(females), 2): pairs.append([females[j], females[j+1]] if j+1<len(females) else [females[j]])
            random.shuffle(pairs)
            pool = [s for pair in pairs for s in pair]
        else:
            random.shuffle(remaining); pool = remaining
        for j in range(len(layout)):
            if layout[j] is None and pool: layout[j] = pool.pop(0)
        score = calculate_score(layout, cols)
        if score > max_score: max_score, best_layout = score, list(layout)
    return best_layout, max_score


# ─── 교실 HTML 생성 ───────────────────────────────────────────────────────────
def build_classroom_html(seats, cols):
    rotations = ["rotate(1deg)", "rotate(-1deg)", "rotate(0deg)"]
    cards_html = ""
    for idx, s in enumerate(seats):
        rot = rotations[idx % 3]
        if not s or not s.get("n"):
            cards_html += '<div class="seat-card empty"></div>\n'; continue
        gender_cls = "male" if s["g"] == "남" else "female"
        dots = ""
        if s.get("fixed_seat"):           dots += '<div class="dot dot-red"    title="고정석"></div>'
        if s.get("pref_v") == "front":    dots += '<div class="dot dot-yellow" title="앞자리선호"></div>'
        elif s.get("pref_v") == "back":   dots += '<div class="dot dot-blue"   title="뒷자리선호"></div>'
        if s.get("pref_h") == "center":   dots += '<div class="dot dot-green"  title="중앙선호"></div>'
        dots_html = f'<div class="seat-dots">{dots}</div>' if dots else ""
        cards_html += f"""
<div class="seat-card {gender_cls}" style="transform:{rot}">
  <div class="seat-num">번 호 &nbsp;{s.get('id', idx+1)}</div>
  <div class="seat-name">{s['n']}</div>
  {dots_html}
</div>
"""
    score = st.session_state.best_score
    return f"""
<div class="classroom-shell">
  <div class="board-top">
    <span class="side-label">창문 (Window)</span>
    <span class="board-label">FRONT / BLACKBOARD</span>
    <span class="side-label">복도 (Corridor)</span>
  </div>
  <div class="seat-grid" style="grid-template-columns:repeat({cols},minmax(0,1fr));">
    {cards_html}
  </div>
  <div class="legend-bar">
    <div class="legend-item"><div class="legend-dot" style="background:rgba(147,197,253,.7)"></div> 남학생</div>
    <div class="legend-item"><div class="legend-dot" style="background:rgba(249,168,212,.7)"></div> 여학생</div>
    <div class="legend-item"><div class="legend-dot" style="background:#ef4444"></div> 고정석</div>
    <div class="legend-item"><div class="legend-dot" style="background:#ca8a04"></div> 앞선호</div>
    <div class="legend-item"><div class="legend-dot" style="background:#3b82f6"></div> 뒤선호</div>
    <div class="legend-item"><div class="legend-dot" style="background:#10b981"></div> 중앙선호</div>
  </div>
</div>
<div class="footer-bar">
  <div class="footer-score">
    <div class="dot-pulse"></div>
    최적화 점수: <strong style="color:#10b981">{score}점</strong>
  </div>
  <div class="footer-status">2,000회 반복 최적화 · 고정석 및 선호도 반영</div>
</div>
"""


# ─── 사이드바 ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ 학생 배치 설정")

    # 명단 불러오기 / 내보내기
    with st.expander("📂 명단 불러오기 / 내보내기", expanded=False):
        uploaded = st.file_uploader("JSON 파일 업로드", type="json", label_visibility="collapsed")
        if uploaded:
            try:
                data = json.load(uploaded)
                st.session_state.students = data
                st.session_state.seats    = list(data)
                st.success(f"{len(data)}명 불러옴!")
                st.rerun()
            except Exception as e:
                st.error(f"파일 오류: {e}")

        roster_json = json.dumps(st.session_state.students, ensure_ascii=False, indent=2)
        st.download_button(
            label="💾 현재 명단 다운로드 (.json)",
            data=roster_json.encode("utf-8"),
            file_name="roster.json",
            mime="application/json",
            use_container_width=True,
        )

    st.divider()

    # 학생별 설정
    updated = []
    for s in st.session_state.students:
        icon = "🔵" if s["g"] == "남" else "🔴"
        with st.expander(f"{icon} {s['n']}  (#{s['id']})", expanded=False):
            fixed = st.number_input(
                "고정 번호 (0=없음)", min_value=0, max_value=len(st.session_state.students),
                value=s.get("fixed_seat") or 0, key=f"fixed_{s['id']}"
            )
            pref_v = st.radio(
                "앞/뒤",
                ["none", "front", "back"],
                format_func=lambda x: {"none": "없음", "front": "앞", "back": "뒤"}[x],
                index=["none", "front", "back"].index(s.get("pref_v", "none")),
                horizontal=True, key=f"pv_{s['id']}"
            )
            pref_h = st.radio(
                "중앙",
                ["none", "center"],
                format_func=lambda x: {"none": "없음", "center": "중앙"}[x],
                index=["none", "center"].index(s.get("pref_h", "none")),
                horizontal=True, key=f"ph_{s['id']}"
            )
            ns = dict(s)
            ns["fixed_seat"] = fixed if fixed > 0 else None
            ns["pref_v"] = pref_v
            ns["pref_h"] = pref_h
            updated.append(ns)
    st.session_state.students = updated


# ─── 메인 ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
  <div class="header-eyebrow">🖥&nbsp; 교실 좌석 배치 시스템</div>
  <div class="main-title">좌석 <span>배치도</span></div>
</div>
""", unsafe_allow_html=True)

col_mode, col_shuffle = st.columns([2, 1])

with col_mode:
    cols = st.selectbox(
        "배열 모드",
        options=[5, 6],
        format_func=lambda x: "5열 (개인별)" if x == 5 else "6열 (남남/여여 짝꿍)",
        index=1 if st.session_state.cols == 6 else 0,
        label_visibility="collapsed",
    )
    st.session_state.cols = cols

with col_shuffle:
    if st.button("🔀  새로 섞기", use_container_width=True, type="primary"):
        with st.spinner("2,000회 최적화 중..."):
            layout, score = do_shuffle(st.session_state.students, cols)
            st.session_state.seats      = layout
            st.session_state.best_score = score
        st.rerun()

st.markdown("<div style='margin-top:8px'></div>", unsafe_allow_html=True)
st.markdown(build_classroom_html(st.session_state.seats, cols), unsafe_allow_html=True)
