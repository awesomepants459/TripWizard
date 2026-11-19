from flask import Blueprint
from application.controllers.BarcelonaController import BarcelonaController

BarcelonaRouter = Blueprint('barcelona_controller', __name__)

BarcelonaRouter.route('/', methods=['GET'])(BarcelonaController.index)