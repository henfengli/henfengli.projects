"""
All database models are defined in this module.

所有的数据库模型
"""

from app import db
""" app/home/views: from ..models import db"""

from datetime import datetime

# 管理员表（略，仅一个管理员）
# 默认管理员账号：admin 密码：admin123

# 用户表
class User(db.Model):
    """ app/home/views: from ..models import Users,Goods"""
    """ app/__init__.create_app(): from models import User, Goods, Orders  # 导入模型"""
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True) # 用户ID，主键
    username = db.Column(db.String(100), unique=True, nullable=False) # 用户名
    password = db.Column(db.String(1000), nullable=False) # hash密码
    phone_number = db.Column(db.String(20), nullable=False, unique=True) # 手机号，唯一
    addtime = db.Column(db.DateTime, nullable=False, default=datetime.now) # 注册时间
    # 关系
    orders = db.relationship('Orders', backref='user') # 用户与订单的一对多关系


    def __repr__(self):
        return f'<用户 {self.username}>'

    # 验证密码
    def check_password(self, raw_password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password, raw_password)

# 商品表
class Goods(db.Model):
    id = db.Column(db.Integer, primary_key=True) # 商品ID，主键
    name = db.Column(db.String(200), nullable=False) # 商品名称
    describe = db.Column(db.Text) # 商品描述
    picture = db.Column(db.String(200)) # 商品图片名称
    price = db.Column(db.Float, nullable=False) # 商品价格
    stock = db.Column(db.Integer, nullable=False) # 商品库存
    views_count = db.Column(db.Integer, default=0) # 商品浏览量
    addtime = db.Column(db.DateTime, nullable=False, default=datetime.now)
    # 关系
    orders = db.relationship('Orders', backref='goods') # 商品与订单的一对多关系)
    # 外键
    #cat_id = db.Column(db.Integer, db.ForeignKey('cat.id')) # 商品大分类ID，关联商品大分类表
    #subcat_id = db.Column(db.Integer, db.ForeignKey('subcat.id')) # 商品子分类ID，关联商品子分类表
    def views():
        pass

# (购物车)订单表(订单-用户,订单-商品 多对一)（用户-商品 多对多）
class Orders(db.Model):
    id = db.Column(db.Integer, primary_key=True) # 订单ID，主键
    addtime = db.Column(db.DateTime, nullable=False, index=True, default=datetime.now) # 订单创建时间
    # 外键
    goods_id = db.Column(db.Integer, db.ForeignKey('goods.id')) # 所购商品，关联商品表
    user_id = db.Column(db.Integer, db.ForeignKey('user.id')) # 所属用户，关联用户表

"""
# 购物车表
class Cart(db.Model):
    pass

# 商品大分类表
class Cat(db.Model):
    pass

# 商品字子分类表
class Subcat(db.Model):
    pass
"""