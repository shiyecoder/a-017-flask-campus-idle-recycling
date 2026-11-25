from flask import Blueprint, jsonify
from db import query_all, query_count
from routes.auth import admin_required

stats_bp = Blueprint('stats', __name__)


@stats_bp.route('/overview', methods=['GET'])
@admin_required
def overview():
    """平台概览数据"""
    total_users = query_count("SELECT COUNT(*) FROM users WHERE role='user'")
    total_items = query_count("SELECT COUNT(*) FROM items")
    total_trades = query_count("SELECT COUNT(*) FROM trades")
    pending_items = query_count("SELECT COUNT(*) FROM items WHERE status='pending'")
    completed_trades = query_count("SELECT COUNT(*) FROM trades WHERE status='completed'")
    today_items = query_count("SELECT COUNT(*) FROM items WHERE DATE(create_time)=CURDATE()")

    return jsonify({'code': 200, 'data': {
        'total_users': total_users,
        'total_items': total_items,
        'total_trades': total_trades,
        'pending_items': pending_items,
        'completed_trades': completed_trades,
        'today_items': today_items
    }})


@stats_bp.route('/user_trend', methods=['GET'])
@admin_required
def user_trend():
    """用户注册趋势（按月）"""
    data = query_all(
        "SELECT DATE_FORMAT(create_time, '%Y-%m') as date, COUNT(*) as count "
        "FROM users WHERE role='user' "
        "GROUP BY DATE_FORMAT(create_time, '%Y-%m') ORDER BY date"
    )
    return jsonify({'code': 200, 'data': data})


@stats_bp.route('/category_distribution', methods=['GET'])
@admin_required
def category_distribution():
    """物品分类分布"""
    data = query_all(
        '''SELECT c.name, COUNT(i.id) as count
        FROM categories c LEFT JOIN items i ON c.id=i.category_id
        GROUP BY c.id, c.name ORDER BY count DESC'''
    )
    return jsonify({'code': 200, 'data': data})


@stats_bp.route('/trade_daily', methods=['GET'])
@admin_required
def trade_daily():
    """交易完成趋势（按月）"""
    data = query_all(
        "SELECT DATE_FORMAT(update_time, '%Y-%m') as date, COUNT(*) as count "
        "FROM trades WHERE status='completed' "
        "GROUP BY DATE_FORMAT(update_time, '%Y-%m') ORDER BY date"
    )
    return jsonify({'code': 200, 'data': data})


@stats_bp.route('/item_status', methods=['GET'])
@admin_required
def item_status():
    """物品状态分布"""
    data = query_all(
        '''SELECT status, COUNT(*) as count FROM items GROUP BY status'''
    )
    status_map = {
        'pending': '待审核', 'approved': '已通过', 'rejected': '已拒绝',
        'sold': '已售出', 'off_shelf': '已下架'
    }
    for d in data:
        d['label'] = status_map.get(d['status'], d['status'])
    return jsonify({'code': 200, 'data': data})


@stats_bp.route('/item_trend', methods=['GET'])
@admin_required
def item_trend():
    """新增物品趋势（按月）"""
    data = query_all(
        "SELECT DATE_FORMAT(create_time, '%Y-%m') as date, COUNT(*) as count "
        "FROM items "
        "GROUP BY DATE_FORMAT(create_time, '%Y-%m') ORDER BY date"
    )
    return jsonify({'code': 200, 'data': data})


@stats_bp.route('/category_trade', methods=['GET'])
@admin_required
def category_trade():
    """各分类交易量排行"""
    data = query_all(
        '''SELECT c.name, COUNT(t.id) as count
        FROM categories c
        LEFT JOIN items i ON c.id=i.category_id
        LEFT JOIN trades t ON i.id=t.item_id AND t.status='completed'
        GROUP BY c.id, c.name ORDER BY count DESC'''
    )
    return jsonify({'code': 200, 'data': data})
