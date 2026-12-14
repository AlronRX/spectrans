from django import forms
from django.utils import timezone
from .models import Order

class OrderForm(forms.ModelForm):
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
        self.fields['purpose'].label = 'Техника и цель аренды'
        self.fields['service'].empty_label = "Выберите услугу"    

    def clean_duration(self):
        day = self.cleaned_data.get('duration')
        if day and day < timezone.localdate():
            raise forms.ValidationError("Выберите сегодняшнюю или будущую дату.")
        return day.isoformat() if day else ""

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 10:
            raise forms.ValidationError("Пожалуйста, введите корректный номер телефона.")
        return phone
        
    def clean_consent(self):
        consent = self.cleaned_data.get('consent')
        if not consent:
            raise forms.ValidationError("Вы должны согласиться с политикой конфиденциальности.")
        return consent