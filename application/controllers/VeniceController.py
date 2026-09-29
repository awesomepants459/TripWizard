from flask import render_template

class VeniceController:

    def index():
        data = {}

        return render_template('venice.html', data=data)
      