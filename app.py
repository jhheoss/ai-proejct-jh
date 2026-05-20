import streamlit as st


st.set_page_config(
    page_title="AI 협업 개발 실습",
    page_icon="🤝",
    layout="centered",
)


if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = []


st.title("AI 협업 개발 실습")
st.caption("첫 번째 Streamlit 앱")

st.write(
    "이 앱은 AI와 함께 작은 기능을 만들고, 수정하고, 확인하는 흐름을 연습하기 위한 "
    "간단한 실습용 웹앱입니다."
)

with st.sidebar:
    st.header("실습 정보")
    participant_name = st.text_input("이름", placeholder="홍길동")
    role = st.selectbox(
        "역할",
        ["개발자", "기획자", "디자이너", "테스터", "옵저버"],
    )
    st.divider()
    st.write("실행 명령어")
    st.code("streamlit run app.py", language="bash")


st.subheader("오늘의 실습 목표")

tasks = [
    "Streamlit 앱 실행하기",
    "화면 문구 수정하기",
    "입력 위젯 추가하기",
    "상태 변경 확인하기",
]

for task in tasks:
    checked = st.checkbox(task, key=f"task_{task}")
    if checked and task not in st.session_state.completed_tasks:
        st.session_state.completed_tasks.append(task)
    if not checked and task in st.session_state.completed_tasks:
        st.session_state.completed_tasks.remove(task)


completed_count = len(st.session_state.completed_tasks)
progress = completed_count / len(tasks)

st.progress(progress)
st.metric("완료한 실습", f"{completed_count} / {len(tasks)}")


st.subheader("AI에게 요청할 작업")

request = st.text_area(
    "요청 내용",
    placeholder="예: 체크리스트를 표 형태로 보여줘",
    height=120,
)

if st.button("요청 초안 만들기", type="primary"):
    name = participant_name.strip() or "참여자"
    st.success("아래 문장을 AI에게 전달해 보세요.")
    st.write(
        f"{name}({role})가 Streamlit 실습 앱을 개선하려고 합니다. "
        f"요청: {request.strip() or '첫 화면을 더 보기 좋게 개선해 주세요.'}"
    )


st.divider()
st.info("작은 변경을 요청하고, 결과를 실행해서 확인하는 과정을 반복해 보세요.")
