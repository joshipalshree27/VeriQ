import hashlib, uuid

SESSIONS = {}

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

def create_session(user_id):
    token = str(uuid.uuid4())
    SESSIONS[token] = user_id
    return token

def get_user(token):
    return SESSIONS.get(token)
