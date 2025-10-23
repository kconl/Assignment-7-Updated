from flask import Flask, render_template, request

from DAL import *

app = Flask(__name__)

@app.route('/')
@app.route('/index')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    mList=getAllProjects()
    return render_template('projects.html',message=mList)


@app.route("/add", methods=["GET","POST"]) # Decorator - Now
def add():
    if request.method == "GET":  # When you first visit the page

        # C1) Run a method called getAllMovies().  Instaniation is not needed.
        mList=getAllProjects()
        return render_template('add.html',message=mList)

    elif request.method == "POST": # When you fill out the form and click SUBMIT
        # C1) Run a method called getAllMovies().  Instaniation is not needed.
        mList=getAllProjects()

        # Get the value from the form object called "movtitle" (it is a textbox)
        Title = request.form.get("title", 0)

        # Get the value from the form object called "movyear" (it is a textbox)
        # This is an INTEGER. Quick, change it from TEXT to INTEGER using int() function
        Description = request.form.get("desc", 0)

        # Get the value from the form object called "movtitle" (it is a textbox)
        ImageName = request.form.get("ImageName", 0)

        # Run the function called saveProjectsDB passing the method the title of the project
        #   and the year the project was release
        saveProjectsDB(Title, Description, ImageName)

        # C1) Run a method called getAllProjects().  Instaniation is not needed.
        mList=getAllProjects()

        #Return the template index.html but pass it the list of projects
        # stored in the variable mList
        return render_template('add.html',message=mList )

    else:
        # How could it have not been a GET or POST? I have no idea how that could have happened.
        return render_template('add.html',message='Something went wrong.')


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)