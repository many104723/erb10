from django.urls import path
from . import views                     # 匯入 views.py function

app_name = "accounts"

urlpatterns = [                                             # 定義 網路徑 與 views.py function 對應關聯清單
    path('register/',views.register, name='register'),      # 註冊頁面路由：當使用者存取 /accounts/regiester 時，執行 views.register function ，URL 名稱為 'register'
    path('login/', views.login , name='login'),              # 登入頁面路由：當使用者存取 /accounts/login  時，   執行 views.login    function ，URL 名稱為 'login'
    path('logout/', views.logout , name='logout'),
    path('dashboard/', views.dashboard , name='dashboard'),

]