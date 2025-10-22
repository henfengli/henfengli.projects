import os

# 数据库配置
class Config:
    """ app/__init__/create_app(): from config import Config """
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_secret_key' # 从操作系统的环境变量中读取 SECRET_KEY 的值,防止敏感信息硬编码

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:X08167211x@localhost/flask_51' # 数据库连接URI
    SQLALCHEMY_TRACK_MODIFICATIONS = False #禁用对象修改追踪