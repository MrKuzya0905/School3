from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from django.db.models import Q, Sum, Avg, Count
from .models import Cabinet, Student, Subject, Grade
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer, SubjectSerializer, GradeSerializer, CabinetSerializer
import random

# Create your views here.

def test_models(request: HttpRequest):
    for i in range(1, 11):
        Cabinet.objects.create(name=f"Cabinet-{i}", description=f"Desc-{i}")

        mat = Subject.objects.create(name="Math")
        it = Subject.objects.create(name="IT")
        phy = Subject.objects.create(name="Physics")
        bio = Subject.objects.create(name="Biology")
        eng = Subject.objects.create(name="English")
        his = Subject.objects.create(name="History")

        student1 = Student.objects.create(full_name="Elliot Alderson", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=1))
        student1.subjects.set([mat, it])
        student1.save()
        student2 = Student.objects.create(full_name="Tony Soprano", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=1))
        student2.subjects.set([eng, his])
        student2.save()
        student3 = Student.objects.create(full_name="Patrick Jane", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=1))
        student3.subjects.set([phy, his])
        student3.save()
        student4 = Student.objects.create(full_name="BoJack Horseman", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=2))
        student4.subjects.set([eng, bio])
        student4.save()
        student5 = Student.objects.create(full_name="Jimmy McGill", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=2))
        student5.subjects.set([eng, his])
        student5.save()
        student6 = Student.objects.create(full_name="Jack Shephard", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=2))
        student6.subjects.set([phy, bio])
        student6.save()
        student7 = Student.objects.create(full_name="Laura Palmer", age=random.randint(12, 18), cabinet=Cabinet.objects.get(pk=3))
        student7.subjects.set([his, mat])
        student7.save()

        for i in range(1, 11):
            Grade.objects.create(student=student1, grade=random.randrange(1, 5), subject=random.choice([mat, his, it, phy, bio, eng]))

        return render(request, "Done")
    
@api_view(["GET"])
def test_api(request: HttpRequest):
    # cabinets = Cabinet.objects.filter(Q(name__contains="Cabinet") | Q(description__contains="Desc")).all()
    # data_cabinets = []
    # for cabinet in cabinets:
    #     data_cabinets.append(CabinetSerializer(cabinet).data)
    # return Response(data_cabinets)

    students = Student.objects.select_related("cabinet").prefetch_related("subjects").aggregate(count_subj=Count('subjects'))
    for student in students:
        print(student.count_subj)
    data = StudentSerializer(student, many=True)
    return Response(data.data)
    

@api_view(["GET"])
def api_grade(request: HttpRequest):
    grades = Grade.objects.filter(grade__gt=4)
    data = GradeSerializer(grades, many=True)
    return Response(data.data)

