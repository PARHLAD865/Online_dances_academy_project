from django import forms
from adminapp.models import PDFUpload


class PDFUploadForm(forms.ModelForm):
    class Meta:  # ✅ "Meta" hona chahiye
        model = PDFUpload
        fields = ['title', 'pdf_file']
