import sys, html, importlib, math
sys.path.insert(0, __import__('os').path.dirname(__file__))
COL = ['#3498db','#e74c3c','#2ecc71','#f39c12','#9b59b6','#1abc9c','#e67e22','#34495e']
E_ = html.escape

def chart_svg(c):
    t = c['type']
    if t == 'table':
        h = ''.join(f'<th>{x}</th>' for x in c['header'])
        r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in row) + '</tr>' for row in c['rows'])
        return f'<table class="dt"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'
    if t == 'pie':
        vals = c['values']; tot = sum(vals); a0 = -math.pi/2; paths = []; leg = []
        for i, (l, v) in enumerate(zip(c['labels'], vals)):
            a1 = a0 + 2*math.pi*v/tot
            x0, y0, x1, y1 = [150+110*f(a) for a in (a0, a0, a1, a1) for f in (math.cos,)][0:1] + [0,0,0]
            x0 = 150+110*math.cos(a0); y0 = 150+110*math.sin(a0); x1 = 150+110*math.cos(a1); y1 = 150+110*math.sin(a1)
            big = 1 if a1-a0 > math.pi else 0
            paths.append(f'<path d="M150 150 L{x0:.1f} {y0:.1f} A110 110 0 {big} 1 {x1:.1f} {y1:.1f} Z" fill="{COL[i%8]}" stroke="#fff" stroke-width="2"/>')
            am = (a0+a1)/2
            paths.append(f'<text x="{150+78*math.cos(am):.1f}" y="{150+78*math.sin(am)+4:.1f}" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">{v:g}</text>')
            leg.append(f'<span><i style="background:{COL[i%8]}"></i>{E_(str(l))}</span>')
            a0 = a1
        return f'<div class="chart"><svg viewBox="0 0 300 300" width="300" role="img">{"".join(paths)}</svg><div class="legend">{"".join(leg)}</div></div>'
    labels = c['labels']; series = c['series']; names = list(series)
    allv = [v for s in series.values() for v in s]; mx = max(allv); step = 10**math.floor(math.log10(mx)); 
    top = math.ceil(mx/step)*step
    for cand in (1,2,2.5,5,10):
        if top/(step*cand) <= 6: break
    ytick = step*cand; top = math.ceil(mx/ytick)*ytick
    W, H, L, B, T = 560, 300, 50, 50, 20
    pw, ph = W-L-10, H-B-T
    out = []
    y = 0
    while y <= top + 1e-9:
        yy = T+ph-ph*y/top
        out.append(f'<line x1="{L}" x2="{W-10}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#e5e5e5"/><text x="{L-6}" y="{yy+4:.1f}" text-anchor="end" font-size="11" fill="#555">{y:g}</text>')
        y += ytick
    n = len(labels); gw = pw/n
    if t == 'bar':
        bw = gw*0.7/len(names)
        for j, l in enumerate(labels):
            for k, nm in enumerate(names):
                v = series[nm][j]; h = ph*v/top; x = L+gw*j+gw*0.15+bw*k
                out.append(f'<rect x="{x:.1f}" y="{T+ph-h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{COL[k%8]}"/>')
                if len(names)*n <= 14: out.append(f'<text x="{x+bw/2:.1f}" y="{T+ph-h-3:.1f}" text-anchor="middle" font-size="10" fill="#333">{v:g}</text>')
            out.append(f'<text x="{L+gw*(j+.5):.1f}" y="{H-B+16}" text-anchor="middle" font-size="11" fill="#333">{E_(str(l))}</text>')
    else:
        for k, nm in enumerate(names):
            pts = [(L+gw*(j+.5), T+ph-ph*series[nm][j]/top) for j in range(n)]
            out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{COL[k%8]}" stroke-width="2.5"/>')
            for (x, y_), v in zip(pts, series[nm]):
                out.append(f'<circle cx="{x:.1f}" cy="{y_:.1f}" r="3.5" fill="{COL[k%8]}"/><text x="{x:.1f}" y="{y_-7:.1f}" text-anchor="middle" font-size="10" fill="#333">{v:g}</text>')
        for j, l in enumerate(labels):
            out.append(f'<text x="{L+gw*(j+.5):.1f}" y="{H-B+16}" text-anchor="middle" font-size="11" fill="#333">{E_(str(l))}</text>')
    out.append(f'<line x1="{L}" x2="{L}" y1="{T}" y2="{T+ph}" stroke="#333"/><line x1="{L}" x2="{W-10}" y1="{T+ph}" y2="{T+ph}" stroke="#333"/>')
    if c.get('ylabel'): out.append(f'<text x="12" y="{T+ph/2}" transform="rotate(-90 12 {T+ph/2})" text-anchor="middle" font-size="11" fill="#555">{E_(c["ylabel"])}</text>')
    leg = ''.join(f'<span><i style="background:{COL[k%8]}"></i>{E_(nm)}</span>' for k, nm in enumerate(names)) if len(names) > 1 else ''
    return f'<div class="chart"><svg viewBox="0 0 {W} {H}" role="img">{"".join(out)}</svg><div class="legend">{leg}</div></div>'

CSS = """
.timer{position:sticky;top:52px;z-index:50;background:#fff;border-bottom:2px solid var(--accent);padding:.5rem 1rem;display:flex;gap:1rem;align-items:center;flex-wrap:wrap;box-shadow:var(--shadow)}
.timer b{font-size:1.2rem;color:var(--primary)} .timer .sp{flex:1}
.btn{background:var(--accent);color:#fff;border:0;padding:.5rem 1.1rem;border-radius:6px;font-weight:600;cursor:pointer;font-size:.9rem}
.btn.alt{background:var(--primary)} .btn:hover{opacity:.9}
.opt{display:block;padding:.45rem .8rem;margin:.35rem 0;border:1px solid var(--border);border-radius:6px;cursor:pointer;background:#fff}
.opt:hover{background:var(--light)} .opt input{margin-right:.6rem}
.mq{background:var(--card);border-radius:8px;box-shadow:var(--shadow);padding:1rem 1.25rem;margin-bottom:1rem;border-left:4px solid var(--primary)}
.mq.topic-rc{border-left-color:#3498db}.mq.topic-qr{border-left-color:#e74c3c}.mq.topic-di{border-left-color:#9b59b6}.mq.topic-lr{border-left-color:#f39c12}.mq.topic-gr{border-left-color:#1abc9c}.mq.topic-hu{border-left-color:#e67e22}.mq.topic-ss{border-left-color:#2ecc71}.mq.topic-sc{border-left-color:#e91e63}
.mq .qt{font-weight:600;margin-bottom:.4rem}
.opt.right{background:#e8f8ee;border-color:var(--correct)} .opt.wrong{background:#fdecea;border-color:#e74c3c}
.exp{display:none;margin-top:.6rem;background:#f0f7ff;border:1px solid #c7ddf5;border-radius:6px;padding:.6rem .9rem;font-size:.9rem}
.done .exp{display:block}
.score{display:none;background:#fff;border:2px solid var(--primary);border-radius:10px;padding:1.2rem;margin-bottom:1.5rem;box-shadow:var(--shadow)}
.done .score{display:block} .score table{border-collapse:collapse;margin-top:.6rem} .score td,.score th{padding:.3rem .9rem;border-bottom:1px solid var(--border);text-align:left}
.big{font-size:2rem;font-weight:800;color:var(--primary)}
.chart svg{max-width:100%;height:auto;background:#fff;border:1px solid var(--border);border-radius:6px}
.legend{display:flex;gap:1rem;flex-wrap:wrap;font-size:.85rem;margin:.4rem 0}.legend i{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:.3rem;vertical-align:middle}
.dt{border-collapse:collapse;margin:.5rem 0;background:#fff}.dt th,.dt td{border:1px solid var(--border);padding:.35rem .8rem;text-align:center}.dt th{background:var(--primary);color:#fff}
.note{background:#fff8e6;border:1px solid #f0d58c;border-radius:6px;padding:.6rem .9rem;margin-bottom:1rem;font-size:.9rem}
.intro{background:var(--card);border-radius:10px;padding:1.2rem 1.5rem;box-shadow:var(--shadow);margin-bottom:1.5rem}
"""
JS = """
const KEY=__KEY__, MIN=__MIN__, SECS=MIN*60;
const form=document.getElementById('t'), tm=document.getElementById('tm'), body=document.body;
let end=null, iv=null, finished=false;
function fmt(s){const m=Math.floor(s/60),x=s%60;return m+':'+String(x).padStart(2,'0')}
function tick(){const left=Math.max(0,Math.round((end-Date.now())/1000));tm.textContent=fmt(left);if(left<=0)submit(true)}
function start(){document.getElementById('intro').style.display='none';document.getElementById('paper').style.display='block';end=Date.now()+SECS*1000;iv=setInterval(tick,500);tick();window.scrollTo(0,0)}
function submit(auto){
  if(finished)return;
  const un=[...form.querySelectorAll('.mq')].filter(q=>!q.querySelector('input:checked')).length;
  if(!auto&&!confirm('Submit the test? Unanswered questions (including other domains\\' questions): '+un))return;
  finished=true;clearInterval(iv);body.classList.add('done');
  const by={};let tot=0,max=0,wr=0;
  form.querySelectorAll('.mq').forEach(q=>{
    const a=+q.dataset.ans,sec=q.dataset.sec,sel=q.querySelector('input:checked');
    const d=by[sec]=by[sec]||{n:0,c:0,w:0,name:q.dataset.name};
    q.querySelectorAll('.opt')[a].classList.add('right');
    if(sel){const v=+sel.value;d.n++;if(v===a){d.c++}else{d.w++;sel.closest('.opt').classList.add('wrong')}}
    form.querySelectorAll('input').forEach(i=>i.disabled=true);
  });
  let rows='';
  for(const k in by){const d=by[k];rows+='<tr><td>'+d.name+'</td><td>'+d.n+'</td><td>'+d.c+'</td><td>'+d.w+'</td></tr>'}
  const dom=['hu','ss','sc'];
  // core score = all non-domain; domain score = best of the three (student's chosen domain)
  let core=0,cmax=0,best=0,bestk='';
  for(const k in by){ if(dom.includes(k)){ if(by[k].c>best||bestk===''){best=by[k].c;bestk=k} } else core+=by[k].c }
  cmax=__CORE__;
  const total=core+(best||0);
  document.getElementById('res').innerHTML='<div class="big">'+total+' / '+(cmax+5)+'</div><p>Core sections '+core+'/'+cmax+' + best attempted domain section ('+(bestk&&by[bestk].name.replace('Part C — ',''))+') '+best+'/5. No negative marking.</p><table><tr><th>Section</th><th>Attempted</th><th>Correct</th><th>Wrong</th></tr>'+rows+'</table>';
  window.scrollTo(0,0);
}
document.getElementById('go').onclick=start;
document.getElementById('sub').onclick=()=>submit(false);
"""

def build(n):
    T = importlib.import_module(f'mock_{n}').TEST
    parts = []; qn = 0; core = 0; DOM = ('hu', 'ss', 'sc')
    for s in T['sections']:
        parts.append(f'<div class="paper-section"><div class="paper-section-header"><h2>{s["name"]}</h2><span>{sum(len(g["qs"]) for g in s["groups"])} marks</span></div><div class="paper-section-body">')
        if s['id'] in DOM and s['id'] == 'hu':
            parts.append('<div class="note"><b>Part C:</b> attempt only the domain section for your intended course. Your best domain section is counted in the score.</div>')
        for g in s['groups']:
            if g.get('title') and g.get('text'):
                parts.append(f'<div class="passage-block"><h4>{g["title"]}</h4>{g["text"]}</div>')
            elif g.get('title'):
                parts.append(f'<p class="chart-label"><b>{g["title"]}</b></p>')
            if g.get('chart'): parts.append(chart_svg(g['chart']))
            for q in g['qs']:
                qn += 1
                if s['id'] not in DOM: core += 1
                opts = ''.join(f'<label class="opt"><input type="radio" name="q{qn}" value="{i}"> {o}</label>' for i, o in enumerate(q['opts']))
                parts.append(f'<div class="mq topic-{s["topic"]}" data-ans="{q["ans"]}" data-sec="{s["id"]}" data-name="{E_(s["name"])}"><div class="qt">Q{qn}. {q["q"]}</div>{opts}<div class="exp"><strong>Answer: {"ABCD"[q["ans"]]}.</strong> {q["exp"]}</div></div>')
        parts.append('</div></div>')
    js = JS.replace('__KEY__', f"'mock{n}'").replace('__MIN__', str(T['minutes'])).replace('__CORE__', str(core))
    nav = ''.join(f'<a href="mock-{i}.html"{" class=active" if i==n else ""}>Mock {i}</a>' for i in (1, 2, 3))
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{T["title"]} — APU Entrance</title><link rel="stylesheet" href="../style.css"><style>{CSS}</style></head>
<body>
<nav><a class="brand" href="../index.html">APU Entrance</a><a href="../index.html">Home</a><a href="../topic-wise.html">Topic-Wise</a><a href="index.html">Mock Tests</a>{nav}</nav>
<div class="hero"><h1>{T["title"]}</h1><p>Modelled on the 2023–2026 papers &bull; {qn} MCQs &bull; {T["minutes"]} minutes &bull; No negative marking</p></div>
<div class="container">
<div id="intro" class="intro"><h3>Instructions</h3><ul style="margin:.6rem 0 1rem 1.4rem;line-height:1.8">
<li>The test has {qn} one-mark MCQs ({core} core + 15 domain). In Part C attempt <b>only your own domain</b> (Humanities, Social Science or Science) — your best domain section counts, so the maximum score is {core+5}.</li>
<li>You have <b>{T["minutes"]} minutes</b>. The test submits itself when time is up.</li>
<li>Answers and explanations are shown only after you submit.</li></ul>
<button class="btn" id="go">Start the test</button> <a class="btn alt" style="text-decoration:none;display:inline-block" href="index.html">Back</a></div>
<div id="paper" style="display:none">
<div class="timer"><span>Time left: <b id="tm">--</b></span><span class="sp"></span><button class="btn" id="sub">Submit</button></div>
<div class="score" id="res" style="margin-top:1rem"></div>
<form id="t" onsubmit="return false" style="margin-top:1rem">{"".join(parts)}</form>
<button class="btn" onclick="document.getElementById('sub').click()">Submit</button>
</div></div>
<footer>Azim Premji University UG Entrance Test Question Bank &bull; Practice mock — original questions in the style of past papers</footer>
<script>{js}</script></body></html>'''
    open(f'mock-{n}.html', 'w').write(page)
    print(n, qn, 'questions; core', core)

if __name__ == '__main__':
    for n in (sys.argv[1:] or ['1', '2', '3']): build(int(n))
