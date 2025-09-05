import logging
import time

# Create your views here.
from django.views.generic.base import View
from rest_framework.viewsets import GenericViewSet
from rest_framework import status
from rest_framework.response import Response

from webhook.utils import format_data, push_event

logger = logging.getLogger('default')


class PingView(View):
    def get(self, request):
        return Response("Pong", status=status.HTTP_200_OK)


class WebhookView(GenericViewSet):
    def create(self, request, *args, **kwargs):
        logger.info(f"request data: {request.data}")
        data = format_data(request.data)
        push_event(data)
        return Response("OK", status=status.HTTP_200_OK)

