from flask import Blueprint
from application.controllers.ParisController import ParisController

ParisRouter = Blueprint('paris_controller', __name__)

ParisRouter.route('/', methods=['GET'])(ParisController.index)