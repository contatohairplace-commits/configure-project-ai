"""Confere as tabelas do modelo em Markdown. Sem escrita ou dependências externas."""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys
import unicodedata


def norm(text):
    plain = unicodedata.normalize('NFKD', text.casefold())
    return ' '.join(''.join(c for c in plain if not unicodedata.combining(c)).split())


def blank(value):
    return norm(value) in {'', '—', '-', '...', '…'} or bool(re.search(r'\[[^\]]*\](?!\()', value))


COLUMNS = {
    'pilares': ['pilar', 'decisao ou pergunta aberta', 'motivo e custo ou limite', 'estado', 'fonte ou responsavel'],
    'requisitos': ['requisito', 'comportamento', 'prioridade', 'criterio observavel'],
    'tarefas': ['tarefa', 'entrega pequena e verificavel', 'dependencias', 'responsavel', 'andamento'],
    'vinculos': ['requisito', 'tarefa', 'teste', 'cenario e resultado esperado', 'evidencia ou execucao'],
}
TOPICS = ['especificacao', 'arquitetura e contexto', 'prompts', 'skills',
          'ferramentas e mcp', 'agentes e handoffs', 'recuperacao e rag',
          'ambiente de execucao', 'testes e avaliacoes', 'seguranca e operacao']


def tables(markdown, errors):
    found = {}
    lines = markdown.splitlines()
    fence = None
    for i, line in enumerate(lines):
        if line.strip().startswith(('~~~', '```')):
            marker = line.strip()[:3]
            if not fence or marker == fence:
                fence = None if fence else marker
        if fence or not line.strip().startswith('|') or i + 1 >= len(lines):
            continue
        header = [norm(cell) for cell in line.strip().strip('|').split('|')]
        name = next((key for key, cols in COLUMNS.items() if header == cols), None)
        if not name:
            continue
        if name in found:
            errors.append(f'Linha {i+1} — tabela repetida de {name}.')
            continue
        found[name] = []
        sep = lines[i+1].strip().strip('|').split('|')
        if len(sep) != len(header) or any(not re.fullmatch(r':?-{3,}:?', x.strip()) for x in sep):
            errors.append(f'Linha {i+2} — separador inválido em {name}.')
        for j in range(i+2, len(lines)):
            row = lines[j].strip()
            if not row.startswith('|'):
                break
            fields = [f.strip() for f in row.strip('|').split('|')]
            if len(fields) != len(header):
                errors.append(f'Linha {j+1} — confira a quantidade de colunas.')
                continue
            found[name].append((j+1, fields))
    for key in COLUMNS:
        if not found.get(key):
            errors.append(f'Tabela ausente, vazia ou fora do formato do modelo — {key}.')
    return found


def check(markdown, template=False):
    errors = []
    data = tables(markdown, errors)
    seen = Counter()
    for num, row in data.get('pilares', []):
        topic, choice, reason, status, source = row
        key = norm(topic)
        seen[key] += 1
        state = norm(status)
        if state not in {'confirmado', 'proposto', 'pendente', 'n/a'}:
            errors.append(f'Linha {num} — estado desconhecido.')
        if state == 'n/a' and blank(reason):
            errors.append(f'Linha {num} — justificar N/A.')
        if not template and state != 'n/a' and any(blank(v) for v in [choice, reason, source]):
            errors.append(f'Linha {num} — preencher decisão, motivo e fonte ou responsável.')
    wanted = {f'{i:02} {value}' for i, value in enumerate(TOPICS, 1)}
    for missing in sorted(wanted - set(seen)):
        errors.append(f'Pilar ausente — {missing}.')
    if any(key not in wanted or count > 1 for key, count in seen.items()):
        errors.append('Há um pilar repetido ou fora do formato.')
    ids = {}
    for name, pattern in [('requisitos', r'N?FR-\d+'), ('tarefas', r'T-\d+')]:
        ids[name] = set()
        for num, fields in data.get(name, []):
            item = fields[0]
            if not re.fullmatch(pattern, item) or item in ids[name]:
                errors.append(f'Linha {num} — identificador inválido ou repetido em {name}.')
            ids[name].add(item)
            if not template and any(blank(value) for value in fields[1:]):
                errors.append(f'Linha {num} — preencher os campos de {name}.')
    covered, links, cases = set(), set(), {}
    for num, values in data.get('vinculos', []):
        req, task, test, scenario, result = values
        if req not in ids['requisitos'] or task not in ids['tarefas']:
            errors.append(f'Linha {num} — vínculo com requisito ou tarefa inexistente.')
        elif not re.fullmatch(r'CT-\d+', test):
            errors.append(f'Linha {num} — usar ID de teste CT seguido de hífen e número.')
        else:
            covered.add(req)
        if (req, task, test) in links:
            errors.append(f'Linha {num} — vínculo duplicado.')
        links.add((req, task, test))
        if cases.setdefault(test, norm(scenario)) != norm(scenario):
            errors.append(f'Linha {num} — o mesmo teste descreve cenários diferentes.')
        if not template and (blank(scenario) or blank(result)):
            errors.append(f'Linha {num} — registrar cenário e situação da execução.')
    for req in sorted(ids['requisitos'] - covered):
        errors.append(f'Requisito sem tarefa e teste válidos — {req}.')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('documento', type=Path)
    parser.add_argument('--modelo', action='store_true', help='Permitir lacunas de formulário.')
    args = parser.parse_args()
    try:
        if not args.documento.is_file():
            parser.error('Indique um arquivo Markdown existente.')
        problems = check(args.documento.read_text(encoding='utf-8-sig'), args.modelo)
    except (OSError, UnicodeError) as exc:
        parser.error(f'Falha ao ler o documento — {exc}')
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    kind = 'Modelo em branco' if args.modelo else 'Documento'
    print(f'{kind} com estrutura consistente nas quatro tabelas. Conteúdo e execução exigem revisão.')
