from django.urls import path
from .views import BlogListView, BlogDetaiLView, NewsDeleteView, NewsCreateView, NewsUpdateView 

urlpatterns = [
    path('', BlogListView.as_view(), name='blog_list_view'),
    path('news/cretae/', NewsCreateView.as_view(), name='news_create'),
    path('news/edit/<int:pk>/', NewsUpdateView.as_view(), name = 'news_update'),
    path('blog/<int:pk>/', BlogDetaiLView.as_view(), name='blog_detail'),
    path('delete/<int:pk>/', NewsDeleteView.as_view(), name='delete_news')

]
