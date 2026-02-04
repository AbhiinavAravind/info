from django.shortcuts import render
from .forms import ContactForm
from .models import Contact

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            Contact.objects.create(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone']
            )

            return render(request, "thankyou.html", {
                "message": f"Thank you, {form.cleaned_data['full_name']}!"
            })
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})