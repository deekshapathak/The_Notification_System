from django.db import models



class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('email' ,'Email'),
        ('sms','SMS'),
        ('whatsapp','WhatsApp'),

    ]


    type = models.CharField(max_length=20,choices = NOTIFICATION_TYPES)
    recipient = models.CharField(max_length=233)
    message = models.TextField()
    subject = models.CharField(max_length=222,blank=True, null = True)
    status = models.CharField(max_length=50,default='pending')
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.type} to {self.recipient}"
