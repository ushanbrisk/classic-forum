# Classic Forum - 项目规划文档

## 1. 项目概述

**项目名称**: Classic Forum (经典论坛系统)
**项目类型**: Web应用
**核心功能**: 为网民提供发帖子、交流信息意见的虚拟社区平台
**目标用户**: 普通网民、论坛管理员

## 2. 技术选型

### 后端框架
- **语言**: Python 3.10+
- **框架**: Flask 3.x (轻量级、灵活)
- **数据库**: SQLite (开发环境) / MySQL/PostgreSQL (生产环境)
- **ORM**: SQLAlchemy 2.x

### 前端
- **模板引擎**: Jinja2 (内置于Flask)
- **CSS框架**: Bootstrap 5 (响应式设计)
- **JavaScript**: 原生JS + 少量jQuery

### 项目结构
```
classic-forum/
├── app/
│   ├── __init__.py
│   ├── models.py          # 数据库模型
│   ├── views.py           # 视图函数
│   ├── forms.py           # 表单验证
│   ├── utils.py           # 工具函数
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── post.html
│       ├── create_post.html
│       ├── profile.html
│       └── admin/
├── config.py              # 配置文件
├── requirements.txt       # 依赖
└── run.py                 # 启动文件
```

## 3. 功能需求

### 3.1 用户系统
- [x] 用户注册 (用户名、邮箱、密码)
- [x] 用户登录/登出
- [x] 用户个人资料查看/编辑
- [x] 修改密码
- [x] 用户头像(可选)

### 3.2 帖子系统
- [x] 发表新帖子 (标题、内容、分类)
- [x] 查看帖子列表 (分页、按最新/最热)
- [x] 查看帖子详情
- [x] 编辑自己的帖子
- [x] 删除自己的帖子
- [x] 帖子搜索 (按标题/内容)

### 3.3 回复系统
- [x] 发表评论/回复
- [x] 回复嵌套显示 (楼中楼)
- [x] 编辑自己的回复
- [x] 删除自己的回复

### 3.4 分类系统
- [x] 帖子分类 (板块)
- [x] 分类管理 (管理员)

### 3.5 用户交互
- [x] 点赞帖子/回复
- [x] 用户关注 (关注/粉丝)

### 3.6 通知系统
- [x] 新回复通知
- [x] 新粉丝通知

### 3.7 管理员功能
- [x] 管理员登录
- [x] 删除任意帖子/回复
- [x] 板块管理
- [x] 用户管理

## 4. 数据库设计

### 用户表 (users)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| username | String(50) | 用户名(唯一) |
| email | String(120) | 邮箱(唯一) |
| password_hash | String(256) | 密码哈希 |
| avatar | String(200) | 头像URL |
| bio | Text | 个人简介 |
| is_admin | Boolean | 是否管理员 |
| created_at | DateTime | 注册时间 |

### 帖子表 (posts)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| title | String(200) | 标题 |
| content | Text | 内容 |
| author_id | Integer | 作者ID(外键) |
| category_id | Integer | 分类ID(外键) |
| view_count | Integer | 浏览量 |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

### 回复表 (replies)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| content | Text | 内容 |
| post_id | Integer | 帖子ID(外键) |
| author_id | Integer | 作者ID(外键) |
| parent_id | Integer | 父回复ID(外键,嵌套) |
| created_at | DateTime | 创建时间 |

### 分类表 (categories)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| name | String(50) | 分类名 |
| description | String(200) | 描述 |
| created_at | DateTime | 创建时间 |

### 点赞表 (likes)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| user_id | Integer | 用户ID |
| post_id | Integer | 帖子ID(可空) |
| reply_id | Integer | 回复ID(可空) |
| created_at | DateTime | 时间 |

### 关注表 (follows)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| follower_id | Integer | 关注者ID |
| followed_id | Integer | 被关注者ID |
| created_at | DateTime | 时间 |

### 通知表 (notifications)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| user_id | Integer | 接收者ID |
| type | String(20) | 通知类型 |
| content | String(200) | 内容 |
| link | String(200) | 链接 |
| is_read | Boolean | 已读状态 |
| created_at | DateTime | 时间 |

## 5. 开发计划

### Phase 1: 基础框架搭建
1. 创建Flask项目结构
2. 配置数据库和SQLAlchemy
3. 实现用户认证系统(注册/登录/登出)

### Phase 2: 核心功能开发
1. 帖子CRUD功能
2. 回复功能
3. 分类功能

### Phase 3: 增强功能
1. 点赞功能
2. 关注功能
3. 通知系统

### Phase 4: 管理员功能
1. 管理员后台
2. 内容管理
3. 用户管理

### Phase 5: 优化与测试
1. 分页功能
2. 搜索功能
3. 界面优化

## 6. 验收标准

1. 用户可以完成注册、登录、登出
2. 用户可以发帖、查看帖子、编辑删除自己的帖子
3. 用户可以回复帖子，支持楼中楼
4. 帖子按分类展示，支持分页
5. 支持搜索帖子
6. 管理员可以管理内容和用户
7. 界面美观，响应式设计
