"""Refresh static case-study cards from projects.json. Standard library only."""
from pathlib import Path
from html import escape
import json
import re
ROOT=Path(__file__).resolve().parent
def card(p,i):
    e=lambda x:escape(str(x),quote=True)
    stack=''.join(f'<li>{e(x)}</li>' for x in p['stack'])
    steps='<b aria-hidden="true">›</b>'.join(f'<span>{e(x)}</span>' for x in p['steps'])
    return f'<article class="project" data-group="{e(p["group"])}"><div class="card-top"><span class="eyebrow">{i:02d} / {e(p["group"])}</span><span class="badge {e(p["tone"])}">{e(p["status"])}</span></div><div class="metric">{e(p["kpi"])}</div><h3>{e(p["title"])}</h3><p class="problem">{e(p["context"])}</p><p>{e(p["delivery"])}</p><div class="mini-flow" aria-label="{e(" then ".join(p["steps"]))}">{steps}</div><div class="outcome"><strong>Business value</strong><p>{e(p["value"])}</p></div><ul class="tags" aria-label="Technology">{stack}</ul><a class="case-link" href="{e(p["link"])}">View architecture &amp; evidence <span aria-hidden="true">↗</span></a></article>'
projects=json.loads((ROOT/'projects.json').read_text(encoding='utf-8'))
assert len({p['id'] for p in projects})==len(projects), 'Project IDs must be unique'
for p in projects:
    assert p['link'].startswith('https://github.com/jclark1377/m365-ai-architecture-portfolio/'), 'Use verified technical portfolio links'
path=ROOT/'index.html'
source=path.read_text(encoding='utf-8')
block='<!-- PROJECTS:START -->'+'\n'.join(card(p,i) for i,p in enumerate(projects,1))+'<!-- PROJECTS:END -->'
updated,count=re.subn(r'<!-- PROJECTS:START -->.*?<!-- PROJECTS:END -->',lambda _:block,source,flags=re.S)
assert count==1,'Missing or duplicate card markers'
path.write_text(updated,encoding='utf-8')
print(f'Rendered {len(projects)} project cards')
