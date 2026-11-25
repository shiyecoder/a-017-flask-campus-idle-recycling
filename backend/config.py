import os

# 数据库配置
DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_USER = 'root'
DB_PASSWORD = '123456'
DB_NAME = 'campus_recycle'

# JWT配置
JWT_SECRET = 'campus_recycle_secret_key_2025_abcd'
JWT_EXPIRE_HOURS = 24

# 文件上传配置
# 放在 backend/uploads，不写死盘符；用绝对路径，避免依赖启动目录
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

# 确保上传目录存在
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
