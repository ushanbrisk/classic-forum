# Classic Forum - 代码规范

本文件定义了本项目的代码编写规范，所有开发工作请务必遵循此规范。

## 1. 项目结构规范

```
classic-forum/
├── app/                    # 主应用包
│   ├── __init__.py        # 应用工厂
│   ├── models.py          # 所有数据库模型
│   ├── views.py           # 路由视图函数
│   ├── forms.py           # WTForms表单定义
│   ├── utils.py           # 工具函数
│   ├── decorators.py      # 装饰器(登录检查等)
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── main.js
│   │   └── images/
│   └── templates/         # Jinja2模板
│       ├── base.html
│       ├── macros.html    # 宏定义
│       └── ...
├── config.py              # 配置文件
├── requirements.txt       # 依赖列表
├── run.py                 # 应用入口
└── instance/              # SQLite数据库目录
```

## 2. 命名规范

### 2.1 文件命名
- **Python文件**: 使用小写下划线 `snake_case.py`
- **模板文件**: 使用小写下划线 `snake_case.html`
- **静态文件**: 使用小写下划线 `snake_case.css`

### 2.2 变量命名
- 普通变量: `user_name`, `post_list`
- 类变量: `User`, `Post`, `Category`
- 常量: `MAX_LENGTH = 100` (全大写下划线)
- 私有变量: `_private_variable` (单下划线前缀)

### 2.3 函数命名
- 普通函数: `get_user_by_id()`
- 类方法: `def get_user_by_id(self):`
- 视图函数: `def login():`

### 2.4 路由命名
- 使用RESTful风格
- 资源名称用复数: `/posts`, `/users`
- 动作明确: `POST /posts`, `GET /posts/<id>`

## 3. 代码格式规范

### 3.1 Python代码格式
- 遵循 **PEP 8** 规范
- 使用4空格缩进
- 行长度限制120字符
- 导入顺序:
  1. 标准库
  2. 第三方库
  3. 本地应用

```python
# 标准库
import os
import datetime
from functools import wraps

# 第三方库
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

# 本地应用
from app import db
from app.models import User
```

### 3.2 数据库模型规范
- 每个模型类单独定义
- 使用 `db.Model` 基类
- 外键使用 `db.ForeignKey`
- 关系使用 `db.relationship`

```python
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))

    # 关系
    posts = db.relationship('Post', backref='author', lazy='dynamic')

    def __repr__(self):
        return f'<User {self.username}>'
```

### 3.3 视图函数规范
- 每个路由对应一个函数
- 函数名与路由功能相关
- 使用蓝图(Blueprint)组织路由

```python
from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models import Post

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).paginate()
    return render_template('index.html', posts=posts)

@bp.route('/post/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', post=post)
```

### 3.4 表单规范
- 使用 WTForms
- 每个表单对应一个类
- 验证规则定义在表单中

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField
from wtforms.validators import DataRequired, Email, Length

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')
```

## 4. 模板规范

### 4.1 模板继承
- 基础模板: `base.html`
- 子模板继承使用 `{% extends "base.html" %}`

### 4.2 块定义
```html
{% block title %}页面标题{% endblock %}
{% block content %}主体内容{% endblock %}
{% block scripts %}脚本{% endblock %}
```

### 4.3 循环和条件
- 使用 Jinja2 内置语法
- 保持简洁，避免嵌套过深

```html
{% for post in posts %}
    <div class="post">
        <h3>{{ post.title }}</h3>
        <p>{{ post.content }}</p>
    </div>
{% endfor %}
```

### 4.4 宏定义
- 复用UI组件使用宏
- 放在 `macros.html` 中

```html
{% macro render_post(post) %}
    <div class="post-item">
        <a href="{{ url_for('main.post_detail', post_id=post.id) }}">
            {{ post.title }}
        </a>
    </div>
{% endmacro %}
```

## 5. 数据库操作规范

### 5.1 查询语法
- 使用 SQLAlchemy ORM
- 优先使用链式调用
- 分页使用 `paginate()`

```python
# 基础查询
users = User.query.all()
user = User.query.get_or_404(user_id)

# 过滤查询
posts = Post.query.filter_by(category_id=cat_id).order_by(Post.created_at.desc())

# 分页
posts = Post.query.paginate(page=page, per_page=20)
```

### 5.2 数据提交
- 修改数据后调用 `db.session.commit()`
- 错误回滚使用 `db.session.rollback()`

```python
try:
    post = Post(title=title, content=content, author=current_user)
    db.session.add(post)
    db.session.commit()
except Exception as e:
    db.session.rollback()
    flash('Error: ' + str(e))
```

## 6. 安全规范

### 6.1 密码处理
- 使用 `werkzeug.security` 处理密码
- 绝不存储明文密码

```python
from werkzeug.security import generate_password_hash, check_password_hash

# 存储
password_hash = generate_password_hash(password)

# 验证
check_password_hash(password_hash, password)
```

### 6.2 表单安全
- 所有表单使用 CSRF 保护
- 启用 `Flask-WTF` 的 CSRF 保护

```python
form = PostForm()
if form.validate_on_submit():
    # 处理表单数据
```

### 6.3 XSS防护
- 模板中自动转义
- 谨慎使用 `| safe` 过滤器

### 6.4 访问控制
- 使用 `@login_required` 装饰器
- 验证资源所有权

```python
@bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        abort(403)
    # 编辑逻辑
```

## 7. 错误处理规范

### 7.1 HTTP错误
```python
from flask import abort

# 404
post = Post.query.get_or_404(post_id)

# 403
if not can_edit:
    abort(403)

# 401
if not current_user.is_authenticated:
    abort(401)
```

### 7.2 表单验证错误
```python
form = RegistrationForm()
if form.validate_on_submit():
    # 处理
else:
    return render_template('register.html', form=form)
```

## 8. 日志和调试

### 8.1 日志使用
```python
import logging

logger = logging.getLogger(__name__)

# 记录错误
logger.error(f'Error processing request: {e}')
```

### 8.2 Flash消息
```python
from flask import flash

flash('发布成功!', 'success')
flash('用户名或密码错误', 'error')
```

## 9. 测试规范

### 9.1 测试文件命名
- `tests/test_models.py`
- `tests/test_views.py`

### 9.2 测试用例示例
```python
def test_user_creation():
    user = User(username='test', email='test@example.com')
    db.session.add(user)
    db.session.commit()
    assert user.id is not None
```

## 10. 配置管理

### 10.1 环境配置
- 开发: `config.DevelopmentConfig`
- 生产: `config.ProductionConfig`
- 测试: `config.TestingConfig`

### 10.2 敏感信息
- 不提交到版本控制
- 使用环境变量

```python
import os

SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///forum.db'
```

## 11. Git提交规范

### 11.1 提交信息格式
```
<类型>: <简短描述>

<详细描述>
```

类型: feat, fix, docs, style, refactor, test, chore

### 11.2 示例
```
feat: 添加用户关注功能

实现用户之间的关注功能，包括关注/取消关注，
在个人主页显示关注列表和粉丝列表。
```

---

**注意**: 所有代码编写请严格遵循本规范,如有疑问请先阅读相关文档。
