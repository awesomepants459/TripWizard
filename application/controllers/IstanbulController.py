from flask import render_template

class IstanbulController:

    def index():
        data = {}

        return render_template('istanbul.html', data=data)
      