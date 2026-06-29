import random
from django.shortcuts import render
from .models import Mensagem

def sala(request, nome_sala):
    # Se o usuário não tiver um "apelido" na sessão dele, geramos um
    if 'usuario_anonimo' not in request.session:
        numero_aleatorio = random.randint(1000, 9999)
        request.session['usuario_anonimo'] = f"Anônimo #{numero_aleatorio}"
    
    # Pega o nome da sessão
    usuario_atual = request.session['usuario_anonimo']
    
    historico_mensagens = Mensagem.objects.filter(sala=nome_sala)
    
    return render(request, 'chat/sala.html', {
        'nome_sala': nome_sala,
        'historico_mensagens': historico_mensagens,
        'usuario_atual': usuario_atual  # Passamos o usuário atual para o HTML
    })