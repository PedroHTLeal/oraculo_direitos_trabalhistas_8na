# Roteiro do vídeo horizontal (YouTube)

**Formato:** horizontal 16:9 (1920×1080 ou 1280×720) · **Duração:** até 10 minutos (roteiro com cerca de 9 min 30 s) · **Exigências da entrega:** problema, solução, tecnologias, arquitetura, funcionamento, componente avançado (IA) e resultados, **com demonstração real do sistema** (não só slides).

As cenas de demonstração podem usar as gravações reais feitas pelo roteiro [`gravar_videos.py`](../ferramentas/gravar_videos.py) (pasta `apresentacao/gravacoes/`, fora do GitHub) ou ser gravadas na hora com o sistema publicado. A narração sugerida está em cada cena; falem com as próprias palavras.

| # | Tempo | Cena (o que aparece) | Narração sugerida |
| --- | --- | --- | --- |
| 1 | 0:00–0:40 | Abertura: logo do Oráculo, nome do projeto, turma 8NA, Kaleido Void Studios, Pedro e Gerson | "Olá! Nós somos a Kaleido Void Studios, da turma 8NA de Ciência da Computação. Este é o Oráculo dos Direitos Trabalhistas, projeto de Fábrica de Software integrado a Tópicos Avançados." |
| 2 | 0:40–1:40 | Problema: imagens de trabalhadores, termos jurídicos difíceis, muita informação espalhada | "Muita gente não conhece os próprios direitos no trabalho: os termos são difíceis, a informação está espalhada e nem sempre é confiável. Isso pesa mais para informais, trabalhadores de aplicativo, domésticas, jovens e estagiários." |
| 3 | 1:40–2:30 | Solução: tela inicial do sistema publicado | "O Oráculo responde dúvidas em linguagem simples, usando só a Cartilha de Direitos e Obrigações no Trabalho do TRT4, e sempre mostra a fonte. Diferente de um assistente geral, ele não inventa: se a cartilha não trata do assunto, ele avisa." |
| 4 | 2:30–3:30 | Arquitetura: diagrama do [Manual Técnico](../manual-tecnico.md#1-visão-geral-da-arquitetura) e lista de tecnologias | "O frontend é em React; a API, em Python com FastAPI; o banco é PostgreSQL no Supabase; a IA é o Google Gemini; os e-mails saem pelo Gmail. Tudo publicado de graça na Vercel, com testes automáticos no GitHub a cada envio." |
| 5 | 3:30–5:00 | **Demonstração:** gravação `01-pergunta-e-resposta` (pergunta digitada, resposta no painel azul, fonte e "Ver na cartilha") | "Vou perguntar: quantos dias de férias eu tenho direito? … A resposta vem em linguagem simples, e aqui embaixo está o trecho da cartilha usado, com o link para o site do TRT4." |
| 6 | 5:00–6:00 | **Demonstração:** gravação `02-saber-mais` (Sim, nome, e-mail, autorização, "Pronto!") e a imagem do e-mail recebido | "Se a pessoa quiser saber mais, informa nome e e-mail, autoriza pela LGPD e recebe a resposta, sites e vídeos sobre o assunto, num e-mail com a identidade do Oráculo." |
| 7 | 6:00–6:30 | **Demonstração:** pergunta fora da cartilha ("Qual é a capital da França?") e a tela no celular | "E quando a pergunta não tem a ver com a cartilha, o sistema avisa em vez de inventar. As telas também funcionam no celular." |
| 8 | 6:30–8:00 | **Componente avançado (IA):** diagrama do RAG (busca → reordenação → IA → verificação) e a [avaliação da IA](../avaliacao-ia.md) | "O coração do projeto é o RAG: primeiro buscamos os trechos certos da cartilha, com sinônimos do dia a dia e mais peso para palavras raras; só então a IA escreve, usando apenas esses trechos, e o sistema confere se as fontes citadas existem. Avaliamos com 15 perguntas de referência e as 15 passaram. Quando o modelo principal está ocupado, uma fila de modelos reserva assume." |
| 9 | 8:00–9:00 | **Demonstração:** gravação `03-painel-da-equipe` (Dashboard, Base de conhecimento, Sinônimos, Sites e vídeos, Atualizações, Relatório com CSV) | "A equipe mantém tudo pelo painel: indicadores reais, o conteúdo da cartilha, os sinônimos da busca, os vídeos do e-mail, as novidades enviadas a quem acompanha cada tema e os relatórios com exportação." |
| 10 | 9:00–9:30 | Resultados: 111 testes, integração contínua, documentação da API (gravação `04-documentacao-api`), manuais | "Entregamos o sistema funcionando e publicado, 111 testes automatizados, a API documentada, os manuais do usuário e técnico e o registro de cada decisão, como a troca do WhatsApp pelo e-mail." |
| 11 | 9:30–9:45 | Encerramento: endereço do sistema e do GitHub na tela | "O Oráculo está no ar em oraculo-direitos-trabalhistas-8na.vercel.app, e o código, no GitHub. Obrigado!" |

## Dicas de gravação e edição

- Gravem a tela em 1920×1080 (no Windows, **Win + Alt + R** grava a janela com a Barra de Jogo; ou use o OBS Studio, gratuito).
- Gravem a narração separada, num lugar silencioso, e encaixem por cima das gravações na edição (CapCut, Clipchamp ou DaVinci Resolve, todos gratuitos).
- Mostrem o rosto de quem fala na abertura e no encerramento, se quiserem; o restante pode ser só a tela.
- Coloquem legendas: ajudam a acompanhar e deixam o vídeo acessível.
- **Antes de gravar:** abram o sistema uma vez para "acordar" o servidor e evitem gastar perguntas da IA com testes no mesmo dia, por causa da cota diária do plano gratuito.
- Publiquem no YouTube como **Público** ou **Não listado** e confiram o link numa janela anônima antes de colocar no documento de entrega.
