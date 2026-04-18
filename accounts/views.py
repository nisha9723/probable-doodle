from django.shortcuts import render, redirect

def register(request):
    # if post request, post request in this view means, user is trying to submit registration form
    if request.method == "POST":
        print("this is post request", request.POST)
        
        return redirect("home_page")

        # if get request, give the registration page
    return render(request, "accounts/register.html")
   
