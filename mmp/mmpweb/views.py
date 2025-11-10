from django.shortcuts import render, redirect
from mmpweb.models import Contactus
from django.core.mail import send_mail

def Aboutme(request):
    return render(request, "Aboutme.html")

def home(request):
    return render(request, "home.html")

def FAQ(request):
    return render(request, "FAQ.html")

def myapproach(request):
    return render(request, "myapproach.html")

def Contactus_view(request):
    if request.method == "POST":
        name = request.POST.get("Name")
        email = request.POST.get("Email")
        subject = request.POST.get("Subject")
        message = request.POST.get("Message")

        contact = Contactus(Name=name, Email=email, Subject=subject, Message=message)
        contact.save()
    
    
        # 2. Send an email to the admin
        subject = "📩 New Contact Form Submission"
        message_body = f"""
        You have a new contact request:
        
        Subject:{subject}
        Name: {name}
        Email: {email}
        Message: {message}
        
        """

        send_mail(
            subject,
            message_body,
            "kom22it@student.mes.ac.in",            # FROM email
            ["kom22it@student.mes.ac.in"],       # TO email
            fail_silently=False,
        )    

    return render(request, "Contactus.html")

def recent(request):
    return render(request,"recent.html")

def investment(request):
    return render(request,"investment.html")
