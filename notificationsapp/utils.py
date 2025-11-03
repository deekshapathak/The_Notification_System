from django.core.mail import EmailMessage


def send_email_notification(subject,message,recipient):
    try:
        email = EmailMessage(subject,message, to = [recipient])
        email.send()
        return True

    except Exception as e:
        print("email erroer",e)
        return False



def send_sms_notification(message,recipient):
    # here we are passsing the dummy data later on we can intregate Twillio
    print(f"SMS send to {recipient}:{message}")
    return True



def send_whasapp_notification(message,recipient):
    # dummy data later whatapp api

    print(f"whatssapp message send to {recipient}:{message}")

    return True
