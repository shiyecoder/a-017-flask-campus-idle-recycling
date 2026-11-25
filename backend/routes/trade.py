from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute
from routes.auth import login_required, admin_required

trade_bp = Blueprint('trade', __name__)


def serialize_trade(trade):
    for key in ['create_time', 'update_time']:
        if trade.get(key):
            trade[key] = str(trade[key])
    if trade.get('price'):
        trade['price'] = float(trade['price'])
    return trade


@trade_bp.route('/create', methods=['POST'])
@login_required
def create_trade():
    """发起交易申请"""
    data = request.get_json()
    item_id = data.get('item_id')
    remark = data.get('remark', '')

    item = query_one("SELECT * FROM items WHERE id=%s AND status='approved'", (item_id,))
    if not item:
        return jsonify({'code': 400, 'msg': '物品不存在或不可交易'})

    if item['user_id'] == g.user_id:
        return jsonify({'code': 400, 'msg': '不能购买自己的物品'})

    # 检查是否已有进行中的交易
    existing = query_one(
        "SELECT id FROM trades WHERE item_id=%s AND buyer_id=%s AND status IN ('pending','accepted')",
        (item_id, g.user_id)
    )
    if existing:
        return jsonify({'code': 400, 'msg': '您已经对该物品发起过交易申请'})

    execute(
        "INSERT INTO trades (item_id, buyer_id, seller_id, status, remark) VALUES (%s,%s,%s,'pending',%s)",
        (item_id, g.user_id, item['user_id'], remark)
    )
    return jsonify({'code': 200, 'msg': '交易申请已发送'})


@trade_bp.route('/my', methods=['GET'])
@login_required
def my_trades():
    """我的交易列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    trade_type = request.args.get('type', '')  # buy / sell
    status = request.args.get('status', '').strip()

    where = 'WHERE 1=1'
    params = []
    if trade_type == 'buy':
        where += ' AND t.buyer_id=%s'
        params.append(g.user_id)
    elif trade_type == 'sell':
        where += ' AND t.seller_id=%s'
        params.append(g.user_id)
    else:
        where += ' AND (t.buyer_id=%s OR t.seller_id=%s)'
        params.extend([g.user_id, g.user_id])

    if status:
        where += ' AND t.status=%s'
        params.append(status)

    total = query_count(f'SELECT COUNT(*) FROM trades t {where}', params)
    offset = (page - 1) * size
    trades = query_all(
        f'''SELECT t.*, i.title as item_title, i.price, i.status as item_status,
        (SELECT GROUP_CONCAT(image_url) FROM item_images WHERE item_id=i.id ORDER BY sort_order) as item_images,
        buyer.username as buyer_name, buyer.phone as buyer_phone,
        seller.username as seller_name, seller.phone as seller_phone
        FROM trades t
        LEFT JOIN items i ON t.item_id=i.id
        LEFT JOIN users buyer ON t.buyer_id=buyer.id
        LEFT JOIN users seller ON t.seller_id=seller.id
        {where} ORDER BY t.create_time DESC LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for trade in trades:
        trade = serialize_trade(trade)
        trade['item_images'] = trade['item_images'].split(',') if trade.get('item_images') else []

    return jsonify({'code': 200, 'data': {'list': trades, 'total': total}})


@trade_bp.route('/accept/<int:trade_id>', methods=['PUT'])
@login_required
def accept_trade(trade_id):
    """接受交易"""
    trade = query_one("SELECT * FROM trades WHERE id=%s AND seller_id=%s AND status='pending'", (trade_id, g.user_id))
    if not trade:
        return jsonify({'code': 400, 'msg': '交易不存在或不可操作'})

    execute("UPDATE trades SET status='accepted' WHERE id=%s", (trade_id,))
    return jsonify({'code': 200, 'msg': '已接受交易'})


@trade_bp.route('/complete/<int:trade_id>', methods=['PUT'])
@login_required
def complete_trade(trade_id):
    """完成交易"""
    trade = query_one(
        "SELECT * FROM trades WHERE id=%s AND (buyer_id=%s OR seller_id=%s) AND status='accepted'",
        (trade_id, g.user_id, g.user_id)
    )
    if not trade:
        return jsonify({'code': 400, 'msg': '交易不存在或不可操作'})

    execute("UPDATE trades SET status='completed' WHERE id=%s", (trade_id,))
    execute("UPDATE items SET status='sold' WHERE id=%s", (trade['item_id'],))
    return jsonify({'code': 200, 'msg': '交易已完成'})


@trade_bp.route('/cancel/<int:trade_id>', methods=['PUT'])
@login_required
def cancel_trade(trade_id):
    """取消交易"""
    trade = query_one(
        "SELECT * FROM trades WHERE id=%s AND (buyer_id=%s OR seller_id=%s) AND status IN ('pending','accepted')",
        (trade_id, g.user_id, g.user_id)
    )
    if not trade:
        return jsonify({'code': 400, 'msg': '交易不存在或不可操作'})

    execute("UPDATE trades SET status='cancelled' WHERE id=%s", (trade_id,))
    return jsonify({'code': 200, 'msg': '交易已取消'})


@trade_bp.route('/all', methods=['GET'])
@admin_required
def all_trades():
    """管理员获取所有交易"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    status = request.args.get('status', '').strip()
    keyword = request.args.get('keyword', '').strip()

    where = 'WHERE 1=1'
    params = []
    if status:
        where += ' AND t.status=%s'
        params.append(status)
    if keyword:
        where += ' AND (i.title LIKE %s OR buyer.username LIKE %s OR seller.username LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw, kw])

    total = query_count(
        f'''SELECT COUNT(*) FROM trades t
        LEFT JOIN items i ON t.item_id=i.id
        LEFT JOIN users buyer ON t.buyer_id=buyer.id
        LEFT JOIN users seller ON t.seller_id=seller.id {where}''',
        params
    )
    offset = (page - 1) * size
    trades = query_all(
        f'''SELECT t.*, i.title as item_title, i.price,
        buyer.username as buyer_name, seller.username as seller_name
        FROM trades t
        LEFT JOIN items i ON t.item_id=i.id
        LEFT JOIN users buyer ON t.buyer_id=buyer.id
        LEFT JOIN users seller ON t.seller_id=seller.id
        {where} ORDER BY t.create_time DESC LIMIT %s OFFSET %s''',
        params + [size, offset]
    )
    for trade in trades:
        trade = serialize_trade(trade)

    return jsonify({'code': 200, 'data': {'list': trades, 'total': total}})
