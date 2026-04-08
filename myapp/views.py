from django.shortcuts import redirect, render
from django.http import HttpResponse
from myapp.models import *
from django.forms.models import model_to_dict
from django.db.models import Q
from django.core.paginator import Paginator




def search_list(request):
    if 'cname' in request.GET:
        cname = request.GET['cname']
        print(cname)
        # resultList = students.objects.filter(cname=cname) # cname要完全一樣
        resultList = students.objects.filter(cname__contains=cname) # cname 有包含就好
    else:
        resultList = students.objects.all().order_by('cid')



    for item in resultList:
        print(model_to_dict(item))
    # return HttpResponse("Hello, this is the search_list page.")
    errormessage=""
    # resultList = [] #模擬查詢結果為空的
    if not resultList:
        errormessage="No data found."
    # return render(request, 'search_list.html', locals())
    return render(request, 'search_list.html', {'resultList': resultList, 'errormessage': errormessage})


def search_name(request):
    return render(request, 'search_name.html')


def index(request):
    if 'site_search' in request.GET:
        site_search = request.GET['site_search']
        site_search = site_search.strip()  # 去除前後空白
        keywords = site_search.split()  # 將輸入的關鍵字以空白分割成列表
        print(keywords)

        #多個關鍵字 搜尋多個欄位
        q_object =Q()
        for keyword in keywords:
            q_object |= (
                Q(cid__contains=keyword) | 
                Q(cname__contains=keyword) | 
                Q(cbirthday__contains=keyword) | 
                Q(cemail__contains=keyword) | 
                Q(cphone__contains=keyword) | 
                Q(caddr__contains=keyword)
            )
        resultList = students.objects.filter(q_object).order_by('cid')
        #print(f"site_search={site_search}")
        #resultList = students.objects.filter(cname__contains=site_search).order_by('cid')

        #一個關鍵字 搜尋多個欄位
        # resultList = students.objects.filter(
        #     Q(cid__contains=site_search) |
        #     Q(cname__contains=site_search) |
        #     Q(cbirthday__contains=site_search) |
        #     Q(cemail__contains=site_search) |
        #     Q(cphone__contains=site_search) |
        #     Q(caddr__contains=site_search)
        # )
    else:
        resultList = students.objects.all().order_by('cid')

    for item in resultList:
        print(model_to_dict(item))
    data_count = resultList.count()

    print(f"Total data count: {data_count}")
    status = True
    errormessage=""
    if not resultList:
        status = False
        errormessage = "No data found."

    # return HttpResponse("This is the index page.")

    #分頁設定 每頁顯示2筆資料
    paginator = Paginator(resultList, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    
    print(f"page_nunber={page_number}")
    for item in page_obj:
        print(model_to_dict(item)) 


    return render(request, 'index.html',{
                    'resultList': resultList,
                    'status': status,
                    'errormessage': errormessage,
                    'data_count': data_count,
                    'page_obj': page_obj,
                    })
def post(request):
    if request.method =='POST':
        cname = request.POST.get('cname')
        csex = request.POST.get('csex')
        cbirthday = request.POST.get('cbirthday')
        cemail = request.POST.get('cemail')
        cphone = request.POST.get('cphone')
        caddr = request.POST.get('caddr')
        print(f"Received POST data: cname={cname}, csex={csex}, cbirthday={cbirthday}, cemail={cemail}, cphone={cphone}, caddr={caddr}")
        add=students(cname=cname, csex=csex, cbirthday=cbirthday, cemail=cemail, cphone=cphone, caddr=caddr)
        add.save()



        # return HttpResponse("已送出POST請求")
        return redirect('index')  # 重定向到首頁，顯示更新後的資料列表
    else:
        return render(request,'post.html')

def edit(request, id):
    print(id)
    if request.method =='POST':
        update = students.objects.get(cid=id)
        cname = request.POST.get('cname')
        csex = request.POST.get('csex')
        cbirthday = request.POST.get('cbirthday')
        cemail = request.POST.get('cemail')
        cphone = request.POST.get('cphone')
        caddr = request.POST.get('caddr')
        print(f"Received POST data: cname={cname}, csex={csex}, cbirthday={cbirthday}, cemail={cemail}, cphone={cphone}, caddr={caddr}")
        update.cname
        update.csex
        update.cbirthday
        update.cemail
        update.cphone
        update.caddr
        update.save()
        # return HttpResponse("已送出POST請求")
        return redirect('index')  # 重定向到首頁，顯示更新後的資料列表
    else:
        obj_data=students.objects.get(cid=id)
        print(model_to_dict(obj_data))
        # return HttpResponse("Hello ")
        return render(request,'edit.html',{'obj_data':obj_data})
    


def delete(request, id):
    print(id)
    if request.method =='POST':
        delete = students.objects.get(cid=id)
        delete.delete()
        return redirect('index')  # 重定向到首頁，顯示更新後的資料列表
    else:
        obj_data=students.objects.get(cid=id)
        print(model_to_dict(obj_data))
        return render(request,'delete.html',{'obj_data':obj_data})
        




    