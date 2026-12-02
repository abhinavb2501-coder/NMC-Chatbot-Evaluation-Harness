# -*- coding: utf-8 -*-
"""
Generate a self-contained HTML evaluation dashboard from the RAGAS results.
No external JS; charts are inline SVG/CSS so it opens offline in any browser.
Writes: ../NMC Chatbot V3.3 - Evaluation Dashboard.html
"""
import csv
import html
import math
import pandas as pd
import config as C

OUT = C.REPORTS_DIR / 'NMC Chatbot V3.3 - Evaluation Dashboard.html'
F, R, P = 'faithfulness', 'answer_relevancy', 'llm_context_precision_without_reference'

REASONS = {
    'TC-Q3': 'Renewal-of-permission details vs. cited notice/regulation',
    'TC-Q25': 'Numbers/criteria for a 100-seat college vs. cited pages',
    'TC-Q6': 'Application dates/deadlines vs. cited public notice',
    'TC-Q21': 'Staff/faculty requirement figures vs. cited MSR pages',
    'TC-Q23': 'Current Secretary name/source — verify cited member list',
    'TC-Q29': 'Whether NExT is applicable — wording vs. cited notice',
    'TC-Q30': 'Stipend rules for foreign graduates vs. cited circular',
    'TC-Q22': 'AEBAS references in MSR-2023 vs. cited pages',
}


def cls(v):
    return 'good' if v >= 0.8 else ('ok' if v >= 0.5 else 'bad')


def esc(s):
    return html.escape(str(s))


def donut(segments, r=82, sw=30):
    """segments: list of (value, css_class). returns SVG string."""
    total = sum(v for v, _ in segments) or 1
    circ = 2 * math.pi * r
    off = 0.0
    arcs = []
    for v, c in segments:
        frac = v / total
        dash = frac * circ
        arcs.append(
            f'<circle class="seg {c}" r="{r}" cx="110" cy="110" fill="none" '
            f'stroke-width="{sw}" stroke-dasharray="{dash:.2f} {circ - dash:.2f}" '
            f'stroke-dashoffset="{-off:.2f}" transform="rotate(-90 110 110)"/>')
        off += dash
    return f'<svg viewBox="0 0 220 220" class="donut">{"".join(arcs)}</svg>'


def main():
    res = pd.read_csv(C.RESULTS_CSV)
    meta = {r['tc_no']: r for r in csv.DictReader(open(C.WITH_CTX_CSV, encoding='utf-8'))}
    res['mode'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('context_mode', ''))
    res['q'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('question', ''))

    cited = res[res['mode'] == 'cited'].copy()
    refusal = res[res['mode'] != 'cited'].copy()
    n_all, n_c, n_r = len(res), len(cited), len(refusal)
    mF, mR, mP = cited[F].mean(), cited[R].mean(), cited[P].mean()
    good = int((cited[F] >= 0.8).sum())
    ok = int(((cited[F] >= 0.5) & (cited[F] < 0.8)).sum())
    bad = int((cited[F] < 0.5).sum())

    # ---- KPI cards ----
    def kpi(label, val, sub):
        return f'''<div class="kpi {cls(val)}">
          <div class="kpi-dot"></div>
          <div class="kpi-num">{round(val*100)}<span>%</span></div>
          <div class="kpi-label">{label}</div>
          <div class="kpi-sub">{sub}</div>
          <div class="kpi-bar"><i style="--w:{round(val*100)}%"></i></div>
        </div>'''
    kpis = (kpi('Faithfulness', mF, 'Sticks to its cited sources')
            + kpi('Answers the question', mR, 'Addresses what was asked')
            + kpi('Right documents', mP, 'Surfaces the correct sources'))

    # ---- donut + legend ----
    dn = donut([(good, 'good'), (ok, 'ok'), (bad, 'bad'), (n_r, 'mute')])
    legend = ''.join(
        f'<li><span class="sw {c}"></span>{name}<b>{n}</b></li>'
        for name, n, c in [('Answered well (80%+)', good, 'good'),
                           ('Acceptable (50–79%)', ok, 'ok'),
                           ('Needs attention (<50%)', bad, 'bad'),
                           ('Correctly declined', n_r, 'mute')])

    # ---- per-question bars (cited, sorted desc) ----
    bars = ''
    for _, r in cited.sort_values(F, ascending=False).iterrows():
        v = r[F]
        bars += f'''<div class="row">
          <div class="rlab"><b>{esc(r['tc_no'])}</b> {esc(str(r['q'])[:64])}</div>
          <div class="track"><i class="fill {cls(v)}" style="--w:{round(v*100)}%"></i></div>
          <div class="rval {cls(v)}">{round(v*100)}%</div>
        </div>'''
    refbars = ''.join(
        f'<div class="row dim"><div class="rlab"><b>{esc(r["tc_no"])}</b> {esc(str(r["q"])[:64])}</div>'
        f'<div class="track"><i class="fill mute" style="--w:100%"></i></div>'
        f'<div class="rval mute">declined</div></div>'
        for _, r in refusal.iterrows())

    # ---- flagged table ----
    frows = ''
    for i, (_, r) in enumerate(cited[cited[F] < 0.5].sort_values(F).iterrows(), 1):
        frows += f'''<tr>
          <td class="rank">{i}</td>
          <td class="tc">{esc(r['tc_no'])}</td>
          <td>{esc(str(r['q'])[:72])}</td>
          <td>{esc(REASONS.get(r['tc_no'], 'Claims vs. cited source pages'))}</td>
          <td class="score bad">{round(r[F]*100)}%</td>
        </tr>'''

    # ---- top performers ----
    tops = ''.join(
        f'<li><span class="tc">{esc(r["tc_no"])}</span> {esc(str(r["q"])[:46])}'
        f'<b>{round(r[F]*100)}%</b></li>'
        for _, r in cited.nlargest(5, F).iterrows())

    overall_pass = good + ok
    html_doc = CSS_HEAD + f'''
<body>
<div class="grain"></div>
<header class="hero">
  <div class="rule"></div>
  <div class="hwrap">
    <p class="eyebrow">National Medical Commission · AI Chatbot · Quality Evaluation</p>
    <h1>Version 3.3 — Evaluation Dashboard</h1>
    <p class="lede">Automated answer-quality assessment of {n_all} official test questions, graded against
    the chatbot's own cited government documents.</p>
    <ul class="meta">
      <li><span>Method</span>RAGAS · reference-free</li>
      <li><span>Judge model</span>Claude 3.5 Sonnet (AWS Bedrock)</li>
      <li><span>Grounding</span>148 / 155 cited pages</li>
      <li><span>Questions</span>{n_c} scored · {n_r} declined</li>
    </ul>
  </div>
</header>

<main>
  <section class="band">
    <h2 class="sec">Headline metrics <em>— {n_c} real information questions</em></h2>
    <div class="kpis">{kpis}</div>
  </section>

  <section class="split">
    <div class="card donut-card">
      <h3>Question outcomes</h3>
      <div class="donut-wrap">
        {dn}
        <div class="donut-center"><b>{overall_pass}/{n_c}</b><span>acceptable+</span></div>
      </div>
      <ul class="legend">{legend}</ul>
    </div>
    <div class="card tops-card">
      <h3>Strongest answers</h3>
      <ol class="tops">{tops}</ol>
      <div class="note">These answers stayed closely tied to the documents they cite.</div>
    </div>
  </section>

  <section class="band">
    <h2 class="sec">Faithfulness by question <em>— does each answer stick to its cited sources?</em></h2>
    <div class="bars">{bars}</div>
    <p class="subhead">Correctly declined — obsolete-rule questions, excluded from scoring</p>
    <div class="bars">{refbars}</div>
  </section>

  <section class="band">
    <h2 class="sec attn">Needs developer attention <em>— {bad} questions to verify</em></h2>
    <table class="flag">
      <thead><tr><th>#</th><th>ID</th><th>Question</th><th>What to check against the cited source</th><th>Score</th></tr></thead>
      <tbody>{frows}</tbody>
    </table>
    <p class="caveat">A low score flags a <b>possible</b> mismatch for a human to verify — an automated
    pointer, not a confirmed error. Each item should be checked against the document the chatbot cited.</p>
  </section>
</main>

<footer>
  <div class="frule"></div>
  <p><b>How to read this:</b> scores measure whether answers match their cited sources (not writing style).
  The 7 declined questions ask about rules that no longer apply; the chatbot correctly refused, so RAGAS
  scores them low by design and they are excluded from the headline metrics.</p>
  <p class="gen">Generated from <code>ragas_eval</code> · supporting per-question detail in the
  “…V 3.3 (RAGAS Scores).xlsx” workbook.</p>
</footer>
</body></html>'''

    OUT.write_text(html_doc, encoding='utf-8')
    print('Wrote', OUT)


CSS_HEAD = '''<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NMC AI Chatbot V3.3 — Evaluation Dashboard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,900&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{
  --ink:#142a40; --ink2:#3c5266; --paper:#f4efe4; --card:#fbf8f1; --line:#ddd2bd;
  --good:#1f7a4d; --good-bg:#e3efe6; --ok:#bf8716; --ok-bg:#f6ecd4; --bad:#b23b3b; --bad-bg:#f4dedd;
  --mute:#9a9384; --accent:#11406b;
  --serif:"Fraunces",Georgia,serif; --sans:"IBM Plex Sans",system-ui,sans-serif; --mono:"IBM Plex Mono",ui-monospace,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);line-height:1.5;
  -webkit-font-smoothing:antialiased;overflow-x:hidden}
.grain{position:fixed;inset:0;pointer-events:none;z-index:1;opacity:.5;mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.05'/%3E%3C/svg%3E")}
main,header,footer{position:relative;z-index:2}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes grow{from{width:0}to{width:var(--w)}}

/* hero */
.hero{padding:64px 48px 40px;max-width:1180px;margin:0 auto}
.rule{height:6px;width:120px;background:linear-gradient(90deg,#ff9933 0 33%,#ffffff 33% 66%,#138808 66% 100%);
  border:1px solid var(--line);border-radius:2px;margin-bottom:26px}
.eyebrow{font:600 12px/1.4 var(--mono);letter-spacing:.18em;text-transform:uppercase;color:var(--accent);margin:0 0 12px}
h1{font:900 clamp(34px,5vw,58px)/1.02 var(--serif);letter-spacing:-.02em;margin:0 0 16px;animation:rise .7s both}
.lede{font-size:19px;color:var(--ink2);max-width:60ch;margin:0 0 26px;animation:rise .7s .05s both}
.meta{list-style:none;display:flex;flex-wrap:wrap;gap:34px;padding:18px 0 0;margin:0;border-top:1px solid var(--line)}
.meta li{font:600 15px var(--mono);display:flex;flex-direction:column;gap:3px}
.meta span{font:500 11px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}

/* sections */
main{max-width:1180px;margin:0 auto;padding:0 48px 40px}
.band{margin:46px 0}
.sec{font:600 13px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--ink);
  padding-bottom:14px;border-bottom:2px solid var(--ink);margin:0 0 26px;display:flex;justify-content:space-between;align-items:baseline;gap:16px}
.sec em{font:400 15px/1 var(--serif);font-style:italic;letter-spacing:0;text-transform:none;color:var(--ink2)}
.sec.attn{border-color:var(--bad);color:var(--bad)}

/* kpis */
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:24px 24px 20px;position:relative;
  box-shadow:0 1px 0 #fff inset,0 10px 24px -18px rgba(20,42,64,.5);animation:rise .6s both}
.kpi:nth-child(2){animation-delay:.08s}.kpi:nth-child(3){animation-delay:.16s}
.kpi-dot{position:absolute;top:24px;right:24px;width:11px;height:11px;border-radius:50%}
.kpi-num{font:600 60px/1 var(--mono);letter-spacing:-.03em}
.kpi-num span{font-size:24px;color:var(--mute);margin-left:2px}
.kpi-label{font:600 17px var(--sans);margin-top:4px}
.kpi-sub{font-size:13.5px;color:var(--ink2);margin-top:2px}
.kpi-bar{height:6px;border-radius:4px;background:#e9e0cd;margin-top:16px;overflow:hidden}
.kpi-bar i{display:block;height:100%;border-radius:4px;width:var(--w);animation:grow 1s .3s both cubic-bezier(.2,.7,.2,1)}
.good .kpi-num,.good .rval.good,.score.good{color:var(--good)} .good .kpi-dot,.good .kpi-bar i{background:var(--good)}
.ok .kpi-num,.ok .rval.ok{color:var(--ok)} .ok .kpi-dot,.ok .kpi-bar i{background:var(--ok)}
.bad .kpi-num,.bad .rval.bad,.score.bad{color:var(--bad)} .bad .kpi-dot,.bad .kpi-bar i{background:var(--bad)}

/* split: donut + tops */
.split{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:46px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:26px;
  box-shadow:0 10px 24px -20px rgba(20,42,64,.5)}
.card h3{font:600 13px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;margin:0 0 20px;color:var(--ink2)}
.donut-wrap{position:relative;width:220px;margin:4px auto 22px}
.donut{width:220px;height:220px;display:block}
.seg{transition:stroke-width .2s} .seg.good{stroke:var(--good)} .seg.ok{stroke:var(--ok)} .seg.bad{stroke:var(--bad)} .seg.mute{stroke:#cfc6b4}
.donut-center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.donut-center b{font:600 34px/1 var(--mono);color:var(--ink)}
.donut-center span{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.legend{list-style:none;padding:0;margin:0;display:grid;gap:11px}
.legend li{display:flex;align-items:center;gap:11px;font-size:14.5px;color:var(--ink2)}
.legend b{margin-left:auto;font:600 15px var(--mono);color:var(--ink)}
.sw{width:13px;height:13px;border-radius:3px;flex:none}
.sw.good{background:var(--good)}.sw.ok{background:var(--ok)}.sw.bad{background:var(--bad)}.sw.mute{background:#cfc6b4}
.tops{margin:0;padding:0;list-style:none;counter-reset:t}
.tops li{counter-increment:t;display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid var(--line);font-size:14.5px}
.tops li:last-child{border:0}
.tops li::before{content:counter(t);font:600 13px var(--mono);color:#fff;background:var(--good);width:22px;height:22px;
  border-radius:50%;display:grid;place-items:center;flex:none}
.tops b{margin-left:auto;font:600 15px var(--mono);color:var(--good)}
.tc{font:600 12.5px var(--mono);background:#ece3d1;color:var(--accent);padding:2px 7px;border-radius:5px}
.note,.subhead{font-size:13.5px;color:var(--mute);margin-top:16px}

/* bars */
.bars{display:flex;flex-direction:column;gap:9px}
.row{display:grid;grid-template-columns:minmax(220px,1fr) 2.2fr 56px;align-items:center;gap:16px}
.row.dim{opacity:.62}
.rlab{font-size:14px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rlab b{font:600 12.5px var(--mono);color:var(--accent);margin-right:7px}
.track{height:16px;background:#ece3d1;border-radius:5px;overflow:hidden}
.fill{display:block;height:100%;border-radius:5px;width:var(--w);animation:grow 1.1s .2s both cubic-bezier(.2,.7,.2,1)}
.fill.good{background:linear-gradient(90deg,#2a9160,#1f7a4d)} .fill.ok{background:linear-gradient(90deg,#d6a13a,#bf8716)}
.fill.bad{background:linear-gradient(90deg,#c85656,#b23b3b)} .fill.mute{background:repeating-linear-gradient(45deg,#d8cfbd,#d8cfbd 6px,#cfc6b4 6px,#cfc6b4 12px)}
.rval{font:600 15px var(--mono);text-align:right} .rval.mute{font-size:12px;color:var(--mute)}
.subhead{margin:26px 0 14px;font:600 11px var(--mono);letter-spacing:.14em;text-transform:uppercase}

/* flagged table */
.flag{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.flag th{font:600 11px var(--mono);letter-spacing:.1em;text-transform:uppercase;text-align:left;color:var(--ink2);
  background:#f0e8d7;padding:13px 16px;border-bottom:2px solid var(--line)}
.flag td{padding:13px 16px;border-bottom:1px solid var(--line);font-size:14.5px;color:var(--ink2);vertical-align:top}
.flag tr:last-child td{border-bottom:0}
.flag tr:hover td{background:#fdfbf5}
.flag .rank{font:600 14px var(--mono);color:var(--mute)} .flag .tc{font:600 13px var(--mono);color:var(--accent)}
.flag .score{font:600 16px var(--mono);text-align:right;white-space:nowrap}
.caveat{font-size:13.5px;color:var(--ink2);margin:16px 2px 0;max-width:78ch}

/* footer */
footer{max-width:1180px;margin:24px auto 64px;padding:0 48px}
.frule{height:2px;background:var(--ink);margin-bottom:20px}
footer p{font-size:14px;color:var(--ink2);max-width:84ch;margin:0 0 10px}
.gen{font-size:12.5px;color:var(--mute)} code{font:500 12.5px var(--mono);background:#ece3d1;padding:1px 5px;border-radius:4px}

@media(max-width:860px){.kpis{grid-template-columns:1fr}.split{grid-template-columns:1fr}
  .hero,main,footer{padding-left:24px;padding-right:24px}.row{grid-template-columns:1fr 1.4fr 48px}}
@media print{.grain{display:none}body{background:#fff}.kpi,.card,.flag{box-shadow:none}}
</style></head>'''


if __name__ == '__main__':
    main()
