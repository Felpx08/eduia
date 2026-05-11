let currentSubject = 0; // 0 = Matemática, 1 = Português

function selectSubject(n) {
  currentSubject = n;
  const icon = document.getElementById('current-subject-icon');
  const title = document.getElementById('current-subject');
  
  if (n === 0) {
    icon.innerHTML = `<i class="fa-solid fa-square-root-variable"></i>`;
    icon.className = "w-9 h-9 bg-blue-600 text-white rounded-2xl flex items-center justify-center";
    title.textContent = "Matemática";
  } else {
    icon.innerHTML = `<i class="fa-solid fa-book"></i>`;
    icon.className = "w-9 h-9 bg-purple-600 text-white rounded-2xl flex items-center justify-center";
    title.textContent = "Português";
  }
}

function sendMessage() {
  const input = document.getElementById('message-input');
  const text = input.value.trim();
  
  if (!text) return;

  const chat = document.getElementById('chat-container');

  // Mensagem do usuário
  const userMsg = document.createElement('div');
  userMsg.className = 'max-w-2xl ml-auto';
  userMsg.innerHTML = `
    <div class="chat-bubble-user">
      <p>${text}</p>
    </div>
  `;
  chat.appendChild(userMsg);
  chat.scrollTop = chat.scrollHeight;

  input.value = '';

  // Resposta simulada da IA
  setTimeout(() => {
    const botMsg = document.createElement('div');
    botMsg.className = 'max-w-2xl';
    botMsg.innerHTML = `
      <div class="chat-bubble-bot">
        <div class="flex gap-3">
          <div class="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-500 text-white rounded-2xl flex items-center justify-center flex-shrink-0 text-xl">👩‍🏫</div>
          <div>
            <p class="text-gray-700">Entendi! Vou te explicar de forma clara e passo a passo...</p>
            <p class="text-xs text-gray-500 mt-3">(Resposta da IA virá aqui)</p>
          </div>
        </div>
      </div>
    `;
    chat.appendChild(botMsg);
    chat.scrollTop = chat.scrollHeight;
  }, 700);
}

function useExample(el) {
  const text = el.textContent;
  const chat = document.getElementById('chat-container');

  const userMsg = document.createElement('div');
  userMsg.className = 'max-w-2xl ml-auto';
  userMsg.innerHTML = `<div class="chat-bubble-user"><p>${text}</p></div>`;
  chat.appendChild(userMsg);
  chat.scrollTop = chat.scrollHeight;

  setTimeout(() => {
    alert("Aqui viria a explicação completa da EduIA!");
  }, 500);
}

function newChat() {
  if (confirm("Iniciar um novo chat?")) {
    document.getElementById('chat-container').innerHTML = `
      <div class="max-w-2xl mx-auto text-center py-12">
        <div class="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-blue-500 to-purple-500 text-white text-5xl rounded-3xl mb-6 shadow-lg">👩‍🏫</div>
        <h2 class="text-3xl font-bold text-gray-800 mb-2">Olá novamente!</h2>
        <p class="text-gray-600">Em que posso te ajudar hoje?</p>
      </div>
    `;
  }
}

// Enviar com Enter
document.getElementById('message-input').addEventListener('keypress', function(e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});