# # from django.shortcuts import render

# # Create your views here.
# from django.shortcuts import render
# from apps.main.models import ContactForm

# def contact_view(request):
#     success = False
#     name = ""
#     if request.method == "POST":
#         model = ContactForm(request.POST)
#         if model.is_valid():
#             name = model.cleaned_data["name"]
#             success = True
#     else:
#         form = ContactForm()

#     return render(request, "contact.html", {"form": form, "success": success, "name": name})

# from django.shortcuts import render
# from apps.main.forms import ContactForm

# def contact_view(request):
#     success = False
#     name = ""
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             name = form.cleaned_data["name"]
#             success = True
#     else:
#         form = ContactForm()

#     return render(request, "contact.html", {"form": form, "success": success, "name": name})

from django.shortcuts import render
from .forms import ContactForm 
from django.views.generic import ListView, CreateView, UpdateView
from django.urls import reverse_lazy
from .models import Post# правильный импорт из forms.py
from .forms import PostForm

def contact_view(request):
    success = False
    name = ""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            success = True
    else:
        form = ContactForm()

    return render(
        request,
        "contact.html",
        {"form": form, "success": success, "name": name}  # контекст передаём сюда!
    )

class PostListView(ListView):
    model = Post
    templates_name = "main/post_list.html"
    context_object_name = "posts"
    ordering = ["-created_at"]
    
class PostCreateView(CreateView):
    model = Post
    fields = ["title", "content"]
    templates_name = "main/post_form.html"
    success_url = reverse_lazy("post_list")
    
class PostUpdateView(UpdateView):
    model = Post
    fields = ["title", "content"]
    template_url = reverse_lazy("post_list")