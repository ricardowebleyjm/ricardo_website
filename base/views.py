from django.shortcuts import render
from django.views.generic import TemplateView
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page



@method_decorator(cache_page(60 * 15), name='dispatch')
class IndexView(TemplateView):
    template_name = "base/index.html"
    
@method_decorator(cache_page(60 * 15), name='dispatch')   
class PrivacyPolicy(TemplateView):
    template_name = "base/privacy-policy.html"

@method_decorator(cache_page(60 * 15), name='dispatch')
class TermsOfService(TemplateView):
    template_name = "base/terms.html"

@method_decorator(cache_page(60 * 15), name='dispatch')
class CookiesPolicy(TemplateView):
    template_name = "base/cookies.html"

@method_decorator(cache_page(60 * 15), name='dispatch')
class ResumeView(TemplateView):
    template_name = "base/resume.html"