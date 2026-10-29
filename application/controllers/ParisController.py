from flask import render_template

class ParisController:

    def index():
        data = {}

        return render_template('paris.html', data=data)
      