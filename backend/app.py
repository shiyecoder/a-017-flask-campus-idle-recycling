import os
from flask import Flask
from flask_cors import CORS
from config import MAX_CONTENT_LENGTH

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
CORS(app, supports_credentials=True)

# 注册蓝图
from routes.auth import auth_bp
from routes.user import user_bp
from routes.item import item_bp
from routes.category import category_bp
from routes.trade import trade_bp
from routes.favorite import favorite_bp
from routes.message import message_bp
from routes.announcement import announcement_bp
from routes.stats import stats_bp
from routes.upload import upload_bp
from routes.storage_point import storage_point_bp

app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(user_bp, url_prefix='/api/user')
app.register_blueprint(item_bp, url_prefix='/api/item')
app.register_blueprint(category_bp, url_prefix='/api/category')
app.register_blueprint(trade_bp, url_prefix='/api/trade')
app.register_blueprint(favorite_bp, url_prefix='/api/favorite')
app.register_blueprint(message_bp, url_prefix='/api/message')
app.register_blueprint(announcement_bp, url_prefix='/api/announcement')
app.register_blueprint(stats_bp, url_prefix='/api/stats')
app.register_blueprint(upload_bp, url_prefix='/api')
app.register_blueprint(storage_point_bp, url_prefix='/api/storage-point')


@app.route('/api/health')
def health():
    return {'code': 200, 'msg': 'ok'}


if __name__ == '__main__':
    # 端口与调试开关走环境变量，避免多份代码同时启动时抢 5000
    app.run(host='0.0.0.0',
            port=int(os.environ.get('PORT', 5000)),
            debug=os.environ.get('FLASK_DEBUG', '0') == '1')
