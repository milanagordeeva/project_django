from django.shortcuts import render, redirect
from .models import Articles 
from .forms import ArticlesForm
from django.views.generic import DetailView, UpdateView, DeleteView

def news_home(request):
    news = Articles.objects.all()
    return render(request, 'news/news_home.html', {'news': news})

class NewsDetailView(DetailView):
    model = Articles
    template_name = 'news/detail_view.html'
    context_object_name = 'article'

class NewsUpdateView(UpdateView):
    model = Articles
    template_name = 'news/create.html'
    form_class = ArticlesForm

class NewsDeleteView(DeleteView):
    model = Articles
    success_url = '/news/'
    template_name = 'news/news-delete.html'

def create(request):
    error = ''
    if request.method == 'POST':
        form = ArticlesForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect('news_home')
        else:
            error = 'Форма была неверной'


    form = ArticlesForm()
    data = {
        'form': form,
        'error': error
    }
    return render(request, 'news/create.html', data)

from django.shortcuts import render, get_object_or_404
from django.utils import translation
from .models import News

def news_home(request):
    lang = translation.get_language()
    news_qs = News.objects.all()
    
    news_translated = []
    for item in news_qs:
        tr = item.translations.filter(language=lang).first()
        if not tr:
            tr = item.translations.filter(language='en').first()
        news_translated.append(tr)
    
    return render(request, 'news/news_home.html', {'news': news_translated})
