from flask import Blueprint
from application.controllers.Man_Survey1Controller import Man_Survey1Controller

Man_Survey1Router = Blueprint('man_survey1_controller', __name__)

Man_Survey1Router.route('/', methods=['GET'])(Man_Survey1Controller.index)