from django.shortcuts import render
from django.views.generic import TemplateView

class IndexView(TemplateView):
    template_name = "base/index.html"
    
    
class PrivacyPolicy(TemplateView):
    template_name = "base/privacy-policy.html"

class TermsOfService(TemplateView):
    template_name = "base/terms.html"

class CookiesPolicy(TemplateView):
    template_name = "base/cookies.html"