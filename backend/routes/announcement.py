from flask import Blueprint, request, jsonify, g
from db import query_all, query_count, execute
from routes.auth import login_required, admin_required

announcement_bp = Blueprint('announcement', __name__)


@announcement_bp.route('/public', methods=['GET'])
def public_list():
    """公开的公告列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))

    total = query_count('SELECT COUNT(*) FROM announcements WHERE status=1')
    offset = (page - 1) * size
    items = query_all(
        '''SELECT a.*, u.username as admin_name
        FROM announcements a LEFT JOIN users u ON a.admin_id=u.id
        WHERE a.status=1 ORDER BY a.create_time DESC LIMIT %s OFFSET %s''',
        (size, offset)
    )
    for item in items:
        for k in ['create_time', 'update_time']:
            if item.get(k):
                item[k] = str(item[k])
    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@announcement_bp.route('/list', methods=['GET'])
@admin_required
def admin_list():
    """管理员公告列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))

    total = query_count('SELECT COUNT(*) FROM announcements')
    offset = (page - 1) * size
    items = query_all(
        '''SELECT a.*, u.username as admin_name
        FROM announcements a LEFT JOIN users u ON a.admin_id=u.id
        ORDER BY a.create_time DESC LIMIT %s OFFSET %s''',
        (size, offset)
    )
    for item in items:
        for k in ['create_time', 'update_time']:
            if item.get(k):
                item[k] = str(item[k])
    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@announcement_bp.route('/add', methods=['POST'])
@admin_required
def add_announcement():
    """发布公告"""
    data = request.get_json()
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    status = data.get('status', 1)

    if not title or not content:
        return jsonify({'code': 400, 'msg': '标题和内容不能为空'})

    execute(
        'INSERT INTO announcements (admin_id, title, content, status) VALUES (%s,%s,%s,%s)',
        (g.user_id, title, content, status)
    )
    return jsonify({'code': 200, 'msg': '发布成功'})


@announcement_bp.route('/update/<int:ann_id>', methods=['PUT'])
@admin_required
def update_announcement(ann_id):
    """编辑公告"""
    data = request.get_json()
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    status = data.get('status', 1)

    if not title or not content:
        return jsonify({'code': 400, 'msg': '标题和内容不能为空'})

    execute(
        'UPDATE announcements SET title=%s, content=%s, status=%s WHERE id=%s',
        (title, content, status, ann_id)
    )
    return jsonify({'code': 200, 'msg': '更新成功'})


@announcement_bp.route('/delete/<int:ann_id>', methods=['DELETE'])
@admin_required
def delete_announcement(ann_id):
    """删除公告"""
    execute('DELETE FROM announcements WHERE id=%s', (ann_id,))
    return jsonify({'code': 200, 'msg': '删除成功'})
