// Edição do vídeo vertical (Instagram): trechos curtos da narração do Pedro de 03/12.
// ["s", n] = n segundos sem fala. Lido pela página (vertical.html) e pelo montar_audio.py.
window.EDICAO = [
  ['s', 1.6],
  [7.9, 13.6],     // "E agora? O que ela tem para receber?..."
  ['s', 0.6],
  [33.3, 37.7],    // "O problema não é a falta de direitos..."
  ['s', 2.6],
  [83.3, 89.4],    // "Você pergunta do seu jeito... fonte oficial"
  ['s', 1.0],
  [93.9, 99.5],    // "Toda resposta mostra de onde veio... não inventa"
  ['s', 6.0],
  [381.95, 385.6], // "você também pode saber. Aponte a câmera..."
  ['s', 5.0],
];

window.LEGENDAS = [
  [8.0, 10.0, 'E agora? O que ela tem para receber?'],
  [10.8, 13.5, 'Quanto tempo ela tem? A quem ela pode recorrer?'],
  [33.5, 37.6, 'O problema não é a falta de direitos. É entender esses direitos.'],
  [83.4, 87.4, 'Você pergunta do seu jeito, com as suas palavras, e ele responde em linguagem simples,'],
  [87.8, 89.3, 'usando uma única fonte oficial.'],
  [94.0, 95.7, 'Toda resposta mostra de onde veio.'],
  [96.1, 99.3, 'E quando a cartilha não fala do assunto, ele avisa. Não inventa.'],
  [382.0, 382.9, 'Você também pode saber.'],
  [383.3, 385.4, 'Aponte a câmera para o QR Code e faça a sua pergunta.'],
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
