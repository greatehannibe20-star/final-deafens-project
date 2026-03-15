from django.shortcuts import render

# Create your views here.
def dashbored_list(request):
    return render(request, 'dashbored/dashbored_list.html')