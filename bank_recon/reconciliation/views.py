import pandas as pd
from django.shortcuts import render
from .forms import UploadFileForm
from .models import Transaction

def upload_file(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            df = pd.read_excel(file)

            for _, row in df.iterrows():
                Transaction.objects.create(
                    date=row['Date'],
                    amount=row['Amount'],
                    type=row['Type'],
                    description=row['Description'],
                    source=row['Source']
                )

    else:
        form = UploadFileForm()

 
   return render(request, 'upload.html', {'form': form})
   from .utils import match_transactions

def dashboard(request):
    matched, unmatched = match_transactions()

    return render(request, 'dashboard.html', {
        'matched': matched,
        'unmatched': unmatched
    })
