from django.shortcuts import render

def show_main(request):
    context = {
        'app_name': 'CakeBall Shop',
        'npm': '2406437533',
        'name': 'Qoriana Syahwa Maharani',
        'class': 'PBP B',
    }
    return render(request, "main.html", context)
