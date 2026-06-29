import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Mensagem

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.nome_sala = self.scope['url_route']['kwargs']['nome_sala']
        self.grupo_sala = f'chat_{self.nome_sala}'

        await self.channel_layer.group_add(self.grupo_sala, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.grupo_sala, self.channel_name)

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        mensagem_texto = text_data_json['mensagem']
        usuario = text_data_json['usuario']  # <-- Recebe o usuário vindo do front

        # Salva no banco incluindo o usuário da sessão
        await self.salvar_mensagem(self.nome_sala, usuario, mensagem_texto)

        # Envia para todos na sala
        await self.channel_layer.group_send(
            self.grupo_sala,
            {
                'type': 'chat_message',
                'mensagem': mensagem_texto,
                'usuario': usuario  # <-- Envia o usuário junto
            }
        )

    async def chat_message(self, event):
        mensagem = event['mensagem']
        usuario = event['usuario']
        
        # Envia de volta para o navegador
        await self.send(text_data=json.dumps({
            'mensagem': mensagem,
            'usuario': usuario
        }))

    @database_sync_to_async
    def salvar_mensagem(self, sala, usuario, conteudo):
        return Mensagem.objects.create(sala=sala, usuario=usuario, conteudo=conteudo)