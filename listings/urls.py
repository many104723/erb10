from django.urls import path
from . import views

app_name = "listings"         # 在 HTML 或其他地方可使用 listings:index 叫網址

urlpatterns = [
    path('', views.index, name='index'),                        # ''  目前app根目錄，如/listings/ ,進入此網址時 執行 views.index() , name='index' -> 之後使用 {% url 'listings:index' %}
    path('<int:listing_id>', views.listing, name='listing'),    # <int:listing_id> = 接收一個整數參數 ,如 /listings/5, Django把5傳給views.listing(request, listing_id)
    path('search/', views.search, name='search'),                # 網址為 /listings/search , 會執行 views.search()
]