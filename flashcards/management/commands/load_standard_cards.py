from django.core.management.base import BaseCommand
from flashcards.models import Lang, StandardCard

class Command(BaseCommand):
    help = 'Загружает стандартные карточки для языков'

    def handle(self, *args, **options):
        # Английские слова (50 штук)
        english_words = [
            ('apple', 'яблоко'),
            ('car', 'машина'),
            ('house', 'дом'),
            ('cat', 'кот'),
            ('dog', 'собака'),
            ('book', 'книга'),
            ('pen', 'ручка'),
            ('table', 'стол'),
            ('chair', 'стул'),
            ('window', 'окно'),
            ('door', 'дверь'),
            ('sun', 'солнце'),
            ('moon', 'луна'),
            ('star', 'звезда'),
            ('water', 'вода'),
            ('fire', 'огонь'),
            ('earth', 'земля'),
            ('air', 'воздух'),
            ('tree', 'дерево'),
            ('flower', 'цветок'),
            ('bird', 'птица'),
            ('fish', 'рыба'),
            ('mother', 'мама'),
            ('father', 'папа'),
            ('brother', 'брат'),
            ('sister', 'сестра'),
            ('friend', 'друг'),
            ('school', 'школа'),
            ('teacher', 'учитель'),
            ('student', 'студент'),
            ('happy', 'счастливый'),
            ('sad', 'грустный'),
            ('big', 'большой'),
            ('small', 'маленький'),
            ('fast', 'быстрый'),
            ('slow', 'медленный'),
            ('red', 'красный'),
            ('blue', 'синий'),
            ('green', 'зеленый'),
            ('yellow', 'желтый'),
            ('black', 'черный'),
            ('white', 'белый'),
            ('good', 'хороший'),
            ('bad', 'плохой'),
            ('new', 'новый'),
            ('old', 'старый'),
            ('love', 'любовь'),
            ('work', 'работа'),
            ('play', 'играть'),
            ('study', 'учиться'),
        ]
        
        # Испанские слова
        spanish_words = [
            ('hola', 'привет'),
            ('gracias', 'спасибо'),
            ('casa', 'дом'),
            ('perro', 'собака'),
            ('gato', 'кот'),
            ('agua', 'вода'),
            ('comida', 'еда'),
            ('amigo', 'друг'),
            ('familia', 'семья'),
            ('trabajo', 'работа'),
            ('escuela', 'школа'),
            ('profesor', 'учитель'),
            ('estudiante', 'студент'),
            ('libro', 'книга'),
            ('lapiz', 'карандаш'),
            ('mesa', 'стол'),
            ('silla', 'стул'),
            ('ventana', 'окно'),
            ('puerta', 'дверь'),
            ('sol', 'солнце'),
            ('luna', 'луна'),
            ('estrella', 'звезда'),
            ('feliz', 'счастливый'),
            ('triste', 'грустный'),
            ('grande', 'большой'),
            ('pequeño', 'маленький'),
            ('rápido', 'быстрый'),
            ('lento', 'медленный'),
            ('rojo', 'красный'),
            ('azul', 'синий'),
            ('verde', 'зеленый'),
            ('amarillo', 'желтый'),
            ('negro', 'черный'),
            ('blanco', 'белый'),
            ('bueno', 'хороший'),
            ('malo', 'плохой'),
            ('nuevo', 'новый'),
            ('viejo', 'старый'),
            ('amor', 'любовь'),
            ('vida', 'жизнь'),
            ('tiempo', 'время'),
            ('día', 'день'),
            ('noche', 'ночь'),
            ('mañana', 'утро'),
            ('comer', 'есть'),
            ('beber', 'пить'),
            ('dormir', 'спать'),
            ('estudiar', 'учиться'),
            ('trabajar', 'работать'),
            ('vivir', 'жить'),
        ]
        
        # Французские слова
        french_words = [
            ('bonjour', 'добрый день'),
            ('merci', 'спасибо'),
            ('maison', 'дом'),
            ('chat', 'кот'),
            ('chien', 'собака'),
            ('eau', 'вода'),
            ('manger', 'есть'),
            ('ami', 'друг'),
            ('famille', 'семья'),
            ('travail', 'работа'),
            ('école', 'школа'),
            ('professeur', 'учитель'),
            ('étudiant', 'студент'),
            ('livre', 'книга'),
            ('stylo', 'ручка'),
            ('table', 'стол'),
            ('chaise', 'стул'),
            ('fenêtre', 'окно'),
            ('porte', 'дверь'),
            ('soleil', 'солнце'),
            ('lune', 'луна'),
            ('étoile', 'звезда'),
            ('heureux', 'счастливый'),
            ('triste', 'грустный'),
            ('grand', 'большой'),
            ('petit', 'маленький'),
            ('rapide', 'быстрый'),
            ('lent', 'медленный'),
            ('rouge', 'красный'),
            ('bleu', 'синий'),
            ('vert', 'зеленый'),
            ('jaune', 'желтый'),
            ('noir', 'черный'),
            ('blanc', 'белый'),
            ('bon', 'хороший'),
            ('mauvais', 'плохой'),
            ('nouveau', 'новый'),
            ('vieux', 'старый'),
            ('amour', 'любовь'),
            ('vie', 'жизнь'),
            ('temps', 'время'),
            ('jour', 'день'),
            ('nuit', 'ночь'),
            ('matin', 'утро'),
            ('soir', 'вечер'),
            ('parler', 'говорить'),
            ('écouter', 'слушать'),
            ('regarder', 'смотреть'),
            ('aimer', 'любить'),
            ('apprendre', 'учить'),
        ]
        
        lang_en = Lang.objects.get(code='en')
        lang_es = Lang.objects.get(code='es')
        lang_fr = Lang.objects.get(code='fr')
        
        # Очищаем старые
        StandardCard.objects.all().delete()
        
        # Добавляем английские
        for word, trans in english_words:
            StandardCard.objects.create(lang=lang_en, word=word, trans=trans, example='')
        
        # Добавляем испанские
        for word, trans in spanish_words:
            StandardCard.objects.create(lang=lang_es, word=word, trans=trans, example='')
        
        # Добавляем французские
        for word, trans in french_words:
            StandardCard.objects.create(lang=lang_fr, word=word, trans=trans, example='')
        
        self.stdout.write(self.style.SUCCESS(f'Стандартные карточки загружены! Английских: {len(english_words)}, Испанских: {len(spanish_words)}, Французских: {len(french_words)}'))