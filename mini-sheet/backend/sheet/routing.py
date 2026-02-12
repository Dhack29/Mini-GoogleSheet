from django.urls import re_path
from .consumers import SheetConsumer

websocket_urlpatterns = [
    re_path(r"ws/sheet/(?P<sheet_id>\w+)/$", SheetConsumer.as_asgi()),
]
