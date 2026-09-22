from flask import Blueprint
from application.controllers.Man_Survey2Controller import Man_Survey2Controller

Man_Survey2Router = Blueprint('man_survey2_controller', __name__)

Man_Survey2Router.route('/', methods=['GET'])(Man_Survey2Controller.index)