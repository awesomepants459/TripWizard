from flask import render_template

class BarcelonaController:

    def index():
        data = {}

        return render_template('barcelona.html', data=data)
      