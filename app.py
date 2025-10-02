import streamlit as st
import random

# 유클리드 호제법 계산 로직 및 과정 기록 함수
def gcd_with_detailed_steps(a, b):
    steps = []
    
    # 두 수 중 큰 수를 A, 작은 수를 B로 설정
    A, B = max(a, b), min(a, b)
    steps.append(f"**[시작]** A={A}, B={B}")
    
    step_num = 1
    
    while B:
        # A를 B로 나눈 몫과 나머지
        quotient = A // B
        remainder = A % B
        
        # 나눗셈 과정 기록
        step_description = f"""
        **단계 {step_num}:**
        - 나눗셈: ${A} = {B} \\times {quotient} + {remainder}$ 
        - 설명: **{A}**를 **{B}**로 나누면 몫은 **{quotient}**, 나머지는 **{remainder}**입니다.
        - 다음 단계에서는 **{B}**와 **{remainder}**의 최대공약수(GCD)를 찾습니다.
        """
        steps.append(step_description)
        
        # A와 B 업데이트 (나누는 수 B가 새로운 A가 되고, 나머지 R이 새로운 B가 됩니다)
        A, B = B, remainder
        step_num += 1

    # B가 0이 되었을 때, 현재 A가 최대공약수입니다.
    steps.append(f"**[최종]** 나머지가 0이 되었습니다. 마지막 나누는 수였던 **{A}**가 최대공약수(GCD)입니다.")
    return A, steps

# 세션 상태 초기화 (랜덤 문제 저장을 위해 필요)
if 'num1' not in st.session_state:
    st.session_state.num1 = random.randint(10, 100)
    st.session_state.num2 = random.randint(10, 100)

# Streamlit 앱 시작
st.title("➗ 유클리드 호제법 시각화 학습 앱")
st.markdown("버튼을 눌러 새로운 문제를 생성하고, 최대공약수(GCD)를 구하는 **나눗셈의 반복 과정**을 단계별로 살펴봅시다.")
st.write("---")


# ----------------------------------------------------
# 3. UI 구성
# ----------------------------------------------------

# 새로운 문제 생성 버튼
if st.button("🔄 새로운 문제 생성하기"):
    # 10에서 100 사이의 무작위 두 정수 생성
    st.session_state.num1 = random.randint(10, 100)
    st.session_state.num2 = random.randint(10, 100)

# 문제 제시
st.subheader("💡 현재 문제")
st.markdown(f"**두 수:** {st.session_state.num1}과 {st.session_state.num2}의 최대공약수(GCD)는?")
st.write("")

# GCD 계산 및 과정 가져오기
final_gcd, process_steps = gcd_with_detailed_steps(st.session_state.num1, st.session_state.num2)

st.subheader("📝 단계별 나눗셈 과정")

# 과정 시각화 (Expander를 사용해 깔끔하게 정리)
for step in process_steps:
    if step.startswith("**[시작]**"):
        st.info(step)
    elif step.startswith("**[최종]**"):
        st.success(step)
    else:
        # 자세한 나눗셈 단계를 Expander 안에 넣어 필요할 때만 보도록 합니다.
        # Markdown을 사용해 수식($$)과 서식을 적용합니다.
        st.markdown(step)

st.write("---")
st.success(f"**✅ 최종 정답:** {st.session_state.num1}과 {st.session_state.num2}의 최대공약수는 **{final_gcd}**입니다.")
st.markdown("---")
st.caption("유클리드 호제법은 '나누는 수와 나머지'의 GCD가 원래 두 수의 GCD와 같다는 성질을 이용해 나눗셈을 반복하는 방법입니다.")
