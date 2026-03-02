from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User
from app.forms import RegistrationForm, LoginForm, ProfileForm, PasswordForm

bp = Blueprint('auth', __name__, url_prefix='/auth')


@bp.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = RegistrationForm()

    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data
        )
        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash('注册成功!请登录', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            flash('登录成功!', 'success')

            # 跳转回原来请求的页面
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('main.index'))
        else:
            flash('邮箱或密码错误', 'error')

    return render_template('login.html', form=form)


@bp.route('/logout')
@login_required
def logout():
    """用户登出"""
    logout_user()
    flash('已退出登录', 'info')
    return redirect(url_for('main.index'))


@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """个人资料编辑"""
    form = ProfileForm()

    if form.validate_on_submit():
        # 检查用户名和邮箱是否被其他用户使用
        existing_username = User.query.filter(
            User.username == form.username.data,
            User.id != current_user.id
        ).first()
        if existing_username:
            flash('该用户名已被使用', 'error')
            return render_template('profile_edit.html', form=form)

        existing_email = User.query.filter(
            User.email == form.email.data,
            User.id != current_user.id
        ).first()
        if existing_email:
            flash('该邮箱已被使用', 'error')
            return render_template('profile_edit.html', form=form)

        current_user.username = form.username.data
        current_user.email = form.email.data
        current_user.bio = form.bio.data
        db.session.commit()

        flash('资料已更新', 'success')
        return redirect(url_for('auth.profile'))

    if request.method == 'GET':
        form.username.data = current_user.username
        form.email.data = current_user.email
        form.bio.data = current_user.bio

    return render_template('profile_edit.html', form=form)


@bp.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    """修改密码"""
    form = PasswordForm()

    if form.validate_on_submit():
        if not current_user.check_password(form.old_password.data):
            flash('当前密码错误', 'error')
            return render_template('change_password.html', form=form)

        current_user.set_password(form.new_password.data)
        db.session.commit()

        flash('密码已修改，请重新登录', 'success')
        logout_user()
        return redirect(url_for('auth.login'))

    return render_template('change_password.html', form=form)
