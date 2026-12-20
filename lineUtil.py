from streamlit import columns as stCLMN, header, text_input, button, session_state, success, error, subheader, file_uploader, sidebar, markdown
from stUtil import rndrCode

def 初始化():
  with sidebar:
    header("API 設定")
    channel_token = text_input("Channel Access Token", type="password")
    channel_secret = text_input("Channel Secret", type="password")
    user_id = text_input("目標用戶 ID")
    
    if button("初始化 API"):
      try:
        session_state.line_api = LineBotApi(channel_token)
        success("API 初始化成功！")
      except Exception as e:
        error(f"初始化失敗：{str(e)}")

# 功能分頁
左, 中, 右 = stCLMN([1, 1, 1])   #"發送訊息", "聊天記錄", "進階功能"

with 左:
    # 訊息發送區
    if session_state.get('line_api') and user_id:
        msg_type = radio("選擇訊息類型", ["文字", "圖片", "按鈕模板"])
        
        if msg_type == "文字":
            text_content = text_area("輸入訊息內容")
            if button("發送文字訊息"):
              try:
                session_state.line_api.push_message( user_id, TextSendMessage(text=text_content))
                success("訊息已發送！")
              except Exception as e:
                error(f"發送失敗：{str(e)}")
        
        elif msg_type == "圖片":
            col1, col2 = stCLMN([1, 1])
            with col1:
                original_url = text_input("原始圖片 URL")
            with col2:
                preview_url = text_input("預覽圖片 URL")
            if button("發送圖片訊息"):
                try:
                    session_state.line_api.push_message(
                        user_id,
                        ImageSendMessage(
                            original_content_url=original_url,
                            preview_image_url=preview_url
                        )
                    )
                    success("圖片已發送！")
                except Exception as e:
                    error(f"發送失敗：{str(e)}")
        
        elif msg_type == "按鈕模板":
            template_title = text_input("模板標題")
            template_text = text_input("模板文字")
            button_labels = text_input("按鈕標籤（用逗號分隔）").split(',')
            
            if button("建立模板"):
                try:
                    buttons = [MessageAction(label=label.strip(), text=label.strip()) 
                             for label in button_labels]
                    
                    template = TemplateSendMessage(
                        alt_text='按鈕模板',
                        template=ButtonsTemplate(
                            title=template_title,
                            text=template_text,
                            actions=buttons
                        )
                    )
                    session_state.line_api.push_message(user_id, template)
                    success("按鈕模板已發送！")
                except Exception as e:
                    error(f"模板發送失敗：{str(e)}")

with 中:
    # 聊天記錄顯示（需配合 Webhook 接收）
    if button("載入最近訊息"):
        # 此處需配合後端資料庫或檔案記錄
        # 以下為模擬資料範例
        sample_chat = [
            {"type": "received", "text": "你們有哪些服務？", "time": "10:00"},
            {"type": "sent", "text": "這是我們的服務清單...", "time": "10:01"}
        ]
        
        for msg in sample_chat:
            with chat_message("user" if msg["type"] == "received" else "assistant"):
                write(f"{msg['time']} - {msg['text']}")

with 右:
    # 進階功能區
    subheader("Rich Menu 管理")
    rich_menu_image = file_uploader("上傳 Rich Menu 圖片", type=["png", "jpg"])
    if button("建立 Rich Menu"):
        if rich_menu_image:
            # 建立 Rich Menu 邏輯
            warning("此功能需完整實作 LINE API 整合")

# Webhook 模擬區（需單獨運行）
with sidebar:
  rndrCode("""**Webhook 設定說明**：
  1. 需另開 terminal 執行 Flask server
  2. 使用 ngrok 建立 HTTPS 通道
  3. 設定 LINE Developers 後台的 Webhook URL""")

