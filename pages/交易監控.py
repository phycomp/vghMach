def show_service_analytics():
    st.title("服务交易监控中心")
    
    # 实时交易地图
    with st.container():
        df = get_realtime_services()
        st.map(df[['lat', 'lon']], 
              zoom=12,
              use_container_width=True)
    
    # 服务类型分布
    col1, col2 = st.columns(2)
    with col1:
        chart_data = prepare_service_type_data()
        st.altair_chart(alt.Chart(chart_data).mark_arc().encode(
            theta='count:Q',
            color='service_type:N'
        ))
    
    # 工程风险预警
    with col2:
        high_risk = get_high_risk_projects()
        st.data_editor(
            high_risk,
            column_config={
                "risk_score": st.column_config.ProgressColumn(
                    label="风险指数",
                    format="%.0f",
                    min_value=0,
                    max_value=100
                )
            },
            hide_index=True
        )
