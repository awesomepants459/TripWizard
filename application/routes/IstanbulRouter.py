from flask import Blueprint
from application.controllers.IstanbulController import IstanbulController

IstanbulRouter = Blueprint('istanbul_controller', __name__)

IstanbulRouter.route('/', methods=['GET'])(IstanbulController.index)