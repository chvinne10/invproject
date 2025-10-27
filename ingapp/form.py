from django import forms
from .models import product 
class productForm(forms.ModelForm):
    class Meta:
        model=product
        fields="__all__"  
        lables={
            'product_id':'Product ID', 
            'name':'Product Name',
            'sku':'SKU',
            'price':'Price',
            'quantity':'Quantity',
            'supplier':'Supplier',
        }  
        widgets={
            'product_id':forms.NumberInput(attrs={'class':'form-control'}),
            'name':forms.TextInput(attrs={'class':'form-control'}), 
            'sku':forms.TextInput(attrs={'class':'form-control'}),
            'price':forms.NumberInput(attrs={'class':'form-control'}),
            'quantity':forms.NumberInput(attrs={'class':'form-control'}),
            'supplier':forms.TextInput(attrs={'class':'form-control'}),
        }

