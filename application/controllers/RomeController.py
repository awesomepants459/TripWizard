from flask import render_template

class RomeController:

    def index():
        data = {}

        return render_template('rome.html', data=data)
      