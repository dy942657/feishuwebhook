from django.urls import re_path

from webhook.views import PingView, WebhookView

urlpatterns = [
    re_path(r'ping/?$', PingView.as_view()),
    re_path(r'webhook/?$', WebhookView.as_view({'post': 'create'})),
]
