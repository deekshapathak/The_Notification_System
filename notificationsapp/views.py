from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Notification
from .serializers import NotificationSerializer
from .utils import send_email_notification,send_whasapp_notification,send_sms_notification



class SendNotificationApiView(APIView):
    def post(self,request):
        serializer = NotificationSerializer(data=request.data)
        if serializer.is_valid():
            notif = serializer.save()

            success = False
            if notif.type =='email':
                success=send_email_notification(notif.subject, notif.message, notif.recipient)

            elif notif.type =='sms':
                success = send_sms_notification(notif.message, notif.recipient)

            elif notif.type =='whatapp':
                success = send_whasapp_notification(notif.message,notif.recipient)


            notif.status = 'sent' if success else 'failed'
            notif.save()


            return Response({
                'message': f'{notif.type.capitalize()} notification sent successfully' if success else 'Failed to send notification',
                'data': NotificationSerializer(notif).data
            }, status=status.HTTP_200_OK)



        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
