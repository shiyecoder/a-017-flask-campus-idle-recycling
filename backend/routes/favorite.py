from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute
from routes.auth import login_required

favorite_bp = Blueprint('favorite', __name__)


@favorite_bp.route('/toggle', methods=['POST'])
@login_required
def toggle_favorite():
    """收藏/取消收藏"""
    data = request.get_json()
    item_id = data.get('item_id')

    if not item_id:
        return jsonify({'code': 400, 'msg': '缺少物品ID'})

    existing = query_one(
        'SELECT id FROM favorites WHERE user_id=%s AND item_id=%s',
        (g.user_id, item_id)
    )

    if existing:
        execute('DELETE FROM favorites WHERE id=%s', (existing['id'],))
        return jsonify({'code': 200, 'msg': '已取消收藏', 'data': {'is_favorited': False}})
    else:
        execute(
            'INSERT INTO favorites (user_id, item_id) VALUES (%s,%s)',
            (g.user_id, item_id)
        )
        return jsonify({'code': 200, 'msg': '收藏成功', 'data': {'is_favorited': True}})


@favorite_bp.route('/my', methods=['GET'])
@login_required
def my_favorites():
    """我的收藏列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))

    total = query_count('SELECT COUNT(*) FROM favorites WHERE user_id=%s', (g.user_id,))
    offset = (page - 1) * size
    items = query_all(
        '''SELECT f.id as fav_id, f.create_time as fav_time, i.*, c.name as category_name,
        u.username as publisher_name,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as images
        FROM favorites f
        LEFT JOIN items i ON f.item_id=i.id
        LEFT JOIN categories c ON i.category_id=c.id
        LEFT JOIN users u ON i.user_id=u.id
        WHERE f.user_id=%s
        ORDER BY f.create_time DESC LIMIT %s OFFSET %s''',
        (g.user_id, size, offset)
    )
    for item in items:
        for key in ['create_time', 'update_time', 'fav_time']:
            if item.get(key):
                item[key] = str(item[key])
        if item.get('price'):
            item['price'] = float(item['price'])
        if item.get('original_price'):
            item['original_price'] = float(item['original_price'])
        item['images'] = item['images'].split(',') if item.get('images') else []

    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@favorite_bp.route('/remove/<int:item_id>', methods=['DELETE'])
@login_required
def remove_favorite(item_id):
    """取消收藏"""
    execute('DELETE FROM favorites WHERE user_id=%s AND item_id=%s', (g.user_id, item_id))
    return jsonify({'code': 200, 'msg': '已取消收藏'})
