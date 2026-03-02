import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

# 初始化扩展
db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

# 登录管理器配置
login_manager.login_view = 'auth.login'
login_manager.login_message = '请先登录后再进行操作'
login_manager.login_message_category = 'info'


def create_app(config_name=None):
    """应用工厂函数"""
    if config_name is None:
        config_name = os.environ.get('FLASK_CONFIG', 'development')

    app = Flask(__name__)

    # 加载配置
    from config import config
    app.config.from_object(config[config_name])

    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # 创建上传目录
    os.makedirs(app.config.get('UPLOAD_FOLDER', 'uploads'), exist_ok=True)

    # 注册模板上下文处理器
    @app.context_processor
    def inject_globals():
        """注入全局模板变量"""
        from app.models import Category, Notification
        from flask_login import current_user

        def get_categories():
            return Category.query.all()

        def get_unread_count():
            if current_user.is_authenticated:
                return Notification.query.filter_by(
                    user_id=current_user.id,
                    is_read=False
                ).count()
            return 0

        return dict(get_categories=get_categories, get_unread_count=get_unread_count)

    # 注册蓝图
    from app.views import bp as main_bp
    from app.auth import bp as auth_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    # 创建数据库表
    with app.app_context():
        db.create_all()

        # 创建默认分类
        from app.models import Category
        if Category.query.count() == 0:
            default_categories = [
                Category(name='综合讨论', description='综合性的讨论板块'),
                Category(name='技术交流', description='编程和技术相关话题'),
                Category(name='生活休闲', description='生活、爱好、娱乐'),
                Category(name='建议反馈', description='对论坛的建议和反馈'),
            ]
            for cat in default_categories:
                db.session.add(cat)
            db.session.commit()

    return app
