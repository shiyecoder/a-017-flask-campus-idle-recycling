from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute, execute_many
from routes.auth import login_required, admin_required

item_bp = Blueprint('item', __name__)


def serialize_item(item):
    """序列化物品数据"""
    for key in ['create_time', 'update_time']:
        if item.get(key):
            item[key] = str(item[key])
    if item.get('price'):
        item['price'] = float(item['price'])
    if item.get('original_price'):
        item['original_price'] = float(item['original_price'])
    return item


@item_bp.route('/publish', methods=['POST'])
@login_required
def publish_item():
    """发布物品"""
    data = request.get_json()
    title = data.get('title', '').strip()
    category_id = data.get('category_id')
    description = data.get('description', '')
    item_condition = data.get('item_condition', '轻微使用')
    price = data.get('price')
    original_price = data.get('original_price', 0)
    trade_method = data.get('trade_method', '面交')
    location = data.get('location', '')
    images = data.get('images', [])

    if not title or not category_id or not price:
        return jsonify({'code': 400, 'msg': '请填写完整物品信息'})

    item_id = execute(
        '''INSERT INTO items (user_id, category_id, title, description, item_condition, price, original_price, trade_method, location, status)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,'pending')''',
        (g.user_id, category_id, title, description, item_condition, price, original_price, trade_method, location)
    )

    if images:
        img_data = [(item_id, img, idx) for idx, img in enumerate(images)]
        execute_many('INSERT INTO item_images (item_id, image_url, sort_order) VALUES (%s,%s,%s)', img_data)

    return jsonify({'code': 200, 'msg': '物品发布成功，等待审核', 'data': {'id': item_id}})


@item_bp.route('/update/<int:item_id>', methods=['PUT'])
@login_required
def update_item(item_id):
    """编辑物品"""
    item = query_one('SELECT * FROM items WHERE id=%s AND user_id=%s', (item_id, g.user_id))
    if not item:
        return jsonify({'code': 404, 'msg': '物品不存在或无权修改'})

    data = request.get_json()
    title = data.get('title', item['title'])
    category_id = data.get('category_id', item['category_id'])
    description = data.get('description', item['description'])
    item_condition = data.get('item_condition', item['item_condition'])
    price = data.get('price', item['price'])
    original_price = data.get('original_price', item['original_price'])
    trade_method = data.get('trade_method', item['trade_method'])
    location = data.get('location', item['location'])
    images = data.get('images')

    execute(
        '''UPDATE items SET title=%s, category_id=%s, description=%s, item_condition=%s,
        price=%s, original_price=%s, trade_method=%s, location=%s, status='pending' WHERE id=%s''',
        (title, category_id, description, item_condition, price, original_price, trade_method, location, item_id)
    )

    if images is not None:
        execute('DELETE FROM item_images WHERE item_id=%s', (item_id,))
        if images:
            img_data = [(item_id, img, idx) for idx, img in enumerate(images)]
            execute_many('INSERT INTO item_images (item_id, image_url, sort_order) VALUES (%s,%s,%s)', img_data)

    return jsonify({'code': 200, 'msg': '物品更新成功，等待重新审核'})


@item_bp.route('/delete/<int:item_id>', methods=['DELETE'])
@login_required
def delete_item(item_id):
    """删除物品"""
    item = query_one('SELECT * FROM items WHERE id=%s', (item_id,))
    if not item:
        return jsonify({'code': 404, 'msg': '物品不存在'})
    # 管理员或物品所有者可以删除
    if g.role != 'admin' and item['user_id'] != g.user_id:
        return jsonify({'code': 403, 'msg': '无权删除该物品'})

    # 先删除相关的收藏、留言、交易记录
    execute('DELETE FROM favorites WHERE item_id=%s', (item_id,))
    execute('DELETE FROM messages WHERE item_id=%s', (item_id,))
    execute('DELETE FROM trades WHERE item_id=%s', (item_id,))
    execute('DELETE FROM item_images WHERE item_id=%s', (item_id,))
    execute('DELETE FROM items WHERE id=%s', (item_id,))
    return jsonify({'code': 200, 'msg': '删除成功'})


@item_bp.route('/my', methods=['GET'])
@login_required
def my_items():
    """我的物品列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    status = request.args.get('status', '').strip()

    where = 'WHERE i.user_id=%s'
    params = [g.user_id]
    if status:
        where += ' AND i.status=%s'
        params.append(status)

    total = query_count(f'SELECT COUNT(*) FROM items i {where}', params)
    offset = (page - 1) * size
    items = query_all(
        f'''SELECT i.*, c.name as category_name,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as images
        FROM items i LEFT JOIN categories c ON i.category_id=c.id
        {where} ORDER BY i.create_time DESC LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for item in items:
        item = serialize_item(item)
        item['images'] = item['images'].split(',') if item.get('images') else []

    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@item_bp.route('/list', methods=['GET'])
def item_list():
    """物品列表（公开）"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    category_id = request.args.get('category_id', '').strip()
    keyword = request.args.get('keyword', '').strip()
    sort = request.args.get('sort', 'newest')

    where = "WHERE i.status='approved'"
    params = []
    if category_id:
        where += ' AND i.category_id=%s'
        params.append(category_id)
    if keyword:
        where += ' AND (i.title LIKE %s OR i.description LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw])

    order = 'ORDER BY i.create_time DESC'
    if sort == 'price_asc':
        order = 'ORDER BY i.price ASC'
    elif sort == 'price_desc':
        order = 'ORDER BY i.price DESC'
    elif sort == 'views':
        order = 'ORDER BY i.view_count DESC'

    total = query_count(f'SELECT COUNT(*) FROM items i {where}', params)
    offset = (page - 1) * size
    items = query_all(
        f'''SELECT i.*, c.name as category_name, u.username as publisher_name, u.avatar as publisher_avatar,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as images
        FROM items i
        LEFT JOIN categories c ON i.category_id=c.id
        LEFT JOIN users u ON i.user_id=u.id
        {where} {order} LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for item in items:
        item = serialize_item(item)
        item['images'] = item['images'].split(',') if item.get('images') else []

    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@item_bp.route('/detail/<int:item_id>', methods=['GET'])
def item_detail(item_id):
    """物品详情"""
    item = query_one(
        '''SELECT i.*, c.name as category_name,
        u.username as publisher_name, u.real_name as publisher_real_name,
        u.phone as publisher_phone, u.dormitory as publisher_dormitory, u.avatar as publisher_avatar
        FROM items i
        LEFT JOIN categories c ON i.category_id=c.id
        LEFT JOIN users u ON i.user_id=u.id
        WHERE i.id=%s''',
        (item_id,)
    )
    if not item:
        return jsonify({'code': 404, 'msg': '物品不存在'})

    # 浏览次数+1
    execute('UPDATE items SET view_count=view_count+1 WHERE id=%s', (item_id,))
    item['view_count'] = (item.get('view_count') or 0) + 1

    item = serialize_item(item)
    images = query_all('SELECT image_url FROM item_images WHERE item_id=%s ORDER BY sort_order', (item_id,))
    item['images'] = [img['image_url'] for img in images]

    # 检查当前用户是否已收藏
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    item['is_favorited'] = False
    if token:
        try:
            import jwt as pyjwt
            from config import JWT_SECRET
            payload = pyjwt.decode(token, JWT_SECRET, algorithms=['HS256'])
            user_id = payload['user_id']
            fav = query_one('SELECT id FROM favorites WHERE user_id=%s AND item_id=%s', (user_id, item_id))
            item['is_favorited'] = fav is not None
        except:
            pass

    return jsonify({'code': 200, 'data': item})


@item_bp.route('/audit/list', methods=['GET'])
@admin_required
def audit_list():
    """待审核物品列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    status = request.args.get('status', '').strip()
    keyword = request.args.get('keyword', '').strip()

    where = 'WHERE 1=1'
    params = []
    if status:
        where += ' AND i.status=%s'
        params.append(status)
    if keyword:
        where += ' AND (i.title LIKE %s OR u.username LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw])

    total = query_count(
        f'SELECT COUNT(*) FROM items i LEFT JOIN users u ON i.user_id=u.id {where}', params
    )
    offset = (page - 1) * size
    items = query_all(
        f'''SELECT i.*, c.name as category_name, u.username as publisher_name,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as images
        FROM items i
        LEFT JOIN categories c ON i.category_id=c.id
        LEFT JOIN users u ON i.user_id=u.id
        {where} ORDER BY i.create_time DESC LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for item in items:
        item = serialize_item(item)
        item['images'] = item['images'].split(',') if item.get('images') else []

    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})


@item_bp.route('/audit/<int:item_id>', methods=['PUT'])
@admin_required
def audit_item(item_id):
    """审核物品"""
    data = request.get_json()
    status = data.get('status')  # approved / rejected
    reject_reason = data.get('reject_reason', '')

    if status not in ('approved', 'rejected'):
        return jsonify({'code': 400, 'msg': '无效的审核状态'})

    execute(
        'UPDATE items SET status=%s, reject_reason=%s WHERE id=%s',
        (status, reject_reason, item_id)
    )
    return jsonify({'code': 200, 'msg': '审核完成'})


@item_bp.route('/off_shelf/<int:item_id>', methods=['PUT'])
@admin_required
def off_shelf(item_id):
    """下架物品"""
    data = request.get_json()
    reason = data.get('reason', '管理员下架')
    execute(
        "UPDATE items SET status='off_shelf', reject_reason=%s WHERE id=%s",
        (reason, item_id)
    )
    return jsonify({'code': 200, 'msg': '物品已下架'})


@item_bp.route('/all', methods=['GET'])
@admin_required
def all_items():
    """管理员获取所有物品"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '').strip()
    status = request.args.get('status', '').strip()
    category_id = request.args.get('category_id', '').strip()

    where = 'WHERE 1=1'
    params = []
    if keyword:
        where += ' AND (i.title LIKE %s OR u.username LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw])
    if status:
        where += ' AND i.status=%s'
        params.append(status)
    if category_id:
        where += ' AND i.category_id=%s'
        params.append(category_id)

    total = query_count(
        f'SELECT COUNT(*) FROM items i LEFT JOIN users u ON i.user_id=u.id {where}', params
    )
    offset = (page - 1) * size
    items = query_all(
        f'''SELECT i.*, c.name as category_name, u.username as publisher_name,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as images
        FROM items i
        LEFT JOIN categories c ON i.category_id=c.id
        LEFT JOIN users u ON i.user_id=u.id
        {where} ORDER BY i.create_time DESC LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for item in items:
        item = serialize_item(item)
        item['images'] = item['images'].split(',') if item.get('images') else []

    return jsonify({'code': 200, 'data': {'list': items, 'total': total}})
