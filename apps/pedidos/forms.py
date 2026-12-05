from django import forms
from produtos.models import Categoria


class EncomendaForm(forms.Form):

    nome = forms.CharField(
        max_length=100,
        label='Nome',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Seu nome'
        })
    )

    telefone = forms.CharField(
        max_length=20,
        label='WhatsApp',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Seu telefone com DDD'
        })
    )

    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        empty_label='Selecione uma categoria',
        label='Tipo de doce',
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    descricao = forms.CharField(
        label='Descrição da encomenda',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Descreva como gostaria do seu doce...',
            'rows': 4
        })
    )

    quantidade = forms.CharField(
        max_length=100,
        label='Quantidade ou tamanho',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex.: bolo de 2 kg ou 50 brigadeiros'
        })
    )

    data_desejada = forms.DateField(
        label='Data desejada',
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )

    imagem_referencia = forms.ImageField(
        label='Foto de referência (opcional)',
        required=False,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control'
        })
    )