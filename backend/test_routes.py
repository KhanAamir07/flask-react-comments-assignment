import unittest
import json
from routes import app, db, Task, Comment

class CommentTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        with app.app_context():
            db.create_all()
            t = Task(title="Test Task")
            db.session.add(t)
            db.session.commit()
            self.task_id = t.id

    def tearDown(self):
        with app.app_context():
            db.drop_all()

    def test_add_comment(self):
        res = self.app.post(f'/tasks/{self.task_id}/comments', 
                             data=json.dumps({'content':'Hello'}), 
                             content_type='application/json')
        self.assertEqual(res.status_code, 201)

    def test_get_comments(self):
        self.app.post(f'/tasks/{self.task_id}/comments', 
                      data=json.dumps({'content':'Hello'}), 
                      content_type='application/json')
        res = self.app.get(f'/tasks/{self.task_id}/comments')
        data = json.loads(res.data)
        self.assertEqual(len(data),1)

if __name__ == '__main__':
    unittest.main()
