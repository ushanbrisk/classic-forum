from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError
from app.models import User


class RegistrationForm(FlaskForm):
    """用户注册表单"""
    username = StringField(
        '用户名',
        validators=[
            DataRequired(message='用户名不能为空'),
            Length(min=3, max=20, message='用户名长度需在3-20个字符之间')
        ]
    )
    email = StringField(
        '邮箱',
        validators=[
            DataRequired(message='邮箱不能为空'),
            Email(message='请输入有效的邮箱地址')
        ]
    )
    password = PasswordField(
        '密码',
        validators=[
            DataRequired(message='密码不能为空'),
            Length(min=6, message='密码长度至少6个字符')
        ]
    )
    confirm_password = PasswordField(
        '确认密码',
        validators=[
            DataRequired(message='请确认密码'),
            EqualTo('password', message='两次输入的密码不一致')
        ]
    )
    submit = SubmitField('注册')

    def validate_username(self, username):
        """验证用户名是否已存在"""
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('该用户名已被注册')

    def validate_email(self, email):
        """验证邮箱是否已存在"""
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('该邮箱已被注册')


class LoginForm(FlaskForm):
    """用户登录表单"""
    email = StringField(
        '邮箱',
        validators=[
            DataRequired(message='邮箱不能为空'),
            Email(message='请输入有效的邮箱地址')
        ]
    )
    password = PasswordField(
        '密码',
        validators=[DataRequired(message='密码不能为空')]
    )
    remember = BooleanField('记住我')
    submit = SubmitField('登录')


class PostForm(FlaskForm):
    """帖子表单"""
    title = StringField(
        '标题',
        validators=[
            DataRequired(message='标题不能为空'),
            Length(min=3, max=200, message='标题长度需在3-200个字符之间')
        ]
    )
    content = TextAreaField(
        '内容',
        validators=[
            DataRequired(message='内容不能为空'),
            Length(min=10, message='内容长度至少10个字符')
        ]
    )
    category_id = SelectField(
        '分类',
        coerce=int,
        validators=[DataRequired(message='请选择分类')]
    )
    submit = SubmitField('发布')


class ReplyForm(FlaskForm):
    """回复表单"""
    content = TextAreaField(
        '回复内容',
        validators=[
            DataRequired(message='回复内容不能为空'),
            Length(min=1, max=2000, message='回复长度需在1-2000个字符之间')
        ]
    )
    submit = SubmitField('提交回复')


class ProfileForm(FlaskForm):
    """个人资料表单"""
    username = StringField(
        '用户名',
        validators=[
            DataRequired(message='用户名不能为空'),
            Length(min=3, max=20, message='用户名长度需在3-20个字符之间')
        ]
    )
    email = StringField(
        '邮箱',
        validators=[
            DataRequired(message='邮箱不能为空'),
            Email(message='请输入有效的邮箱地址')
        ]
    )
    bio = StringField(
        '个人简介',
        validators=[Length(max=200, message='简介长度不能超过200个字符')]
    )
    submit = SubmitField('保存')


class PasswordForm(FlaskForm):
    """修改密码表单"""
    old_password = PasswordField(
        '当前密码',
        validators=[DataRequired(message='请输入当前密码')]
    )
    new_password = PasswordField(
        '新密码',
        validators=[
            DataRequired(message='请输入新密码'),
            Length(min=6, message='新密码长度至少6个字符')
        ]
    )
    confirm_password = PasswordField(
        '确认新密码',
        validators=[
            DataRequired(message='请确认新密码'),
            EqualTo('new_password', message='两次输入的密码不一致')
        ]
    )
    submit = SubmitField('修改密码')


class SearchForm(FlaskForm):
    """搜索表单"""
    keyword = StringField(
        '搜索',
        validators=[DataRequired(message='请输入搜索关键词')]
    )
    submit = SubmitField('搜索')


class CategoryForm(FlaskForm):
    """分类表单"""
    name = StringField(
        '分类名称',
        validators=[
            DataRequired(message='分类名称不能为空'),
            Length(min=2, max=50, message='名称长度需在2-50个字符之间')
        ]
    )
    description = StringField(
        '描述',
        validators=[Length(max=200, message='描述长度不能超过200个字符')]
    )
    submit = SubmitField('保存')
