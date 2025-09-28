from flask import Flask, jsonify, request, abort, make_response

app = Flask(__name__)

# In-memory user store: id (int) -> user dict
users = {}
next_id = 1


def _get_next_id():
    global next_id
    nid = next_id
    next_id += 1
    return nid


@app.errorhandler(400)
def bad_request(error):
    return make_response(jsonify({'error': 'Bad Request', 'message': str(error)}), 400)


@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not Found', 'message': str(error)}), 404)


@app.route('/users', methods=['GET'])
def list_users():
    """Return a list of all users."""
    return jsonify(list(users.values()))


@app.route('/', methods=['GET'])
def index():
    """Root endpoint with basic guidance to avoid 404 when visiting the base URL."""
    return jsonify({
        'message': 'Users API running. Use /users to list or create users. GET /health for status.'
    })


@app.route('/health', methods=['GET'])
def health():
    """Simple healthcheck endpoint."""
    return jsonify({'status': 'ok'})


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        abort(404, description=f'User {user_id} not found')
    return jsonify(user)


@app.route('/users', methods=['POST'])
def create_user():
    if not request.is_json:
        abort(400, description='Request must be JSON')
    payload = request.get_json()
    # minimal validation
    name = payload.get('name')
    email = payload.get('email')
    if not name or not email:
        abort(400, description='`name` and `email` are required')

    user_id = _get_next_id()
    user = {'id': user_id, 'name': name, 'email': email}
    # allow optional fields
    for k, v in payload.items():
        if k not in user:
            user[k] = v

    users[user_id] = user
    return make_response(jsonify(user), 201)


@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if not request.is_json:
        abort(400, description='Request must be JSON')
    user = users.get(user_id)
    if not user:
        abort(404, description=f'User {user_id} not found')
    payload = request.get_json()
    # update allowed fields
    for field in ('name', 'email'):
        if field in payload:
            user[field] = payload[field]
    # merge other fields
    for k, v in payload.items():
        if k not in ('id',):
            user[k] = v

    users[user_id] = user
    return jsonify(user)


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = users.pop(user_id, None)
    if not user:
        abort(404, description=f'User {user_id} not found')
    return jsonify({'result': True, 'deleted': user})


if __name__ == '__main__':
    # Run the app in debug for local development
    app.run(host='127.0.0.1', port=5000, debug=True)
