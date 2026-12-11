---
marp: true
size: 16:9
theme: default
paginate: true
footer: ESILV / Next Generation AI / TD3
style: |
  section {
    background: #fff;
    color: #23364a;
    font: 20px/1.26 Arial, sans-serif;
    padding: 37px 52px 50px;
    justify-content: flex-start;
    align-content: start;
  }
  section h1 { color: #11253d; font-size: 45px; line-height: 1.08; margin: 0 0 8px; padding: 0; }
  section h2 { color: #11253d; font-size: 23px; line-height: 1.13; margin: 0 0 7px; padding: 0; }
  p { margin: 0 0 10px; }
  strong { color: #11253d; }
  footer, section::after { color: #486474; font-size: 14px; }
  .lead { color: #006c66; font-size: 22px; margin-bottom: 15px; }
  .source { position: absolute; bottom: 42px; left: 52px; font-size: 13px; color: #526778; }
  .split { display: grid; grid-template-columns: 1.15fr 1fr; gap: 30px; }
  .panel { border-top: 2px solid #087c73; padding-top: 10px; }
  section table { display: table; width: 100%; margin: 0; border-collapse: collapse; }
  section table tr { background: white; }
  section table th, section table td { padding: 4px 8px; border: 0; border-bottom: 1px solid #dce5eb; }
  section table thead th { background: #eaf5f3; color: #11253d; }
  .heat { font-size: 15px; table-layout: fixed; }
  .heat th, .heat td { text-align: center; padding: 5px 0; }
  .heat th:first-child { width: 210px; text-align: left; padding-left: 8px; }
  .heat th:last-child { width: 82px; }
  .heat td { border: 2px solid white; }
  .C { background: #bce7d4; color: #15583b; }
  .I { background: #f5c5c6; color: #87202a; }
  .M { background: #e0e5e9; color: #414f5d; }
  .legend { font-size: 15px; margin: 7px 0 13px; }
  .legend span { display: inline-block; padding: 2px 8px; margin-right: 7px; }
  .prices { font-size: 15px; white-space: nowrap; }
  .prices th, .prices td, .cost th, .cost td { padding-top: 3px; padding-bottom: 3px; }
  .prices td:nth-child(3), .prices td:nth-child(4) { text-align: right; }
  .detail { font-size: 17px; }
  .small { font-size: 15px; color: #486474; }
  .bar { display: flex; height: 36px; margin: 6px 0 12px; }
  .bar span { display: grid; place-items: center; font-weight: bold; font-size: 16px; }
  .compare { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; }
  .cases { font-size: 17px; min-height: 48px; }
  .vote { display: grid; grid-template-columns: 1.32fr auto 1fr auto 1fr; align-items: center; gap: 12px; margin: 7px 0 12px; }
  .votes { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; }
  .vote-box { background: #eaf5f3; padding: 10px 14px; }
  .vote-box b { display: block; font-size: 25px; }
  .vote-box.I { background: #f5c5c6; }
  .arrow { color: #087c73; font-size: 28px; }
  .callout { background: #eaf5f3; border-left: 5px solid #087c73; padding: 9px 14px; }
  .cost { font-size: 16px; white-space: nowrap; }
  .cost th:not(:first-child), .cost td:not(:first-child) { text-align: right; }
  .cost tbody tr:last-child { background: #eaf5f3; font-weight: bold; }
  .decision { grid-template-columns: 1fr 1fr; margin-top: 12px; }
---

# Six models on 20 revenue questions

<p class="lead">GPT-OSS 120B led this batch with 19 of 20 correct. The replayed day model got 18 of 20.</p>

<table class="heat">
  <thead><tr><th>Model</th><th>C01</th><th>C02</th><th>C03</th><th>C04</th><th>C05</th><th>C06</th><th>C07</th><th>C08</th><th>C09</th><th>C10</th><th>C11</th><th>C12</th><th>C13</th><th>C14</th><th>C15</th><th>C16</th><th>C17</th><th>C18</th><th>C19</th><th>C20</th><th>Correct</th></tr></thead>
  <tbody>
  <tr><th scope="row">GPT-OSS 120B</th><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td>19 of 20</td></tr>
  <tr><th scope="row">GPT-OSS 20B</th><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td>18 of 20</td></tr>
  <tr><th scope="row">North Mini Code</th><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="I">I</td><td class="I">I</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td>13 of 20</td></tr>
  <tr><th scope="row">Qwen 3.8 27B</th><td class="C">C</td><td class="C">C</td><td class="M">–</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="M">–</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="I">I</td><td class="I">I</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td>13 of 20</td></tr>
  <tr><th scope="row">Dots 3 Note Preview</th><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="I">I</td><td class="C">C</td><td class="C">C</td><td>15 of 20</td></tr>
  <tr><th scope="row">Ling 3.0 Flash Sante (day)</th><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="C">C</td><td class="I">I</td><td class="I">I</td><td class="C">C</td><td>18 of 20</td></tr>
  </tbody>
</table>
<div class="legend"><span class="C">C · Correct</span><span class="I">I · Incorrect</span><span class="M">– · Missing value</span> Final attempt per model and question</div>

<div class="split">
  <div class="panel">
    <h2>Paid API prices</h2>
    <p class="small">USD per million tokens. Date = price record or availability check.</p>
    <table class="prices">
      <thead><tr><th>Model</th><th>Paid route</th><th>Input</th><th>Output</th><th>Date</th></tr></thead>
      <tbody>
  <tr><td>GPT-OSS 120B</td><td>Groq Developer</td><td>0.33</td><td>0.71</td><td>2026-12-02</td></tr>
  <tr><td>GPT-OSS 20B</td><td>Groq Developer</td><td>0.17</td><td>0.36</td><td>2026-12-02</td></tr>
  <tr><td>North Mini Code</td><td>N/A</td><td>N/A</td><td>N/A</td><td>2026-10-14</td></tr>
  <tr><td>Qwen 3.8 27B</td><td>Groq Developer</td><td>0.80</td><td>4.00</td><td>2026-12-02</td></tr>
  <tr><td>Dots 3 Note Preview</td><td>N/A</td><td>N/A</td><td>N/A</td><td>2026-10-14</td></tr>
  <tr><td>Ling 3.0 Flash Sante (day)</td><td>N/A</td><td>N/A</td><td>N/A</td><td>2026-12-02</td></tr>
      </tbody>
    </table>
  </div>
  <div class="panel detail">
    <h2>Why answers failed</h2>
    <p><strong>Age filters.</strong> GPT-OSS 20B used the wrong birth years (C02, C11). GPT-OSS 120B and Ling narrowed the C19 cohort to a single birthday. Ling used a birthday match in C18, which asks for age at order time.</p>
    <p><strong>Rejected SQL.</strong> Qwen’s C03 and C10 outputs failed the SELECT guard and yielded no value. TD1 also logged HTTP 401 on earlier attempts.</p>
  </div>
</div>

<div class="source">Sources · TD1 matrix, traces and reference values · TD3 day traces, day prices and Pair B individual-model review</div>

---

# Two matching votes can still be wrong

<p class="lead">Both quorums require two identical valid values. Missing values cast no vote.</p>

<div class="compare">
  <div class="panel">
    <h2>TD2 quorum · without the day model</h2>
    <p class="detail">GPT-OSS 120B + North Mini Code + Qwen 3.8 27B</p>
    <div class="bar" aria-label="16 of 20 correct, 2 of 20 wrong, 2 of 20 abstained"><span class="C" style="width:80%">16 of 20</span><span class="I" style="width:10%">2 of 20</span><span class="M" style="width:10%">2 of 20</span></div>
    <p class="cases"><strong>Wrong</strong> C09 and C19. <strong>Abstained</strong> C10 and C17.<br>C19 minority vote: Qwen’s 83,580¢ also missed the reference.</p>
  </div>
  <div class="panel">
    <h2>Day quorum · with the day model</h2>
    <p class="detail">GPT-OSS 120B + GPT-OSS 20B + Ling (replay)</p>
    <div class="bar" aria-label="19 of 20 correct, 1 of 20 wrong, 0 of 20 abstained"><span class="C" style="width:95%">19 of 20</span><span class="I" style="width:5%"></span></div>
    <p class="cases"><strong>Wrong</strong> 1 of 20 (C19). <strong>Abstained</strong> 0 of 20.</p>
  </div>
</div>
<div class="legend"><span class="C">Correct</span><span class="I">Wrong</span><span class="M">Abstained</span> An abstention signals insufficient agreement. Detecting an error requires a separate check.</div>

<div class="panel">
  <h2>C19 · Day quorum on September revenue for product d (euro cents)</h2>
  <div class="vote">
    <div class="vote-box votes"><span>GPT-OSS 120B</span><strong>0¢</strong><span>GPT-OSS 20B</span><strong>1,990¢</strong><span>Ling</span><strong>0¢</strong></div>
    <span class="arrow">→</span>
    <div class="vote-box I">Majority · 2 votes<b>0¢</b></div>
    <span class="arrow">↔</span>
    <div class="vote-box">Independent reference<b>1,990¢</b></div>
  </div>
  <p class="callout detail"><strong>Automatic check.</strong> Recompute with a read-only query using the same product and order dates and <strong>2000-09-25 &lt; birth date ≤ 2001-09-25</strong>. It returns 1,990¢ and flags the majority’s 0¢.</p>
</div>

<div class="source">Sources · TD1 traces and references · TD2 C09 and C19 analyses · TD3 day traces, configuration table and Pair B voting review</div>

---

# Route sales-revenue questions, then verify

<p class="lead">Online shop revenue assistant · Assume $200 per wrong customer figure and $2 per abstention (manual follow-up).</p>
<p class="callout detail"><strong>Recommend TD2 routing.</strong> Use GPT-OSS 120B for F2 (C02, C08, C09, C11) and GPT-OSS 20B otherwise. Batch result: 20 of 20 correct.</p>

<table class="cost">
  <thead><tr><th>Configuration</th><th>Wrong</th><th>Abstained</th><th>Lab spend / q</th><th>API equivalent / q</th><th>Expected total / q</th></tr></thead>
  <tbody>
    <tr><td>GPT-OSS 20B</td><td>2 of 20</td><td>0 of 20</td><td>$0</td><td>$0.00019453</td><td>$20.00019453</td></tr>
    <tr><td>GPT-OSS 120B</td><td>1 of 20</td><td>0 of 20</td><td>$0</td><td>$0.00038630</td><td>$10.00038630</td></tr>
    <tr><td>Ling (day model)</td><td>2 of 20</td><td>0 of 20</td><td>$0</td><td>N/A</td><td>N/A ($20 penalty)</td></tr>
    <tr><td>TD2 quorum</td><td>2 of 20</td><td>2 of 20</td><td>$0</td><td>N/A</td><td>N/A ($20.20 penalty)</td></tr>
    <tr><td>Day quorum</td><td>1 of 20</td><td>0 of 20</td><td>$0</td><td>N/A</td><td>N/A ($10 penalty)</td></tr>
    <tr><td>TD2 routing</td><td>0 of 20</td><td>0 of 20</td><td>$0</td><td>$0.00024440</td><td>$0.00024440</td></tr>
  </tbody>
</table>
<p class="small" style="margin-top:5px">USD per submitted question. Lab spend reflects free routes/replay. Expected total adds observed error and abstention frequencies × assumed penalties to API-equivalent calls.</p>

<div class="split decision">
  <div class="panel detail">
    <h2>Break-even and uncertainty</h2>
    <p><strong>$0.0004987 per error.</strong> Routing costs less than GPT-OSS 20B alone above this Pair C tipping point, using batch outcomes.</p>
    <p><strong>95% Wilson error-rate intervals.</strong> Routing 0–16.11%, 20B 2.79–30.10%, 120B 0.89–23.61%. At the Wilson upper bound, routing costs <strong>$32.22626950 per question</strong> in the sensitivity scenario.</p>
  </div>
  <div class="panel detail">
    <h2>Verification before release</h2>
    <p>Enforce read-only SQL, validate the result format and independently check the requested age interval. Withhold failures for an independent calculation or manual review.</p>
    <p><strong>Limits.</strong> Routing was tuned on the same 20 questions, so future accuracy is uncertain. Errors can correlate. Paid prices and verification costs are incomplete. In the 120B withdrawal replay, routing abstained on 4 of 20.</p>
  </div>
</div>

<div class="source">Sources · TD3 decision and configuration table · Pair C analysis, uncertainty and slide evidence</div>

