from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    return render(request, 'main/contact.html')

def counter_view(request):
    count = request.session.get('visit_count', 0)
    count += 1
    request.session['visit_count'] = count
    return HttpResponse(f"You visited this page {count} time(s).")
