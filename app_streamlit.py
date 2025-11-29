
import streamlit as st
from aimi_core import load_params, calc_aimi

st.set_page_config(page_title="AIMI 评估工具", layout="centered")

st.title("AI 成熟度指数（AIMI）评估工具")
st.markdown("基于 7 个关键指标，计算项目成为高绩效 AI 项目的概率，并给出 0–100 的 AIMI 指数。")

params = load_params()

with st.sidebar:
    st.header("全局说明")
    st.write("参数来自 config.json，可根据需要自行调整 beta0 与各指标权重。")

st.subheader("1. 输入 7 个指标（0–1）")
col1, col2 = st.columns(2)

with col1:
    x1 = st.slider("x1 规模化程度", 0.0, 1.0, 0.5, 0.05,
                   help="0: 仅试验；0.5: 试点；0.75: 多场景规模化；1: 成为默认工作方式")
    x2 = st.slider("x2 流程重构程度", 0.0, 1.0, 0.5, 0.05,
                   help="0: 没有改流程；0.5: 局部优化；1: 根本性流程重构")
    x3 = st.slider("x3 目标结构（是否包含增长/创新）", 0.0, 1.0, 0.5, 0.05,
                   help="0: 只讲降本效率；0.5: 降本+增长 或 降本+创新；1: 降本+增长+创新")

with col2:
    x4 = st.slider("x4 领导承诺程度", 0.0, 1.0, 0.6, 0.05,
                   help="0: 无人兜底；0.3: 偶尔表态；0.6: 明确牵头和资源支持；1: 高层战略工程")
    x5 = st.slider("x5 最佳实践采用程度", 0.0, 1.0, 0.5, 0.05,
                   help="落地的人机协同、数据治理、监控机制等实践比例")
    x6 = st.slider("x6 AI 预算占比归一化", 0.0, 1.0, 0.4, 0.05,
                   help="约为 AI 投入 / 数字化投入，20% 及以上可记为 1")
    x7 = st.slider("x7 覆盖职能比例", 0.0, 1.0, 0.5, 0.05,
                   help="覆盖职能数 / 11，例如覆盖 4 个职能约为 0.36")

if st.button("计算 AIMI 指数"):
    S, P, AIMI = calc_aimi(params, x1, x2, x3, x4, x5, x6, x7)
    st.subheader("2. 结果")
    st.metric("Linear Score S", f"{S:.4f}")
    st.metric("P(High Performer)", f"{P:.2%}")
    st.metric("AIMI 指数 (0–100)", f"{AIMI:.2f}")

    st.progress(min(max(AIMI/100.0, 0.0), 1.0))

    st.subheader("3. 解读建议")
    if AIMI < 20:
        st.write("• 目前项目仍处于非常早期阶段，更像概念验证或尝试。")
    elif AIMI < 40:
        st.write("• 项目有一定基础，但距离“可规模化”和“高绩效”仍有明显差距。")
    elif AIMI < 60:
        st.write("• 已具备一定成熟度，可以作为重点培育对象，逐步完善流程和治理。")
    elif AIMI < 80:
        st.write("• 已接近高绩效项目水平，建议在更多职能推广并增强预算与流程重构。")
    else:
        st.write("• 处于高成熟度区间，可作为标杆项目对外展示或对内复用经验。")
