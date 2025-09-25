from django.urls import path
from .views import RegisterDeviceView, SendTestPushView, TopicSubscribeView, TopicSendView

urlpatterns = [
    path("register/", RegisterDeviceView.as_view(), name="notifications-register"),
    path("send-test/", SendTestPushView.as_view(), name="notifications-send-test"),
    path("topic/subscribe/", TopicSubscribeView.as_view(), name="notifications-topic-subscribe"),
    path("topic/send/", TopicSendView.as_view(), name="notifications-topic-send"),
]
