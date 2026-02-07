from django.shortcuts import render

from .models import *


def index_view(request):
    togri = None
    notogrilar = None
    message = None

    search = request.GET.get('search')
    if search:
        search = search.lower()
        togrilar = Togri.objects.filter(soz=search)
        if togrilar.exists():
            togri = togrilar.first()
            notogrilar = Notogri.objects.filter(togri=togri)
        else:
            notogrilar = Notogri.objects.filter(soz=search)
            if notogrilar.exists():
                notogri = notogrilar.first()
                togri = notogri.togri
                notogrilar = togri.notogri_set.all()
            else:
                if not search.isalpha():
                    message = "Faqat harflardan iborat so'z kiriting!"
                elif 'h' not in search and 'x' not in search:
                    message = "So'z tarkibida Xx yoki Hh mavjud emas!"
                else:
                    message = "So'z ro'yxatimizda mavjud emas!"


    context = {
        'search': search,
        'togri': togri,
        'notogrilar': notogrilar,
        'message': message
    }
    return render(request, 'index.html', context)
