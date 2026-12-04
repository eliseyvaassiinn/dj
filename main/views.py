import random
from datetime import datetime

from django.shortcuts import render


def home(request):
    quotes = [
        "The secret of getting ahead is getting started. — Mark Twain",
        "Believe you can and you're halfway there. — Theodore Roosevelt",
        "It always seems impossible until it's done. — Nelson Mandela",
        "Stay hungry, stay foolish. — Steve Jobs",
    ]

    days = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]

    context = {
        "day": days[datetime.today().weekday()],
        "quote": random.choice(quotes),
    }

    return render(request, "main/home.html", context)