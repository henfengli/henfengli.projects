
from flask import Blueprint, render_template, request, session, redirect, url_for, make_response, flash
from wtforms import form

from .forms import RegisterForm, LoginForm
from ..models import db, User, Goods

home = Blueprint('home', __name__, url_prefix='/home/')
"""app/__init__.create_app(): from .home.views import home"""

# 首页路由
@home.route("/")
@home.route('/index/')
def index():
    if "user_id" in session: # 已登录才可进入首页
        user_id = session['user_id']
        index_goods= Goods.query.filter(Goods.views_count>=1).order_by(Goods.addtime.desc()).limit(12).all() # 首页展示商品（热度大于1按时间降序的所有记录的列表）        
        return render_template("home/index.html", index_goods=index_goods)
    else:
        return redirect(url_for("home.register"))


# 注册页面路由
@home.route('/register/', methods=['GET', 'POST'])
def register():
    if "user_id" in session: # 如果用户已登录，重定向到首页 
        return redirect(url_for("home.index")) # redirect()生成重定向响应，重定向到指定URL；url_for("home.index"）根据视图函数名称index生成对应的URL“/home/index/”
    form = RegisterForm(request.form) # 创建注册表单实例
    
     # 处理注册表单的提交
    if form.validate_on_submit(): # 等效request.method in ('POST', 'PUT', 'PATCH', 'DELETE') 有表单提交and form.validate()；form.validate()验证数据是否符合要求；
        data = form.data # 获取表单数据
        # 密码哈希
        from werkzeug.security import generate_password_hash
        hash_password = generate_password_hash(data["password"]) 
        # 赋值入数据库
        user = User(
            username=data["username"],
            phone_number=data["phone_number"],
            password=hash_password
            )
        db.session.add(user)
        db.session.commit()

        return redirect(url_for("home.index")) # 注册成功后重定向到首页

    return render_template("home/register.html",form=form)


# 登录页面路由
@home.route('/login/', methods=['GET', 'POST'])
def login():
    if "user_id" in session:
        return redirect(url_for("home.index"))
    form = LoginForm(request.form)
    if form.validate_on_submit():  # 处理提交到本路径的登录表单
        data = form.data
        # 手机号验证（略，待添加）
        # 用户名和密码验证
        user = User.query.filter_by(username=data["username"]).first()
        """if session.get('image').lower() != form.verify_code.data.lower(): # 判断验证码
            flash("验证码错误",'err')
            return render_template("home/login.html", form=form)"""
        if user and user.check_password(data["password"]):
            session['user_id'] = user.id  # 将用户ID和username存储在session中，表示用户已登录
            session["username"] = user.username
            return redirect(url_for("home.index"))
        elif not user:
           flash("用户名不存在!","err") # 消息闪现
        else:
            flash("密码错误!","err")        
    return render_template("home/login.html", form=form)

# 退出登录路由
@home.route('/logout/', methods=['GET','POST'])
def logout():
    session.pop("user_id", None) # 删除自定义session中的user_id，退出登录(或者使用session.clear()清除所有session数据)
    session.pop("username", None)
    response = make_response(redirect(url_for("home.login"))) # 重定向到登录页面
    response.delete_cookie("session") # 删除浏览器session cookie
    return redirect(url_for("home.login"))

# 商品详情页路由
@home.route('/goods/<goods_id>')
def goods_detail(goods_id):
    goods = Goods.query.filter_by(id=goods_id)
    return render_template("/home/goods_detail.html",goods=goods)

# 个人信息页路由
@home.route('/my_info/')
def my_info():
    user_id= session['user_id']
    username = session['username']
    return render_template('/home/my_info.html',username=username)