from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import plan, ContactThread, ContactMessage
# Create your views here.

def welcome(request):
    return render(request, "welcome.html")

def view_plan(request):
    plans = plan.objects.all()
    return render(request, "plans.html", {'plans': plans})

def plan_details(request, id):
    selected_plan = get_object_or_404(plan, id=id)
    return render(request, 'plan_details.html', {'plan': selected_plan})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message_text = request.POST.get('message')
        subject = request.POST.get('subject') or 'Contact message'

        if not (name and email and message_text):
            messages.error(request, 'Please fill in all required fields.')
            return redirect('contact')

        thread = ContactThread.objects.create(name=name, email=email, subject=subject)
        ContactMessage.objects.create(thread=thread, sender='user', message=message_text)
        messages.success(request, 'Your message has been sent. We will reply soon.')
        return redirect('contact_thread', token=thread.token)

    return render(request, 'contact.html')


def contact_thread(request, token):
    thread = get_object_or_404(ContactThread, token=token)
    if request.method == 'POST':
        reply_text = request.POST.get('message')
        if reply_text:
            ContactMessage.objects.create(thread=thread, sender='user', message=reply_text)
            return redirect('contact_thread', token=thread.token)

    messages_qs = thread.messages.select_related(None).all()
    return render(request, 'contact_thread.html', { 'thread': thread, 'messages': messages_qs })