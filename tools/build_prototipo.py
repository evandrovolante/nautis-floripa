"""Gera src/prototipo-completo.html (página única que abre no navegador) a partir de src/prototipo.html."""
import pathlib
base = pathlib.Path(__file__).resolve().parent.parent
s = (base / 'src' / 'prototipo.html').read_text(encoding='utf8')
i = s.index('<div class="bar">')
out = ('<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
       + s[:i] + '</head>\n<body>\n' + s[i:] + '\n</body>\n</html>\n')
(base / 'src' / 'prototipo-completo.html').write_text(out, encoding='utf8')
print('ok: src/prototipo-completo.html')
