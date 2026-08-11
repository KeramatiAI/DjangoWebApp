from django.urls import path
from . import views

urlpatterns=[
    path('',views.index,name='home_page'),
    path('posts',views.posts,name='posts-page'),
    path('posts/<slug:slug>', views.single_post,name='post-detail') # for example: myweblog.com/posts/fifa-world-cup-2026
]

