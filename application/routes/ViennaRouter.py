from flask import Blueprint
from application.controllers.ViennaController import ViennaController

ViennaRouter = Blueprint('vienna_controller', __name__)

ViennaRouter.route('/', methods=['GET'])(ViennaController.index)