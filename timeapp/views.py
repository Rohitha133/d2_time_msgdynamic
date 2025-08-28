from django.shortcuts import render
from datetime import datetime

def display(request):
    d1=datetime.now()
    d=int(d1.strftime('%H'))
    msg='Hi '
    if (d < 12):
        msg += 'Good Morning'
    elif (d < 16):
        msg += 'Good Afternoon'
    elif (d < 21):
        msg += 'Good Evng'
    else:
        msg += 'Good Night'
    dict={'insert_date':d1,'insert_msg':msg}

    return render(request, 'timeapp/time.html', context=dict)