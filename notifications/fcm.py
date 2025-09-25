from firebase_admin import messaging

def send_to_token(token: str, title: str, body: str, data: dict | None = None):
    message = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        token=token,
        data=data or {},
        android=messaging.AndroidConfig(
            priority="high",
            notification=messaging.AndroidNotification(
                channel_id="default", sound="default"
            ),
        ),
        apns=messaging.APNSConfig(
            payload=messaging.APNSPayload(
                aps=messaging.Aps(sound="default")
            )
        ),
        webpush=messaging.WebpushConfig(headers={"Urgency": "high"}),
    )
    return messaging.send(message)

def send_multicast(tokens: list[str], title: str, body: str, data: dict | None = None):
    if not tokens:
        return None
    message = messaging.MulticastMessage(
        notification=messaging.Notification(title=title, body=body),
        tokens=tokens,
        data=data or {},
    )
    return messaging.send_multicast(message)

def subscribe_tokens(tokens: list[str], topic: str):
    return messaging.subscribe_to_topic(tokens, topic)

def send_to_topic(topic: str, title: str, body: str, data: dict | None = None):
    message = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        topic=topic,
        data=data or {},
    )
    return messaging.send(message)
