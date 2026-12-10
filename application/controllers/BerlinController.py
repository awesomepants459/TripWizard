from flask import render_template

class BerlinController:

    def index():
        data = {}

        return render_template('berlin.html', data=data)
      