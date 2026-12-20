# analytics_dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from streamlit import multiselect, sidebar, columns as stCLMN, radio as stRadio, text_input, tabs as stTAB, data_editor, session_state
MENU, 表單=[], ['TMPL', '客戶', '服務', '整合', '成本', '正則', '項目', '客戶/美療師', '地圖', '預約', '金流', '蘆洲', '輪播', 'oauth', '登入'] #訂單, cart購物車
for ndx, Menu in enumerate(表單): MENU.append(f'{ndx}{Menu}')
if menu==len(表單):
  pass
elif menu==MENU[3]:    #創新
  from 眼科.創新 import 創新
elif menu==MENU[2]:    #想法
  from 眼科.想法 import 想法
elif menu==MENU[1]:    #卓越
  from 眼科.卓越 import 卓越
elif menu==MENU[0]:    #示範
  from 眼科.示範 import 示範
def analytics_dashboard():
    st.subheader("📊 对话数据分析")
    
    # 数据加载
    conn = sqlite3.connect('chat_data.db')
    df = pd.read_sql('''
        SELECT 
            DATE(timestamp) as date,
            strftime('%H', timestamp) as hour,
            user_id,
            LENGTH(message) as msg_length,
            CASE WHEN INSTR(message, '?') > 0 THEN 1 ELSE 0 END as is_question
        FROM interactions
    ''', conn)
    
    # 时间范围选择
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("开始日期", value=df['date'].min())
    with col2:
        end_date = st.date_input("结束日期", value=df['date'].max())
    
    filtered_df = df[(df['date'] >= start_date) & (df['date'] <= end_date)]
    
    # 指标卡
    kpi1, kpi2, kpi3 = st.columns(3)
    with kpi1:
        st.metric("总对话量", filtered_df.shape[0])
    with kpi2:
        st.metric("活跃用户数", filtered_df['user_id'].nunique())
    with kpi3:
        st.metric("平均对话长度", f"{filtered_df['msg_length'].mean():.1f} 字")
    
    # 可视化分析
    tab1, tab2, tab3 = st.tabs(["时序分析", "用户分析", "内容分析"])
    
    with tab1:
        st.write("### 对话量趋势")
        daily_count = filtered_df.groupby('date').size().reset_index(name='counts')
        fig = px.line(daily_count, x='date', y='counts')
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.write("### 用户活跃分布")
        user_activity = filtered_df['hour'].value_counts().sort_index()
        fig = px.bar(user_activity, labels={'index': '时段', 'value': '对话量'})
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.write("### 问题类型分布")
        question_ratio = filtered_df['is_question'].value_counts(normalize=True)
        fig = px.pie(question_ratio, names=['普通消息', '问题'], values=question_ratio.values)
        st.plotly_chart(fig, use_container_width=True)
