from flask import render_template

class AmsterdamController:

    def index():
        data = {}

        return render_template('amsterdam.html', data=data)
      