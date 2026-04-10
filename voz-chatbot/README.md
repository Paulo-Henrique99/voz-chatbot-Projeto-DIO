# 🎙️ Assistente de Voz com Whisper e gTTS em Python

## 📌 Sobre o Projeto

Este projeto foi desenvolvido em Python com o objetivo de criar um assistente simples capaz de:

* Converter áudio em texto utilizando o modelo **Whisper** executado localmente;
* Exibir no terminal a transcrição do áudio informado;
* Gerar uma resposta automática baseada no texto capturado;
* Converter essa resposta em áudio utilizando a biblioteca **gTTS (Google Text-to-Speech)**.

---

## 🚀 Tecnologias Utilizadas

* **Python 3**
* **Whisper**
* **NumPy**
* **gTTS**
* **Wave**

---

## ⚙️ Funcionalidades

### 🎤 Transcrição de Áudio

O sistema lê um arquivo `.wav` contendo a fala do usuário e realiza a transcrição automática através do modelo Whisper.

### 💬 Resposta Simulada

Após identificar o texto, o sistema gera uma resposta simples reutilizando a frase informada.

### 🔊 Conversão Texto para Voz

A resposta gerada é convertida em áudio e salva como arquivo `.mp3`.

---

## 📌 Observações Técnicas

* A transcrição de voz é realizada **localmente na máquina**, utilizando o modelo Whisper sem necessidade de chamadas externas de API para reconhecimento de fala.
* A conversão de texto para voz utiliza a biblioteca **gTTS**, que depende de conexão com internet para gerar o áudio.

---

## 📂 Estrutura do Projeto

```bash
voz-chatbot/
│
├── main.py
├── audio.wav
├── resposta.mp3
└── README.md
```

---

## ▶️ Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/voz-chatbot.git
```

### 2. Acesse a pasta do projeto

```bash
cd voz-chatbot
```

### 3. Instale as dependências

```bash
pip install openai-whisper numpy gtts
```

### 4. Adicione seu arquivo de áudio

Insira um arquivo chamado:

```bash
audio.wav
```

na raiz do projeto.

### 5. Execute o programa

```bash
python main.py
```

---

## 📌 Exemplo de Saída

```bash
Você disse: Bom dia
Resposta: Você falou: Bom dia
Áudio resposta gerado com sucesso!
```

---

## 🧠 Aprendizados Aplicados

Durante o desenvolvimento deste projeto foram praticados conceitos como:

* Manipulação de arquivos de áudio em Python;
* Processamento de arrays com NumPy;
* Utilização de Inteligência Artificial para Speech-to-Text;
* Conversão de texto para voz;
* Estruturação de projetos Python para portfólio.

---

## 📈 Melhorias Futuras

* Captura de áudio diretamente pelo microfone;
* Integração com APIs de IA para respostas inteligentes;
* Interface gráfica para interação com usuário;
* Reprodução automática do áudio gerado.

---

## 👨‍💻 Autor

Desenvolvido por **Paulo Henrique Alves da Silva** 🚀
