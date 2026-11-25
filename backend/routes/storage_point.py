from flask import Blueprint, request, jsonify, g
from db import query_one, query_all, query_count, execute
from routes.auth import login_required, admin_required

storage_point_bp = Blueprint('storage_point', __name__)


def serialize_application(app):
    for key in ['create_time', 'update_time']:
        if app.get(key):
            app[key] = str(app[key])
    return app


@storage_point_bp.route('/apply', methods=['POST'])
@login_required
def apply_storage_point():
    """学生申请新增暂存点"""
    data = request.get_json()
    point_name = data.get('point_name', '').strip()
    reason = data.get('reason', '').strip()

    if not point_name:
        return jsonify({'code': 400, 'msg': '请填写暂存点名称'})
    if len(point_name) > 100:
        return jsonify({'code': 400, 'msg': '暂存点名称不能超过100字'})
    if not reason:
        return jsonify({'code': 400, 'msg': '请填写申请原因'})

    # 避免同一用户重复提交同名且待审核的申请
    existing = query_one(
        "SELECT id FROM storage_point_applications WHERE applicant_id=%s AND point_name=%s AND status='pending'",
        (g.user_id, point_name)
    )
    if existing:
        return jsonify({'code': 400, 'msg': '您已提交过该暂存点申请，请等待审核'})

    execute(
        "INSERT INTO storage_point_applications (point_name, reason, applicant_id, status) VALUES (%s,%s,%s,'pending')",
        (point_name, reason, g.user_id)
    )
    return jsonify({'code': 200, 'msg': '申请已提交，等待管理员审核'})


@storage_point_bp.route('/my', methods=['GET'])
@login_required
def my_applications():
    """我的暂存点申请记录"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))

    total = query_count(
        "SELECT COUNT(*) FROM storage_point_applications WHERE applicant_id=%s",
        (g.user_id,)
    )
    offset = (page - 1) * size
    rows = query_all(
        """SELECT spa.*, reviewer.username as reviewer_name
        FROM storage_point_applications spa
        LEFT JOIN users reviewer ON spa.reviewer_id=reviewer.id
        WHERE spa.applicant_id=%s
        ORDER BY spa.create_time DESC LIMIT %s OFFSET %s""",
        (g.user_id, size, offset)
    )
    for row in rows:
        serialize_application(row)

    return jsonify({'code': 200, 'data': {'list': rows, 'total': total}})


@storage_point_bp.route('/list', methods=['GET'])
@admin_required
def list_applications():
    """管理员查看暂存点申请列表"""
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    status = request.args.get('status', '').strip()
    keyword = request.args.get('keyword', '').strip()

    where = 'WHERE 1=1'
    params = []
    if status:
        where += ' AND spa.status=%s'
        params.append(status)
    if keyword:
        where += ' AND (spa.point_name LIKE %s OR spa.reason LIKE %s OR applicant.username LIKE %s OR applicant.real_name LIKE %s)'
        kw = f'%{keyword}%'
        params.extend([kw, kw, kw, kw])

    total = query_count(
        f"""SELECT COUNT(*) FROM storage_point_applications spa
        LEFT JOIN users applicant ON spa.applicant_id=applicant.id
        {where}""",
        params
    )
    offset = (page - 1) * size
    rows = query_all(
        f"""SELECT spa.*,
        applicant.username as applicant_name,
        applicant.real_name as applicant_real_name,
        reviewer.username as reviewer_name
        FROM storage_point_applications spa
        LEFT JOIN users applicant ON spa.applicant_id=applicant.id
        LEFT JOIN users reviewer ON spa.reviewer_id=reviewer.id
        {where} ORDER BY spa.create_time DESC LIMIT %s OFFSET %s""",
        params + [size, offset]
    )
    for row in rows:
        serialize_application(row)

    return jsonify({'code': 200, 'data': {'list': rows, 'total': total}})


@storage_point_bp.route('/review/<int:application_id>', methods=['PUT'])
@admin_required
def review_application(application_id):
    """管理员审核暂存点申请"""
    data = request.get_json()
    status = data.get('status', '').strip()
    review_remark = data.get('review_remark', '').strip()

    if status not in ('approved', 'rejected'):
        return jsonify({'code': 400, 'msg': '审核状态不合法'})

    application = query_one(
        "SELECT id,status FROM storage_point_applications WHERE id=%s",
        (application_id,)
    )
    if not application:
        return jsonify({'code': 404, 'msg': '申请不存在'})
    if application['status'] != 'pending':
        return jsonify({'code': 400, 'msg': '该申请已审核'})

    execute(
        "UPDATE storage_point_applications SET status=%s, reviewer_id=%s, review_remark=%s WHERE id=%s",
        (status, g.user_id, review_remark, application_id)
    )
    return jsonify({'code': 200, 'msg': '审核完成'})
