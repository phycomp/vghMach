def show_credit_dashboard(merchant_id):
    # 获取实时信用分
    base_score = get_credit_score(merchant_id)
    risk_level = get_risk_prediction(merchant_id)
    
    # 可视化布局
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("当前信用分", f"{base_score:.1f}", delta="+2.3本周")
        st.altair_chart(render_spider_chart(merchant_id))
    
    with col2:
        st.subheader("风险预警")
        st.progress(risk_level, text=f"异常概率 {risk_level*100:.1f}%")
        st.table(show_top_risk_factors(merchant_id))
    
    with col3:
        st.subheader("关键指标")
        st.write(f"✅ 订单完成率: {get_completion_rate(merchant_id)}%")
        st.write(f"⚠️ 平均响应时间: {get_avg_response(merchant_id)}分钟")
        st.write(f"📜 宗教合规率: {get_compliance_rate(merchant_id)}%")
