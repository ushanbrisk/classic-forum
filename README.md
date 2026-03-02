# Classic Forum - 经典论坛系统

一个为网民提供发帖子、交流信息意见的虚拟社区平台。

## 项目简介

Classic Forum 是一个基于 Flask 开发的轻量级论坛系统，提供完整的用户注册登录、帖子发布、回复评论、分类浏览、搜索、点赞关注等功能。

## 功能特性

### 用户系统
- 用户注册（用户名、邮箱、密码）
- 用户登录/登出
- 个人资料查看与编辑
- 修改密码
- 关注/粉丝功能

### 帖子系统
- 发布新帖子（标题、内容、分类）
- 查看帖子列表（支持分页、按最新/最热排序）
- 查看帖子详情
- 编辑自己的帖子
- 删除自己的帖子
- 帖子搜索（按标题/内容）

### 回复系统
- 发表评论/回复
- 回复嵌套显示（楼中楼）
- 编辑自己的回复
- 删除自己的回复

### 分类系统
- 帖子分类（板块）
- 分类浏览

### 用户交互
- 点赞帖子/回复
- 用户关注

### 通知系统
- 新回复通知
- 新粉丝通知
- 点赞通知

### 管理员功能
- 管理员登录
- 删除任意帖子/回复

## 技术栈

- **后端**: Python 3.10+, Flask 3.x
- **数据库**: SQLite (开发) / MySQL/PostgreSQL (生产)
- **ORM**: SQLAlchemy 2.x
- **前端**: Bootstrap 5, Jinja2 模板引擎
- **认证**: Flask-Login
- **表单**: Flask-WTF

## 项目结构

```
classic-forum/
├── app/                    # 主应用包
│   ├── __init__.py        # 应用工厂
│   ├── models.py          # 数据库模型
│   ├── views.py           # 主视图路由
│   ├── auth.py            # 认证路由
│   ├── forms.py           # 表单定义
│   ├── decorators.py      # 装饰器
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   └── templates/         # Jinja2模板
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── post.html
│       ├── create_post.html
│       ├── profile.html
│       └── ...
├── config.py              # 配置文件
├── requirements.txt       # 依赖列表
├── run.py                 # 应用入口
└── instance/             # SQLite数据库目录
```

## 环境要求

- Python 3.10+
- Miniconda3 (推荐)

## 安装部署

### 1. 克隆或下载项目

```bash
cd /home/luke
```

### 2. 创建并激活虚拟环境

```bash
# 使用 Miniconda 创建虚拟环境
/home/luke/miniconda3/bin/conda create -n classic_forum python=3.10 -y

# 激活虚拟环境
source /home/luke/miniconda3/bin/activate classic_forum
```

### 3. 安装依赖

```bash
cd /home/luke/classic-forum
pip install -r requirements.txt
```

依赖包括：
- Flask==3.0.0
- Flask-SQLAlchemy==3.1.1
- Flask-Login==0.6.3
- Flask-WTF==1.2.1
- SQLAlchemy==2.0.23
- Werkzeug==3.0.1
- email-validator==2.1.0
- python-dotenv==1.0.0

### 4. 配置环境变量（可选）

创建 `.env` 文件：

```bash
# .env
FLASK_CONFIG=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///forum.db
```

### 5. 启动应用

```bash
python run.py
```

应用将在 http://localhost:5000 启动。

## 首次使用

### 创建测试账户

应用首次启动时会自动创建数据库和默认分类。

你可以通过以下方式创建用户：

#### 方式一：网页注册

1. 打开浏览器访问 http://localhost:5000
2. 点击右上角「注册」按钮
3. 填写用户名、邮箱、密码完成注册

#### 方式二：命令行创建

```bash
source /home/luke/miniconda3/bin/activate classic_forum

python -c "
from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    # 创建普通用户
    user = User(username='your_username', email='your_email@example.com')
    user.set_password('your_password')
    db.session.add(user)

    # 创建管理员用户
    admin = User(username='admin', email='admin@example.com', is_admin=True)
    admin.set_password('admin123')
    db.session.add(admin)

    db.session.commit()
    print('用户创建成功!')
"
```

### 默认分类

系统自动创建以下分类：
1. 综合讨论 - 综合性的讨论板块
2. 技术交流 - 编程和技术相关话题
3. 生活休闲 - 生活、爱好、娱乐
4. 建议反馈 - 对论坛的建议和反馈

## 使用指南

### 用户操作

#### 注册账号
1. 访问论坛首页
2. 点击「注册」链接
3. 填写用户名（3-20字符）、邮箱、密码（至少6位）
4. 点击「注册」按钮
5. 注册成功后自动跳转到登录页面

#### 登录账号
1. 点击「登录」链接
2. 输入邮箱和密码
3. 可勾选「记住我」保持登录状态
4. 点击「登录」按钮

#### 发布帖子
1. 登录后，点击导航栏「发布」按钮
2. 填写帖子标题（3-200字符）
3. 填写帖子内容（至少10字符）
4. 选择所属分类
5. 点击「发布」按钮

#### 回复帖子
1. 进入帖子详情页
2. 找到底部的回复表单
3. 填写回复内容
4. 点击「提交回复」按钮

#### 回复他人回复（楼中楼）
1. 在他人回复下方点击「回复」按钮
2. 填写回复内容
3. 提交后回复会显示在原回复下方

#### 点赞
1. 登录后进入帖子详情页
2. 点击帖子或回复下方的点赞按钮
3. 再次点击可取消点赞

#### 关注用户
1. 进入某用户主页
2. 点击「关注」按钮
3. 关注后可在「我的主页」查看关注列表和粉丝列表

#### 修改个人资料
1. 登录后点击右上角用户名
2. 选择「个人资料」
3. 修改用户名、邮箱、个人简介
4. 点击「保存」按钮

#### 修改密码
1. 点击右上角用户名
2. 选择「修改密码」
3. 输入当前密码、新密码、确认密码
4. 点击「修改密码」按钮
5. 修改成功后需要重新登录

#### 搜索帖子
1. 在导航栏搜索框输入关键词
2. 点击搜索按钮或按回车
3. 查看搜索结果

### 分类浏览

点击导航栏中的分类名称（如「技术交流」）可查看该分类下的所有帖子。

### 通知中心

当有他人回复你的帖子、点赞你的内容、关注你时，会收到通知。

1. 点击右上角用户名
2. 选择「通知」
3. 可查看所有通知记录
4. 点击通知可跳转到对应内容

### 管理员操作

管理员可以：
- 删除任意帖子或回复
- 管理分类

## 页面说明

| 页面 | 路径 | 说明 |
|------|------|------|
| 首页 | `/` | 展示帖子列表 |
| 登录 | `/auth/login` | 用户登录 |
| 注册 | `/auth/register` | 用户注册 |
| 帖子详情 | `/post/<id>` | 查看帖子及回复 |
| 发布帖子 | `/post/create` | 创建新帖子 |
| 编辑帖子 | `/post/<id>/edit` | 编辑帖子 |
| 分类页面 | `/category/<id>` | 查看分类下帖子 |
| 搜索结果 | `/search` | 搜索帖子 |
| 用户主页 | `/user/<id>` | 查看用户信息 |
| 个人资料 | `/auth/profile` | 编辑个人资料 |
| 修改密码 | `/auth/change-password` | 修改密码 |
| 通知列表 | `/notifications` | 查看通知 |

## 配置说明

### config.py 配置项

```python
class Config:
    SECRET_KEY = '密钥'

    # 数据库
    SQLALCHEMY_DATABASE_URI = 'sqlite:///forum.db'

    # 分页
    POSTS_PER_PAGE = 20      # 每页帖子数
    REPLIES_PER_PAGE = 50    # 每页回复数

    # 上传
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    UPLOAD_FOLDER = 'uploads'

    # 会话
    PERMANENT_SESSION_LIFETIME = 7  # 7天
```

### 环境配置

支持三种环境配置：
- `development` - 开发环境（默认）
- `production` - 生产环境
- `testing` - 测试环境

设置方式：
```bash
export FLASK_CONFIG=production
```

## 数据库说明

### 数据表

| 表名 | 说明 |
|------|------|
| users | 用户表 |
| posts | 帖子表 |
| replies | 回复表 |
| categories | 分类表 |
| likes | 点赞表 |
| follows | 关注表 |
| notifications | 通知表 |

### 数据库位置

- SQLite: `instance/forum.db`

### 查看数据库

```bash
source /home/luke/miniconda3/bin/activate classic_forum

python -c "
from app import create_app, db
from app.models import User, Post, Category

app = create_app()
with app.app_context():
    print(f'用户数: {User.query.count()}')
    print(f'帖子数: {Post.query.count()}')
    print(f'分类数: {Category.query.count()}')
"
```

## 常见问题

### Q: 如何修改端口？
A: 编辑 `run.py`，修改 `app.run(port=5000)` 中的端口号。

### Q: 如何修改数据库？
A: 修改 `config.py` 中的 `SQLALCHEMY_DATABASE_URI`，或设置环境变量 `DATABASE_URL`。

### Q: 如何开启管理员权限？
A: 在创建用户时设置 `is_admin=True`，或直接在数据库中修改用户记录。

### Q: 如何重置数据库？
A: 删除 `instance/forum.db` 文件，重新启动应用即可自动创建新数据库。

### Q: 如何关闭调试模式？
A: 修改 `run.py` 中 `debug=True` 为 `debug=False`，或使用生产环境配置。

## 开发指南

### 运行测试

```bash
# 激活环境
source /home/luke/miniconda3/bin/activate classic_forum

# 运行应用
python run.py
```

### 代码规范

遵循 `CLAUDE.md` 中的代码规范：
- 使用 PEP 8 格式
- 4空格缩进
- RESTful 路由风格
- 使用蓝图组织路由

### 模板规范

- 使用 Jinja2 模板引擎
- 基础模板: `base.html`
- 块定义: `{% block title %}{% endblock %}`

## 许可证

MIT License

## 贡献者

本项目由 Classic Forum Team 开发。

## 联系方式

如有问题，请提交 Issue 或联系管理员。

---

**注意**: 本项目仅供学习和参考，请勿用于生产环境。如需部署到生产环境，请做好安全加固措施。
