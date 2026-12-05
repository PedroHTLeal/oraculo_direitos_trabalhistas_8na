// Edição do vídeo vertical, versão 4 (05/12): até 55 s, narrado do começo ao fim (Pedro e Gerson),
// com trechos de gravacoes/audio/narracao-v5-combinada.wav. ["s", n] = n segundos sem fala.
window.EDICAO = [["s", 0.8], [0.95, 8.1], ["s", 0.45], [8.7, 11.1], ["s", 0.5], [56.8, 58.8], ["s", 0.2], [704.433, 706.083], [722.171, 723.771], ["s", 0.3], [79.55, 81.2], ["s", 0.3], [82.5, 86.05], ["s", 1.0], [86.85, 90.3], ["s", 0.8], [191.16, 193.61], ["s", 0.4], [203.16, 213.11], ["s", 0.5], [171.95, 178.95], ["s", 0.4], [181.05, 184.95], ["s", 2.4]];
window.LEGENDAS = [[1.14, 5.38, "São sete e quarenta da manhã. A Maria pega o celular e lê:"], [5.94, 7.96, "\"a partir de amanhã, você não precisa mais vir.\""], [8.84, 10.98, "E agora? O que ela tem para receber?"], [56.94, 58.66, "Foi pensando nisso que criamos o Oráculo."], [704.713, 705.833, "Oi! Eu sou o Pedro…"], [722.351, 723.631, "…e eu sou o Gerson."], [79.72, 81.04, "Eu vou fazer a pergunta da Maria:"], [82.66, 85.9, "\"o patrão me mandou embora sem justa causa. O que eu recebo?\""], [86.96, 90.12, "Em poucos segundos, a resposta chega, em linguagem simples."], [191.36, 193.46, "Mas como tudo isso funciona por dentro?"], [203.36, 208.36, "A API busca os trechos no banco de dados PostgreSQL, no Supabase,"], [208.96, 212.96, "chama a inteligência artificial do Google Gemini e devolve a resposta."], [172.09, 175.71, "E o nosso diferencial é juntar duas coisas que quase nunca andam juntas:"], [176.11, 178.79, "a linguagem simples de uma conversa e a segurança de uma fonte oficial."], [181.22, 182.3, "Você também pode saber:"], [182.72, 184.84, "aponte a câmera para o QR Code e faça a sua pergunta."]];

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
