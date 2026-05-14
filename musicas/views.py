from django.shortcuts import render




def lista(request):

    musicas = [
        {
            'nome': 'Blinding Lights',
            'artista': 'The Weeknd'
        },
        {
            'nome': 'As It Was',
            'artista': 'Harry Styles'
        },
        {
            'nome': 'Flowers',
            'artista': 'Miley Cyrus'
        }
    ]

    return render(request, 'musicas/lista.html', {'musicas': musicas})


def detalhe(request):
    return render(request, 'musicas/detalhe.html')
