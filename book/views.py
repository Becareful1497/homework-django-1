from django.http import HttpResponse


def pushkin(request):
    """Цитата Александра Сергеевича Пушкина"""
    html = """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Александр Пушкин</title>
        <style>
            body { font-family: Georgia, serif; max-width: 700px; margin: 60px auto; background: #fdf6e3; color: #333; }
            .card { background: white; border-left: 5px solid #8B1A1A; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #8B1A1A; }
            blockquote { font-size: 1.3em; font-style: italic; line-height: 1.8; margin: 20px 0; }
            .author { font-weight: bold; color: #555; margin-top: 15px; }
            nav { margin-bottom: 20px; }
            nav a { margin-right: 15px; color: #8B1A1A; text-decoration: none; font-weight: bold; }
        </style>
    </head>
    <body>
        <nav>
            <a href="/book/pushkin/">Пушкин</a>
            <a href="/book/dostoevsky/">Достоевский</a>
            <a href="/book/tolstoy/">Толстой</a>
        </nav>
        <div class="card">
            <h1>📖 Александр Пушкин</h1>
            <blockquote>
                «Я помню чудное мгновенье:<br>
                Передо мной явилась ты,<br>
                Как мимолётное виденье,<br>
                Как гений чистой красоты.»
            </blockquote>
            <p class="author">— А. С. Пушкин, «К***» (1825)</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)


def dostoevsky(request):
    """Цитата Фёдора Михайловича Достоевского"""
    html = """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Фёдор Достоевский</title>
        <style>
            body { font-family: Georgia, serif; max-width: 700px; margin: 60px auto; background: #f0f0f5; color: #333; }
            .card { background: white; border-left: 5px solid #2c3e7a; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #2c3e7a; }
            blockquote { font-size: 1.3em; font-style: italic; line-height: 1.8; margin: 20px 0; }
            .author { font-weight: bold; color: #555; margin-top: 15px; }
            nav { margin-bottom: 20px; }
            nav a { margin-right: 15px; color: #2c3e7a; text-decoration: none; font-weight: bold; }
        </style>
    </head>
    <body>
        <nav>
            <a href="/book/pushkin/">Пушкин</a>
            <a href="/book/dostoevsky/">Достоевский</a>
            <a href="/book/tolstoy/">Толстой</a>
        </nav>
        <div class="card">
            <h1>📖 Фёдор Достоевский</h1>
            <blockquote>
                «Красота спасёт мир.»
            </blockquote>
            <p class="author">— Ф. М. Достоевский, «Идиот» (1869)</p>
            <blockquote>
                «Человек есть тайна. Её надо разгадать, и ежели будешь её разгадывать всю жизнь, то не говори, что потерял время.»
            </blockquote>
            <p class="author">— Ф. М. Достоевский (из письма брату)</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)


def tolstoy(request):
    """Цитата Льва Николаевича Толстого"""
    html = """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Лев Толстой</title>
        <style>
            body { font-family: Georgia, serif; max-width: 700px; margin: 60px auto; background: #f5f5e8; color: #333; }
            .card { background: white; border-left: 5px solid #4a7c1f; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #4a7c1f; }
            blockquote { font-size: 1.3em; font-style: italic; line-height: 1.8; margin: 20px 0; }
            .author { font-weight: bold; color: #555; margin-top: 15px; }
            nav { margin-bottom: 20px; }
            nav a { margin-right: 15px; color: #4a7c1f; text-decoration: none; font-weight: bold; }
        </style>
    </head>
    <body>
        <nav>
            <a href="/book/pushkin/">Пушкин</a>
            <a href="/book/dostoevsky/">Достоевский</a>
            <a href="/book/tolstoy/">Толстой</a>
        </nav>
        <div class="card">
            <h1>📖 Лев Толстой</h1>
            <blockquote>
                «Все счастливые семьи похожи друг на друга, каждая несчастливая семья несчастлива по-своему.»
            </blockquote>
            <p class="author">— Л. Н. Толстой, «Анна Каренина» (1878)</p>
            <blockquote>
                «Если тебе плохо, сделай что-нибудь хорошее для кого-нибудь другого.»
            </blockquote>
            <p class="author">— Л. Н. Толстой</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)
