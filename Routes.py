from flask import render_template, request, redirect, url_for
from models import Todo

def register_routes(app, db):
 @app.route('/')
 def home():
    return redirect(url_for('todos'))
 @app.route('/todos')
 def todos():
   search= request.args.get('search', '')
   status= request.args.get('status', 'all')
   sort= request.args.get('sort', 'newest')
   query=Todo.query
   if sort=='oldest':
      query=query.order_by (Todo.id.asc())
   elif sort=='az':
      query=query.order_by(Todo.title.asc())
   else:
      query=query.order_by(Todo.id.desc())      
   if search:
    query =query.filter(
        Todo.title.ilike(f'%{search}%')
    )
   if status == 'completed':
    query=query.filter_by(completed=True)
   elif status == 'pending':
    query =query.filter_by(completed=False)
   all_todos = query.all()
   return render_template(
    'todo.html',todos=all_todos,
    search=search,
    status=status,sort=sort
)
 @app.route('/add_todo',methods=['POST'])
 def add_todo():
    title=request.form.get('title')
    description=request.form.get('description')
    new_todo=Todo(title=title,description=description)
    db.session.add(new_todo)
    db.session.commit()
    return redirect(url_for('todos'))
 @app.route('/complete_todo/<int:todo_id>',methods=['POST'])
 def complete_todo(todo_id):
     todo = Todo.query.get_or_404(todo_id)
     todo.completed =not todo.completed
     db.session.commit()
     return redirect(url_for('todos'))
 @app.route('/edit_todo/<int:todo_id>', methods=['GET','POST'])
 def edit_todo(todo_id):
      todo =Todo.query.get_or_404(todo_id)
      if request.method=='POST':
            todo.title=request.form.get('title')
            todo.description=request.form.get('description')
            db.session.commit()
            return redirect(url_for('todos'))
      return render_template('edit_todo.html',todo=todo)
 @app.route('/delete_todo/<int:todo_id>', methods=['POST'])
 def delete_todo(todo_id):
       todo= Todo.query.get_or_404(todo_id)
       db.session.delete(todo)
       db.session.commit()
       return redirect(url_for('todos'))