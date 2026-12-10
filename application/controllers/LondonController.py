from flask import render_template

class LondonController:

    def index():
        data = {}

        return render_template('london.html', data=data)
      