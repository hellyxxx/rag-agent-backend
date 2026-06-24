
from data_base.models import Message
from data_base.engine import session

def add_message(role: str, content: str):
    msg = Message(role=role, content=content)
    session.add(msg)
    session.commit()

def get_all_messages():
    messages = session.query(Message).all()
    result = []
    for msg in messages:
        result.append(msg.to_dict())
    return result

def get_last_messages(n=100):
    sort_by_id = Message.id.desc()
    return session.query(Message).order_by(sort_by_id).limit(n).all()

def load_data_to_db(n=100):
    messages = get_last_messages(n)
    messages.reverse()
    result = []
    for mgs in messages:
        result.append(
            {'role': mgs.role, 'content': mgs.content}
        )
    return result

