from flask import Blueprint
from application.controllers.RomeController import RomeController

RomeRouter = Blueprint('rome_controller', __name__)

RomeRouter.route('/', methods=['GET'])(RomeController.index)