from flask import Blueprint, request, jsonify
from db import query_all, query_one, query_count, execute
from routes.auth import admin_required

category_bp = Blueprint('category', __name__)


@category_bp.route('/list', methods=['GET'])
def category_list():
    """获取所有分类（公开）"""
    categories = query_all('SELECT * FROM categories ORDER BY sort_order ASC')
    for c in categories:
        c['create_time'] = str(c['create_time']) if c.get('create_time') else ''
        # 统计该分类下的物品数
        count = query_count("SELECT COUNT(*) FROM items WHERE category_id=%s AND status='approved'", (c['id'],))
        c['item_count'] = count
    return jsonify({'code': 200, 'data': categories})


@category_bp.route('/all', methods=['GET'])
@admin_required
def all_categories():
    """管理员获取所有分类"""
    categories = query_all('SELECT * FROM categories ORDER BY sort_order ASC')
    for c in categories:
        c['create_time'] = str(c['create_time']) if c.get('create_time') else ''
        count = query_count('SELECT COUNT(*) FROM items WHERE category_id=%s', (c['id'],))
        c['item_count'] = count
    return jsonify({'code': 200, 'data': categories})


@category_bp.route('/add', methods=['POST'])
@admin_required
def add_category():
    """添加分类"""
    data = request.get_json()
    name = data.get('name', '').strip()
    icon = data.get('icon', '')
    sort_order = data.get('sort_order', 0)

    if not name:
        return jsonify({'code': 400, 'msg': '分类名称不能为空'})

    existing = query_one('SELECT id FROM categories WHERE name=%s', (name,))
    if existing:
        return jsonify({'code': 400, 'msg': '分类名称已存在'})

    execute(
        'INSERT INTO categories (name, icon, sort_order) VALUES (%s,%s,%s)',
        (name, icon, sort_order)
    )
    return jsonify({'code': 200, 'msg': '添加成功'})


@category_bp.route('/update/<int:cat_id>', methods=['PUT'])
@admin_required
def update_category(cat_id):
    """编辑分类"""
    data = request.get_json()
    name = data.get('name', '').strip()
    icon = data.get('icon', '')
    sort_order = data.get('sort_order', 0)
    status = data.get('status', 1)

    if not name:
        return jsonify({'code': 400, 'msg': '分类名称不能为空'})

    execute(
        'UPDATE categories SET name=%s, icon=%s, sort_order=%s, status=%s WHERE id=%s',
        (name, icon, sort_order, status, cat_id)
    )
    return jsonify({'code': 200, 'msg': '更新成功'})


@category_bp.route('/delete/<int:cat_id>', methods=['DELETE'])
@admin_required
def delete_category(cat_id):
    """删除分类"""
    count = query_count('SELECT COUNT(*) FROM items WHERE category_id=%s', (cat_id,))
    if count > 0:
        return jsonify({'code': 400, 'msg': f'该分类下还有{count}个物品，无法删除'})

    execute('DELETE FROM categories WHERE id=%s', (cat_id,))
    return jsonify({'code': 200, 'msg': '删除成功'})
