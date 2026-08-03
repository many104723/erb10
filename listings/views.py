from django.shortcuts import render, get_object_or_404
from .models import Listing
from django.core.paginator import Paginator
from django.utils import timezone
from django.db.models import Q
from .choices import category_choices, district_choices, price_choices

# Create your views here.
def index(request):
    listings = Listing.objects.order_by('-list_date').filter(is_published=True)   # 取得資料庫中已上架的餐廳，並按日期倒序排列

    paginator = Paginator(listings, 3)                  # 設定分頁器：每頁最多 3 筆資料
    page_number = request.GET.get('page')               # 從 URL 取得當前頁碼 (例如: ?page=2)
    paged_listings = paginator.get_page(page_number)    # 取得該頁的資料物件
    current_time = timezone.localtime().time()

    context = {"listings": paged_listings, "current_time" : current_time}   # 打包要傳給前端模板 (HTML) 的 context 資料
    return render(request,"listings/listings.html", context)

def listing(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)             # 取得指定 Primary Key (pk) 的餐廳，不存在則觸發 404 錯誤
    current_time = timezone.localtime().time()                      # 取得當前時間
    context = {"listing":listing, "current_time":current_time}      
    return render(request,"listings/listing.html", context)

def search(request):
    queryset_list = Listing.objects.order_by('-list_date')      # 初始查詢集：取得所有餐廳並按日期倒序排列
    current_time = timezone.localtime().time()                  

    if 'keywords' in request.GET:                           # 1. 關鍵字搜尋 (Keywords)
        keywords = request.GET['keywords']
        if keywords:
            queryset_list = queryset_list.filter(Q(description__icontains=keywords)| Q(title__icontains=keywords))      # 使用 Q 物件進行 OR 條件搜尋：標題包含 OR 描述包含

    if 'district' in request.GET:
        district = request.GET['district']
        if district:
            queryset_list = queryset_list.filter(district__iexact=district)

    if 'category' in request.GET:
        category = request.GET['category']
        if category:
            queryset_list = queryset_list. filter(cuisine_choices__iexact=category)
        
    if 'price' in request.GET:
        price = request.GET['price']
        if price:
            if price == 'Budget':
                    queryset_list = queryset_list.filter(price__lte=200)
            if price == 'Average' :
                    queryset_list = queryset_list.filter(price__gt=200).filter(price__lte=400)
            if price == 'Premium' :
                queryset_list = queryset_list.filter(price__gt=400)

    if 'open' in request.GET:
        open = request.GET['open']
        if open == 'yes':
            queryset_list = queryset_list.filter(opening_hours__gte=current_time)
    paginator = Paginator(queryset_list, 3)

    page_number = request.GET.get('page')
    paged_listings = paginator.get_page(page_number)
    get_params = request.GET.copy()
    get_params.pop('page',None)
    clean_query = get_params.urlencode()

    context = {"listings":paged_listings , "current_time":current_time, "category_choices":category_choices,"district_choices":district_choices,"price_choices":price_choices,"values":request.GET,"clean_query":clean_query }

    return render(request,"listings/search.html", context)
