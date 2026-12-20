from stUtil import rndrCode
from pandas import read_csv
from streamlit import multiselect, sidebar, columns as stCLMN, radio as stRadio, text_input, tabs as stTAB, data_editor, session_state
# from dbUtil import runQuery, dbCLMN
from pandas import DataFrame, concat as pndsConcat

MENU, 表單=[], ['TMPL', '客戶', '服務', '整合', '成本', '正則', '項目', '客戶/美療師', '地圖', '預約', '金流', '蘆洲', '輪播', 'oauth', '登入'] #訂單, cart購物車
for ndx, Menu in enumerate(表單): MENU.append(f'{ndx}{Menu}')

with sidebar:
  #stImage(logoURL, width=100)
  menu=stRadio('表單', MENU, horizontal=True, index=0)
  srch=text_input('搜尋', '')
if menu==len(表單):
  pass
elif menu==MENU[13]: #'登入'
  from st_login_form import login_form
  login_form()
elif menu==MENU[1]: #'登入'
  #from st_login_form import login_form
  #login_form()
  from base64 import b64encode, b64decode
  from streamlit import markdown
  fname='nvim.zip'
  with open(fname, 'rb')as fin:
      byteStrm = b64encode(fin.read()).decode() #  # some strings <-> bytes conversions necessary here
      #fname, ext=splitext(csv)
      href = f'<a href="data:file/zip;base64,{byteStrm}" download="{fname}">{fname}</a>'
      markdown(href, unsafe_allow_html=True)
elif menu==MENU[0]: #'登入'
  TMPL='''from streamlit import multiselect, sidebar, columns as stCLMN, radio as stRadio, text_input, tabs as stTAB, data_editor, session_state
MENU, 表單=[], ['TMPL', '客戶', '服務', '整合', '成本', '正則', '項目', '客戶/美療師', '地圖', '預約', '金流', '蘆洲', '輪播', 'oauth', '登入'] #訂單, cart購物車
for ndx, Menu in enumerate(表單): MENU.append(f'{ndx}{Menu}')
if menu==len(表單):
  pass'''
  MENUS=text_input('表單', '示範 卓越 想法 創新')
  if MENUS:
    單表=MENUS.split()
    rndrCode([單表, len(單表)])
    if 單表:
      for ndx in range(len(單表)-1, -1, -1):
        TMPL+=f'''
elif menu==MENU[{ndx}]:    #{單表[ndx]}
  from 眼科.{單表[ndx]} import {單表[ndx]}'''
    rndrCode(TMPL)
#   tmpl=text_input('TMPL', ) #第一
#   if tmpl:
#     if not session_state.功能:
#       session_state.功能=[]
#     else:
#       if not session_state.功能.count(tmpl):
#         session_state.功能.append(tmpl)
#   rndrCode(['功能', session_state.功能])
#   功能=list(filter(lambda x:x, session_state.功能))
#   with sidebar:
#     menu=stRadio('功能', 功能, horizontal=True, index=0)
#     if menu:
#       功能.remove(menu)
#       session_state.功能=功能
#       rndrCode(session_state.功能)

# #   from st_login_form import login_form
# #   login_form()
