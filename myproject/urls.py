from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from flashcards import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
 
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='flashcards/password_reset.html'),
         name='password_reset'),
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='flashcards/password_reset_done.html'),
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='flashcards/password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='flashcards/password_reset_complete.html'),
         name='password_reset_complete'),
    
    path('choose/', views.choose_lang, name='choose_lang'),
    path('learn/<int:lang_id>/', views.learn, name='learn'),
    path('learn/card-studied/<int:card_id>/', views.learn_card_studied, name='learn_card_studied'),  
    path('add/<int:lang_id>/', views.add_card, name='add_card'),
    path('my_words/<int:lang_id>/', views.my_words, name='my_words'),
    path('all_words/<int:lang_id>/', views.all_words, name='all_words'),
    path('test/<int:lang_id>/', views.test, name='test'),
    path('mark-difficult/<int:card_id>/', views.mark_difficult, name='mark_difficult'),
    path('export/<int:lang_id>/', views.export_words, name='export_words'),
    path('export/<int:lang_id>/<int:category_id>/', views.export_words, name='export_words_category'),
]