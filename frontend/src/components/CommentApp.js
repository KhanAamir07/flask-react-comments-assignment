import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './CommentApp.css'; // CSS file for styling

const CommentApp = () => {
  const [comments, setComments] = useState([]);
  const [newComment, setNewComment] = useState('');
  const taskId = 1; // default task id

  useEffect(() => {
    fetchComments();
  }, []);

  const fetchComments = async () => {
    try {
      const res = await axios.get(`http://127.0.0.1:5000/tasks/${taskId}/comments`);
      setComments(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const addComment = async () => {
    if (!newComment) return;
    try {
      await axios.post(`http://127.0.0.1:5000/tasks/${taskId}/comments`, { content: newComment });
      setNewComment('');
      fetchComments();
    } catch (err) {
      console.error(err);
    }
  };

  const updateComment = async (id) => {
    const updated = prompt('Enter new comment:');
    if (!updated) return;
    try {
      await axios.put(`http://127.0.0.1:5000/comments/${id}`, { content: updated });
      fetchComments();
    } catch (err) {
      console.error(err);
    }
  };

  const deleteComment = async (id) => {
    try {
      await axios.delete(`http://127.0.0.1:5000/comments/${id}`);
      fetchComments();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="comment-container">
      <h2>Task {taskId} Comments</h2>

      <div className="input-box">
        <input
          type="text"
          placeholder="Add a new comment..."
          value={newComment}
          onChange={(e) => setNewComment(e.target.value)}
        />
        <button onClick={addComment}>Add</button>
      </div>

      <ul className="comment-list">
        {comments.map((c) => (
          <li key={c.id}>
            {c.content}
            <div>
              <button onClick={() => updateComment(c.id)} className="edit-btn">Edit</button>
              <button onClick={() => deleteComment(c.id)} className="delete-btn">Delete</button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default CommentApp;
