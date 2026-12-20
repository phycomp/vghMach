from stUtil import rndrCode
from pandas import read_csv
from streamlit import multiselect, sidebar, columns as stCLMN, radio as stRadio, text_input, tabs as stTAB, data_editor, session_state, button
# from dbUtil import runQuery, dbCLMN
from pandas import DataFrame, concat as pndsConcat

def service_marketplace():
    title("宗教服务交易市集")
    
    # 服务筛选侧边栏
    with sidebar:
        header("筛选条件")
        service_type = selectbox("服务类型", ["清洁", "运送", "修缮"])
        payment_type = radio("支付方式", ["FTC虚拟币", "法币", "混合支付"])
        max_price = slider("最高预算", 0, 1000, 500)
    
    # 动态服务列表
    services = load_services(service_type, max_price)
    
    # 服务卡片展示
    左, 中, 右 = columns([1, 1, 1])
    for idx, service in enumerate(services):
      with 左:
        image(service['cover_img'])
        write(f"**{service['title']}**")
        caption(f"服务者：{service['provider']['name']} ★ {service['rating']}")
        write(f"价格：`{service['price']} FTC`" if service['use_ftc'] 
              else f"价格：`¥{service['price']}`")
        
        if button("立即预约", key=service['id']):
          立即預約(service)
      with 中:
            image(service['cover_img'])
            write(f"**{service['title']}**")
            caption(f"服务者：{service['provider']['name']} ★ {service['rating']}")
            write(f"价格：`{service['price']} FTC`" if service['use_ftc'] 
                    else f"价格：`¥{service['price']}`")
            
            if button("立即预约", key=service['id']):
                立即預約(service)
      with 右:
        image(service['cover_img'])
        write(f"**{service['title']}**")
        caption(f"服务者：{service['provider']['name']} ★ {service['rating']}")
        write(f"价格：`{service['price']} FTC`" if service['use_ftc'] 
                else f"价格：`¥{service['price']}`")
        
        if button("立即预约", key=service['id']):
          立即預約(service)
