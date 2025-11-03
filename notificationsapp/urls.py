from django.urls import path
from .views import SendNotificationApiView


urlpatterns  = [
    path('send/',SendNotificationApiView.as_view(),name='send-notification')
]
