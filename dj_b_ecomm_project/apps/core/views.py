from django.shortcuts import render
from . import forms


# Create your views here.
def homepage_view(request):
    return render(request, "home.html")

def about_view(request):
    return render(request, 'about.html')

def contact_view(request):
    if request.method == 'POST':
        form = forms.ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact.html', {
                'form': forms.ContactForm(),  # empty form after saving
                'success': True
            })
    else:
        form = forms.ContactForm()

    # ✅ Always return a response, even for GET
    return render(request, 'contact.html', {'form': form})