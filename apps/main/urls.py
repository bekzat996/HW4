from django.urls import path
from apps.main.views import contact_view
from .views import PostCreateView, PostListView, PostUpdateView

urlpatterns = [
    path("contact/", contact_view, name="contact"),
    path("", PostListView.as_view(), name="post_list"),
    path("post/new/", PostListView.as_view(), name="post_create"),
    path("post/<int:pk>edit/", PostUpdateView.as_view(), name="post_update"),
]
