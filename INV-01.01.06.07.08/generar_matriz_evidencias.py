"""Genera Matriz_evidencias.md desde KNOWLEDGE_REGISTER.md (nivel declarado -> clase de evidencia). Uso: python generar_matriz_evidencias.py"""
import re, pathlib, collections
R = pathlib.Path('../KNOWLEDGE_REGISTER.md').read_text(encoding='utf8')
CL = {'DO': 'Declaración observada', 'DC': 'Comportamiento deducido del código', 'CE': 'Configuración efectiva observada', 'RF': 'Restricción física observada',
      'RL': 'Resultado experimental local', 'HI': 'Hipótesis', 'RE': 'Resultado refutado', 'DE': 'Desconocido / no evaluado'}
# Anulaciones manuales (con motivo); el resto se deriva del nivel declarado.
OVER = {'K113': ('DO', 'síntesis documental'), 'K114': ('DO', 'síntesis documental'), 'K18': ('RE', 'H11 refutada bajo sus criterios (INV-03.02)'), 'K52': ('DE', 'bajo revisión confidencial (Q-S15); no se detalla'), 'K59': ('HI', 'deducción de un caso; contrastada después por K69'),
        'K104': ('RF', 'FK/NOT NULL leídos de PostgreSQL en esta instalación'), 'K105': ('RF', 'PK/índices leídos de PostgreSQL; orientación por tabla'),
        'K111': ('RL', 'contiene un resultado refutado: 07.07·H17a (la fila ya estaba actualizada al validar)'), 'K97': ('DC', 'corrección C15 de una referencia'),
        'K11': ('CE', 'comparación de 17 propiedades entre registros de una instalación'), 'K06': ('CE', 'configuración efectiva en una copia')}
rows = []
for m in re.finditer(r'^\|(K\d+)\|([^|]*)\|(.*)$', R, re.M):
    k, nivel, rest = m.groups(); aff = rest.split('|')[0] if rest.count('|') else rest
    if 'Reconstrucción' in nivel or nivel.strip().startswith('2'): c = 'DC'
    elif nivel.strip().startswith('1'): c = 'HI'
    elif nivel.strip().startswith('3'): c = 'CE'
    elif nivel.strip().startswith('4') or 'Validado' in nivel or 'Experimento' in nivel: c = 'RL'
    else: c = 'DO'          # filas históricas de contexto (K16–K20) sin nivel numérico
    nota = ''
    if k in OVER: c, nota = OVER[k]
    rows.append((k, re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', nivel).strip()[:60], c, re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', aff).strip()[:110].replace('|', '/'), nota))
cnt = collections.Counter(r[2] for r in rows)
out = ['# Matriz de evidencias (06.07.08)', '', 'Generada por `generar_matriz_evidencias.py` desde el nivel declarado en el registro; las anulaciones manuales llevan motivo. Una clase experimental es **local** a su caso.', '',
       '|Clase|Código|Afirmaciones|', '|---|---|---|'] + ['|%s|%s|%d|' % (CL[c], c, cnt.get(c, 0)) for c in CL] + ['', '|ID|Nivel declarado|Clase|Afirmación (inicio)|Nota|', '|---|---|---|---|---|']
out += ['|%s|%s|%s|%s|%s|' % r for r in rows]
out += ['', 'Hipótesis de la serie 06.07.07: 21 respaldadas (clase RL), 1 refutada (07.07·H17a, clase RE); sin hipótesis no evaluadas en la serie, pero ver las preguntas no evaluadas en su [Cobertura](../INV-01.01.06.07.07/Cobertura_preguntas.md).']
pathlib.Path('Matriz_evidencias.md').write_text('\n'.join(out) + '\n', encoding='utf8')
print(dict(cnt), len(rows))
