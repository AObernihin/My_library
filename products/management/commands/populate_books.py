from django.core.management.base import BaseCommand
from products.models import Book


class Command(BaseCommand):
    help = 'Заповнити БД тестовими книгами'

    def handle(self, *args, **kwargs):
        # Видалити існуючі книги
        Book.objects.all().delete()
        
        books = [
            {
                'title': 'Кобзар',
                'author': 'Тарас Шевченко',
                'description': 'Найвідоміша збірка поезій великого українського поета, що стала символом національної ідентичності. Вірші пройняті любов\'ю до України, волі та справедливості.',
                'genre': 'Поезія',
                'year': 1840,
                'pages': 256,
                'isbn': '978-966-03-4567-8',
                'publisher': 'А-БА-БА-ГА-ЛА-МА-ГА',
                'cover_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=800',
                'copies_available': 5,
                'is_available': True
            },
            {
                'title': 'Майстер і Маргарита',
                'author': 'Михайло Булгаков',
                'description': 'Філософський роман про вічну боротьбу добра і зла, кохання та віри. Сатиричне зображення радянської Москви переплітається з біблійними мотивами.',
                'genre': 'Роман, Філософська проза',
                'year': 1967,
                'pages': 480,
                'isbn': '978-5-17-085467-9',
                'publisher': 'АСТ',
                'cover_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800',
                'copies_available': 3,
                'is_available': True
            },
            {
                'title': 'Тіні забутих предків',
                'author': 'Михайло Коцюбинський',
                'description': 'Лірична повість про життя гуцулів, їхні традиції та звичаї. Трагічна історія кохання Івана та Марічки на тлі карпатської природи.',
                'genre': 'Повість, Романтизм',
                'year': 1912,
                'pages': 120,
                'isbn': '978-966-441-567-3',
                'publisher': 'Школа',
                'cover_url': 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=800',
                'copies_available': 4,
                'is_available': True
            },
            {
                'title': '1984',
                'author': 'Джордж Орвелл',
                'description': 'Антиутопічний роман про тоталітарне суспільство майбутнього, де влада контролює кожен аспект життя громадян. Попередження про небезпеку диктатури.',
                'genre': 'Антиутопія, Науково-фантастичний роман',
                'year': 1949,
                'pages': 328,
                'isbn': '978-0-452-28423-4',
                'publisher': 'Secker & Warburg',
                'cover_url': 'https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=800',
                'copies_available': 6,
                'is_available': True
            },
            {
                'title': 'Гаррі Поттер і філософський камінь',
                'author': 'Джоан Роулінг',
                'description': 'Перша книга серії про юного чарівника Гаррі Поттера. Хлопчик-сирота дізнається про свою магічну природу та вступає до школи чаклунства Гоґвортс.',
                'genre': 'Фентезі, Пригоди',
                'year': 1997,
                'pages': 432,
                'isbn': '978-0-7475-3269-9',
                'publisher': 'Bloomsbury',
                'cover_url': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=800',
                'copies_available': 8,
                'is_available': True
            },
            {
                'title': 'Маленький принц',
                'author': 'Антуан де Сент-Екзюпері',
                'description': 'Філософська казка про маленького хлопчика з іншої планети. Розповідь про дружбу, кохання, відповідальність та справжні цінності життя.',
                'genre': 'Філософська казка',
                'year': 1943,
                'pages': 96,
                'isbn': '978-617-585-065-4',
                'publisher': 'А-БА-БА-ГА-ЛА-МА-ГА',
                'cover_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=800',
                'copies_available': 7,
                'is_available': True
            },
            {
                'title': 'Злочин і кара',
                'author': 'Федір Достоєвський',
                'description': 'Психологічний роман про студента Родіона Раскольникова, який скоює вбивство. Глибоке дослідження людської психології, моралі та совісті.',
                'genre': 'Психологічний роман',
                'year': 1866,
                'pages': 671,
                'isbn': '978-5-17-982456-7',
                'publisher': 'Російський Вісник',
                'cover_url': 'https://images.unsplash.com/photo-1519682337058-a94d519337bc?w=800',
                'copies_available': 2,
                'is_available': True
            },
            {
                'title': 'Собор',
                'author': 'Олесь Гончар',
                'description': 'Роман про боротьбу за збереження історичної пам\'яті та духовних цінностей. Символічна розповідь про захист старовинного собору від руйнування.',
                'genre': 'Роман, Соціальна проза',
                'year': 1968,
                'pages': 192,
                'isbn': '978-966-339-567-2',
                'publisher': 'Веселка',
                'cover_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800',
                'copies_available': 3,
                'is_available': True
            },
            {
                'title': 'Великий Гетсбі',
                'author': 'Френсіс Скотт Фіцджеральд',
                'description': 'Роман про американську мрію 1920-х років. Історія багатого та таємничого Джея Гетсбі та його нещасливого кохання до Дейзі Б\'юкенен.',
                'genre': 'Роман, Модернізм',
                'year': 1925,
                'pages': 180,
                'isbn': '978-0-7432-7356-5',
                'publisher': 'Scribner',
                'cover_url': 'https://images.unsplash.com/photo-1506880018603-83d5b814b5a6?w=800',
                'copies_available': 4,
                'is_available': True
            },
            {
                'title': 'Граф Монте-Крісто',
                'author': 'Александр Дюма',
                'description': 'Пригодницький роман про помсту. Едмон Дантес, несправедливо ув\'язнений, втікає з в\'язниці та під іменем графа Монте-Крісто мститься своїм кривдникам.',
                'genre': 'Пригодницький роман',
                'year': 1844,
                'pages': 1276,
                'isbn': '978-5-17-076543-2',
                'publisher': 'Пеликан',
                'cover_url': 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=800',
                'copies_available': 0,
                'is_available': False
            },
            {
                'title': 'Чарівник Смарагдового міста',
                'author': 'Олександр Волков',
                'description': 'Казка про дівчинку Еллі та її собаку Тотошку, яких ураган переніс до чарівної країни. Подорож дорогою з жовтої цегли до Смарагдового міста.',
                'genre': 'Казка, Фентезі',
                'year': 1939,
                'pages': 288,
                'isbn': '978-5-17-085456-3',
                'publisher': 'АСТ',
                'cover_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800',
                'copies_available': 6,
                'is_available': True
            },
            {
                'title': 'Шерлок Холмс. Повне зібрання творів',
                'author': 'Артур Конан Дойл',
                'description': 'Зібрання детективних оповідань про найвідомішого приватного детектива Шерлока Холмса та його друга доктора Ватсона.',
                'genre': 'Детектив',
                'year': 1892,
                'pages': 1088,
                'isbn': '978-966-498-345-2',
                'publisher': 'Фоліо',
                'cover_url': 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=800',
                'copies_available': 5,
                'is_available': True
            },
        ]
        
        for book_data in books:
            Book.objects.create(**book_data)
            self.stdout.write(
                self.style.SUCCESS(f'✓ Додано: {book_data["title"]} - {book_data["author"]}')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Успішно додано {len(books)} книг до бібліотеки!')
        )