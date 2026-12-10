from flask import render_template

class MunichController:

    def index():
        data = {}

        return render_template('munich.html', data=data)
      