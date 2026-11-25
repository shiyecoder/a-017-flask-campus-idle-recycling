import os
import uuid
import time
from flask import Blueprint, request, jsonify, send_from_directory
from config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS
from routes.auth import login_required

upload_bp = Blueprint('upload', __name__)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_bp.route('/upload', methods=['POST'])
@login_required
def upload_file():
    """文件上传"""
    if 'file' not in request.files:
        return jsonify({'code': 400, 'msg': '没有文件'})

    file = request.files['file']
    if file.filename == '':
        return jsonify({'code': 400, 'msg': '未选择文件'})

    if not allowed_file(file.filename):
        return jsonify({'code': 400, 'msg': '不支持的文件格式'})

    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{int(time.time())}_{uuid.uuid4().hex[:8]}.{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    return jsonify({
        'code': 200,
        'msg': '上传成功',
        'data': {'filename': filename, 'url': f'/api/uploads/{filename}'}
    })


@upload_bp.route('/uploads/<filename>', methods=['GET'])
def get_file(filename):
    """获取上传的文件"""
    return send_from_directory(UPLOAD_FOLDER, filename)
