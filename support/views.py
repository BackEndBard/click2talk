from django.shortcuts import render, redirect, get_object_or_404
from .models import SupportUser
from django.core.paginator import Paginator # Imported django's built-in paginator method
from django.db.models import Q #For mutli field search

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
    # extracting data of workers from the database
    all_workers = SupportUser.objects.all().order_by('first_name','last_name')

    #URL se search query ko extract kro
    search_name = request.GET.get('search_name', '').strip()

    #If user enterd a name to be filtered out, apply filter
    if search_name:
        # Q ka use karke hum 'OR' condition laga rahe hain:
        # Ya toh first_name match kare YA last_name match kare
        all_workers = all_workers.filter(
            Q(first_name__icontains=search_name) | Q(last_name__icontains=search_name)
        )

    #Jab bhi user dropdown pr koi number ko select krega, toh URL mai aisa dikhega 'per_page=10', toh iss URL se number ko nikalenge or utne data ko database se fetch krenge. If value nhi milti, to by default 10 entries hi show krenge.
    per_page = request.GET.get('per_page',10)

    #To check if value is correct integer or not
    try:
        per_page = int(per_page)
    except ValueError:
        per_page = 10 #If URL mai correct integer value nhi hai, to wapis 10 enteries per fallback krenge.

    # per_page ki value pass krenge django ko, or woh database se utne workers ke data ko fetch krega
    paginator = Paginator(all_workers,per_page)

    # URL se current page number nikala (e.g., /workers/?page=2)
    # Agar URL mein page number nahi hai, toh default '1' manega
    page_number = request.GET.get('page', 1)

    #Uss specific page ka data extract krne ke liye
    page_obj = paginator.get_page(page_number)    

    #Context me search_name bhi bhejenge taaki input box khali na ho jaye
    context = {
        'page_obj': page_obj, 
        'per_page': per_page,
        'search_name': search_name 
    }
    
    # Sending the data to the list page
    return render(request, 'support_user_list.html', context)
#Edit function
def edit_support_user(request, pk):
    # 1. Database se us worker ka data nikalo jiski ID 'pk' hai
    # Agar ID nahi mili toh yeh apne aap 404 error (Page not found) de dega
    worker = get_object_or_404(SupportUser, pk=pk)

    if request.method == 'POST':
        # 2. Jab user 'Save' button dabaye, toh naya data nikaliye
        worker.first_name = request.POST.get('first_name')
        worker.last_name = request.POST.get('last_name')
        worker.email = request.POST.get('email')
        worker.phone = request.POST.get('phone')
        
        # 3. Database mein changes save karo
        worker.save()
        
        # 4. Wapas list wale page par redirect kr do
        return redirect('support_user_list')
    
    # 5. GET request: Pehli baar page khulne par purana data HTML ko bheja
    return render(request, 'add_support_user.html', {'worker': worker, 'is_edit': True})
