from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Lang, Card, StandardCard, Category
from django.http import HttpResponse
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
import random


def index(request):
    langs = Lang.objects.all()[:3]
    return render(request, 'flashcards/index.html', {'langs': langs})

def register_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        psw1 = request.POST['password1']
        psw2 = request.POST['password2']
        
        if psw1 != psw2:
            return render(request, 'flashcards/register.html', {'error': 'Пароли не совпадают'})
        
        if User.objects.filter(username=email).exists():
            return render(request, 'flashcards/register.html', {'error': 'Пользователь с таким email уже зарегистрирован'})
        
        user = User.objects.create_user(username=email, email=email, password=psw1)
      
        standard_cards = StandardCard.objects.all()
        for card in standard_cards:
            Card.objects.get_or_create(
                user=user,
                lang=card.lang,
                category=card.category,
                word=card.word,
                trans=card.trans,
                example=card.example
            )
        
        login(request, user)
        return redirect('choose_lang')
    
    return render(request, 'flashcards/register.html')

def login_view(request):
    if request.method == 'POST':
        name = request.POST['username']
        psw = request.POST['password']
        user = authenticate(request, username=name, password=psw)
        if user:
            login(request, user)
            return redirect('choose_lang')
        else:
            return render(request, 'flashcards/login.html', {'error': 'Неверный email или пароль'})
    return render(request, 'flashcards/login.html')

def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def choose_lang(request):
    langs = Lang.objects.all()
    for lang in langs:
        total_cards = Card.objects.filter(user=request.user, lang=lang).count()
        studied_cards = Card.objects.filter(user=request.user, lang=lang, studied=True).count()
        lang.word_count = total_cards
        lang.progress = int(studied_cards / total_cards * 100) if total_cards > 0 else 0
    return render(request, 'flashcards/choose_lang.html', {'langs': langs})

@login_required
def learn(request, lang_id):
    language = Lang.objects.get(id=lang_id)
    difficult_cards = Card.objects.filter(user=request.user, lang_id=lang_id, is_difficult=True)
    easy_cards = Card.objects.filter(user=request.user, lang_id=lang_id, is_difficult=False)
    cards = list(difficult_cards) + list(easy_cards)
    cards_json = [{'id': c.id, 'word': c.word, 'trans': c.trans} for c in cards]
    return render(request, 'flashcards/learn.html', {
        'cards': cards, 
        'cards_json': cards_json,
        'lang_id': lang_id,
        'language_name': language.name
    })

@login_required
def learn_card_studied(request, card_id):
    if request.method == 'POST':
        card = Card.objects.get(id=card_id, user=request.user)
        card.studied = True
        card.save()
    return redirect('learn', lang_id=card.lang.id)

@login_required
def mark_difficult(request, card_id):
    if request.method == 'POST':
        card = Card.objects.get(id=card_id, user=request.user)
        card.is_difficult = not card.is_difficult
        card.save()
        return redirect('learn', lang_id=card.lang.id)
    return redirect('learn', lang_id=card.lang.id)

@login_required
def add_card(request, lang_id):
    categories = Category.objects.all()
    if request.method == 'POST':
        w = request.POST['word']
        t = request.POST['trans']
        ex = request.POST.get('example', '')
        category_id = request.POST.get('category')
        category = Category.objects.get(id=category_id) if category_id else None
        Card.objects.create(
            user=request.user,
            lang_id=lang_id,
            category=category,
            word=w,
            trans=t,
            example=ex
        )
        return redirect('learn', lang_id=lang_id)
    return render(request, 'flashcards/add_card.html', {'lang_id': lang_id, 'categories': categories})

@login_required
def my_words(request, lang_id):
    standard_words = StandardCard.objects.filter(lang_id=lang_id).values_list('word', flat=True)
    cards = Card.objects.filter(user=request.user, lang_id=lang_id).exclude(word__in=standard_words)
    categories = Category.objects.all()
    return render(request, 'flashcards/my_words.html', {
        'cards': cards,
        'lang_id': lang_id,
        'categories': categories
    })

@login_required
def all_words(request, lang_id):
    cards = Card.objects.filter(user=request.user, lang_id=lang_id)
    categories = Category.objects.all()
    return render(request, 'flashcards/all_words.html', {
        'cards': cards,
        'lang_id': lang_id,
        'categories': categories
    })

@login_required
def test(request, lang_id):
    cards = list(Card.objects.filter(user=request.user, lang_id=lang_id))
    if len(cards) < 2:
        return render(request, 'flashcards/test.html', {
            'error': 'Добавь хотя бы 2 слова для теста', 
            'lang_id': lang_id, 
            'cards': [],
            'cards_json': []
        })
    test_cards = random.sample(cards, min(5, len(cards)))
    cards_json = [{'word': c.word, 'trans': c.trans} for c in test_cards]
    return render(request, 'flashcards/test.html', {
        'cards': test_cards, 
        'cards_json': cards_json,
        'lang_id': lang_id
    })

@login_required
def export_words(request, lang_id, category_id=None):
    if category_id:
        cards = Card.objects.filter(user=request.user, lang_id=lang_id, category_id=category_id)
        category = Category.objects.get(id=category_id)
        filename = f"{category.name}_{lang_id}.xlsx"
    else:
        cards = Card.objects.filter(user=request.user, lang_id=lang_id)
        filename = f"Все_слова_{lang_id}.xlsx"
    
    lang = Lang.objects.get(id=lang_id)
   
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Слова"
   
    headers = ["Слово", "Перевод", "Пример", "Категория", "Сложное слово", "Изучено", "Дата добавления"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")
   
    for row, card in enumerate(cards, 2):
        ws.cell(row=row, column=1, value=card.word)
        ws.cell(row=row, column=2, value=card.trans)
        ws.cell(row=row, column=3, value=card.example if card.example else "")
        ws.cell(row=row, column=4, value=card.category.name if card.category else "Без категории")
        ws.cell(row=row, column=5, value="Да" if card.is_difficult else "Нет")
        ws.cell(row=row, column=6, value="Да" if card.studied else "Нет")
        ws.cell(row=row, column=7, value=card.date.strftime("%d.%m.%Y %H:%M") if card.date else "")
    
    for col in range(1, 8):
        ws.column_dimensions[chr(64 + col)].width = 20
   
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    wb.save(response)
    return response