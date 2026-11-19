from flask import Blueprint
from application.controllers.LondonController import LondonController

LondonRouter = Blueprint('london_controller', __name__)

LondonRouter.route('/', methods=['GET'])(LondonController.index)