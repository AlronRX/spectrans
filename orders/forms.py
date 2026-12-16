import re
import uuid

from django import forms
from django.utils import timezone
from .models import Order


class OrderForm(forms.ModelForm):
    submission = forms.UUIDField(widget=forms.HiddenInput, initial=uuid.uuid4, required=False)
    duration = forms.DateField(
        label="Дата начала аренды", required=False,
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
    )

    class Meta:
        model = Order
        fields = ['name', 'email', 'phone', 'service', 'purpose', 'duration', 'location', 'comment', 'consent']

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Иванов Иван / ООО Ромашка'}),
            'email': forms.EmailInput(attrs={'placeholder': 'example@mail.ru'}),
            'phone': forms.TextInput(attrs={'placeholder': '+7 (999) 123-45-67'}),
            'purpose': forms.Textarea(attrs={'rows': 3}),
            'location': forms.TextInput(attrs={'placeholder': 'Например: г. Якутск, ул. Ленина 1'}),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['service'].queryset = self.fields['service'].queryset.filter(is_active=True)
        self.fields['duration'].widget.attrs['min'] = timezone.localdate().isoformat()
        self.fields['consent'].required = True
        self.fields['name'].widget.attrs.update(autocomplete='name')
        self.fields['email'].widget.attrs.update(autocomplete='email')
        self.fields['phone'].widget.attrs.update(autocomplete='tel', inputmode='tel')
        self.fields['phone'].widget.input_type = 'tel'
        self.fields['location'].label = 'Адрес или район работ'
        self.fields['purpose'].label = 'Техника и цель аренды'
        self.fields['service'].empty_label = "Выберите услугу"

    def clean_duration(self):
        day = self.cleaned_data.get('duration')
        if day and day < timezone.localdate():
            raise forms.ValidationError("Выберите сегодняшнюю или будущую дату.")
        return day.isoformat() if day else ""

    def clean_submission(self):
        return self.cleaned_data["submission"] or uuid.uuid4()

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        digits = ''.join(filter(str.isdigit, phone))
        valid_format = re.fullmatch(r"\+?[0-9() -]+", phone)
        valid_digits = re.fullmatch(r"7[0-9]{10}" if phone.startswith("+") else r"[78]?[0-9]{10}", digits)
        if not valid_format or not valid_digits:
            raise forms.ValidationError("Пожалуйста, введите корректный номер телефона.")
        return phone
