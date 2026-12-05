// Edição da narração do Pedro (03/12, versão 2): trechos do áudio original, em segundos, na ordem do vídeo.
// ["s", n] = n segundos sem fala. Lido pela página (previa2.html) e pelo montar_audio.py.
window.EDICAO = [
  ['s', 1.0],
  [0.6, 17.4],     // 1 · a mensagem
  ['s', 1.2],
  [18.0, 32.4],    // 2 · quem somos
  ['s', 0.6],
  [33.2, 55.3],    // 3 · o problema
  [71.6, 79.6],    //     (segunda tomada do "chat qualquer")
  ['s', 2.6],
  [80.4, 99.6],    // 4 · a solução
  ['s', 1.4],
  [100.7, 106.6],  // 5 · funcionando de verdade
  [106.8, 110.4],
  ['s', 3.0],
  [110.7, 120.7],
  ['s', 0.6],
  [121.5, 125.9],
  ['s', 2.0],
  [126.3, 129.6],
  ['s', 0.8],
  [133.6, 145.0],
  ['s', 2.2],
  [145.6, 181.4],
  ['s', 1.5],
  [183.8, 224.1],  // 6 · por dentro
  ['s', 1.0],
  [225.9, 275.3],  // 7 · raio-X da IA
  ['s', 1.0],
  [277.3, 288.4],  // 8 · processamento
  ['s', 0.4],
  [297.0, 312.9],
  ['s', 0.8],
  [313.4, 336.2],  //     CUDA e OpenCL
  ['s', 1.0],
  [353.2, 378.1],  // 9 · resultados (segunda tomada)
  ['s', 1.2],
  [379.0, 385.7],  // 10 · encerramento
  ['s', 0.6],
  [386.7, 387.6],
  ['s', 9.0],
];

// Legendas: [início, fim] no áudio original e o texto revisado.
window.LEGENDAS = [
  [0.8, 3.5, 'São sete e quarenta da manhã. A Maria pega o celular e lê:'],
  [3.5, 7.3, '"a partir de amanhã, você não precisa mais vir."'],
  [8.0, 13.5, 'E agora? O que ela tem para receber? Quanto tempo ela tem? A quem ela pode recorrer?'],
  [14.3, 17.2, 'Muita gente já passou por esse momento sem saber por onde começar.'],
  [18.3, 21.1, 'Oi! Eu sou o Pedro… e eu sou o Gerson.'],
  [21.7, 25.2, 'Somos a Kaleido Void Studios, da turma 8NA de Ciência da Computação.'],
  [25.2, 28.4, 'E este é o Oráculo dos Direitos Trabalhistas,'],
  [28.4, 32.1, 'o nosso projeto integrador de Fábrica de Software e Tópicos Avançados.'],
  [33.5, 37.6, 'O problema não é a falta de direitos. É entender esses direitos.'],
  [38.5, 43.2, 'Aviso prévio indenizado. Verbas rescisórias. Multa do FGTS.'],
  [43.2, 46.0, 'A linguagem é difícil, a informação está espalhada…'],
  [46.0, 49.6, 'e quem mais precisa é justamente quem tem menos acesso:'],
  [49.6, 55.0, 'trabalhadores informais, de aplicativo, domésticos, jovens no primeiro emprego.'],
  [71.9, 75.2, 'E quando a pessoa pergunta para a internet, ou para um chat qualquer,'],
  [75.2, 77.8, 'recebe uma resposta convincente… mas sem fonte nenhuma.'],
  [78.6, 79.4, 'E se ela estiver errada?'],
  [80.7, 82.7, 'Foi pensando nisso que criamos o Oráculo.'],
  [83.4, 88.0, 'Você pergunta do seu jeito, com as suas palavras, e ele responde em linguagem simples,'],
  [88.0, 93.4, 'usando uma única fonte oficial: a Cartilha de Direitos e Obrigações no Trabalho, do TRT4.'],
  [94.0, 96.4, 'Toda resposta mostra de onde veio.'],
  [96.4, 99.3, 'E quando a cartilha não fala do assunto, ele avisa. Não inventa.'],
  [101.0, 103.2, 'Vamos ver funcionando, no sistema que está no ar.'],
  [103.8, 106.4, 'Eu vou fazer a pergunta da Maria, do jeito que ela falaria:'],
  [107.0, 110.2, '"o patrão me mandou embora sem justa causa. O que eu recebo?"'],
  [110.9, 113.8, 'Em poucos segundos, a resposta chega, em linguagem simples.'],
  [114.5, 120.4, 'Logo abaixo, aparece o trecho exato da cartilha que foi usado, com o link para a página oficial do TRT4.'],
  [121.7, 123.6, 'Agora, uma pergunta que não tem nada a ver:'],
  [124.3, 125.6, '"qual é a capital da França?"'],
  [126.5, 129.4, 'Ele não inventa: avisa que a cartilha não trata disso.'],
  [133.9, 136.4, 'Se a Maria quiser saber mais, é só clicar em "Sim".'],
  [137.0, 140.8, 'Ela informa o nome e o e-mail, autoriza o uso dos dados, como manda a LGPD,'],
  [140.8, 144.5, 'e recebe a resposta junto com sites e vídeos sobre o assunto.'],
  [145.9, 149.6, 'E quem cria uma conta pode escolher temas para acompanhar, como férias ou rescisão,'],
  [149.6, 152.8, 'e recebe por e-mail cada novidade publicada pela equipe.'],
  [152.8, 155.5, 'Do outro lado, a equipe tem um painel.'],
  [155.9, 160.8, 'O dashboard mostra o uso real e, principalmente, as perguntas que ficaram sem resposta.'],
  [161.4, 164.0, 'Com um clique, a equipe inclui esse conteúdo na base.'],
  [165.0, 168.6, 'É pelo painel que cuidamos dos trechos da cartilha, dos sinônimos da busca,'],
  [168.6, 172.0, 'dos vídeos enviados por e-mail, das novidades e dos relatórios.'],
  [172.4, 175.0, 'E cada perfil só acessa o que pode.'],
  [175.9, 177.1, 'Tudo funciona no celular.'],
  [177.6, 181.2, 'E a API está documentada, com trinta e oito rotas.'],
  [184.0, 186.4, 'Mas como tudo isso funciona por dentro?'],
  [187.0, 188.9, 'A tela que você viu é feita em React.'],
  [189.5, 195.9, 'Quando a Maria pergunta, a pergunta vai para a nossa API em Python, com FastAPI.'],
  [197.4, 202.6, 'A API busca os trechos no banco de dados PostgreSQL, no Supabase,'],
  [203.2, 206.2, 'chama a inteligência artificial do Google Gemini e devolve a resposta.'],
  [207.2, 208.6, 'Os e-mails saem pelo Gmail.'],
  [209.3, 210.7, 'O sistema está publicado na Vercel.'],
  [210.7, 213.3, 'E, a cada alteração enviada ao GitHub,'],
  [214.3, 218.8, 'cento e onze testes automáticos rodam antes de a nova versão ir ao ar.'],
  [219.3, 223.9, 'O banco tem catorze tabelas, senhas protegidas e controle de acesso por perfil.'],
  [226.2, 228.1, 'E aqui está o coração do projeto.'],
  [228.9, 230.5, 'Vamos fazer um raio-X da pergunta da Maria.'],
  [231.2, 236.8, 'Primeiro, o sistema traduz o jeito de falar do dia a dia: "patrão" vira "empregador".'],
  [237.4, 242.7, 'Depois, busca na cartilha até sessenta trechos candidatos e coloca em ordem de relevância,'],
  [242.9, 246.0, 'dando mais peso às palavras raras, que dizem mais sobre o assunto.'],
  [246.7, 251.3, 'Só os seis melhores trechos vão para a IA, que escreve a resposta usando apenas eles.'],
  [252.1, 256.1, 'Essa técnica se chama RAG: geração aumentada por recuperação.'],
  [256.9, 260.6, 'Por fim, o sistema confere se cada fonte citada veio mesmo da busca.'],
  [261.3, 263.0, 'Se não veio, não aparece.'],
  [263.0, 268.6, 'E se o modelo principal estiver sobrecarregado, uma fila de modelos reserva assume na hora.'],
  [269.3, 272.4, 'Para medir a qualidade, testamos quinze perguntas de referência.'],
  [273.0, 275.0, 'As quinze foram aprovadas em todos os critérios.'],
  [277.6, 279.4, 'Agora, processamento e otimização.'],
  [280.0, 281.9, 'O dashboard faz cinco consultas ao banco.'],
  [282.4, 284.6, 'Uma depois da outra, levam quase um segundo.'],
  [285.1, 288.2, 'Em paralelo, com threads em Python, levam menos da metade:'],
  [297.2, 299.5, 'duas vírgula três vezes mais rápido.'],
  [300.2, 302.5, 'Os e-mails das novidades também saem em paralelo.'],
  [302.8, 304.4, 'E a maior otimização é o próprio RAG:'],
  [305.1, 309.9, 'em vez de mandar a cartilha inteira para a IA, com 217 trechos, mandamos só 6.'],
  [310.4, 312.8, 'Menos texto, resposta mais rápida.'],
  [313.6, 315.7, 'E CUDA e OpenCL?'],
  [316.4, 320.3, 'Essas tecnologias aceleram cálculos pesados na placa de vídeo, a GPU.'],
  [321.0, 323.4, 'No Oráculo, a IA roda na nuvem do Google,'],
  [323.9, 326.6, 'e o que mais pesa é a espera pela rede, não o cálculo.'],
  [327.0, 329.0, 'Por isso, threads foram a escolha certa.'],
  [329.4, 332.8, 'Se no futuro rodarmos um modelo próprio de busca semântica no nosso servidor,'],
  [333.3, 335.9, 'aí sim a GPU, com CUDA, faria diferença.'],
  [353.4, 357.6, 'Foram onze Sprints, do planejamento à entrega, cada uma documentada,'],
  [357.6, 359.6, 'com versões publicadas e revisão de código.'],
  [360.4, 363.9, 'O resultado é um sistema no ar, gratuito, testado e documentado:'],
  [364.5, 370.0, 'cento e onze testes, trinta e oito rotas de API e a cartilha inteira, organizada em vinte e cinco temas.'],
  [370.6, 374.6, 'E o nosso diferencial é juntar duas coisas que quase nunca andam juntas:'],
  [374.6, 377.9, 'a linguagem simples de uma conversa e a segurança de uma fonte oficial.'],
  [379.2, 381.4, 'Agora a Maria sabe quais são os direitos dela.'],
  [381.4, 385.4, 'E você também pode saber: aponte a câmera para o QR Code e faça a sua pergunta.'],
  [386.9, 387.4, 'Obrigado!'],
];

// Quem "fala" em cada trecho nas cenas com os bonecos (para animar a boca)
window.FALAS_BONECOS = [
  ['pedro', 18.3, 19.6], ['gerson', 19.7, 21.1], ['gerson', 21.7, 25.2], ['pedro', 25.2, 32.1],
  ['gerson', 379.2, 381.4], ['pedro', 381.4, 385.4], ['pedro', 386.9, 387.4], ['gerson', 386.9, 387.4],
];

window.noVideo = function (original) {
  let saida = 0;
  for (const parte of window.EDICAO) {
    if (parte[0] === 's') { saida += parte[1]; continue; }
    const [a, b] = parte;
    if (original < a) return saida;
    if (original <= b) return saida + (original - a);
    saida += b - a;
  }
  return saida;
};
window.DURACAO_EDITADA = window.EDICAO.reduce((t, p) => t + (p[0] === 's' ? p[1] : p[1] - p[0]), 0);
