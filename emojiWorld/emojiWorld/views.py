from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'emoji_map.html')

def submit(request):
    card = request.GET.get('emoji-card',"none")
    if card != "none":
        return HttpResponse('''<div> the selected emoji is:''' + card + ''' </div>''') 
    else:
        return render(request,'emoji_map.html')

