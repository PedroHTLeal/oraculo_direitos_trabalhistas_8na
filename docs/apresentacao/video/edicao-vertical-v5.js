// Edição do vídeo vertical, versão 5 (05/12): como a versão 4 (até 1 minuto), com a fala final do Gerson
// ("Agora a Maria sabe os direitos dela, e você também pode saber") antes do convite do Pedro.
window.EDICAO = [["s", 0.8], [0.95, 8.1], ["s", 0.45], [8.7, 11.1], ["s", 0.5], [56.8, 58.8], ["s", 0.2], [704.433, 706.083], [722.171, 723.771], ["s", 0.3], [79.55, 81.2], ["s", 0.3], [82.5, 86.05], ["s", 1.0], [86.85, 90.3], ["s", 0.8], [191.16, 193.61], ["s", 0.4], [203.16, 213.11], ["s", 0.5], [171.95, 178.95], ["s", 0.35], [306.2, 310.45], ["s", 0.25], [182.55, 184.95], ["s", 2.6]];
window.LEGENDAS = [[1.14, 5.38, "São sete e quarenta da manhã. A Maria pega o celular e lê:"], [5.94, 7.96, "\"a partir de amanhã, você não precisa mais vir.\""], [8.84, 10.98, "E agora? O que ela tem para receber?"], [56.94, 58.66, "Foi pensando nisso que criamos o Oráculo."], [79.72, 81.04, "Eu vou fazer a pergunta da Maria:"], [82.66, 85.9, "\"o patrão me mandou embora sem justa causa. O que eu recebo?\""], [86.96, 90.12, "Em poucos segundos, a resposta chega, em linguagem simples."], [172.09, 175.71, "E o nosso diferencial é juntar duas coisas que quase nunca andam juntas:"], [176.11, 178.79, "a linguagem simples de uma conversa e a segurança de uma fonte oficial."], [306.4, 308.7, "Agora a Maria sabe os direitos dela,"], [308.9, 310.3, "e você também pode saber."], [182.72, 184.84, "Aponte a câmera para o QR Code e faça a sua pergunta."]];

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
