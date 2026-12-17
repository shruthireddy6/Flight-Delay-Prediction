from django.db.models import Count
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
import datetime
import openpyxl


# Create your views here.
from Remote_User.models import review_Model,ClientRegister_Model,flight_delay_prediction_model,recommend_Model,search_ratio_model


def login(request):


    if request.method == "POST" and 'submit1' in request.POST:

        username = request.POST.get('username')
        password = request.POST.get('password')
        try:

            enter = ClientRegister_Model.objects.get(username=username, password=password)
            request.session["userid"] = enter.id

            search_ratio_model.objects.all().delete()
            return redirect('Add_DataSet_Details')
        except:
            pass

    return render(request,'RUser/login.html')



def Add_DataSet_Details(request):
    if request.method == "GET":
        return render(request, 'RUser/Add_DataSet_Details.html', {})

    excel_file = request.FILES.get("excel_file")

    if not excel_file:
        return render(
            request,
            'RUser/Add_DataSet_Details.html',
            {'message': 'Please select an Excel file.'}
        )

    try:
        wb = openpyxl.load_workbook(excel_file, data_only=True)
        worksheet = wb["Sheet1"]

        excel_data = []

        # Delete existing records only once
        flight_delay_prediction_model.objects.all().delete()

        # Your Excel file has data starting from row 1
        for r in range(1, worksheet.max_row + 1):

            row = [
                worksheet.cell(r, c).value
                for c in range(1, 15)
            ]

            excel_data.append([str(value) for value in row])

            flight_delay_prediction_model.objects.create(
                Departure_Country=str(row[0] or ''),
                Departure_Airport=str(row[1] or ''),
                Flight_Name=str(row[2] or ''),
                names=str(row[3] or ''),
                Date=str(row[4] or ''),
                Departure_Scheduled_Time=str(row[5] or ''),
                Pre_Flight=str(row[6] or ''),
                Expected_Delay=int(row[7] or 0),
                Historical_Flight_Delay=int(row[8] or 0),
                Arrival_Country=str(row[9] or ''),
                Arrival_Airport=str(row[10] or ''),
                Airport_Delay_Reason=str(row[11] or ''),
                Air_Route_Delay_Reason=str(row[12] or ''),
                Other_Reason=str(row[13] or '')
            )

        return render(
            request,
            'RUser/Add_DataSet_Details.html',
            {
                'excel_data': excel_data,
                'message': 'Dataset uploaded successfully!'
            }
        )

    except Exception as e:
        return render(
            request,
            'RUser/Add_DataSet_Details.html',
            {'message': f'Upload failed: {str(e)}'}
        )
   

def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phoneno = request.POST.get('phoneno')
        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')
        ClientRegister_Model.objects.create(username=username, email=email, password=password, phoneno=phoneno,
                                            country=country, state=state, city=city)

        return render(request, 'RUser/Register1.html')
    else:

        return render(request,'RUser/Register1.html')


def ViewYourProfile(request):
    userid = request.session['userid']
    obj = ClientRegister_Model.objects.get(id= userid)
    return render(request,'RUser/ViewYourProfile.html',{'object':obj})



def Search_FlightDelay_DataSets(request):
    if request.method == "POST":
        kword = request.POST.get('keyword', '').strip()

        obj = flight_delay_prediction_model.objects.filter(
            names__contains=kword
        )

        if obj.exists():
            obj1 = obj.first()
            delay = obj1.Historical_Flight_Delay
            edelay = obj1.Expected_Delay
            tdelay = delay - edelay
        else:
            tdelay = None

        return render(
            request,
            'RUser/Search_FlightDelay_DataSets.html',
            {'objs': obj, 'tdelay': tdelay}
        )

    return render(request, 'RUser/Search_FlightDelay_DataSets.html')



def ratings(request,pk):
    vott1, vott, neg = 0, 0, 0
    objs = flight_delay_prediction_model.objects.get(id=pk)
    unid = objs.id
    vot_count = flight_delay_prediction_model.objects.all().filter(id=unid)
    for t in vot_count:
        vott = t.ratings
        vott1 = vott + 1
        obj = get_object_or_404(flight_delay_prediction_model, id=unid)
        obj.ratings = vott1
        obj.save(update_fields=["ratings"])
        return redirect('Add_DataSet_Details')

    return render(request,'RUser/ratings.html',{'objs':vott1})



