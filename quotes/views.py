# Alphavantage API key: L8GGRHKJT3XIYWLW

from django.shortcuts import render, redirect
from .models import Stock
from .forms import StockForm
from django.contrib import messages

# Create your views here.
def home(request):
    import requests
    import json

    if request.method == "POST":
        ticker = request.POST['ticker']
        # طلب البيانات من API
        url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={ticker}L&apikey=L8GGRHKJT3XIYWLW"
        api_request = requests.get(url)
        
        try:
            raw_data = json.loads(api_request.content)
            print("Data coming from the website:", raw_data)
            # الدخول لمفتاح Global Quote
            quote = raw_data.get('Global Quote', {})
            # هنا السحر: نعيد تسمية المفاتيح لأسماء بسيطة 
            api = {
                'symbol': quote.get('01. symbol'),
                'open': quote.get('02. open'),
                'high': quote.get('03. high'),
                'low': quote.get('04. low'),
                'price': quote.get('05. price'),
                'volume': quote.get('06. volume'),
                'last_day': quote.get('07. latest trading day'),
                'prev_close': quote.get('08. previous close'),
                'change': quote.get('09. change'),
                'percent': quote.get('10. change percent'),
                }
        except Exception as e:
            api = "Error..."

        return render(request, 'home.html', {'api': api})

    else:
        return render(request, 'home.html', {'ticker': "Enter a Ticker Symbol Above..."})

def about(request):
    return render(request, 'about.html', {})

def add_stock(request):
    import requests
    import json

    if request.method == "POST":
        form = StockForm(request.POST or None)
        if form.is_valid():
            form.save()
            messages.success(request, ("Stock Has Been Added"))
            return redirect('add_stock')
    else:
        ticker = Stock.objects.all()
        output = []
        for ticker_item in ticker:
            url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={ticker_item}L&apikey=L8GGRHKJT3XIYWLW"
            api_request = requests.get(url)
            try:
                raw_data = json.loads(api_request.content)
                # print("Data coming from the website:", raw_data)
                # الدخول لمفتاح Global Quote
                quote = raw_data.get('Global Quote', {})
                # هنا السحر: نعيد تسمية المفاتيح لأسماء بسيطة 
                api = {
                    'symbol': quote.get('01. symbol'),
                    'open': quote.get('02. open'),
                    'high': quote.get('03. high'),
                    'low': quote.get('04. low'),
                    'price': quote.get('05. price'),
                    'volume': quote.get('06. volume'),
                    'last_day': quote.get('07. latest trading day'),
                    'prev_close': quote.get('08. previous close'),
                    'change': quote.get('09. change'),
                    'percent': quote.get('10. change percent'),
                    }
                output.append(api)
            except Exception as e:
                api = "Error..."

        return render(request, 'add_stock.html', {'ticker': ticker, 'output': output})

def delete(request, stock_id):
    item = Stock.objects.get(pk=stock_id)
    item.delete()
    messages.success(request,("Stock Has Been Deleted!."))
    return redirect(delete_stock)

def delete_stock(request):
    ticker = Stock.objects.all()
    return render(request, 'delete_stock.html', {'ticker': ticker})