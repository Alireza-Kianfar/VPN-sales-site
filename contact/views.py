from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.

def contact(request):
    return render(request, "contact.html")



def ticket_app(request):
    title = request.GET.get('title')
    description = request.GET.get('description')
    priority = request.GET.get('priority', 'low')

    if title and description:
        Ticket.objects.create(
            title=title,
            description=description,
            priority=priority,
            situation=False
        )
        messages.success(request, "✅ Ticket created successfully!")
        return redirect('welcome_ticket')
    else:
        messages.error(request, "❌ Title and description are required!")
        return render(request, 'ticket_app.html'
        )