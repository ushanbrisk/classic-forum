from flask import Blueprint, render_template, redirect, url_for, flash, request, abort, current_app
from flask_login import login_required, current_user
from sqlalchemy import or_
from app import db
from app.models import Post, Category, Reply, Like, User, Notification

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """首页"""
    page = request.args.get('page', 1, type=int)
    category_id = request.args.get('category', type=int)
    sort = request.args.get('sort', 'newest')

    # 查询
    query = Post.query.filter_by(is_deleted=False)

    # 分类过滤
    if category_id:
        query = query.filter_by(category_id=category_id)

    # 排序
    if sort == 'hottest':
        query = query.order_by(Post.view_count.desc(), Post.created_at.desc())
    else:
        query = query.order_by(Post.created_at.desc())

    # 分页
    per_page = current_app.config.get('POSTS_PER_PAGE', 20)
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    # 获取分类
    categories = Category.query.all()

    return render_template(
        'index.html',
        posts=pagination.items,
        pagination=pagination,
        categories=categories,
        current_category=category_id,
        current_sort=sort
    )


@bp.route('/post/<int:post_id>')
def post_detail(post_id):
    """帖子详情页"""
    post = Post.query.get_or_404(post_id)

    # 增加浏览量
    post.view_count += 1
    db.session.commit()

    # 获取回复
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('REPLIES_PER_PAGE', 50)

    # 只获取顶级回复（一级楼）
    replies = Reply.query.filter_by(
        post_id=post_id,
        parent_id=None,
        is_deleted=False
    ).order_by(Reply.created_at.asc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return render_template('post.html', post=post, replies=replies)


@bp.route('/post/create', methods=['GET', 'POST'])
@login_required
def create_post():
    """发布新帖子"""
    from app.forms import PostForm

    form = PostForm()
    # 填充分类选项
    form.category_id.choices = [(c.id, c.name) for c in Category.query.all()]

    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            category_id=form.category_id.data,
            author=current_user
        )
        db.session.add(post)
        db.session.commit()
        flash('帖子发布成功!', 'success')
        return redirect(url_for('main.post_detail', post_id=post.id))

    return render_template('create_post.html', form=form)


@bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    """编辑帖子"""
    post = Post.query.get_or_404(post_id)

    # 权限检查
    if post.author_id != current_user.id and not current_user.is_admin:
        abort(403)

    from app.forms import PostForm
    form = PostForm()
    form.category_id.choices = [(c.id, c.name) for c in Category.query.all()]

    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.category_id = form.category_id.data
        db.session.commit()
        flash('帖子更新成功!', 'success')
        return redirect(url_for('main.post_detail', post_id=post.id))

    if request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content
        form.category_id.data = post.category_id

    return render_template('edit_post.html', form=form, post=post)


@bp.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    """删除帖子"""
    post = Post.query.get_or_404(post_id)

    # 权限检查
    if post.author_id != current_user.id and not current_user.is_admin:
        abort(403)

    # 软删除
    post.is_deleted = True
    db.session.commit()
    flash('帖子已删除', 'success')
    return redirect(url_for('main.index'))


@bp.route('/post/<int:post_id>/reply', methods=['POST'])
@login_required
def create_reply(post_id):
    """发表回复"""
    from app.forms import ReplyForm

    post = Post.query.get_or_404(post_id)

    if post.is_locked:
        flash('该帖子已锁定，无法回复', 'error')
        return redirect(url_for('main.post_detail', post_id=post_id))

    form = ReplyForm()
    parent_id = request.form.get('parent_id', type=int)

    if form.validate_on_submit():
        reply = Reply(
            content=form.content.data,
            post_id=post_id,
            author=current_user,
            parent_id=parent_id if parent_id else None
        )
        db.session.add(reply)
        db.session.commit()

        # 通知被回复的人
        if parent_id:
            parent_reply = Reply.query.get(parent_id)
            if parent_reply and parent_reply.author_id != current_user.id:
                notification = Notification(
                    user_id=parent_reply.author_id,
                    type='reply',
                    content=f'{current_user.username} 回复了你的评论',
                    link=url_for('main.post_detail', post_id=post_id, _external=True)
                )
                db.session.add(notification)
                db.session.commit()
        elif post.author_id != current_user.id:
            # 通知帖子作者
            notification = Notification(
                user_id=post.author_id,
                type='reply',
                content=f'{current_user.username} 回复了你的帖子',
                link=url_for('main.post_detail', post_id=post_id, _external=True)
            )
            db.session.add(notification)
            db.session.commit()

        flash('回复成功!', 'success')
    else:
        flash('回复内容不能为空', 'error')

    return redirect(url_for('main.post_detail', post_id=post_id))


@bp.route('/reply/<int:reply_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_reply(reply_id):
    """编辑回复"""
    reply = Reply.query.get_or_404(reply_id)

    if reply.author_id != current_user.id and not current_user.is_admin:
        abort(403)

    from app.forms import ReplyForm
    form = ReplyForm()

    if form.validate_on_submit():
        reply.content = form.content.data
        db.session.commit()
        flash('回复已更新', 'success')
        return redirect(url_for('main.post_detail', post_id=reply.post_id))

    if request.method == 'GET':
        form.content.data = reply.content

    return render_template('edit_reply.html', form=form, reply=reply)


@bp.route('/reply/<int:reply_id>/delete', methods=['POST'])
@login_required
def delete_reply(reply_id):
    """删除回复"""
    reply = Reply.query.get_or_404(reply_id)
    post_id = reply.post_id

    if reply.author_id != current_user.id and not current_user.is_admin:
        abort(403)

    reply.is_deleted = True
    db.session.commit()
    flash('回复已删除', 'success')

    return redirect(url_for('main.post_detail', post_id=post_id))


@bp.route('/like/post/<int:post_id>', methods=['POST'])
@login_required
def like_post(post_id):
    """点赞帖子"""
    post = Post.query.get_or_404(post_id)

    existing_like = Like.query.filter_by(
        user_id=current_user.id,
        post_id=post_id
    ).first()

    if existing_like:
        db.session.delete(existing_like)
        db.session.commit()
        flash('已取消点赞', 'info')
    else:
        like = Like(user_id=current_user.id, post_id=post_id)
        db.session.add(like)
        db.session.commit()

        # 通知帖子作者
        if post.author_id != current_user.id:
            notification = Notification(
                user_id=post.author_id,
                type='like',
                content=f'{current_user.username} 赞了你的帖子',
                link=url_for('main.post_detail', post_id=post_id, _external=True)
            )
            db.session.add(notification)
            db.session.commit()

        flash('点赞成功!', 'success')

    return redirect(url_for('main.post_detail', post_id=post_id))


@bp.route('/like/reply/<int:reply_id>', methods=['POST'])
@login_required
def like_reply(reply_id):
    """点赞回复"""
    reply = Reply.query.get_or_404(reply_id)

    existing_like = Like.query.filter_by(
        user_id=current_user.id,
        reply_id=reply_id
    ).first()

    if existing_like:
        db.session.delete(existing_like)
        db.session.commit()
    else:
        like = Like(user_id=current_user.id, reply_id=reply_id)
        db.session.add(like)
        db.session.commit()

    return redirect(url_for('main.post_detail', post_id=reply.post_id))


@bp.route('/search')
def search():
    """搜索"""
    keyword = request.args.get('keyword', '').strip()
    page = request.args.get('page', 1, type=int)

    if not keyword:
        flash('请输入搜索关键词', 'warning')
        return redirect(url_for('main.index'))

    # 搜索帖子标题和内容
    query = Post.query.filter(
        Post.is_deleted == False,
        or_(
            Post.title.like(f'%{keyword}%'),
            Post.content.like(f'%{keyword}%')
        )
    ).order_by(Post.created_at.desc())

    per_page = current_app.config.get('POSTS_PER_PAGE', 20)
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    return render_template(
        'search.html',
        posts=pagination.items,
        pagination=pagination,
        keyword=keyword
    )


@bp.route('/category/<int:category_id>')
def category(category_id):
    """分类页面"""
    category = Category.query.get_or_404(category_id)

    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 20)

    posts = Post.query.filter_by(
        category_id=category_id,
        is_deleted=False
    ).order_by(Post.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    categories = Category.query.all()

    return render_template(
        'category.html',
        category=category,
        posts=posts.items,
        pagination=posts,
        categories=categories
    )


@bp.route('/user/<int:user_id>')
def user_profile(user_id):
    """用户主页"""
    user = User.query.get_or_404(user_id)

    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 20)

    posts = Post.query.filter_by(
        author_id=user_id,
        is_deleted=False
    ).order_by(Post.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    # 关注状态
    is_following = False
    if current_user.is_authenticated:
        is_following = current_user.is_following(user)

    follower_count = user.followers.count()
    following_count = user.following.count()

    return render_template(
        'profile.html',
        user=user,
        posts=posts.items,
        pagination=posts,
        is_following=is_following,
        follower_count=follower_count,
        following_count=following_count
    )


@bp.route('/user/<int:user_id>/follow', methods=['POST'])
@login_required
def follow_user(user_id):
    """关注用户"""
    user = User.query.get_or_404(user_id)

    if user.id == current_user.id:
        flash('不能关注自己', 'error')
        return redirect(url_for('main.user_profile', user_id=user_id))

    if current_user.is_following(user):
        current_user.unfollow(user)
        flash('已取消关注', 'info')
    else:
        current_user.follow(user)
        # 通知被关注的人
        notification = Notification(
            user_id=user_id,
            type='follow',
            content=f'{current_user.username} 关注了你',
            link=url_for('main.user_profile', user_id=current_user.id, _external=True)
        )
        db.session.add(notification)
        db.session.commit()
        flash('关注成功!', 'success')

    return redirect(url_for('main.user_profile', user_id=user_id))


@bp.route('/notifications')
@login_required
def notifications():
    """通知列表"""
    page = request.args.get('page', 1, type=int)
    per_page = 20

    notifications = Notification.query.filter_by(
        user_id=current_user.id
    ).order_by(Notification.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return render_template('notifications.html', notifications=notifications.items)


@bp.route('/notifications/<int:notification_id>/read', methods=['POST'])
@login_required
def mark_notification_read(notification_id):
    """标记通知为已读"""
    notification = Notification.query.get_or_404(notification_id)

    if notification.user_id != current_user.id:
        abort(403)

    notification.is_read = True
    db.session.commit()

    return redirect(notification.link or url_for('main.notifications'))


@bp.route('/notifications/read-all', methods=['POST'])
@login_required
def mark_all_notifications_read():
    """标记所有通知为已读"""
    Notification.query.filter_by(
        user_id=current_user.id,
        is_read=False
    ).update({'is_read': True})
    db.session.commit()

    flash('所有通知已标记为已读', 'success')
    return redirect(url_for('main.notifications'))


@bp.route('/unread-notifications-count')
@login_required
def unread_notifications_count():
    """获取未读通知数量"""
    count = Notification.query.filter_by(
        user_id=current_user.id,
        is_read=False
    ).count()
    return {'count': count}
