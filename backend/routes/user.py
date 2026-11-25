from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute
from routes.auth import login_required, admin_required

user_bp = Blueprint('user', __name__)


@user_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """获取个人信息"""
    user = query_one(
        'SELECT id,username,real_name,phone,email,student_id,dormitory,avatar,role,status,create_time FROM users WHERE id=%s',
        (g.user_id,)
    )
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在'})
    user['create_time'] = str(user['create_time']) if user['create_time'] else ''
    return jsonify({'code': 200, 'data': user})


@user_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """修改个人信息"""
    data = request.get_json()
    real_name = data.get('real_name', '')
    phone = data.get('phone', '')
    email = data.get('email', '')
    student_id = data.get('student_id', '')
    dormitory = data.get('dormitory', '')
    avatar = data.get('avatar', '')

    execute(
        'UPDATE users SET real_name=%s, phone=%s, email=%s, student_id=%s, dormitory=%s, avatar=%s WHERE id=%s',
        (real_name, phone, email, student_id, dormitory, avatar, g.user_id)
    )
    return jsonify({'code': 200, 'msg': '个人信息更新成功'})


@user_bp.route('/list', methods=['GET'])
@admin_required
def user_list():
    """管理员获取用户列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '').strip()
    role = request.args.get('role', '').strip()

    where = 'WHERE 1=1'
    params = []
    if keyword:
        where += ' AND (username LIKE %s OR real_name LIKE %s OR phone LIKE %s OR student_id LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw, kw, kw])
    if role:
        where += ' AND role=%s'
        params.append(role)

    total = query_count(f'SELECT COUNT(*) FROM users {where}', params)
    offset = (page - 1) * size
    users = query_all(
        f'SELECT id,username,real_name,phone,email,student_id,dormitory,avatar,role,status,create_time FROM users {where} ORDER BY create_time DESC LIMIT %s OFFSET %s',
        params + [size, offset]
    )
    for u in users:
        u['create_time'] = str(u['create_time']) if u['create_time'] else ''
    return jsonify({'code': 200, 'data': {'list': users, 'total': total}})


@user_bp.route('/status', methods=['PUT'])
@admin_required
def change_status():
    """管理员启用/禁用用户"""
    data = request.get_json()
    user_id = data.get('user_id')
    status = data.get('status')

    if user_id == g.user_id:
        return jsonify({'code': 400, 'msg': '不能修改自己的状态'})

    execute('UPDATE users SET status=%s WHERE id=%s', (status, user_id))
    return jsonify({'code': 200, 'msg': '操作成功'})


@user_bp.route('/detail/<int:user_id>', methods=['GET'])
@admin_required
def user_detail(user_id):
    """管理员查看用户详情"""
    user = query_one(
        'SELECT id,username,real_name,phone,email,student_id,dormitory,avatar,role,status,create_time FROM users WHERE id=%s',
        (user_id,)
    )
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在'})
    user['create_time'] = str(user['create_time']) if user['create_time'] else ''

    item_count = query_count('SELECT COUNT(*) FROM items WHERE user_id=%s', (user_id,))
    trade_count = query_count('SELECT COUNT(*) FROM trades WHERE buyer_id=%s OR seller_id=%s', (user_id, user_id))
    user['item_count'] = item_count
    user['trade_count'] = trade_count
    return jsonify({'code': 200, 'data': user})
