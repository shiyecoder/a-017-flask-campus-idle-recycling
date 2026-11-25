import hashlib
import jwt
import datetime
from functools import wraps
from flask import Blueprint, request, jsonify, g
from db import query_one, execute
from config import JWT_SECRET, JWT_EXPIRE_HOURS

auth_bp = Blueprint('auth', __name__)


def md5_hash(text):
    """MD5加密"""
    return hashlib.md5(text.encode('utf-8')).hexdigest()


def generate_token(user_id, role):
    """生成JWT token"""
    payload = {
        'user_id': user_id,
        'role': role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=JWT_EXPIRE_HOURS)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm='HS256')


def login_required(f):
    """登录验证装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'code': 401, 'msg': '请先登录'}), 401
        try:
            payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
            g.user_id = payload['user_id']
            g.role = payload['role']
        except jwt.ExpiredSignatureError:
            return jsonify({'code': 401, 'msg': '登录已过期，请重新登录'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'code': 401, 'msg': '无效的token'}), 401
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    """管理员权限装饰器"""
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if g.role != 'admin':
            return jsonify({'code': 403, 'msg': '权限不足'}), 403
        return f(*args, **kwargs)
    return decorated


@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录"""
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'})

    user = query_one('SELECT * FROM users WHERE username=%s', (username,))
    if not user:
        return jsonify({'code': 400, 'msg': '用户名不存在'})

    if user['password'] != md5_hash(password):
        return jsonify({'code': 400, 'msg': '密码错误'})

    if user['status'] == 0:
        return jsonify({'code': 400, 'msg': '该账号已被禁用，请联系管理员'})

    token = generate_token(user['id'], user['role'])
    return jsonify({
        'code': 200,
        'msg': '登录成功',
        'data': {
            'token': token,
            'user': {
                'id': user['id'],
                'username': user['username'],
                'real_name': user['real_name'],
                'phone': user['phone'],
                'email': user['email'],
                'student_id': user['student_id'],
                'dormitory': user['dormitory'],
                'avatar': user['avatar'],
                'role': user['role']
            }
        }
    })


@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册"""
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    real_name = data.get('real_name', '').strip()
    phone = data.get('phone', '').strip()
    student_id = data.get('student_id', '').strip()

    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'})

    if len(password) < 6:
        return jsonify({'code': 400, 'msg': '密码长度不能少于6位'})

    existing = query_one('SELECT id FROM users WHERE username=%s', (username,))
    if existing:
        return jsonify({'code': 400, 'msg': '用户名已存在'})

    execute(
        'INSERT INTO users (username, password, real_name, phone, student_id, role) VALUES (%s,%s,%s,%s,%s,%s)',
        (username, md5_hash(password), real_name, phone, student_id, 'user')
    )
    return jsonify({'code': 200, 'msg': '注册成功'})


@auth_bp.route('/change_password', methods=['POST'])
@login_required
def change_password():
    """修改密码"""
    data = request.get_json()
    old_password = data.get('old_password', '').strip()
    new_password = data.get('new_password', '').strip()

    if not old_password or not new_password:
        return jsonify({'code': 400, 'msg': '请输入旧密码和新密码'})

    if len(new_password) < 6:
        return jsonify({'code': 400, 'msg': '新密码长度不能少于6位'})

    user = query_one('SELECT * FROM users WHERE id=%s', (g.user_id,))
    if user['password'] != md5_hash(old_password):
        return jsonify({'code': 400, 'msg': '旧密码错误'})

    execute('UPDATE users SET password=%s WHERE id=%s', (md5_hash(new_password), g.user_id))
    return jsonify({'code': 200, 'msg': '密码修改成功'})
