# Guia de instalação e execução

Passo a passo para instalar e executar o **Oráculo dos Direitos Trabalhistas** do zero, no computador ou na internet. Os detalhes de cada serviço estão no [guia de configuração](configuracao.md), e a explicação técnica completa, no [Manual Técnico](manual-tecnico.md).

> **Para só usar o sistema**, não é preciso instalar nada: acesse https://oraculo-direitos-trabalhistas-8na.vercel.app (a equipe entra em `/entrar`).

## 1. O que você precisa

| Item | Para quê | Custo |
| --- | --- | --- |
| Python 3.12 ou mais novo | Backend (API) | Gratuito |
| Node.js 20 ou mais novo | Frontend (telas) | Gratuito |
| Git | Baixar o código | Gratuito |
| Conta no Supabase | Banco de dados | Plano gratuito |
| Conta no Google AI Studio | IA (Gemini) | Plano gratuito |
| Conta do Gmail com verificação em duas etapas | Envio dos e-mails | Gratuito |
| Conta no Google Cloud (opcional) | Vídeos do YouTube no e-mail | Gratuito |
| Conta na Vercel (opcional) | Publicar na internet | Plano gratuito |

## 2. Baixar o código

```bash
git clone https://github.com/PedroHTLeal/oraculo_direitos_trabalhistas_8na.git
cd oraculo_direitos_trabalhistas_8na
```

## 3. Configurar as chaves

```bash
cp backend/.env.example backend/.env
```

Abra o `backend/.env` e preencha (o arquivo nunca vai para o GitHub):

| Variável | Onde conseguir |
| --- | --- |
| `SUPABASE_URL` e `SUPABASE_SERVICE_ROLE_KEY` | Supabase › Project Settings › API ([guia, seção 1](configuracao.md#1-supabase-banco-de-dados)) |
| `GEMINI_API_KEY` | https://aistudio.google.com › Get API key ([guia, seção 2](configuracao.md#2-google-gemini-inteligência-artificial-gratuito)) |
| `EMAIL_REMETENTE` e `EMAIL_SENHA_APP` | Gmail e senha de app ([guia, seção 3](configuracao.md#3-e-mail-pelo-gmail-gratuito)) |
| `YOUTUBE_API_KEY` (opcional) | Google Cloud › YouTube Data API v3 ([guia, seção 4](configuracao.md#4-sites-e-vídeos-do-saber-mais)) |

## 4. Criar o banco de dados

1. No Supabase, crie um projeto (região **South America – São Paulo**).
2. Em **SQL Editor**, execute **em ordem** os arquivos da pasta [`supabase/`](../supabase/), do `001` ao `008` (cole o conteúdo de cada um e clique em **Run**).
3. Carregue a cartilha do TRT4 (25 temas e 217 trechos) e crie o primeiro administrador:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # no Linux ou macOS: source .venv/bin/activate
pip install -r requirements.txt
python scripts/carregar_cartilha.py
python scripts/criar_administrador.py
cd ..
```

A estrutura final do banco está em [banco-de-dados.md](banco-de-dados.md), e o MER e o modelo relacional, nos [diagramas](sprints/sprint-02/diagramas.md).

## 5. Executar

**No Windows**, na pasta do projeto:

```bash
iniciar.bat
```

O script instala as dependências que faltarem, compila as telas e abre o sistema em **http://localhost:8000**. No Linux ou macOS, use `./iniciar.sh`.

**Para desenvolver** (recarrega a cada alteração), em dois terminais, com o ambiente do Python ativado no primeiro:

```bash
cd backend && uvicorn app.main:app --reload --port 8000
```

```bash
cd frontend && npm install && npm run dev
```

As telas ficam em http://localhost:5173 e a documentação da API em http://localhost:8000/api/docs.

## 6. Conferir

1. Abra o sistema e faça uma pergunta, por exemplo "Quantos dias de férias eu tenho direito?". A resposta aparece com a fonte da cartilha.
2. Clique em **Sim** em "Quer saber mais sobre o assunto?", informe nome e e-mail e confira o e-mail recebido.
3. Entre em `/entrar` com o administrador criado no passo 4 e abra o **Dashboard**.
4. Rode os testes automatizados:

```bash
cd backend && pytest
```

## 7. Publicar na internet (opcional)

Importe o repositório na Vercel, cadastre as mesmas variáveis do `backend/.env` em **Settings › Environment Variables** e clique em **Deploy**. O passo a passo completo está no [guia de publicação](publicacao.md). Depois disso, cada envio ao `main` publica uma versão nova sozinho.

## 8. Problemas comuns

| Problema | Solução |
| --- | --- |
| "O serviço ainda não foi configurado" | Falta alguma variável no `backend/.env` (ou na Vercel) |
| "Ocorreu um erro inesperado" ao listar os temas | O banco gratuito do Supabase pode ter pausado: abra o projeto no Supabase e clique em **Restore project** |
| "A inteligência artificial está muito ocupada agora" | Pico de uso do plano gratuito do Gemini: tente de novo em alguns segundos |
| O e-mail não chega | Confira `EMAIL_REMETENTE` e `EMAIL_SENHA_APP` e a pasta de spam |
| `iniciar.bat` não encontra o Python ou o Node | Instale as versões do item 1 e marque "Add to PATH" na instalação do Python |
