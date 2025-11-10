from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship


engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    
    orders = relationship('Order', back_populates='user')
    
class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    
    orders = relationship('Order', back_populates='product')
    
class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    
    user = relationship('User', back_populates='orders')
    product = relationship('Product', back_populates='orders')
    
    
Base.metadata.create_all(engine)

user1 = User(name="Alice", email='Alice@example.com')
user2 = User(name='Bob', email='bboy@example.com')

product1 = Product(name='PC', price=2000)
product2 = Product(name='Keyboard', price=80)
product3 = Product(name='Mouse', price=40)

orders1 = Order(user=user1, product = product2, quantity=3)
orders2 = Order(user = user2, product = product1, quantity=2)
orders3 = Order(user=user1, product = product3, quantity = 4)
orders4 = Order(user = user2, product = product2, quantity=1)

session.add_all([user1, user2, product1, product2, product3, orders1, orders2, orders3, orders4])
session.commit()


users = session.query(User).all()
for user in users:
    print(f'User_id: {user.id}, User: {user.name}, Email: {user.email}')
    
products = session.query(Product).all()
for product in products:
    print(f'Product_id: {product.id}, Product: {product.name}, Price: {product.price}')
    
orders = session.query(Order).all()
for order in orders:
    print(f'User_name: {order.user.name}, Product_name: {order.product.name}, Quantity:{order.quantity}')
    
update_price = session.query(Product).filter_by(name='PC').first()
update_price.price = 1500
session.commit()
    
delete_user = session.query(User).filter_by(name='Bob').first()
session.delete(delete_user)
session.commit()