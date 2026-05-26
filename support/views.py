from django.shortcuts import render, redirect
from .models import SupportUser

# Adding new user in the table
def add_support_user(request):
    # is user sumbitted the form
    if request.method == "POST":
        # Getting all the details from the form
        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        user_email = request.POST.get('email')
        user_phone = request.POST.get('phone')

        # Saving the details in the database
        SupportUser.objects.create(
            first_name=f_name,
            last_name=l_name,
            email=user_email,
            phone=user_phone
        )
        # After saving, redirect to the table page
        return redirect('support_user_list')

    # If user open normal page, then show the form page
    return render(request, 'add_support_user.html')


# showing the data in the table
def support_user_list(request):
    # Storing all the data from the database to a variable
    all_workers = SupportUser.objects.all()
    
    # Sending the data to the list page
    return render(request, 'support_user_list.html', {'workers': all_workers})