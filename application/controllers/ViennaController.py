from flask import render_template

class ViennaController:

    def index():
        data = {}

        return render_template('vienna.html', data=data)
      