from docx import Document
from legal_api import get_law_articles

def generate_compliance_report(violation):
    doc = Document()
    doc.add_heading(f'違規處置報告 #{violation.id}', 0)
    
    # 自動匹配法律條款
    articles = get_law_articles(violation.type)
    doc.add_paragraph(f"依據 {articles[0]['code']} 第{articles[0]['section']}條")
    
    # 添加證據鏈
    doc.add_heading('證據清單', level=1)
    for proof in violation.evidences:
        doc.add_bullet_point(f"{proof['type']}: {proof['hash']}")
        
    return doc
