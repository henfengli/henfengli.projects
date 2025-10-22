"""
主应用文件，初始化 Flask 应用和扩展。
"""
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import pymysql
from flask_migrate import Migrate

from config import Config

db = SQLAlchemy() # 创建SQLAlchemy实例
"""app/models: from app import db"""
migrate = Migrate() # 用于数据库迁移

def create_app():
    app = Flask(
        __name__,
        template_folder="templates",  # 相对于 app/ 的路径
        static_folder="static"        # 可选：静态文件路径
    )

    # 导入配置
    app.config.from_object(Config)

    from .home.views import home
    app.register_blueprint(home) # 注册蓝图home

    db.init_app(app) # 初始化SQLAlchemy实例,绑定Flask应用
    migrate.init_app(app,db) # 初始化Flask-Migrate实例

    with app.app_context():
        from .models import User, Goods, Orders  # 导入模型
        db.create_all()

    @app.route('/',methods=['GET','POST'])
    def index():      
        return  redirect(url_for("home.index"))

    
    # 其他初始化代码（注册蓝图、配置等）
    return app

