// Utilitários para gravar texto com segurança em planilhas Excel e nomes de arquivo.
const EXCEL_MAX_CELL_CHARS = 32767;
// Caracteres de controle inválidos em XML/XLSX (mantém \t, \n, \r)
const ILLEGAL_XML_CHARS = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\uFFFE\uFFFF]/g;
// Surrogates órfãos (emoji cortado) que quebram a codificação
const LONE_SURROGATES = /[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/g;

export const sanitizeCell = (value) => {
  if (value === null || value === undefined) return "";
  return String(value)
    .normalize("NFC")
    .replace(ILLEGAL_XML_CHARS, "")
    .replace(LONE_SURROGATES, "")
    .slice(0, EXCEL_MAX_CELL_CHARS);
};

export const safeMarkdownFilename = (title, fallbackId = "") => {
  const base = sanitizeCell(title)
    .replace(/[^a-zA-Z0-9À-ÿ\s\-_]/g, "")
    .trim()
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .slice(0, 120);
  return `${base || `sem-titulo-${fallbackId || Date.now()}`}.md`;
};
