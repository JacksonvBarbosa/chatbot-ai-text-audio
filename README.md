# 🎤 Chatbot por Voz com IA

Bem-vindo ao **Chatbot por Voz com IA**, um assistente inteligente que permite gravar áudio pelo microfone, transcrever sua fala em texto, gerar respostas usando inteligência artificial e ouvir a resposta em áudio diretamente pelo aplicativo.

Este projeto foi desenvolvido com foco em **processamento de áudio local**, **IA generativa** e **experiência interativa**, sendo ideal para estudos, demonstrações técnicas e portfólio profissional.

---

## 🚀 Funcionalidades

- Gravação de áudio pelo microfone:
  - ⏱️ **Modo por tempo**: escolha a duração da gravação em segundos.
  - ⏯️ **Modo manual**: iniciar e parar gravação com botões no Streamlit.
- Transcrição de áudio em texto usando **Faster-Whisper** (rápido e estável em Windows, Linux e macOS).
- Geração de resposta em texto com **ChatGPT API (OpenAI)**.
- Conversão de texto em fala (**Text-to-Speech**) usando **pyttsx3 ou gTTS**.
- Player de áudio integrado para ouvir:
  - O áudio gravado pelo usuário
  - A resposta da IA
- Interface intuitiva e interativa via **Streamlit**.
- Compatível com **Python 3.11+**, Windows, Linux e macOS.
- Execução local ou via **Docker**.

---

## 🗂️ Estrutura do Projeto

```text
chatbot_projeto
│
├─ .venv/                  # Ambiente virtual (opcional)
├─ record_audio/           # Áudios gravados pelo usuário
├─ response_audio/         # Áudios gerados pelo TTS da IA
├─ src/
│  ├─ chatbot_project/
│  │  ├─ audio/            # Gravação de áudio e TTS
│  │  ├─ llm/              # Integração com ChatGPT (OpenAI)
│  │  ├─ speech/           # Transcrição de áudio (Whisper / Faster-Whisper)
│  │  └─ ui/               # Aplicação Streamlit
│  └─ main.py              # Ponto de entrada principal (opcional)
├─ .env                    # Variáveis de ambiente (API Keys)
├─ python-version          # Versão do Python utilizada
├─ poetry.lock             # Dependências travadas pelo Poetry
├─ pyproject.toml          # Configurações do Poetry
├─ Dockerfile              # Imagem Docker para execução local
├─ docker-compose.yml      # Orquestração do container
└─ README.md               # Documentação do projeto
```

## 🛠 Tecnologias Utilizadas

- Python 3.11+
- Streamlit – Interface web interativa
- Faster-Whisper – Transcrição de áudio
- OpenAI API (ChatGPT) – Geração de respostas inteligentes
- pyttsx3 / gTTS – Text-to-Speech
- SoundDevice – Gravação de áudio
- NumPy e SciPy – Processamento de áudio
- Docker – Padronização do ambiente de execução

## ⚡ Pré-requisitos

Antes de rodar o projeto, você precisará de uma das opções abaixo:

**Opção A - Docker (recomendado)**

- Docker
- Docker Compose

**Opção B - Execução local**
- Python 3.11+ instalado
- Instalar o Poetry
- Conta e API Key do OpenAI para ChatGPT

## 🐳 Como Rodar com Docker (Recomendado)

Esta é a forma mais simples e confiável, pois garante todas as dependências de áudio (PortAudio, FFmpeg, etc).

1️⃣ **Clone o repositório**

```bash
git clone https://github.com/JacksonvBarbosa/chatbot-ai-text-audio.git
cd chatbot_ai_text_audio
```

2️⃣ **Crie o arquivo .env**

```bash
OPENAI_API_KEY="sua_chave_api_aqui"
```

3️⃣ **Suba o container**

```bash
docker-compose up --build
```

4️⃣ **Acesse no navegador**

```bash
http://localhost:8501
```
## 💻 Como Rodar Localmente (Sem Docker)

## Usando Poetry (recomendado)

2. Instale as dependências:
```bash
poetry install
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

## 🎤 Como Usar o Aplicativo

1. Escolha o modo de gravação:

    - ⏱️ Por tempo: selecione a duração e clique em Gravar.
    - ⏯️ Manual: clique em Iniciar gravação, fale, depois clique em Parar gravação.

2. Clique em Processar áudio para transcrever e gerar a resposta da IA.

3. A resposta aparecerá em texto.

4. Para ouvir a resposta em áudio, clique em Ouvir resposta.

5. Você pode ouvir a gravação original ou a resposta quantas vezes quiser sem resetar a tela.

## ☁️ Sobre Deploy em Streamlit Cloud

⚠️ **Importante**

Este projeto não é compatível com Streamlit Cloud para uso completo, pois:

  - O Streamlit Cloud não suporta acesso a microfone

  - Bibliotecas como sounddevice e PortAudio exigem hardware local

👉 Por isso, a execução correta deve ser feita localmente ou via Docker.

Essa limitação é da plataforma, não do projeto.

## ⚠️ Observações Importantes

- O áudio da resposta é salvo em response_audio/ para reutilização.

- Certifique-se de que o microfone está habilitado no sistema operacional.

- Em Windows, caso haja problemas com Whisper:

  - Utilize CPU

  - Configure fp16=False

- Para melhor experiência, use fones de ouvido.

- Projeto ideal para estudos de:

  - IA Generativa

  - Processamento de áudio

  - Aplicações interativas com Streamlit

  ---

  ## 📌 Autor

Projeto desenvolvido para fins educacionais, portfólio e demonstração técnica de integração entre voz, IA e aplicações web.