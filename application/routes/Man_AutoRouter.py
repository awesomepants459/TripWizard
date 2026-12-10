from flask import Blueprint
from application.controllers.Man_AutoController import Man_AutoController

Man_AutoRouter = Blueprint('man_auto_controller', __name__)

Man_AutoRouter.route('/', methods=['GET'])(Man_AutoController.index)