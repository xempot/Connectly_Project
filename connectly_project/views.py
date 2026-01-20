from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to Connectly API</h1><p>See /posts/ for API endpoints.</p>")
