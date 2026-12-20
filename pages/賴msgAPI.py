import requests
import os
import json
from linebot import LineBotApi
from linebot.models import TextSendMessage, ImageSendMessage, TemplateSendMessage, ButtonsTemplate, MessageAction

from streamlit import title, set_page_config as pageConfig,multiselect, sidebar, columns as stCLMN, radio as stRadio, text_input, tabs as stTAB, data_editor, session_state
MENU, 表單=[], ['TMPL', '客戶', '服務', '整合', '成本', '正則', '項目', '客戶/美療師', '地圖', '預約', '金流', '蘆洲', '輪播', 'oauth', '登入'] #訂單, cart購物車
for ndx, Menu in enumerate(表單): MENU.append(f'{ndx}{Menu}')
with sidebar:
  menu=stRadio('表單', MENU, horizontal=True, index=0)
  srch=text_input('搜尋', '')

if menu==len(表單):
  pass
elif menu==MENU[3]:    #創新
  from 眼科.創新 import 創新
elif menu==MENU[2]:    #想法
  from 眼科.想法 import 想法
elif menu==MENU[1]:    #卓越
  from 眼科.卓越 import 卓越
elif menu==MENU[0]:    #示範
  #from 眼科.示範 import 示範
  from lineUtil import 初始化
  初始化()
  #pageConfig(page_title="LINE Chat Manager", layout="wide")
  title("📲 LINE Messaging API 管理面板")
  if 'line_api' not in session_state:
    session_state.line_api = None
