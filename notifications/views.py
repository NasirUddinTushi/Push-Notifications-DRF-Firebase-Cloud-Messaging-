from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.utils import timezone

from .models import Device
from .serializers import DeviceSerializer
from .fcm import send_to_token, send_to_topic, subscribe_tokens

class RegisterDeviceView(APIView):
   
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        ser = DeviceSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        token = ser.validated_data["token"]
        platform = ser.validated_data["platform"]

        device, created = Device.objects.get_or_create(
            token=token,
            defaults={
                "platform": platform,
                "user": request.user if request.user.is_authenticated else None,
            },
        )
        if not created:
            if request.user.is_authenticated and device.user != request.user:
                device.user = request.user
            if device.platform != platform:
                device.platform = platform
            device.last_seen = timezone.now()
            device.save()

        return Response({"ok": True, "created": created}, status=status.HTTP_200_OK)

class SendTestPushView(APIView):
   
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        token = request.data.get("token")
        title = request.data.get("title", "Test")
        body = request.data.get("body", "Hello from mrsdh2023")
        if not token:
            return Response({"detail": "token required"}, status=400)
        try:
            resp = send_to_token(token, title, body, data={"click_action": "OPEN_APP"})
            return Response({"message_id": resp})
        except Exception as e:
            return Response({"error": str(e)}, status=400)

class TopicSubscribeView(APIView):
    
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        topic = request.data.get("topic")
        tokens = request.data.get("tokens", [])
        if not topic or not tokens:
            return Response({"detail": "topic & tokens required"}, status=400)
        resp = subscribe_tokens(tokens, topic)
        return Response({"success_count": resp.success_count, "failure_count": resp.failure_count})

class TopicSendView(APIView):
   
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        topic = request.data.get("topic")
        title = request.data.get("title", "Update")
        body = request.data.get("body", "")
        if not topic:
            return Response({"detail": "topic required"}, status=400)
        try:
            resp = send_to_topic(topic, title, body)
            return Response({"message_id": resp})
        except Exception as e:
            return Response({"error": str(e)}, status=400)
