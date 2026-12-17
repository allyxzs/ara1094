"""Trilingual page for ARA 1094 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1094 — Sanitation Lab</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,#134e4a,transparent),radial-gradient(760px 480px at -10% 110%,#0c4a6e,transparent),#03141a;color:#ecfdf5}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ccfbf1;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#2dd4bf,#38bdf8);color:#04202b}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#99d8cf;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.slider{margin:26px 0}.slider label{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;font-weight:700}
.slider output{font-size:30px;color:#2dd4bf;font-weight:800}
input[type=range]{width:100%;accent-color:#2dd4bf;height:34px;cursor:pointer}
.row{display:flex;flex-wrap:wrap;gap:12px}.row label{flex:1 1 150px;color:#99d8cf;font-size:13px}
.row input{width:100%;margin-top:6px;border-radius:14px;border:1px solid rgba(255,255,255,.2);background:#02141a;color:#ecfdf5;padding:11px;font-size:16px}
.preset{border:1px solid rgba(45,212,191,.5);background:rgba(45,212,191,.12);color:#ccfbf1;border-radius:999px;padding:10px 18px;font-weight:700;cursor:pointer}
.preset:hover{background:rgba(45,212,191,.3)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#5eead4}.kpi span{color:#99d8cf;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.bars{display:flex;align-items:flex-end;gap:6px;height:170px;margin-top:14px}
.bar{flex:1;background:linear-gradient(180deg,#2dd4bf,#0e7490);border-radius:8px 8px 3px 3px;min-height:4px;position:relative}
.bar i{position:absolute;bottom:-22px;left:50%;transform:translateX(-50%);font-style:normal;font-size:11px;color:#99d8cf}
textarea{width:100%;min-height:110px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#02141a;color:#ecfdf5;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#2dd4bf,#38bdf8);color:#04202b;cursor:pointer;margin-top:12px}
.note{color:#7fb8ad;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1094</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="sliders"></h2>
<div class="slider"><label><span data-i18n="investment"></span><output id="o-inv"></output></label>
<input type="range" id="s-inv" min="0" max="40" step="1" value="18"></div>
<div class="slider"><label><span data-i18n="coverageTarget"></span><output id="o-cov"></output></label>
<input type="range" id="s-cov" min="70" max="100" step="1" value="98"></div>
<div class="slider"><label><span data-i18n="lossesTarget"></span><output id="o-loss"></output></label>
<input type="range" id="s-loss" min="10" max="50" step="1" value="25"></div>
<div class="row">
<label><span data-i18n="population"></span><input type="number" id="n-pop" value="120000" min="1000" step="1000"></label>
<label><span data-i18n="years"></span><input type="number" id="n-years" value="10" min="1" max="40"></label>
</div>
<h3 data-i18n="presets"></h3>
<div class="row">
<button class="preset" data-preset="8,94,32" data-i18n="conservative"></button>
<button class="preset" data-preset="18,98,25" data-i18n="balanced"></button>
<button class="preset" data-preset="32,100,18" data-i18n="accelerated"></button>
</div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="water"></span><b id="k-water">–</b></div>
<div class="kpi"><span data-i18n="sewage"></span><b id="k-sewage">–</b></div>
<div class="kpi"><span data-i18n="losses"></span><b id="k-losses">–</b></div>
<div class="kpi"><span data-i18n="score"></span><b id="k-score">–</b></div>
<div class="kpi"><span data-i18n="saved"></span><b id="k-saved">–</b></div>
<div class="kpi"><span data-i18n="gap"></span><b id="k-gap">–</b></div>
<div class="kpi"><span data-i18n="unserved"></span><b id="k-unserved">–</b></div>
<div class="kpi"><span data-i18n="progress"></span><b id="k-progress">–</b></div>
</div><p class="note" id="msg"></p></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="projection"></h2>
<div class="bars" id="bars" style="margin-bottom:26px"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="simulate"></button></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Sanitation Lab",subtitle:"Move the sliders and watch estimated coverage, losses and funding respond — a private scenario lab for water and sewage, starting from 88% water, 64% sewage and 38% losses.",sliders:"Scenario sliders",investment:"Investment (million / year)",coverageTarget:"Coverage target (%)",lossesTarget:"Losses target (%)",population:"Population",years:"Horizon (years)",presets:"Preset scenarios",conservative:"Conservative",balanced:"Balanced",accelerated:"Accelerated",indicators:"Estimated indicators",water:"Water coverage",sewage:"Sewage coverage",losses:"Losses",score:"Score / 100",saved:"Water saved ML/day",gap:"Funding gap (million)",unserved:"Without sewage (people)",progress:"Gap closed",projection:"Sewage coverage by year",try:"Simulate your scenario",tryhint:"Paste scenario JSON like the example and simulate locally.",simulate:"Simulate",limits:"Honest limits: an estimated simulation with simplified, stated assumptions. It does not replace an engineering study, a sanitation plan, or the official water and sanitation agencies.",ok:"Simulation updated.",err:"Invalid scenario JSON."},
pt:{title:"Laboratório de Saneamento",subtitle:"Mova os controles e veja cobertura, perdas e financiamento estimados responderem — laboratório privado de cenários de água e esgoto, partindo de 88% de água, 64% de esgoto e 38% de perdas.",sliders:"Controles do cenário",investment:"Investimento (milhões / ano)",coverageTarget:"Meta de cobertura (%)",lossesTarget:"Meta de perdas (%)",population:"População",years:"Horizonte (anos)",presets:"Cenários prontos",conservative:"Conservador",balanced:"Equilibrado",accelerated:"Acelerado",indicators:"Indicadores estimados",water:"Cobertura de água",sewage:"Cobertura de esgoto",losses:"Perdas",score:"Nota / 100",saved:"Água economizada ML/dia",gap:"Falta de verba (milhões)",unserved:"Sem esgoto (pessoas)",progress:"Meta alcançada",projection:"Cobertura de esgoto por ano",try:"Simule seu cenário",tryhint:"Cole o JSON do cenário como no exemplo e simule localmente.",simulate:"Simular",limits:"Limites honestos: simulação estimada com premissas simplificadas e declaradas. Não substitui estudo de engenharia, plano de saneamento nem os órgãos oficiais de água e saneamento.",ok:"Simulação atualizada.",err:"JSON de cenário inválido."},
es:{title:"Laboratorio de Saneamiento",subtitle:"Mueve los controles y mira cómo responden la cobertura, las pérdidas y la financiación estimadas — laboratorio privado de escenarios de agua y alcantarillado, desde 88% de agua, 64% de alcantarillado y 38% de pérdidas.",sliders:"Controles del escenario",investment:"Inversión (millones / año)",coverageTarget:"Meta de cobertura (%)",lossesTarget:"Meta de pérdidas (%)",population:"Población",years:"Horizonte (años)",presets:"Escenarios listos",conservative:"Conservador",balanced:"Equilibrado",accelerated:"Acelerado",indicators:"Indicadores estimados",water:"Cobertura de agua",sewage:"Cobertura de alcantarillado",losses:"Pérdidas",score:"Nota / 100",saved:"Agua ahorrada ML/día",gap:"Falta de fondos (millones)",unserved:"Sin alcantarillado (personas)",progress:"Meta alcanzada",projection:"Cobertura de alcantarillado por año",try:"Simula tu escenario",tryhint:"Pega el JSON del escenario como en el ejemplo y simula localmente.",simulate:"Simular",limits:"Límites honestos: simulación estimada con supuestos simplificados y declarados. No sustituye un estudio de ingeniería, un plan de saneamiento ni los organismos oficiales de agua y saneamiento.",ok:"Simulación actualizada.",err:"JSON de escenario no válido."}};
let lang=localStorage.getItem("ara1094-lang")||"en"; if(!I18N[lang])lang="en";
const $=id=>document.getElementById(id);
function scenario(){return {name:"custom",population:+$("n-pop").value,water_coverage_pct:88,sewage_coverage_pct:64,losses_pct:38,treatment_pct:75,investment_million_per_year:+$("s-inv").value,years:+$("n-years").value,target_coverage_pct:+$("s-cov").value,target_losses_pct:+$("s-loss").value};}
function outputs(){$("o-inv").textContent=$("s-inv").value;$("o-cov").textContent=$("s-cov").value+"%";$("o-loss").textContent=$("s-loss").value+"%";}
function render(d){$("k-water").textContent=d.water_coverage_pct+"%";$("k-sewage").textContent=d.sewage_coverage_pct+"%";
 $("k-losses").textContent=d.losses_pct+"%";$("k-score").textContent=d.score;$("k-saved").textContent=d.water_saved_ml_day;
 $("k-gap").textContent=d.funding_gap_million;$("k-unserved").textContent=d.unserved_sewage_people.toLocaleString();
 $("k-progress").textContent=d.progress_pct+"%";
 $("bars").innerHTML=d.projection.map(p=>'<div class="bar" style="height:'+p.sewage_coverage_pct+'%"><i>'+p.year+'</i></div>').join("");}
let timer=null;
async function update(){outputs();try{const r=await fetch("/api/simular",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(scenario())});
 if(!r.ok)throw 0;render(await r.json());$("msg").textContent=I18N[lang].ok;}
 catch(e){$("msg").textContent=I18N[lang].err;}}
function schedule(){clearTimeout(timer);timer=setTimeout(update,120);}
["s-inv","s-cov","s-loss","n-pop","n-years"].forEach(id=>$(id).addEventListener("input",schedule));
document.querySelectorAll("[data-preset]").forEach(b=>b.onclick=()=>{const v=b.dataset.preset.split(",");
 $("s-inv").value=v[0];$("s-cov").value=v[1];$("s-loss").value=v[2];update();});
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1094-lang",lang);apply();});
$("run").onclick=async()=>{try{const r=await fetch("/api/simular",{method:"POST",headers:{"Content-Type":"application/json"},body:$("input").value});
 if(!r.ok)throw 0;render(await r.json());$("msg").textContent=I18N[lang].ok;}
 catch(e){$("msg").textContent=I18N[lang].err;}};
$("input").value=JSON.stringify(scenario(),null,2);
apply();update();
</script></body></html>
"""
