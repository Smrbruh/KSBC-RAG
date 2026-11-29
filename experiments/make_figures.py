"""Regenerate figures from archived rankings and explicitly illustrative mathematics."""
from pathlib import Path
from statistics import mean
import json
import math
import html
import xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from reanalyse import load, METHODS, measures

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'docs/assets'
rows = load(ROOT / 'datasets/darisai/retrieval_rows.csv')
values = {m: dict(zip(('hit_at_4', 'macro_recall_at_4', 'mrr_at_4'), map(mean, zip(*(measures(r, m) for r in rows))))) for m in METHODS}
(ROOT / 'results/metrics.json').write_text(json.dumps({'n_queries': len(rows), 'source': 'DärisAI, 8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc', 'methods': values}, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'svg.fonttype': 'path', 'svg.hashsalt': 'ksbc-rag-v0.1.0', 'pdf.fonttype': 42})


def save(fig, name, theme, pdf=False):
    for ext in ('svg', 'png') + (('pdf',) if pdf else ()):
        meta = {'Date': None} if ext == 'svg' else ({'CreationDate': None, 'ModDate': None} if ext == 'pdf' else {})
        fig.savefig(ASSETS / f'{name}-{theme}.{ext}', dpi=180, facecolor=fig.get_facecolor(), metadata=meta)
    plt.close(fig)


def svg_diagram(theme, name, title, subtitle, body, height):
    bg, fg, muted, blue, panel, line = palette(theme)
    head = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}" role="img" aria-labelledby="title desc">
<title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(subtitle)}</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8" fill="{blue}"/></marker></defs>
<rect width="1100" height="{height}" fill="{bg}"/>
<style>text{{font-family:Arial,Helvetica,sans-serif;fill:{fg}}}.muted{{fill:{muted}}}.box{{fill:{panel};stroke:{line};stroke-width:1.2}}.arrow{{fill:none;stroke:{blue};stroke-width:1.6;marker-end:url(#arrow)}}.label{{font-size:16px}}.small{{font-size:13px}}</style>
<text x="40" y="42" font-size="22" font-weight="600">{html.escape(title)}</text>
<text x="40" y="69" class="muted label">{html.escape(subtitle)}</text>'''
    # Inline presentation attributes also work in scientific PDF/SVG importers
    # that do not implement embedded CSS stylesheets.
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    document = ET.fromstring(head + body + '</svg>')
    styles = {'muted': {'fill': muted}, 'box': {'fill': panel, 'stroke': line, 'stroke-width': '1.2'},
              'arrow': {'fill': 'none', 'stroke': blue, 'stroke-width': '1.6', 'marker-end': 'url(#arrow)'},
              'label': {'font-size': '16'}, 'small': {'font-size': '13'}}
    for element in document.iter():
        if element.tag.endswith('}text'):
            element.set('font-family', 'Arial,Helvetica,sans-serif')
            element.set('fill', fg)
        for class_name in element.get('class', '').split():
            for key, value in styles.get(class_name, {}).items():
                element.set(key, value)
    (ASSETS / f'{name}-{theme}.svg').write_text(ET.tostring(document, encoding='unicode') + '\n', encoding='utf-8', newline='\n')


def palette(theme):
    return ('#ffffff', '#172c43', '#56697d', '#537ca5', '#f3f6f9', '#cbd6e0') if theme == 'light' else ('#0d1117', '#e6edf3', '#a2b4c6', '#8eb4da', '#161f2b', '#3b5065')


for theme in ('light', 'dark'):
    bg, fg, muted, blue, panel, line = palette(theme)
    plt.rcParams.update({'text.color': fg, 'axes.labelcolor': muted, 'xtick.color': muted, 'ytick.color': fg, 'axes.edgecolor': line, 'axes.facecolor': bg, 'figure.facecolor': bg})
    order = ['dense', 'lexical', 'hybrid_no_expansion', 'hybrid', 'hybrid_temporal']
    labels = ['Dense', 'BM25 + expansion', 'Hybrid, no expansion', 'Hybrid RRF', 'Hybrid temporal RRF']
    fig, axs = plt.subplots(1, 3, figsize=(12.2, 4.7), sharey=True)
    fig.subplots_adjust(left=.205, right=.965, top=.73, bottom=.20, wspace=.30)
    fig.text(.045, .92, 'Archived retrieval · three metrics, different conclusions', fontsize=16, weight='bold')
    fig.text(.045, .85, '30 synthetic queries · 1 Russian lecture · no KSBC-RAG evaluation', fontsize=10, color=muted)
    for ax, metric, title in zip(axs, ('hit_at_4', 'macro_recall_at_4', 'mrr_at_4'), ('Hit@4', 'Macro Recall@4', 'MRR@4')):
        y = np.arange(5)
        v = [values[m][metric] for m in order]
        ax.hlines(y, 0, v, color=line, lw=2)
        ax.scatter(v, y, s=55, color=[muted]*3+[blue, fg], zorder=3)
        for yy, val in zip(y, v):
            ax.text(val+.025, yy, f'{val:.3f}', va='center', fontsize=9)
        ax.set_title(title, loc='left', fontsize=12, weight='bold', color=fg, pad=14)
        ax.set_xlim(0, 1.04); ax.set_xticks([0, .5, 1]); ax.set_ylim(4.6, -.6)
        ax.set_yticks(y, labels); ax.grid(axis='x', color=line, alpha=.45, linewidth=.7)
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.tick_params(axis='both', length=0, pad=8)
    fig.text(.045, .07, 'Source: DärisAI contributors (MIT), pinned ranking artifact. Descriptive values; no significance claim.', fontsize=9, color=muted)
    save(fig, 'benchmark', theme, pdf=True)

    fig, axs = plt.subplots(1, 2, figsize=(11, 3.9))
    fig.subplots_adjust(left=.08, right=.96, top=.74, bottom=.23, wspace=.33)
    fig.text(.045,.92,'Why coverage saturates', fontsize=16, weight='bold')
    fig.text(.045,.84,'Illustrative single-concept case: v = 0.5, u = 1, weight = 1, relevance term = 0', fontsize=10,color=muted)
    k=np.arange(7); coverage=1-.5**k
    axs[0].plot(k,coverage,'o-',color=blue,lw=2,ms=5)
    axs[0].set(xlabel='Number of selected chunks',ylabel='Coverage utility',ylim=(0,1.06),xticks=k)
    axs[1].bar(k[:-1],.5**(k[:-1]+1),width=.55,color=blue)
    axs[1].set(xlabel='Already selected chunks',ylabel='Gain from one more chunk',ylim=(0,.55),xticks=k[:-1])
    for ax in axs:
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',color=line,alpha=.4)
        ax.set_axisbelow(True)
    fig.text(.045,.055,'A mathematical illustration, not measured learning gain. Fixed nonnegative scores are essential.',fontsize=9,color=muted)
    save(fig,'diminishing-returns',theme)

    body=''
    boxes=[(40,'01 · OBSERVE','Question / timestamp','Diagnostic evidence'),(250,'02 · INFER','Mastery uncertainty','Concept priorities'),(460,'03 · RETRIEVE','Authorized candidates','Hybrid + prerequisites'),(670,'04 · SELECT','Marginal gain / cost','Fixed token budget'),(880,'05 · RESPOND','Grounded tutoring','Citations / abstention')]
    for x, tag, a, b in boxes:
        body+=f'<rect class="box" x="{x}" y="112" width="180" height="116" rx="5"/><text x="{x+14}" y="140" class="small muted">{tag}</text><text x="{x+14}" y="173" class="label">{a}</text><text x="{x+14}" y="198" class="small muted">{b}</text>'
        if x<880: body+=f'<path class="arrow" d="M{x+180},170 H{x+203}"/>'
    body+='<path class="arrow" d="M970,228 V282 H340 V235"/><text x="530" y="274" class="small muted">Consented diagnostic feedback</text><text x="40" y="328" class="small muted">Proposed system. This release implements metric reanalysis and the constructed selection example only.</text>'
    svg_diagram(theme,'architecture','Knowledge-state-aware evidence selection','Authorization bounds the candidate pool; uncertainty informs coverage priorities.',body,355)

    body=''
    stages=[(40,120,300,'1  Freeze candidates and weights','Deduplicate; remove items exceeding budget'),(400,120,300,'2  Score feasible candidates','Choose largest marginal gain per token'),(760,120,300,'3  Add a positive-gain item','Update coverage and remaining budget'),(760,270,300,'4  Compare best singleton','Keep the higher-utility feasible set'),(400,270,300,'5  Serialize and count tokens','Include citation wrappers and separators'),(40,270,300,'6  Return grounded context','If over budget: repack, then recheck')]
    for x,y,w,a,b in stages:
        body+=f'<rect class="box" x="{x}" y="{y}" width="{w}" height="88" rx="5"/><text x="{x+15}" y="{y+32}" class="label">{a}</text><text x="{x+15}" y="{y+59}" class="small muted">{b}</text>'
    body+='<path class="arrow" d="M340,164 H392"/><path class="arrow" d="M700,164 H752"/><path class="arrow" d="M910,120 V95 H550 V113"/><text x="690" y="91" class="small muted">Repeat while gain &gt; 0 and feasible</text><path class="arrow" d="M910,208 V262"/><text x="926" y="244" class="small muted">Stop</text><path class="arrow" d="M760,314 H708"/><path class="arrow" d="M400,314 H348"/><text x="40" y="402" class="small muted">Density-greedy + best singleton. No (1 − 1/e) guarantee is claimed for this procedure.</text>'
    svg_diagram(theme,'algorithm','Budgeted context packing','Algorithm 1 in the manuscript · fixed scores during each selection pass',body,430)

# Social preview is a typeset mathematical figure, not generative branding.
fig=plt.figure(figsize=(12.8,6.4),facecolor='#f9fbfd')
ax=fig.add_axes([.67,.22,.28,.52],facecolor='#f9fbfd')
x=np.arange(7);ax.plot(x,1-.5**x,color='#537ca5',lw=2.5);ax.scatter(x,1-.5**x,color='#17334b',s=35)
ax.set(xlim=(-.3,6.3),ylim=(-.04,1.06),xticks=[0,2,4,6],yticks=[0,.5,1],xlabel='Selected evidence',ylabel='Coverage surrogate')
ax.spines[['top','right']].set_visible(False);ax.spines[['left','bottom']].set_color('#b7c7d6');ax.tick_params(colors='#526273');ax.xaxis.label.set_color('#526273');ax.yaxis.label.set_color('#526273')
fig.text(.055,.84,'KSBC-RAG',fontsize=40,weight='bold',color='#17334b')
fig.text(.057,.71,'Beyond relevance.',fontsize=25,color='#17334b')
fig.text(.057,.62,'Knowledge-state-aware context optimization',fontsize=15,color='#526273')
fig.text(.057,.57,'under a finite token budget',fontsize=15,color='#526273')
fig.text(.057,.39,r'$\max_{S\subseteq A}\ F(S)\quad\mathrm{s.t.}\quad\sum_{d\in S}c_d\leq B$',fontsize=23,color='#17334b')
fig.text(.057,.18,'Bakdaulet Sotsial · Astana IT University',fontsize=13,color='#17334b')
fig.text(.057,.10,'PRELIMINARY RESEARCH MANUSCRIPT  /  NOT PEER-REVIEWED',fontsize=10,color='#526273')
fig.savefig(ASSETS/'social-preview.png',dpi=100,facecolor=fig.get_facecolor());plt.close(fig)
print('Generated themed diagrams, data-derived benchmarks, mathematical illustration and social preview.')
