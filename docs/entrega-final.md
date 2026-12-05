# Entrega Final — Fábrica de Software

## 1. Identificação

| | |
| --- | --- |
| **Projeto** | Oráculo dos Direitos Trabalhistas |
| **Disciplinas** | Fábrica de Software, integrada a Tópicos Avançados (com DevOps Tools) |
| **Curso e turma** | Ciência da Computação · 8NA |
| **Equipe** | Kaleido Void Studios |
| **Integrantes** | Pedro Henrique Tenório Leal (matrícula 01591056) · Gerson Martinho Mesquita Neto (matrícula 01604283) |
| **Versão entregue** | 1.0.0-rc.5 |

## 2. Descrição do projeto

O **Oráculo dos Direitos Trabalhistas** é uma plataforma web que recebe dúvidas em linguagem natural e responde, em linguagem simples, sobre direitos e obrigações no trabalho, usando **somente** a *Cartilha de Direitos e Obrigações no Trabalho* do TRT4 e sempre mostrando a fonte.

- **Problema:** termos jurídicos difíceis, informação espalhada e pouco confiável afastam as pessoas dos próprios direitos, principalmente informais, trabalhadores de aplicativo, domésticas, jovens e estagiários.
- **Solução:** uma consulta pública, sem cadastro, com Inteligência Artificial em arquitetura **RAG**: o sistema busca os trechos certos da cartilha e a IA escreve só com base neles; se a cartilha não trata do assunto, o sistema avisa em vez de inventar.
- **Módulos:** (1) gestão da base de conhecimento pela equipe, com dashboard e relatórios; (2) acompanhamento de temas, com novidades por e-mail; (3) consulta inteligente, com o "Saber mais" que envia a resposta, sites e vídeos por e-mail.
- **Tecnologias:** React 18 (Vite), Python 3.12 com FastAPI, PostgreSQL no Supabase, Google Gemini, Gmail (SMTP), GitHub Actions e Vercel.

## 3. Repositório no GitHub

**<https://github.com/PedroHTLeal/oraculo_direitos_trabalhistas_8na>**

O [README](../README.md) traz a descrição, o objetivo, as tecnologias, os requisitos, a instalação, a configuração, o banco de dados, a execução, a estrutura de pastas e a equipe.

## 4. Documentação

| Documento | Link |
| --- | --- |
| Manual Técnico (arquitetura, tecnologias, módulos, APIs, IA, regras de negócio, segurança) | [docs/manual-tecnico.md](manual-tecnico.md) |
| Manual do Usuário (com capturas de tela) | [docs/manual-do-usuario.md](manual-do-usuario.md) |
| Guia de instalação e execução | [docs/guia-de-instalacao.md](guia-de-instalacao.md) |
| Modelo do banco de dados (tabelas, chaves, regras) | [docs/banco-de-dados.md](banco-de-dados.md) |
| Diagramas: MER, modelo relacional, casos de uso, arquitetura | [docs/sprints/sprint-02/diagramas.md](sprints/sprint-02/diagramas.md) |
| Documentação da API | [docs/api.md](api.md) e Swagger em <https://oraculo-direitos-trabalhistas-8na.vercel.app/api/docs> |
| Componente avançado: avaliação da IA e paralelismo | [docs/avaliacao-ia.md](avaliacao-ia.md) e [docs/paralelismo.md](paralelismo.md) |
| Evidências dos testes (113 testes automatizados, roteiro no navegador, 42 capturas e a gravação da demonstração no sistema real) | [docs/evidencias/](evidencias/) e [Sprint 09](sprints/sprint-09/README.md) |
| Registro de decisões | [docs/decisoes.md](decisoes.md) |
| Documentação de cada Sprint e relatório único em PDF | [docs/README.md](README.md) e [docs/entrega/](entrega/) |
| Histórico de versões | [CHANGELOG.md](../CHANGELOG.md) |

## 5. Vídeos de apresentação

| Vídeo | Link |
| --- | --- |
| YouTube (horizontal, 6 min 12 s, com demonstração real do sistema publicado) | **<https://youtu.be/K-E71Mf6IAs>** |
| Instagram (vertical, 58 s, marcando @pryscillabgoncalves e @antenorparnaiba) | **<https://www.instagram.com/reel/DgkkbLJI_EDI56MTap4OV-GYvyANKc9nLwjIK80/>** |

Os roteiros estão em [docs/apresentacao/](apresentacao/).

## 6. Como acessar ou executar o sistema

**Sistema publicado (não precisa instalar nada):** <https://oraculo-direitos-trabalhistas-8na.vercel.app>

- **Consulta pública:** abra o endereço, digite a dúvida (por exemplo, "Quantos dias de férias eu tenho direito?") e clique em **Perguntar**.
- **Painel da equipe:** <https://oraculo-direitos-trabalhistas-8na.vercel.app/entrar>. As credenciais de avaliação são enviadas aos professores à parte, para não ficarem públicas no GitHub.
- **Documentação interativa da API:** <https://oraculo-direitos-trabalhistas-8na.vercel.app/api/docs>

**Executar no computador:** siga o [guia de instalação](guia-de-instalacao.md). Em resumo: clonar o repositório, copiar `backend/.env.example` para `backend/.env` e preencher as chaves, executar os scripts `001` a `008` da pasta `supabase/`, carregar a cartilha e rodar `iniciar.bat` (Windows) ou `./iniciar.sh` (Linux e macOS). O sistema abre em <http://localhost:8000>.

## 7. Observações técnicas

- **Planos gratuitos:** todos os serviços usam planos gratuitos. A primeira resposta do dia pode demorar alguns segundos enquanto o servidor da Vercel "acorda".
- **Banco de dados:** o Supabase gratuito pausa o banco depois de um período sem uso. Uma rotina do GitHub Actions usa o banco a cada 2 dias; se mesmo assim ele pausar, a mensagem "Ocorreu um erro inesperado" aparece e basta clicar em **Restore project** no Supabase.
- **Inteligência artificial:** o Gemini gratuito tem cota diária e picos de uso. Quando o modelo principal está ocupado, uma fila de 3 modelos reserva assume; se todos estiverem ocupados, o sistema pede para tentar de novo em alguns segundos.
- **Vídeos no e-mail:** sem a chave `YOUTUBE_API_KEY`, o e-mail traz os vídeos escolhidos pela equipe e um link para a pesquisa do YouTube só com vídeos sobre o assunto da pergunta.
- **Processamento e otimização (Tópicos Avançados):** o componente avançado é a IA com RAG. O processamento paralelo usa threads em Python no envio dos e-mails de novidades e nas consultas do dashboard ([detalhes e medições](paralelismo.md)). CUDA e OpenCL não se aplicam: o projeto não treina nem executa modelos localmente, e a IA roda na nuvem do Google (Gemini), que não exige GPU no servidor.
- **Qualidade:** 113 testes automatizados (pytest), ruff e ESLint, executados pelo GitHub Actions a cada envio ao `main`, que também publica a nova versão na Vercel.
- **Segurança:** as chaves ficam apenas no `backend/.env` (fora do GitHub) e nas variáveis de ambiente da Vercel; senhas com hash; tokens com validade; RLS no banco; consentimento LGPD antes de guardar nome e e-mail.
