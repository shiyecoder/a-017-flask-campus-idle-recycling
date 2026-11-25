from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute
from routes.auth import login_required

message_bp = Blueprint('message', __name__)


@message_bp.route('/send', methods=['POST'])
@login_required
def send_message():
    """发送留言"""
    data = request.get_json()
    item_id = data.get('item_id')
    to_user_id = data.get('to_user_id')
    content = data.get('content', '').strip()

    if not content:
        return jsonify({'code': 400, 'msg': '留言内容不能为空'})
    if not to_user_id:
        return jsonify({'code': 400, 'msg': '缺少接收者'})

    execute(
        'INSERT INTO messages (item_id, from_user_id, to_user_id, content) VALUES (%s,%s,%s,%s)',
        (item_id, g.user_id, to_user_id, content)
    )
    return jsonify({'code': 200, 'msg': '留言发送成功'})


@message_bp.route('/my', methods=['GET'])
@login_required
def my_messages():
    """我的消息列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    msg_type = request.args.get('type', 'received')  # received / sent

    if msg_type == 'sent':
        where = 'WHERE m.from_user_id=%s'
    else:
        where = 'WHERE m.to_user_id=%s'

    total = query_count(f'SELECT COUNT(*) FROM messages m {where}', (g.user_id,))
    offset = (page - 1) * size
    messages = query_all(
        f'''SELECT m.*,
        sender.username as from_username, sender.avatar as from_avatar,
        receiver.username as to_username,
        i.title as item_title
        FROM messages m
        LEFT JOIN users sender ON m.from_user_id=sender.id
        LEFT JOIN users receiver ON m.to_user_id=receiver.id
        LEFT JOIN items i ON m.item_id=i.id
        {where} ORDER BY m.create_time DESC LIMIT %s OFFSET %s''',
        (g.user_id, size, offset)
    )
    for msg in messages:
        msg['create_time'] = str(msg['create_time']) if msg.get('create_time') else ''

    return jsonify({'code': 200, 'data': {'list': messages, 'total': total}})


@message_bp.route('/read/<int:msg_id>', methods=['PUT'])
@login_required
def read_message(msg_id):
    """标记消息已读"""
    execute('UPDATE messages SET is_read=1 WHERE id=%s AND to_user_id=%s', (msg_id, g.user_id))
    return jsonify({'code': 200, 'msg': '已读'})


@message_bp.route('/read_all', methods=['PUT'])
@login_required
def read_all():
    """全部标记已读"""
    execute('UPDATE messages SET is_read=1 WHERE to_user_id=%s', (g.user_id,))
    return jsonify({'code': 200, 'msg': '全部已读'})


@message_bp.route('/unread_count', methods=['GET'])
@login_required
def unread_count():
    """未读消息数"""
    count = query_count(
        'SELECT COUNT(*) FROM messages WHERE to_user_id=%s AND is_read=0',
        (g.user_id,)
    )
    return jsonify({'code': 200, 'data': count})


@message_bp.route('/item/<int:item_id>', methods=['GET'])
@login_required
def item_messages(item_id):
    """获取物品相关的留言"""
    messages = query_all(
        '''SELECT m.*,
        sender.username as from_username, sender.avatar as from_avatar
        FROM messages m
        LEFT JOIN users sender ON m.from_user_id=sender.id
        WHERE m.item_id=%s
        ORDER BY m.create_time ASC''',
        (item_id,)
    )
    for msg in messages:
        msg['create_time'] = str(msg['create_time']) if msg.get('create_time') else ''
    return jsonify({'code': 200, 'data': messages})
