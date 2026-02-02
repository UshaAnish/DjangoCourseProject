from django.shortcuts import render
from .forms import DoctorReviewForm
from .models import DoctorReview

# Create your views here.

def home(request):
    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')

# Creating Reviews for writing reviews
# Write review (public)
def write_review(request):
    success = False

    if request.method == 'POST':
        form = DoctorReviewForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = DoctorReviewForm() 
    else:
        form = DoctorReviewForm()

    return render(request, 'write_review.html', {
        'form': form,
        'success': success
    })


# View reviews (public)
def public_review(request):
    reviews = DoctorReview.objects.all()
    return render(request, 'public_review.html', {
        'reviews': reviews
    })
