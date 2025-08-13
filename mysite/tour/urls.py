from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.index, name= 'index'),
    path('category', views.category_list, name= 'category'),
    path('category/<int:category_id>/', views.category_gallery, name= 'category_gallery'),
    path('category/<int:category_id>/add_photo/', views.add_photo_to_category, name='add_photo_to_category'),
    path('add-review/', views.add_review, name='add_review'),
    path('review-success/', views.review_success, name='review_success'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='tour/login.html'), name ='login'),
    path('logout/', auth_views.LoginView.as_view(next_page='login'), name='logout')
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)