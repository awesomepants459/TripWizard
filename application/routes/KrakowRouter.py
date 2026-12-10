from flask import Blueprint
from application.controllers.KrakowController import KrakowController

KrakowRouter = Blueprint('krakow_controller', __name__)

KrakowRouter.route('/', methods=['GET'])(KrakowController.index)