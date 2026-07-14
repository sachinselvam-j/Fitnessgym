from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('membership/', views.membership, name='membership'),
    path('membership/book/<str:plan>/', views.book_membership, name='book_membership'),
    path('bookings/', views.bookings, name='bookings'),
    path('supplements/', views.supplements, name='supplements'),
    path('login/', views.login_user, name='login'),
    path('signup/', views.signup_user, name='signup'),
    path('logout/', views.logout_user, name='logout'),
]
