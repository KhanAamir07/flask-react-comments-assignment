from flask import Flask, request, jsonify
from flask_cors import CORS           # ← Add this line
from models import db, Task, Comment
from config import Config

app = Flask(__name__)
CORS(app)                             # ← Enable CORS
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()

# Add Comment
@app.route('/tasks/<int:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    data = request.json
    task = Task.query.get_or_404(task_id)
    comment = Comment(content=data['content'], task=task)
    db.session.add(comment)
    db.session.commit()
    return jsonify({'id': comment.id, 'content': comment.content}), 201

# Get Comments
@app.route('/tasks/<int:task_id>/comments', methods=['GET'])
def get_comments(task_id):
    task = Task.query.get_or_404(task_id)
    comments = [{'id': c.id, 'content': c.content} for c in task.comments]
    return jsonify(comments)

# Update Comment
@app.route('/comments/<int:comment_id>', methods=['PUT'])
def update_comment(comment_id):
    data = request.json
    comment = Comment.query.get_or_404(comment_id)
    comment.content = data['content']
    db.session.commit()
    return jsonify({'id': comment.id, 'content': comment.content})

# Delete Comment
@app.route('/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({'message': 'Deleted successfully'})

# Temporary route to create a default task
@app.route('/create_default_task')
def create_default_task():
    t = Task(title="Default Task")
    db.session.add(t)
    db.session.commit()
    return jsonify({'id': t.id, 'title': t.title})


if __name__ == '__main__':
    app.run(debug=True)
