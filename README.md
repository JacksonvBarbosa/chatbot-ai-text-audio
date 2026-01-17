# 🎤 Chatbot por Voz com IA

Bem-vindo ao **Chatbot por Voz com IA**, um assistente inteligente que permite gravar áudio, transcrever sua fala em texto, gerar respostas usando inteligência artificial e ouvir a resposta em áudio diretamente pelo aplicativo.  

---

## 🚀 Funcionalidades

- Gravação de áudio pelo microfone:
  - ⏱️ **Modo por tempo**: escolha a duração da gravação em segundos.
  - ⏯️ **Modo manual**: iniciar e parar gravação com botões no Streamlit.
- Transcrição de áudio em texto usando **Faster-Whisper** (mais rápido e estável em Windows, Linux e macOS).
- Geração de resposta em texto com **ChatGPT API**.
- Conversão de texto em fala (**TTS**) usando **pyttsx3 ou gTTS**.
- Player de áudio integrado para ouvir tanto a gravação quanto a resposta da IA.
- Interface intuitiva e interativa via **Streamlit**.
- Compatível com **Python 3.11+**, Windows, Linux e macOS.

---

## 🗂️ Estrutura do Projeto

```text
chatbot_projeto
│
├─ .venv/                  # Ambiente virtual
├─ record_audio/           # Áudios gravados pelo usuário
├─ response_audio/         # Áudios gerados pelo TTS da IA
├─ src/
│  ├─ chatbot_project/
│  │  ├─ audio/            # Gravação e TTS
│  │  ├─ llm/              # Integração com ChatGPT
│  │  ├─ speech/           # Transcrição de áudio (Whisper/Faster-Whisper)
│  │  └─ ui/               # App Streamlit
│  └─ main.py              # Ponto de entrada principal (opcional)
├─ .env                    # Configurações de API
├─ python-version          # Versão do Python utilizada
├─ poetry.lock             # Dependências travadas pelo Poetry
├─ pyproject.toml          # Configurações do Poetry
└─ README.md               # Este arquivo
```
## 🛠 Tecnologias Utilizadas

- Python 3.11+
- Streamlit – Interface web interativa
- Faster-Whisper – Transcrição de áudio
- ChatGPT API – Geração de respostas inteligentes
- pyttsx3 / gTTS – Text-to-Speech
- SoundDevice – Gravação de áudio
- NumPy e SciPy – Processamento de áudio

## ⚡ Pré-requisitos

1. Antes de rodar o projeto, é necessário:

- Python 3.11+ instalado
- Instalar o Poetry
- Conta e API Key do OpenAI para ChatGPT

## 💻 Como Rodar Localmente

Clone o repositório:
```bash
git clone https://github.com/SEU_USUARIO/chatbot_projeto.git
cd chatbot_projeto
```

## Usando Poetry (recomendado)

2. Instale as dependências:
```bash
poetry install
```

3. Configure o arquivo .env na raiz:
```bash
OPENAI_API_KEY="sua_chave_api_aqui"
```

4. Ative o ambiente virtual:
```bash
poetry shell
```

5. Execute o app Streamlit:

```bash
streamlit run src/chatbot_project/ui/app_chatbot.py
```

6. Abra o navegador no endereço fornecido pelo Streamlit (geralmente http://localhost:8501).


## Alternativa: Usando ambiente virtual .venv (sem Poetry)

Caso você não queira usar o Poetry, pode criar e ativar um ambiente virtual manualmente:

1. Criar o ambiente virtual:
```bash
python -m venv .venv
```

2. Ativar o ambiente:

- Windows (PowerShell):
```bash
.venv\Scripts\Activate.ps1
```

- Windows (CMD):
```bash
.venv\Scripts\activate.bat
```

- Linux/macOS:
```bash
source .venv/bin/activate
```

3. Instalar as dependências diretamente:
```bash
pip install -r requirements.txt
```

(crie requirements.txt a partir do poetry export -f requirements.txt --output requirements.txt se necessário)

4. Execute o app Streamlit:
```bash
streamlit run src/chatbot_project/ui/app_chatbot.py
```

Abra o navegador no endereço fornecido pelo Streamlit (geralmente http://localhost:8501).

## 🎤 Como Usar

1. Escolha o modo de gravação:

    - ⏱️ Por tempo: selecione a duração e clique em Gravar.
    - ⏯️ Manual: clique em Iniciar gravação, fale, depois clique em Parar gravação.

2. Clique em Processar áudio para transcrever e gerar a resposta da IA.

3. A resposta aparecerá em texto.

4. Para ouvir a resposta em áudio, clique em Ouvir resposta.

5. Você pode ouvir a gravação original ou a resposta quantas vezes quiser sem resetar a tela.

## ☁️ Deploy no Streamlit Cloud

1. Acesse Streamlit Cloud.

2. Conecte seu repositório do GitHub.

3. Configure a variável de ambiente OPENAI_API_KEY.

4. Clique em Deploy e compartilhe o link com recrutadores ou usuários.

## ⚠️ Observações Importantes

- O modo manual e o TTS funcionam sem necessidade de terminal.

- O áudio da resposta é salvo em response_audio/ para reutilização e reprodução múltipla.

- Certifique-se de ter microfone ativo e permissões corretas.

- Em Windows, se houver problema com o Whisper/Faster-Whisper, use CPU e fp16=False.

- Para melhor experiência, use fones de ouvido ao ouvir respostas.