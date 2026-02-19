from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView
from app.models import *
from app.forms import *
from django.views.generic import FormView
from app.forms import StudentMF



# Create your views here.
from django.views.generic import TemplateView

class RenderHtmlByTV(TemplateView):
    template_name='RenderHtmlByTV.html'

    def get_context_data(self, **kwargs):
        ECDO = super().get_context_data(**kwargs)
        ECDO['name'] = 'vamsi'
        ECDO['age'] = '17'
        return ECDO
    


class InsertByTV(TemplateView):
    template_name='InsertByTV.html'

    def get_context_data(self, **kwargs):
        ECDO = super().get_context_data(**kwargs)
        ECDO['ECDO'] = StudentMF()
        return ECDO

    def post(self, request):
        SMFDO = StudentMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('data is inserted')
        else:
            return HttpResponse('data is not inserted')
        
    
class insertByFV(FormView):
    template_name='insertByFV.html'
    form_class=StudentMF
    def form_valid(self,form):
        form.save()
        return HttpResponse('data is inserted')


    







