from flask import Blueprint
from application.controllers.AmsterdamController import AmsterdamController

AmsterdamRouter = Blueprint('amsterdam_controller', __name__)

AmsterdamRouter.route('/', methods=['GET'])(AmsterdamController.index)