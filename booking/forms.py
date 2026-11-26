from django import forms
from .models import Equipment, Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ("equipment", "start", "end", "purpose")
        widgets = {
            "start": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M"
            ),
            "end": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M"
            ),
        }


class ReservationFilterForm(forms.Form):
    equipment = forms.ModelChoiceField(
        queryset=Equipment.objects.order_by("name"),
        required=False,
        empty_label="Все оборудование",
        label="Оборудование"
    )