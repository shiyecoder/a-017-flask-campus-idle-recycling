import win32com.client
import os

# 打开文档
doc_file = '开题报告.doc'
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
function_keywords = ['功能', '模块', '需求', '管理员', '员工', '用户', '订单', '仓库', '出入库', '运输', '车辆', '公告', '反馈', '商品', '收藏', '地址', '能源', '设备', '电价', '约束', '决策', 'DRL', 'DQN', '强化学习']
print("=== 与系统功能相关的段落 ===")
for i, text in enumerate(paragraphs_text):
    if any(keyword in text for keyword in function_keywords):
        # 只显示包含功能描述的重要段落
        if len(text) > 50:  # 过滤太短的段落
            print(f"段落 {i+1}: {text[:500]}...")  # 限制长度避免输出过长

# 提取所有表格，查找功能相关的表格
print("\n=== 所有表格（查找功能相关） ===")
try:
    for i in range(1, doc.Tables.Count + 1):
        table = doc.Tables(i)
        # 检查表格第一行是否包含功能相关关键词
        if table.Rows.Count > 0:
            first_row = []
            try:
                for j in range(1, table.Rows(1).Cells.Count + 1):
                    cell_text = table.Rows(1).Cells(j).Range.Text.strip()
                    first_row.append(cell_text)
                first_row_text = ' '.join(first_row)
                if any(keyword in first_row_text for keyword in ['功能', '模块', '角色', '权限', '测试功能', '设备', '电价', '约束']):
                    print(f"\n表格 {i}:")
                    max_rows = min(10, table.Rows.Count)
                    for row_idx in range(1, max_rows + 1):
                        row_text = []
                        try:
                            for col_idx in range(1, table.Rows(row_idx).Cells.Count + 1):
                                cell_text = table.Rows(row_idx).Cells(col_idx).Range.Text.strip()
                                row_text.append(cell_text)
                            print(row_text)
                        except:
                            pass
                    if table.Rows.Count > 10:
                        print(f"... 还有 {table.Rows.Count - 10} 行")
            except:
                pass
except Exception as e:
    print(f"表格读取时出现错误: {e}")
    print("（已跳过表格部分，但段落内容已成功提取）")

# 提取完整文本并保存到txt文件
full_text = doc.Content.Text
output_file = doc_file.replace('.doc', '.txt')
if output_file == doc_file:
    output_file = doc_file + '.txt'

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(full_text)

print(f"\n=== 完整文档内容已保存到: {output_file} ===")
print(f"文档总长度: {len(full_text)} 字符")

# 关闭文档和Word应用
try:
    doc.Close()
    word.Quit()
except:
    pass  # 忽略关闭时的错误
