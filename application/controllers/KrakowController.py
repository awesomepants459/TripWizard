from flask import render_template

class KrakowController:

    def index():
        data = {}

        return render_template('krakow.html', data=data)
      