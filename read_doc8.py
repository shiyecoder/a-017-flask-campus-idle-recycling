import win32com.client
import os

# 打开文档
doc_file = '开题报告(8).docx'
abs_path = os.path.abspath(doc_file)

# 使用Word COM接口打开文档
word = win32com.client.Dispatch("Word.Application")
word.Visible = False  # 不显示Word窗口
doc = word.Documents.Open(abs_path)

# 提取所有段落文本
paragraphs_text = []
for para in doc.Paragraphs:
    text = para.Range.Text.strip()
    if text:
        paragraphs_text.append(text)

# 提取与系统功能相关的段落
function_keywords = ['功能', '模块', '需求', '管理员', '用户', '订单', '闲置', '回收', '资源', '商品', '收藏', '公告', '反馈', '校园', '发布', '交易', '评价', '分类', '搜索', '注册', '登录', '个人信息', '系统', '角色', '权限']
print("=== 与系统功能相关的段落 ===")
for i, text in enumerate(paragraphs_text):
    if any(keyword in text for keyword in function_keywords):
        if len(text) > 20:
            print(f"段落 {i+1}: {text[:800]}")

# 提取所有表格
print("\n=== 所有表格 ===")
try:
    for i in range(1, doc.Tables.Count + 1):
        table = doc.Tables(i)
        if table.Rows.Count > 0:
            print(f"\n表格 {i} ({table.Rows.Count} 行):")
            max_rows = min(30, table.Rows.Count)
            for row_idx in range(1, max_rows + 1):
                row_text = []
                try:
                    for col_idx in range(1, table.Rows(row_idx).Cells.Count + 1):
                        cell_text = table.Rows(row_idx).Cells(col_idx).Range.Text.strip()
                        row_text.append(cell_text)
                    print(row_text)
                except:
                    pass
            if table.Rows.Count > 30:
                print(f"... 还有 {table.Rows.Count - 30} 行")
except Exception as e:
    print(f"表格读取时出现错误: {e}")

# 提取完整文本并保存到txt文件
full_text = doc.Content.Text
output_file = '开题报告8.txt'

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(full_text)

print(f"\n=== 完整文档内容已保存到: {output_file} ===")
print(f"文档总长度: {len(full_text)} 字符")

# 关闭文档和Word应用
try:
    doc.Close()
    word.Quit()
except:
    pass
