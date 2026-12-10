from flask import Blueprint
from application.controllers.BerlinController import BerlinController

BerlinRouter = Blueprint('berlin_controller', __name__)

BerlinRouter.route('/', methods=['GET'])(BerlinController.index)