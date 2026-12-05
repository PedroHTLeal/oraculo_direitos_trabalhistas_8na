// Edição do vídeo vertical, versão 3 (05/12): até 55 s, com trechos de gravacoes/audio/narracao-v5-combinada.wav
// (Pedro a partir de 0 s; vídeo do Pedro a partir de 703,933 s; vídeo do Gerson a partir de 721,571 s).
// ["s", n] = n segundos sem fala. Lido pela página (vertical3.html) e pelo montar_audio.py.
window.EDICAO = [
  ['s', 1.4],
  [8.6, 14.3],          // "E agora? O que ela tem para receber?..."
  ['s', 0.4],
  [704.433, 706.083],   // vídeo do Pedro: "Oi, eu sou o Pedro"
  [722.171, 728.271],   // vídeo do Gerson: "e eu sou o Gerson, somos a Kaleido Void Studios..."
  [712.183, 714.283],   // vídeo do Pedro: "e este é o Oráculo dos Direitos Trabalhistas"
  ['s', 0.5],
  [26.6, 31.85],        // "O problema não é a falta de direitos..."
  ['s', 1.8],
  [59.05, 65.35],       // "Você pergunta do seu jeito... usando a única fonte oficial"
  ['s', 1.6],
  [70.3, 75.75],        // "Toda resposta mostra de onde veio... não inventa"
  ['s', 6.2],
  [181.05, 184.95],     // "E você também pode saber: aponte a câmera..."
  ['s', 4.2],
];

window.LEGENDAS = [
  [8.84, 11.0, 'E agora? O que ela tem para receber?'],
  [11.58, 14.1, 'Quanto tempo ela tem? A quem ela pode recorrer?'],
  [704.713, 705.833, 'Oi! Eu sou o Pedro…'],
  [722.351, 728.131, '…e eu sou o Gerson. Somos a Kaleido Void Studios, da turma 8NA de Ciência da Computação.'],
  [712.293, 714.233, 'E este é o Oráculo dos Direitos Trabalhistas.'],
  [26.7, 31.7, 'O problema não é a falta de direitos. É entender esses direitos.'],
  [59.18, 63.2, 'Você pergunta do seu jeito, com as suas palavras, e ele responde em linguagem simples,'],
  [63.46, 65.28, 'usando uma única fonte oficial.'],
  [70.46, 72.04, 'Toda resposta mostra de onde veio.'],
  [72.46, 75.58, 'E quando a cartilha não fala do assunto, ele avisa. Não inventa.'],
  [181.22, 182.3, 'Você também pode saber:'],
  [182.72, 184.84, 'aponte a câmera para o QR Code e faça a sua pergunta.'],
];

// Instante da narração → instante no vídeo (os trechos vêm de arquivos diferentes, fora de ordem)
window.noVideo = function (original) {
  let saida = 0, melhor = null;
  for (const parte of window.EDICAO) {
    if (parte[0] === 's') { saida += parte[1]; continue; }
    const [a, b] = parte;
    if (original >= a && original <= b) return saida + (original - a);
    if (a > original && (melhor === null || a < melhor[0])) melhor = [a, saida];
    saida += b - a;
  }
  return melhor ? melhor[1] : saida;
};
window.DURACAO_EDITADA = window.EDICAO.reduce((t, p) => t + (p[0] === 's' ? p[1] : p[1] - p[0]), 0);
