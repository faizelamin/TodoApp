from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db=SQLAlchemy()

def create_app():
    app=Flask(__name__,template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///todo.db'

    db.init_app(app)
    from Routes import register_routes
    register_routes(app,db)
    migrate=Migrate(app,db)
    with app.app_context():
      from models import person,Todo
      db.create_all()
      print ("Database:",db.engine.url)
      print("Database path:",db.engine.url.database)
    return app