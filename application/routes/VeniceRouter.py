from flask import Blueprint
from application.controllers.VeniceController import VeniceController

VeniceRouter = Blueprint('venice_controller', __name__)

VeniceRouter.route('/', methods=['GET'])(VeniceController.index)