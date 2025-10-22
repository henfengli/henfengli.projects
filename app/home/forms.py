"""
frond-end forms
前台表单
"""

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, TextAreaField
from wtforms.validators import DataRequired, Length, EqualTo, Regexp

# 用户注册表单(验证用户输入的注册信息)
class RegisterForm(FlaskForm):
    """ app/home/views: from .forms import RegisterForm"""
    username = StringField(
        label="用户名 :",
        validators=[
            DataRequired("用户名不能为空 !"),
            Length(min=3, max=15, message="用户名长度在3-15个字符之间 !")
        ],
        description="用户名",
        render_kw={
            "type": "text",
            "placeholder":"请输入用户名",
            "class":"validate-username",
            "size":38,
            }
        )
    phone_number = StringField(
        label="手机号 :",
        validators=[
            DataRequired("手机号不能为空 !"),
            Regexp("1[34578][0-9]{9}", message="手机号格式不正确 !")
        ],
        description="手机号",
        render_kw={
            "type": "text",
            "placeholder":"请输入手机号",
            "size":38,
            }
        )
    password = PasswordField(
        label="密码 :",
        validators=[
            DataRequired("密码不能为空 !")
        ],
        description="密码",
        render_kw={
            "placeholder":"请输入密码",
            "size":38,
            }
        )
    repassword = PasswordField(
        label="确认密码 :",
        validators=[
            DataRequired("请再次输入密码 !"),
            EqualTo("password", message="两次输入的密码不一致 !")
        ],
        description="确认密码",
        render_kw={
            "placeholder":"请再次输入密码",
            "size":38,
            }
        )
    submit = SubmitField(
        "注册",
        render_kw={
            "class":"btn btn-primary btn-block btn-large",
            }
        )
    def validate_username(self, field): # validate_字段名：自定义验证器，表单提交时自动调用。抛出异常则表单标记无效
        from app.models import User
        if User.query.filter_by(username=field.data).first(): # 查询 User 表中 username 等于用户输入值的记录; .first()：返回第一条匹配的记录
            raise ValueError("用户名已存在!")
    
    def validate_phone(self, field):
        from app.models import User
        if User.query.filter_by(phone_number=field.data).first():
            raise ValueError("手机号已被注册 !")


# 用户登录表单
class LoginForm(FlaskForm):
    """ app/home/views: from .forms import LoginForm"""
    username = StringField(
        label="用户名 :",
        validators=[
            DataRequired("用户名不能为空 !"),
            Length(min=3, max=15, message="用户名长度在3-15个字符之间 !")
        ],
        description="用户名",
        render_kw={
            "type": "text",
            "placeholder":"请输入用户名",
            "size":38,
            }
        )
    password = PasswordField(
        label="密码 :",
        validators=[
            DataRequired("密码不能为空 !")
        ],
        description="密码",
        render_kw={
            "placeholder":"请输入密码",
            "size":38,
            }
        )
    submit = SubmitField(
        "登录",
        render_kw={
            "class":"btn btn-primary btn-block btn-large",
            }
        )