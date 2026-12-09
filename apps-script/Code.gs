/**
 * Ferramentas Nutricionais · Lua Leite
 * Recebe o PDF enviado pelas ferramentas e questionários do site e salva no Google Drive,
 * dentro de "Consultório Lua Leite Nutri" / "Pacientes" / <nome da paciente>.
 */
const TOKEN = 'udDuQNWppl6gWY0mLLanhhZN';
const PASTA_PACIENTES_ID = '1-sMnv5BbKfIJvHdOHisFb_em2ZJGn2Pp'; // Consultório Lua Leite Nutri › Pacientes

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.token !== TOKEN) return resposta({ ok: false, erro: 'acesso negado' });
    if (!d.pdf) return resposta({ ok: false, erro: 'arquivo vazio' });
    const paciente = limpar(d.paciente) || 'Sem nome';
    const raiz = DriveApp.getFolderById(PASTA_PACIENTES_ID);
    const destino = pasta(raiz, paciente);
    const nomeArquivo = (limpar(d.arquivo) || limpar(d.ferramenta) || 'Ferramenta') + '.pdf';
    const blob = Utilities.newBlob(Utilities.base64Decode(d.pdf), 'application/pdf', nomeArquivo);
    const arquivo = destino.createFile(blob);
    return resposta({ ok: true, pasta: paciente, arquivo: arquivo.getName() });
  } catch (err) {
    return resposta({ ok: false, erro: String(err) });
  }
}

function doGet() {
  return resposta({ ok: true, servico: 'Ferramentas Nutricionais · Lua Leite' });
}

function pasta(pai, nome) {
  const it = pai.getFoldersByName(nome);
  return it.hasNext() ? it.next() : pai.createFolder(nome);
}

function limpar(s) {
  return String(s || '').replace(/[\\/:*?"<>|]/g, '-').replace(/\s+/g, ' ').trim().slice(0, 120);
}

function resposta(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
