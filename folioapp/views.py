from django.shortcuts import render, redirect

# Create your views here.

def home(request):
    return render(request, 'index.html')

def portfolio(request):
    return render(request, 'portfolio-details.html')

def service(request):
    return render(request, 'service-details.html')

def starter(request):
    return render(request, 'starter-page.html')

def contact(request):
    if request.method == 'POST':
        # Handle form submission here (e.g., save data, send email, etc.)
        return redirect('index')  # Redirect to the home page after processing the form
    return render(request, 'contact.html')