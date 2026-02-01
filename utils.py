import vk_api
from vk_api.utils import get_random_id

import config

vk_session = vk_api.VkApi(token=config.token)
vk = vk_session.get_api()
USER_ID = 736638560


def send_message(name, email, msg):
    msg_id = get_random_id()
    data = f"MESSAGE: {msg_id}\n" \
           f"USER_NAME: {name}\n" \
           f"USER_EMAIL: {email}\n" \
           f"TEXT: {msg}"
    vk.messages.send(user_id=USER_ID, message=data, random_id=msg_id)
