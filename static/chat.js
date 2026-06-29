const roomName = JSON.parse(document.getElementById('room-name').textContent);
const meuUsuario = JSON.parse(document.getElementById('user-name').textContent);
const chatLog = document.querySelector('#chat-log');

// Função auxiliar para sempre manter o scroll no final das mensagens
function rolarParaBaixo() {
    chatLog.scrollTop = chatLog.scrollHeight;
}

// Executa ao carregar a página
rolarParaBaixo();

// Inicia conexão WebSocket
const chatSocket = new WebSocket(
    'ws://' + window.location.host + '/ws/chat/' + roomName + '/'
);

// Quando o WebSocket recebe uma nova mensagem em tempo real
chatSocket.onmessage = function(e) {
    const data = JSON.parse(e.data);
    
    let elementoMensagem = '';
    
    if (data.usuario === meuUsuario) {
        // Se fui eu que enviei
        elementoMensagem = `
            <div class="msg-box msg-minha shadow-sm">
                <span class="user-tag text-success">Você</span>
                ${data.mensagem}
            </div>
        `;
    } else {
        // Se foi outra pessoa
        elementoMensagem = `
            <div class="msg-box msg-outra shadow-sm">
                <span class="user-tag text-muted">${data.usuario}</span>
                ${data.mensagem}
            </div>
        `;
    }
    
    chatLog.innerHTML += elementoMensagem;
    rolarParaBaixo();
};

chatSocket.onclose = function(e) {
    console.error('O chat encerrou inesperadamente');
};

// Evento de clique no botão enviar
document.querySelector('#chat-message-submit').onclick = function(e) {
    const messageInputDom = document.querySelector('#chat-message-input');
    const message = messageInputDom.value;
    
    if (message.trim() !== "") {
        chatSocket.send(JSON.stringify({
            'mensagem': message,
            'usuario': meuUsuario
        }));
        messageInputDom.value = '';
    }
};

// Evento de apertar a tecla "Enter" no teclado
document.querySelector('#chat-message-input').onkeyup = function(e) {
    if (e.keyCode === 13) {
        document.querySelector('#chat-message-submit').click();
    }
};