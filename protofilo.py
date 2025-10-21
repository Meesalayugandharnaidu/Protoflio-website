from flask import Flask,render_template

app=Flask(__name__)

@app.route('/')
def Home():
    return render_template('home.html')
@app.route('/about')
def About():
    return render_template('about.html')

@app.route('/skills')
def Skills():
    return render_template('skills.html')

@app.route('/project')
def Project():
    return render_template('project.html')










if __name__=="__main__":
      app.run(debug=True)