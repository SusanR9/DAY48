from flask import Flask, render_template 
app = Flask(__name__) 
# Sample blog data 
posts = [ 
    {"id": 1, "title": "Introduction to Flask", "content": "Flask is a lightweight Python framework."}, 
    {"id": 2, "title": "Understanding Jinja2", "content": "Jinja2 helps in dynamic templating in Flask."}, 
] 
@app.route('/') 
def home(): 
    return render_template('index.html', posts=posts) 
@app.route('/post/<int:post_id>') 
def post_detail(post_id): 
    post = next((post for post in posts if post["id"] == post_id), None) 
    return render_template('post.html', post=post) 
if __name__ == '__main__': 
    app.run(debug=True)