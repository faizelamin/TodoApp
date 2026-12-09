from app import db 
class person(db.Model):
    __tablename__="people"
    pid = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.Text,nullable=False)
    age = db.Column(db.Integer)
    job = db.Column(db.Text)
    def __repr__(self):
        return f"Person {self.name}, {self.age}, {self.job}"
    
class Todo(db.Model):
        __tablename_="todos"
        id =db.Column(db.Integer,primary_key=True)
        title = db.Column(db.Text,nullable=False)
        description = db.Column(db.Text)

        completed = db.Column(db.Boolean,default=False)

        def __repr__(self):
            return f"Todo {self.title}"