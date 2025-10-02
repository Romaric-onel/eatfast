from django.shortcuts import render, HttpResponse

# Create your views here.
def register(request, *args, **kwargs):
    return render(request, template_name="registration/inscription.html")