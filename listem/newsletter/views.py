from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from .forms import SubscriberForm

def subscribe(request):
    if request.method == 'POST':
        form = SubscriberForm(request.POST)
        if form.is_valid():
            subscriber = form.save()
            send_mail(
                subject='Yeni Abone!',
                message=f'Yeni abone: {subscriber.email}',
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            return redirect('thank_you')
        else:
            print(form.errors)  # Hataları terminalde göster
    else:
        form = SubscriberForm()
    return render(request, 'newsletter/signup.html', {'form': form})

def thank_you(request):
    return render(request, 'newsletter/thank_you.html')

