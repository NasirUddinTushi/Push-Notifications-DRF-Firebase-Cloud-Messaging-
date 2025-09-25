# mrsdh2023 — Firebase Push Notifications (DRF + APIView)

এটা একটা **খুব সহজ**, **মানুষ-বোঝে এমন** Django REST Framework (APIView) প্রজেক্ট, যেখানে Firebase Cloud Messaging (FCM) দিয়ে
push notification পাঠানো দেখানো হয়েছে।

- Project name: **mrsdh2023**
- App name: **notifications**
- Core endpoints (APIView):
  - `POST /api/notifications/register/` — device token save/update
  - `POST /api/notifications/send-test/` — single token এ টেস্ট push
  - `POST /api/notifications/topic/subscribe/` — এক বা একাধিক token কে topic এ যুক্ত করা
  - `POST /api/notifications/topic/send/` — topic এ push পাঠানো

> ⚠️ **Security Note**: আপনার Firebase service account JSON **public এ শেয়ার করবেন না**। leak হয়ে গেলে Google Cloud → IAM → Service Accounts → Keys থেকে key **revoke** করে **new key** নিন।

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.sample .env
# .env ফাইলে FIREBASE_CREDENTIALS_FILE=/absolute/path/to/firebase.json সেট করুন

python manage.py migrate
python manage.py runserver
```

### `.env`

```
SECRET_KEY=change-me
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
FIREBASE_CREDENTIALS_FILE=/abs/path/to/firebase.json
CORS_ALLOW_ALL_ORIGINS=True
```

## API Examples (curl)

**1) Register device**
```bash
curl -X POST http://127.0.0.1:8000/api/notifications/register/   -H "Content-Type: application/json"   -d '{ "token": "FCM_TOKEN_HERE", "platform": "android" }'
```

**2) Send test push to single token**
```bash
curl -X POST http://127.0.0.1:8000/api/notifications/send-test/   -H "Content-Type: application/json"   -d '{ "token": "FCM_TOKEN_HERE", "title": "Hello", "body": "World" }'
```

**3) Subscribe tokens to a topic**
```bash
curl -X POST http://127.0.0.1:8000/api/notifications/topic/subscribe/   -H "Content-Type: application/json"   -d '{ "topic": "news", "tokens": ["TOKEN_1","TOKEN_2"] }'
```

**4) Send to a topic**
```bash
curl -X POST http://127.0.0.1:8000/api/notifications/topic/send/   -H "Content-Type: application/json"   -d '{ "topic": "news", "title": "Breaking", "body": "Update available" }'
```
