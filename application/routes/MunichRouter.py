from flask import Blueprint
from application.controllers.MunichController import MunichController

MunichRouter = Blueprint('munich_controller', __name__)

MunichRouter.route('/', methods=['GET'])(MunichController.index)