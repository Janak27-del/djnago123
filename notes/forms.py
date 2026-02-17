from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
    title = forms.CharField(max_length=100, error_messages={'required': 'Please enter a title'})
    description = forms.CharField(widget=forms.Textarea(), error_messages={'required': 'Please enter a description'})
    
    class Meta:
        model = Note
        fields = ('title', 'description')

    def create(self, validated_data):
        return Note.objects.create(**validated_data)