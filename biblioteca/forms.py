from django import forms
from django.urls import reverse
from .models import Libro, Autor

class LibroForm(forms.ModelForm):
    autor_existente = forms.ModelChoiceField(
        queryset=Autor.objects.all(),
        required=False,
        label="Selecciona un autor existente",
        empty_label="--- Seleccione un autor ---"
    )
    
    nuevo_autor_nombre = forms.CharField(
        required=False,
        label="Nombre del nuevo autor",
        max_length=100
    )
    
    nuevo_autor_nacionalidad = forms.CharField(
        required=False,
        label="Nacionalidad del nuevo autor",
        max_length=50
    )
    
    nuevo_autor_fecha_nacimiento = forms.DateField(
        required=False,
        label="Fecha de nacimiento (YYYY-MM-DD)",
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Libro
        fields = ["titulo", "anio"]
        labels = {
            "anio": "Año"
        }
        widgets = {
            'anio': forms.NumberInput(attrs={'min': 1000, 'max': 9999}),
        }

    def clean(self):
        cleaned_data = super().clean()
        autor_existente = cleaned_data.get("autor_existente")
        nuevo_autor_nombre = cleaned_data.get("nuevo_autor_nombre")
        
        if not autor_existente and not nuevo_autor_nombre:
            raise forms.ValidationError(
                "Debe seleccionar un autor existente o ingresar uno nuevo."
            )
            
        if nuevo_autor_nombre:
            if not cleaned_data.get("nuevo_autor_nacionalidad"):
                self.add_error('nuevo_autor_nacionalidad', 'Este campo es requerido para un nuevo autor.')
            if not cleaned_data.get("nuevo_autor_fecha_nacimiento"):
                self.add_error('nuevo_autor_fecha_nacimiento', 'Este campo es requerido para un nuevo autor.')
        
        return cleaned_data

    def save(self, commit=True):
        libro = super().save(commit=False)
        autor_existente = self.cleaned_data.get("autor_existente")
        nuevo_autor_nombre = self.cleaned_data.get("nuevo_autor_nombre")
        
        if autor_existente:
            # autor existe
            libro.autor = autor_existente
        elif nuevo_autor_nombre:
            # nuevo autor
            autor = Autor.objects.create(
                nombre=nuevo_autor_nombre,
                nacionalidad=self.cleaned_data.get("nuevo_autor_nacionalidad"),
                fecha_nacimiento=self.cleaned_data.get("nuevo_autor_fecha_nacimiento")
            )
            libro.autor = autor
        
        if commit:
            libro.save()
        return libro

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields["autor_existente"].initial = self.instance.autor