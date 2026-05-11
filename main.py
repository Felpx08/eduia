from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn
import asyncio
import random
import socket

app = FastAPI(title="EduIA - Servidor Educacional")

# Modelo de dados para a comunicação entre o site e o servidor
class ChatRequest(BaseModel):
    message: str
    subject: str

# Função que contém as "Respostas Prontas" baseadas em palavras-chave
def obter_resposta_inteligente(mensagem: str, materia: str):
    msg = mensagem.lower()
    
    # --- Lógica de Validação Específica para Português ---
    if materia == "Português":
        # Bloqueio de matemática no módulo de português
        termos_fora_de_contexto = ["+", "-", "*", "/", "=", "raiz", "equação", "calcula", "delta", "bhaskara", "geometria"]
        if any(termo in msg for termo in termos_fora_de_contexto):
            return (
                "<strong>Foco no Português!</strong><br><br>"
                "Detectei termos matemáticos. Para resolver cálculos, muda para o módulo de <b>Matemática</b> no menu lateral. "
                "Aqui, posso ajudar-te com gramática, literatura e escrita!"
            )

        # Novos Tópicos: Português
        if "figura" in msg and "linguagem" in msg:
            return (
                "<strong>Figuras de Linguagem:</strong><br><br>"
                "São recursos usados para dar mais expressividade ao texto. Exemplos comuns:<br>"
                "• <b>Metáfora:</b> Comparação implícita ('A vida é um rio').<br>"
                "• <b>Hipérbole:</b> Exagero intencional ('Morri de rir').<br>"
                "• <b>Personificação:</b> Dar vida a objetos ('O vento sussurrou').<br><br>"
                "Queres que eu analise uma frase tua para encontrar figuras?"
            )
        
        if "acento" in msg or "acentuação" in msg:
            return (
                "<strong>Regras de Acentuação (Acordo Ortográfico):</strong><br><br>"
                "1. <b>Oxítonas:</b> Acentuam-se as terminadas em <i>a, e, o, em, ens</i> (Ex: Café, Parabéns).<br>"
                "2. <b>Paroxítonas:</b> A maior parte das palavras portuguesas. Não levam acento se terminarem em <i>a, e, o</i>.<br>"
                "3. <b>Proparoxítonas:</b> <u>Todas</u> são acentuadas (Ex: Lâmpada, Matemática).<br><br>"
                "Tens dúvida em alguma palavra específica?"
            )

        if "redação" in msg or "texto" in msg:
            return (
                "<strong>Guia de Redação:</strong><br><br>"
                "• <b>Tese:</b> Define o teu ponto de vista logo no início.<br>"
                "• <b>Coesão:</b> Usa conectivos (visto que, além disso, contudo).<br>"
                "• <b>Revisão:</b> Verifica a concordância verbal e nominal antes de finalizar.<br><br>"
                "Gostarias de um tema para treinares a escrita hoje?"
            )
        
        if "verbo" in msg or "conjugação" in msg:
            return (
                "<strong>Dica de Verbos:</strong><br><br>"
                "Atenção aos verbos irregulares como 'Haver' (no sentido de existir, é impessoal) e 'Fazer' (indicando tempo decorrido, não vai para o plural).<br>"
                "Ex: <i>Faz</i> dois anos, e não <i>Fazem</i> dois anos."
            )

    # --- Lógica para MATEMÁTICA ---
    if materia == "Matemática":
        # Novos Tópicos: Matemática
        if "porcentagem" in msg or "%" in msg:
            return (
                "<strong>Cálculo de Porcentagem:</strong><br><br>"
                "Para calcular <i>X%</i> de um valor:<br>"
                "1. Multiplica o valor pela porcentagem.<br>"
                "2. Divide o resultado por 100.<br><br>"
                "<b>Exemplo:</b> 20% de 80 -> (20 * 80) / 100 = 16.<br>"
                "Dica: Multiplicar por 0,20 é o mesmo que calcular 20%!"
            )

        if "fração" in msg or "frações" in msg:
            return (
                "<strong>Operações com Frações:</strong><br><br>"
                "• <b>Soma/Subtração:</b> Se os denominadores forem iguais, soma os numeradores. Se diferentes, usa o MMC.<br>"
                "• <b>Multiplicação:</b> Numerador vezes numerador, denominador vezes denominador.<br>"
                "• <b>Divisão:</b> Mantém a primeira e multiplica pelo inverso da segunda.<br><br>"
                "Manda-me uma conta para resolvermos juntos!"
            )

        if "equação" in msg and ("2" in msg or "segundo" in msg):
            return (
                "<strong>Equação do 2º Grau:</strong><br><br>"
                "Usa a fórmula de Bhaskara: <b>Δ = b² - 4ac</b> e <b>x = (-b ± √Δ) / 2a</b>.<br>"
                "Lembra-te: se Δ for negativo, não existem raízes reais!"
            )
        
        if "regra de três" in msg or "regra de 3" in msg:
            return (
                "<strong>Regra de Três:</strong><br><br>"
                "Crucial para proporções! Se 10 canetas custam 5€, quanto custam 20?<br>"
                "10 --- 5<br>20 --- X<br>10X = 100 -> X = 10€.<br><br>"
                "Sempre organiza as grandezas em colunas antes de cruzar os valores."
            )

    return None

async def processar_ia(message: str, subject: str):
    await asyncio.sleep(1.0)
    
    resposta_fixa = obter_resposta_inteligente(message, subject)
    if resposta_fixa:
        return resposta_fixa
    
    # Respostas genéricas melhoradas
    if subject == "Matemática":
        respostas = [
            f"Interessante! Sobre '{message}', queres que eu te mostre um passo a passo prático ou preferes a teoria primeiro?",
            "A matemática é pura lógica. Vamos tentar resolver um exemplo parecido?",
            "Para dominar este tópico, o segredo é fazer muitos exercícios. Posso criar um desafio para ti?"
        ]
    else:
        respostas = [
            f"Sobre '{message}', a língua portuguesa tem nuances fascinantes. Gostarias de ver como isto cai nas provas?",
            "Ótima pergunta! A norma culta ajuda-nos a comunicar com mais precisão. Queres um exemplo de aplicação?",
            "Entendi a tua dúvida. No Português, o contexto é tudo. Vamos analisar mais a fundo?"
        ]
    
    return random.choice(respostas)

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        texto_resposta = await processar_ia(request.message, request.subject)
        return {"response": texto_resposta}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno.")

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    return """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EduIA - Sua Tutora Inteligente</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/css/all.min.css">
    <style>
        body { font-family: 'Segoe UI', system-ui, sans-serif; }
        .chat-bubble-user { background: linear-gradient(135deg, #3b82f6, #2563eb); color: white; padding: 1rem 1.25rem; border-radius: 1.5rem; border-top-right-radius: 0; max-width: 85%; align-self: flex-end; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); }
        .chat-bubble-bot { background-color: #f3f4f6; padding: 1rem 1.25rem; border-radius: 1.5rem; border-top-left-radius: 0; max-width: 85%; border: 1px solid #e5e7eb; }
        #chat-container::-webkit-scrollbar { width: 6px; }
        #chat-container::-webkit-scrollbar-thumb { background-color: #cbd5e1; border-radius: 20px; }
    </style>
</head>
<body class="bg-gray-50 h-screen overflow-hidden">

<div class="flex h-full">
    <!-- Sidebar -->
    <div class="w-72 bg-white border-r border-gray-200 flex flex-col hidden md:flex">
        <div class="p-6 border-b">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 bg-gradient-to-br from-blue-600 to-purple-600 rounded-2xl flex items-center justify-center text-white text-2xl font-bold">E</div>
                <div>
                    <h1 class="text-2xl font-bold text-gray-800">EduIA</h1>
                    <p class="text-xs text-gray-500 -mt-1">Tutora Inteligente</p>
                </div>
            </div>
        </div>

        <div class="p-4 space-y-3">
            <p class="text-xs font-bold text-gray-400 uppercase px-4">Matérias</p>
            <div onclick="selectSubject(0)" id="card-math" class="bg-blue-50 border-2 border-blue-200 rounded-2xl p-4 cursor-pointer transition-all">
                <div class="flex items-center gap-3 text-blue-600">
                    <i class="fa-solid fa-square-root-variable text-2xl"></i>
                    <h3 class="font-bold text-gray-800">Matemática</h3>
                </div>
            </div>
            <div onclick="selectSubject(1)" id="card-port" class="bg-white border border-gray-100 rounded-2xl p-4 cursor-pointer hover:bg-purple-50 transition-all">
                <div class="flex items-center gap-3 text-purple-600">
                    <i class="fa-solid fa-book text-2xl"></i>
                    <h3 class="font-bold text-gray-800">Português</h3>
                </div>
            </div>
        </div>
    </div>

    <!-- Chat Area -->
    <div class="flex-1 flex flex-col bg-white">
        <!-- Header -->
        <div class="px-6 py-4 border-b flex items-center justify-between">
            <div class="flex items-center gap-3">
                <div id="subject-icon" class="w-10 h-10 bg-blue-600 text-white rounded-xl flex items-center justify-center shadow-lg">
                    <i class="fa-solid fa-square-root-variable"></i>
                </div>
                <h2 id="subject-title" class="font-bold text-lg text-gray-800">Matemática</h2>
            </div>
        </div>

        <!-- Messages -->
        <div id="chat-container" class="flex-1 overflow-y-auto p-6 space-y-6 flex flex-col">
            <div id="welcome" class="text-center py-20">
                <div class="text-6xl mb-4">👩‍🏫</div>
                <h3 class="text-2xl font-bold text-gray-800">Olá! Eu sou a EduIA.</h3>
                <p class="text-gray-500">Como posso ajudar nos teus estudos hoje?</p>
            </div>
        </div>

        <!-- Input -->
        <div class="p-6 border-t">
            <div class="max-w-4xl mx-auto relative">
                <textarea id="user-input" rows="1" class="w-full bg-gray-100 border-none rounded-2xl px-6 py-4 pr-16 focus:ring-2 focus:ring-blue-500 focus:bg-white transition-all outline-none resize-none" placeholder="Pergunta-me sobre Equação do 2º Grau..."></textarea>
                <button onclick="sendMessage()" class="absolute right-2 top-2 bottom-2 px-4 bg-blue-600 text-white rounded-xl hover:bg-blue-700 transition-all">
                    <i class="fa-solid fa-paper-plane"></i>
                </button>
            </div>
        </div>
    </div>
</div>

<script>
    let currentSubject = "Matemática";

    function selectSubject(id) {
        const icon = document.getElementById('subject-icon');
        const title = document.getElementById('subject-title');
        const cardMath = document.getElementById('card-math');
        const cardPort = document.getElementById('card-port');
        const input = document.getElementById('user-input');

        if (id === 0) {
            currentSubject = "Matemática";
            title.innerText = "Matemática";
            input.placeholder = "Pergunta-me sobre Equação, Frações ou Porcentagem...";
            icon.className = "w-10 h-10 bg-blue-600 text-white rounded-xl flex items-center justify-center shadow-lg";
            icon.innerHTML = '<i class="fa-solid fa-square-root-variable"></i>';
            cardMath.className = "bg-blue-50 border-2 border-blue-200 rounded-2xl p-4 cursor-pointer";
            cardPort.className = "bg-white border border-gray-100 rounded-2xl p-4 cursor-pointer hover:bg-purple-50";
        } else {
            currentSubject = "Português";
            title.innerText = "Português";
            input.placeholder = "Dúvidas sobre Acentuação, Figuras de Linguagem ou Redação...";
            icon.className = "w-10 h-10 bg-purple-600 text-white rounded-xl flex items-center justify-center shadow-lg";
            icon.innerHTML = '<i class="fa-solid fa-book"></i>';
            cardPort.className = "bg-purple-50 border-2 border-purple-200 rounded-2xl p-4 cursor-pointer";
            cardMath.className = "bg-white border border-gray-100 rounded-2xl p-4 cursor-pointer hover:bg-blue-50";
        }
    }

    async function sendMessage() {
        const input = document.getElementById('user-input');
        const chat = document.getElementById('chat-container');
        const welcome = document.getElementById('welcome');
        const text = input.value.trim();

        if (!text) return;
        if (welcome) welcome.remove();

        const uDiv = document.createElement('div');
        uDiv.className = 'chat-bubble-user';
        uDiv.innerHTML = `<p>${text}</p>`;
        chat.appendChild(uDiv);
        input.value = '';
        chat.scrollTop = chat.scrollHeight;

        const bDiv = document.createElement('div');
        bDiv.className = 'chat-bubble-bot';
        bDiv.innerHTML = '<div class="flex gap-1"><span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce"></span><span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.2s"></span><span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.4s"></span></div>';
        chat.appendChild(bDiv);
        chat.scrollTop = chat.scrollHeight;

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text, subject: currentSubject })
            });
            const data = await response.json();
            
            bDiv.innerHTML = `
                <div class="flex gap-3">
                    <div class="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500 to-purple-500 text-white flex items-center justify-center shrink-0">IA</div>
                    <div class="text-gray-800 text-sm leading-relaxed">${data.response}</div>
                </div>`;
        } catch (e) {
            bDiv.innerHTML = "Erro ao contactar a tutora.";
        }
        chat.scrollTop = chat.scrollHeight;
    }

    document.getElementById('user-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
</script>
</body>
</html>
    """

def find_free_port(start_port: int = 8000, max_tries: int = 10):
    for port in range(start_port, start_port + max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return start_port

if __name__ == "__main__":
    port = find_free_port(8000)
    print(f"--- SERVIDOR INICIADO NA PORTA: {port} ---")
    uvicorn.run(app, host="127.0.0.1", port=port)