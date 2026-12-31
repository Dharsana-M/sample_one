from django.shortcuts import render



def home(request):

  return render(request,"home.html")


def tech(request):
    teacher=['anu','nitya','maya','parvathi']
    context={'teachers':teacher}    
    return render(request,"tech.html",context)
