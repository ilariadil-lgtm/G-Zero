from django import forms
from .models import Project, TimeLog

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title', 'client', 'description', 'start_date', 'deadline', 
            'estimated_hours', 'total_price', 'amount_paid', 'status'
        ]
        labels = {
            'title': 'Titolo del Progetto',
            'client': 'Cliente',
            'description': 'Descrizione',
            'start_date': 'Data Inizio',
            'deadline': 'Scadenza',
            'estimated_hours': 'Ore Stimate',
            'total_price': 'Prezzo Totale (€)',
            'amount_paid': 'Importo Già Pagato (€)',
            'status': 'Stato del Progetto',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Es. Redesign Sito Web'}),
            'client': forms.TextInput(attrs={'placeholder': 'Nome del cliente o azienda'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Dettagli del progetto...'}),
            'start_date': forms.DateInput(attrs={'type': 'text', 'placeholder': 'GG/MM/AAAA'}, format='%d/%m/%Y'),
            'deadline': forms.DateInput(attrs={'type': 'text', 'placeholder': 'GG/MM/AAAA'}, format='%d/%m/%Y'),
            'estimated_hours': forms.TextInput(attrs={'placeholder': '0', 'type': 'text'}),
            'total_price': forms.TextInput(attrs={'placeholder': '0.00', 'type': 'text'}),
            'amount_paid': forms.TextInput(attrs={'placeholder': '0.00', 'type': 'text'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['start_date'].input_formats = ['%d/%m/%Y', '%d-%m-%Y', '%d %m %Y', '%Y-%m-%d']
        self.fields['deadline'].input_formats = ['%d/%m/%Y', '%d-%m-%Y', '%d %m %Y', '%Y-%m-%d']

class TimeLogForm(forms.ModelForm):
    class Meta:
        model = TimeLog
        fields = ['project', 'date', 'hours', 'description']
        labels = {
            'project': 'Progetto',
            'date': 'Data',
            'hours': 'Durata (Ore)',
            'description': 'Attività Svolta',
        }
        widgets = {
            'project': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'hours': forms.TextInput(attrs={'placeholder': '0.5', 'type': 'text'}),
            'description': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Cosa hai fatto?'}),
        }

from .models import Material

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['project', 'name', 'file', 'url', 'notes']
        labels = {
            'project': 'Progetto',
            'name': 'Nome File',
            'file': 'Carica File',
            'url': 'Link Esterno (Opzionale)',
            'notes': 'Note aggiuntive (Opzionale)',
        }
        widgets = {
            'project': forms.Select(attrs={'class': 'form-select custom-select py-3'}),
            'name': forms.TextInput(attrs={'class': 'form-control py-3', 'placeholder': 'Es. Briefing, Mockup...'}),
            'url': forms.URLInput(attrs={'class': 'form-control py-3 border-start-0 ps-0', 'placeholder': 'https://...'}),
            'file': forms.FileInput(attrs={'class': 'form-control py-3'}),
            'notes': forms.Textarea(attrs={'class': 'form-control py-3', 'rows': 3, 'placeholder': 'Inserisci eventuali annotazioni o descrizioni...'}),
        }

from .models import ProjectPhase

class ProjectPhaseForm(forms.ModelForm):
    class Meta:
        model = ProjectPhase
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nuova fase...', 
                'class': 'form-control rounded-pill text-white shadow-none',
                'style': 'background-color: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1);'
            }),
        }
