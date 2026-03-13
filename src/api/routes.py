# HTTP endpoints (thin layer)
from flask import Blueprint

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health():
    return {'status': 'ok'}
