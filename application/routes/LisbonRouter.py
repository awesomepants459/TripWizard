from flask import Blueprint
from application.controllers.LisbonController import LisbonController

LisbonRouter = Blueprint('lisbon_controller', __name__)

LisbonRouter.route('/', methods=['GET'])(LisbonController.index)