from flask import render_template

class LisbonController:

    def index():
        data = {}

        return render_template('lisbon.html', data=data)
      