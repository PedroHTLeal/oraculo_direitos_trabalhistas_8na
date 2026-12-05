// Edição da versão com as duas vozes (04/12): narração combinada em gravacoes/audio/narracao-v3-combinada.wav
// (Pedro, Gerson bloco 6, Gerson bloco 7, Gerson encerramento e a gravação antiga do Pedro, nessa ordem).
// O bloco 8 e o "Somos a Kaleido Void Studios" ainda usam a gravação antiga do Pedro, até o Gerson gravar.
// ["s", n] = silêncio (mesma sequência da versão 2); ["x", n] = emenda curta entre arquivos.
window.EDICAO = [["s", 1.0], [0.8, 17.95], ["s", 1.2], [18.5, 19.85], ["x", 0.3], [334.91, 338.66], ["x", 0.3], [20.75, 26.72], ["s", 0.6], [26.68, 56.3], ["s", 2.6], [56.8, 75.7], ["s", 1.4], [76.7, 81.25], ["x", 0.3], [82.5, 86.05], ["s", 3.0], [86.85, 97.0], ["s", 0.6], [97.7, 101.35], ["s", 2.0], [101.85, 105.2], ["s", 0.8], [105.5, 116.2], ["s", 2.2], [118.0, 152.4], ["s", 1.5], [191.16, 233.06], ["s", 1.0], [236.3, 302.5], ["s", 1.0], [590.66, 601.76], ["s", 0.4], [610.36, 626.26], ["s", 0.8], [626.76, 649.56], ["s", 1.0], [154.5, 178.95], ["s", 1.2], [306.2, 308.8], ["x", 0.3], [181.1, 184.95], ["s", 0.6], [700.06, 700.96], ["s", 9.0]];
window.EDICAO_V2 = [
  ['s', 1.0],
  [0.6, 17.4],     
  ['s', 1.2],
  [18.0, 32.4],    
  ['s', 0.6],
  [33.2, 55.3],    
  [71.6, 79.6],    
  ['s', 2.6],
  [80.4, 99.6],    
  ['s', 1.4],
  [100.7, 106.6],  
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
  [183.8, 224.1],  
  ['s', 1.0],
  [225.9, 275.3],  
  ['s', 1.0],
  [277.3, 288.4],  
  ['s', 0.4],
  [297.0, 312.9],
  ['s', 0.8],
  [313.4, 336.2],  
  ['s', 1.0],
  [353.2, 378.1],  
  ['s', 1.2],
  [379.0, 385.7],  
  ['s', 0.6],
  [386.7, 387.6],
  ['s', 9.0],
];
// Âncoras [instante na narração da versão 2, instante na narração nova]: as cenas da versão 2 se encaixam nas falas novas
window.ANCORAS = [[0.8, 1.1], [3.6, 4.3], [8.0, 8.8], [14.3, 14.8], [17.2, 17.82], [18.3, 18.68], [19.6, 19.7], [21.7, 335.06], [25.2, 338.56], [25.3, 20.92], [32.1, 26.7], [33.5, 26.7], [38.5, 32.3], [43.2, 36.2], [46.0, 39.8], [49.6, 43.3], [55.0, 47.84], [71.9, 48.74], [75.2, 50.9], [77.0, 53.6], [78.6, 55.16], [79.4, 56.2], [80.7, 56.94], [83.4, 59.2], [88.0, 63.8], [94.0, 70.5], [96.4, 72.6], [99.3, 75.58], [101.0, 76.8], [103.8, 79.7], [106.4, 81.04], [107.0, 82.66], [110.2, 85.9], [110.9, 86.96], [114.5, 90.9], [120.4, 96.88], [121.7, 97.82], [124.3, 99.9], [125.6, 101.22], [126.5, 101.98], [129.4, 104.9], [133.9, 105.7], [136.4, 107.9], [137.0, 108.4], [140.8, 112.0], [144.5, 116.04], [145.9, 118.17], [149.6, 122.4], [152.8, 126.45], [155.9, 128.6], [158.5, 131.2], [161.4, 133.5], [165.0, 136.7], [166.8, 139.0], [168.6, 141.4], [170.0, 142.8], [171.2, 143.8], [172.4, 144.8], [175.9, 147.83], [177.6, 148.95], [181.2, 152.19], [184.0, 191.36], [187.0, 194.36], [189.5, 197.16], [197.4, 203.36], [203.2, 208.96], [207.2, 213.86], [209.3, 216.66], [210.7, 218.76], [214.3, 221.96], [219.3, 226.86], [223.9, 232.86], [226.2, 236.5], [228.9, 239.1], [231.2, 241.8], [235.6, 245.5], [237.4, 248.0], [242.9, 255.2], [246.0, 258.9], [246.7, 271.4], [249.6, 275.3], [252.1, 278.0], [256.9, 282.8], [261.3, 288.1], [263.0, 289.5], [269.3, 295.9], [273.0, 300.0], [275.0, 302.3], [277.6, 590.96], [336.0, 649.36], [353.4, 154.69], [357.4, 158.0], [357.6, 158.2], [360.4, 161.2], [364.5, 165.5], [370.6, 172.1], [374.6, 176.7], [377.9, 178.79], [379.2, 306.4], [381.4, 308.75], [381.45, 181.22], [383.3, 182.72], [385.4, 184.84], [386.9, 700.26], [387.4, 700.76]];
window.LEGENDAS = [[1.1, 4.3, "São sete e quarenta da manhã. A Maria pega o celular e lê:"], [4.3, 8.0, "\"a partir de amanhã, você não precisa mais vir.\""], [8.8, 14.1, "E agora? O que ela tem para receber? Quanto tempo ela tem? A quem ela pode recorrer?"], [14.8, 17.8, "Muita gente já passou por esse momento sem saber por onde começar."], [18.68, 19.7, "Oi! Eu sou o Pedro…"], [335.06, 338.56, "Somos a Kaleido Void Studios, da turma 8NA de Ciência da Computação."], [20.92, 23.3, "E este é o Oráculo dos Direitos Trabalhistas,"], [23.3, 26.7, "o nosso projeto integrador de Fábrica de Software e Tópicos Avançados."], [26.7, 31.7, "O problema não é a falta de direitos. É entender esses direitos."], [32.3, 36.2, "Aviso prévio indenizado. Verbas rescisórias. Multa do FGTS."], [36.2, 39.3, "A linguagem é difícil, a informação está espalhada…"], [39.8, 42.7, "e quem mais precisa é justamente quem tem menos acesso:"], [43.3, 47.8, "trabalhadores informais, de aplicativo, domésticos, jovens no primeiro emprego."], [48.74, 52.6, "E quando a pessoa pergunta para a internet, ou para um chat qualquer,"], [52.6, 54.4, "recebe uma resposta convincente… mas sem fonte nenhuma."], [55.16, 56.2, "E se ela estiver errada?"], [56.94, 58.7, "Foi pensando nisso que criamos o Oráculo."], [59.2, 63.8, "Você pergunta do seu jeito, com as suas palavras, e ele responde em linguagem simples,"], [63.8, 69.5, "usando uma única fonte oficial: a Cartilha de Direitos e Obrigações no Trabalho, do TRT4."], [70.5, 72.6, "Toda resposta mostra de onde veio."], [72.6, 75.6, "E quando a cartilha não fala do assunto, ele avisa. Não inventa."], [76.8, 79.2, "Vamos ver funcionando, no sistema que está no ar."], [79.7, 81.04, "Eu vou fazer a pergunta da Maria:"], [82.66, 85.9, "\"o patrão me mandou embora sem justa causa. O que eu recebo?\""], [86.96, 90.1, "Em poucos segundos, a resposta chega, em linguagem simples."], [90.9, 96.9, "Logo abaixo, aparece o trecho exato da cartilha que foi usado, com o link para a página oficial do TRT4."], [97.82, 99.6, "Agora, uma pergunta que não tem nada a ver:"], [99.6, 101.22, "\"qual é a capital da França?\""], [101.98, 104.9, "Ele não inventa: avisa que a cartilha não trata disso."], [105.7, 108.4, "Se a Maria quiser saber mais, é só clicar em \"Sim\"."], [108.4, 112.0, "Ela informa o nome e o e-mail, autoriza o uso dos dados, como manda a LGPD,"], [112.0, 116.0, "e recebe a resposta junto com sites e vídeos sobre o assunto."], [118.17, 122.4, "E quem cria uma conta pode escolher temas para acompanhar, como férias ou rescisão,"], [122.4, 125.3, "e recebe por e-mail cada novidade publicada pela equipe."], [126.45, 128.6, "Do outro lado, a equipe tem um painel."], [128.6, 132.9, "O dashboard mostra o uso real e, principalmente, as perguntas que ficaram sem resposta."], [133.5, 135.9, "Com um clique, a equipe inclui esse conteúdo na base."], [136.7, 141.4, "É pelo painel que cuidamos dos trechos da cartilha, dos sinônimos da busca,"], [141.4, 144.3, "dos vídeos enviados por e-mail, das novidades e dos relatórios."], [144.8, 146.9, "E cada perfil só acessa o que pode."], [147.83, 148.95, "Tudo funciona no celular."], [148.95, 152.2, "E a API está documentada, com trinta e oito rotas."], [191.36, 193.46, "Mas como tudo isso funciona por dentro?"], [194.36, 196.56, "A tela que você viu é feita em React."], [197.16, 202.16, "Quando a Maria pergunta, a pergunta vai para a nossa API em Python, com FastAPI."], [203.36, 208.36, "A API busca os trechos no banco de dados PostgreSQL, no Supabase,"], [208.96, 212.96, "chama a inteligência artificial do Google Gemini e devolve a resposta."], [213.86, 215.26, "Os e-mails saem pelo Gmail."], [216.66, 221.26, "O sistema está publicado na Vercel e, a cada alteração enviada ao GitHub,"], [221.96, 226.06, "cento e onze testes automáticos rodam antes de a nova versão ir ao ar."], [226.86, 232.86, "O banco tem catorze tabelas, senhas protegidas e controle de acesso por perfil."], [236.5, 238.4, "E aqui está o coração do projeto."], [239.1, 241.0, "Vamos fazer um raio-X da pergunta da Maria."], [241.8, 247.2, "Primeiro, o sistema traduz o jeito de falar do dia a dia: \"patrão\" vira \"empregador\"."], [248.0, 254.6, "Depois, busca na cartilha até sessenta trechos candidatos e coloca em ordem de relevância,"], [255.2, 258.9, "dando mais peso às palavras raras, que dizem mais sobre o assunto."], [259.8, 264.4, "Na pergunta da Maria, o trecho certo, \"Dispensa sem justa causa\","], [264.4, 270.5, "estava em nono lugar na busca do banco. Depois da reordenação, subiu para segundo."], [271.4, 277.3, "Só os seis melhores trechos vão para a IA, que escreve a resposta usando apenas eles."], [278.0, 281.9, "Essa técnica se chama RAG: geração aumentada por recuperação."], [282.8, 287.5, "Por fim, o sistema confere se cada fonte citada veio mesmo da busca."], [288.1, 289.5, "Se não veio, não aparece."], [289.5, 295.3, "E se o modelo principal estiver sobrecarregado, uma fila de modelos reserva assume na hora."], [295.9, 299.4, "Para medir a qualidade, testamos quinze perguntas de referência."], [300.0, 302.3, "As quinze foram aprovadas em todos os critérios."], [590.96, 592.76, "Agora, processamento e otimização."], [593.36, 595.26, "O dashboard faz cinco consultas ao banco."], [595.76, 597.96, "Uma depois da outra, levam quase um segundo."], [598.46, 601.56, "Em paralelo, com threads em Python, levam menos da metade:"], [610.56, 612.86, "duas vírgula três vezes mais rápido."], [613.56, 615.86, "Os e-mails das novidades também saem em paralelo."], [616.16, 617.76, "E a maior otimização é o próprio RAG:"], [618.46, 623.26, "em vez de mandar a cartilha inteira para a IA, com 217 trechos, mandamos só 6."], [623.76, 626.16, "Menos texto, resposta mais rápida."], [626.96, 629.06, "E CUDA e OpenCL?"], [629.76, 633.66, "Essas tecnologias aceleram cálculos pesados na placa de vídeo, a GPU."], [634.36, 636.76, "No Oráculo, a IA roda na nuvem do Google,"], [637.26, 639.96, "e o que mais pesa é a espera pela rede, não o cálculo."], [640.36, 642.36, "Por isso, threads foram a escolha certa."], [642.76, 646.16, "Se no futuro rodarmos um modelo próprio de busca semântica no nosso servidor,"], [646.66, 649.26, "aí sim a GPU, com CUDA, faria diferença."], [154.69, 160.4, "Foram onze Sprints, do planejamento à entrega, cada uma documentada, com versões publicadas e revisão de código."], [161.2, 164.8, "O resultado é um sistema no ar, gratuito, testado e documentado:"], [165.5, 171.3, "cento e treze testes, trinta e oito rotas de API e a cartilha inteira, organizada em vinte e cinco temas."], [172.1, 176.7, "E o nosso diferencial é juntar duas coisas que quase nunca andam juntas:"], [176.7, 178.8, "a linguagem simples de uma conversa e a segurança de uma fonte oficial."], [306.4, 308.75, "Agora a Maria sabe quais são os direitos dela."], [181.22, 184.84, "E você também pode saber: aponte a câmera para o QR Code e faça a sua pergunta."], [700.26, 700.76, "Obrigado!"]];
window.FALAS_BONECOS = [["pedro", 18.68, 19.7, "abertura"], ["pedro", 335.06, 338.56, "abertura"], ["pedro", 20.92, 26.7, "abertura"], ["gerson", 306.4, 308.75, "final"], ["pedro", 181.22, 184.84, "final"], ["pedro", 700.26, 700.76, "final"], ["gerson", 700.26, 700.76, "final"]];

function saidaDe(edicao, original) {
  // Os trechos podem vir de arquivos diferentes, fora de ordem: procura o trecho que contém o instante;
  // se ele caiu num corte, usa o início do trecho seguinte mais próximo
  let saida = 0, melhor = null;
  for (const parte of edicao) {
    if (parte[0] === 's' || parte[0] === 'x') { saida += parte[1]; continue; }
    const [a, b] = parte;
    if (original >= a && original <= b) return saida + (original - a);
    if (a > original && (melhor === null || a < melhor[0])) melhor = [a, saida];
    saida += b - a;
  }
  return melhor ? melhor[1] : saida;
}
function silencios(edicao) {
  const lista = []; let saida = 0;
  for (const parte of edicao) {
    if (parte[0] === 's') { lista.push([saida, saida + parte[1]]); saida += parte[1]; } else if (parte[0] === 'x') saida += parte[1]; else saida += parte[1] - parte[0];
  }
  return lista;
}
const sv2 = silencios(window.EDICAO_V2), snova = silencios(window.EDICAO);
const pares = [];
sv2.forEach((s, i) => { if (snova[i]) { pares.push([s[0], snova[i][0]], [s[1], snova[i][1]]); } });
window.ANCORAS.forEach(([v, n]) => pares.push([saidaDe(window.EDICAO_V2, v), saidaDe(window.EDICAO, n)]));
pares.sort((p, q) => p[0] - q[0]);
const ancorasSaida = pares.filter((p, i) => i === 0 || (p[0] > pares[i - 1][0] + 1e-6 && p[1] >= pares[i - 1][1]));
function mapear(x) {
  const P = ancorasSaida;
  if (x <= P[0][0]) return P[0][1] + (x - P[0][0]);
  for (let i = 1; i < P.length; i++) if (x <= P[i][0]) return P[i - 1][1] + (x - P[i - 1][0]) * (P[i][1] - P[i - 1][1]) / (P[i][0] - P[i - 1][0]);
  const u = P[P.length - 1]; return u[1] + (x - u[0]);
}
// As cenas usam os instantes da narração da versão 2; legendas e bocas dos bonecos, os da narração nova
window.noVideo = (antigo) => mapear(saidaDe(window.EDICAO_V2, antigo));
window.noVideoNovo = (novo) => saidaDe(window.EDICAO, novo);
window.DURACAO_EDITADA = window.EDICAO.reduce((t, p) => t + (p[0] === 's' || p[0] === 'x' ? p[1] : p[1] - p[0]), 0);
