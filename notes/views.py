from django.shortcuts import render
from .models import Note

def index(request):
    notes = Note.objects.all().order_by('-id')
    return render(request, 'notes/index.html', {
        'notes': notes
    })

def add_note(request):
    return render(request, 'notes/add.html')