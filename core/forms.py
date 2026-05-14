from django import forms

class FilmForm(forms.Form):
    title = forms.CharField(
        label='Title',
        max_length=255,
        widget=forms.TextInput(attrs={"class": "validate"})
    )

    description = forms.CharField(
        label='Description',
        widget=forms.Textarea(attrs={"class": "materialize-textarea"})
    )

    creation_date = forms.DateField(
        label='Date of creation',
        widget=forms.DateInput(attrs={"class": "datepicker"})
    )

    poster = forms.ImageField(
        label='Poster',
        required=False,
        widget=forms.FileInput(attrs={"class": "file-path validate"})
    )

    country = forms.CharField(
        label='Country',
        max_length=100,
        widget=forms.TextInput(attrs={"class": "validate"})
    )