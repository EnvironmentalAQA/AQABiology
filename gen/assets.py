"""Static CSS and JS for the site (written to site/style.css and site/app.js)."""

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&family=JetBrains+Mono:wght@500&display=swap');
:root{--ink:#1d2433;--muted:#5d6577;--paper:#f7f5f0;--card:#fff;--line:#e2ddd2;--soft:#efebe2;--accent:#2f7d32;--accent-2:#24622a;--accent-soft:#e3f1e0;
--navy:#17321f;--copper:#b5652b;--ms:#f1f7f6;--ms-line:#cfe5e1;--input:#fff;--good:#2f8f4e;--bad:#c2413b;--warn:#d59a1f;
--m0:#5b6474;--m1:#2f5fa7;--m2:#0f766e;--m3:#c46a1c;--m4:#6d3fa6;--m5:#4f8a1c;--m6:#b23a48;--m7:#8a5a14;--m8:#1f6f8b;--d1:#3f9a5a;--d2:#7aa83c;--d3:#d2a019;--d4:#e0712f;--d5:#c2393b;
--p1:#2f5fa7;--p2:#b23a48;--p3:#6d3fa6;--shadow:0 1px 2px rgba(20,30,50,.06),0 4px 14px rgba(20,30,50,.05)}
[data-theme=dark]{--ink:#e7e9ee;--muted:#a3aab8;--paper:#121612;--card:#1a201b;--line:#2b342c;--soft:#222a23;--accent:#6cc070;--accent-2:#8fd492;--accent-soft:#1b3320;
--navy:#0c1220;--ms:#16231f;--ms-line:#264139;--input:#11151c;--shadow:0 1px 2px rgba(0,0,0,.3)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,Segoe UI,Arial,sans-serif;font-size:17px;line-height:1.55;color:var(--ink);background:var(--paper)}
h1,h2,h3,.brand,.num{font-family:var(--display),'Segoe UI',sans-serif;letter-spacing:-.01em}
a{color:var(--accent)}sub,sup{font-size:.72em;line-height:0}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px}
header.top{background:var(--navy);color:#fff;position:sticky;top:0;z-index:30}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:60px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:700;font-size:1.15rem}
.brand svg{width:30px;height:30px}
nav.main{display:flex;flex-wrap:wrap;align-items:center;gap:2px}nav.main a{color:#d9def0;text-decoration:none;padding:7px 11px;border-radius:8px;font-size:.95rem}
nav.main a:hover,nav.main a.on{background:rgba(255,255,255,.12);color:#fff}
.tbtn{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);color:#fff;border-radius:8px;padding:5px 10px;cursor:pointer;font:inherit;font-size:.88rem;margin-left:6px}
.hero{background:linear-gradient(135deg,#17321f 0%,#21503a 55%,#4f8a1c 120%);color:#fff;padding:46px 0 40px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-60px;top:-40px;width:420px;height:420px;background:radial-gradient(circle,rgba(255,255,255,.10) 0 2px,transparent 3px) 0 0/22px 22px;transform:rotate(12deg);opacity:.7}
.hero .wrap{position:relative;z-index:1}.hero h1{margin:0 0 8px;font-size:2.3rem;line-height:1.15}.hero p{margin:0;max-width:780px;color:#dfe6f3}
.hero.small{padding:30px 0 26px}.hero.small h1{font-size:1.8rem}
.crumbs{font-size:.88rem;margin-bottom:10px;color:#bcc7dc}.crumbs a{color:#fff}
.pill{display:inline-block;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.1);border-radius:999px;padding:2px 11px;font-size:.82rem;margin:10px 6px 0 0}
main{padding:26px 0 50px}
h2.sec{font-size:1.45rem;margin:30px 0 12px;display:flex;align-items:center;gap:12px}h2.sec:after{content:"";flex:1;height:1px;background:var(--line)}
.grid{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
@media(max-width:900px){.g3,.g4{grid-template-columns:1fr 1fr}}@media(max-width:640px){.g2,.g3,.g4{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--shadow)}
.card h3{margin:0 0 6px;font-size:1.15rem}.card p{margin:0 0 8px;color:var(--muted)}
.stat{font-family:var(--display),sans-serif;font-size:2rem;font-weight:700;color:var(--accent);line-height:1.1}
.btn{display:inline-block;background:var(--accent);color:#fff!important;text-decoration:none;border:0;border-radius:9px;padding:8px 14px;font:inherit;font-weight:600;font-size:.93rem;cursor:pointer}
.btn:hover{background:var(--accent-2)}.btn.ghost{background:transparent;color:var(--accent)!important;border:1.5px solid var(--accent)}.btn.ghost:hover{background:var(--accent-soft)}
.btn.sm{padding:4px 10px;font-size:.84rem}
.mod{border-left:5px solid var(--mc,var(--accent))}
.mod-0{--mc:var(--m0)}.mod-1{--mc:var(--m1)}.mod-2{--mc:var(--m2)}.mod-3{--mc:var(--m3)}.mod-4{--mc:var(--m4)}.mod-5{--mc:var(--m5)}.mod-6{--mc:var(--m6)}.mod-7{--mc:var(--m7)}.mod-8{--mc:var(--m8)}
.modhead{display:flex;align-items:baseline;gap:12px;margin:26px 0 10px}.modhead .tag{background:var(--mc);color:#fff;border-radius:8px;padding:2px 10px;font-family:var(--display);font-weight:600;font-size:.95rem}
.modhead h2{margin:0;font-size:1.3rem}.modhead .pp{color:var(--muted);font-size:.9rem}
.tlist{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(max-width:760px){.tlist{grid-template-columns:1fr}}
a.trow{display:flex;gap:12px;align-items:center;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;transition:transform .1s,box-shadow .1s}
a.trow:hover{transform:translateY(-1px);box-shadow:var(--shadow)}
a.trow .code{font-family:var(--display);font-weight:700;color:var(--mc);min-width:62px}a.trow .nm{font-weight:600}a.trow .meta{font-size:.84rem;color:var(--muted)}
.bar{height:6px;background:var(--soft);border-radius:4px;overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--good);width:0}
.ppill{display:inline-block;font-size:.74rem;font-weight:700;border-radius:5px;padding:0 6px;color:#fff;margin-right:3px}.ppill.p1{background:var(--p1)}.ppill.p2{background:var(--p2)}.ppill.p3{background:var(--p3)}
.diff{display:inline-flex;align-items:center;gap:5px;font-size:.8rem;font-weight:600;color:var(--dc);white-space:nowrap}
.diff i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--soft);border:1px solid var(--dc)}.diff i.on{background:var(--dc)}
.d1{--dc:var(--d1)}.d2{--dc:var(--d2)}.d3{--dc:var(--d3)}.d4{--dc:var(--d4)}.d5{--dc:var(--d5)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:18px 0 12px}
.tabs button{background:none;border:0;border-bottom:3px solid transparent;padding:9px 12px;font:inherit;font-weight:600;color:var(--muted);cursor:pointer}
.tabs button.on{color:var(--ink);border-color:var(--accent)}.tabs .n{font-size:.78rem;background:var(--soft);border-radius:999px;padding:1px 7px;margin-left:4px}
.panel{display:none}.panel.on{display:block}
.filters{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0 14px;font-size:.92rem}
.filters label{display:inline-flex;gap:5px;align-items:center;cursor:pointer}.filters .grp{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.filters b{color:var(--muted);font-weight:600}
.q{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--line);border-radius:14px;padding:16px 20px;margin:16px 0;box-shadow:var(--shadow)}
.q[data-st="1"]{border-left-color:var(--warn)}.q[data-st="2"]{border-left-color:var(--good)}
.qh{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:10px}
.qh .num{font-weight:700;font-size:1.08rem}.qh .meta{color:var(--muted);font-size:.84rem}.qh .right{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.stbtns{display:inline-flex;gap:4px}.stbtns button{font:inherit;font-size:.78rem;border:1px solid var(--line);background:var(--soft);color:var(--ink);border-radius:999px;padding:2px 9px;cursor:pointer}
.stbtns button.on1{background:var(--warn);border-color:var(--warn);color:#fff}.stbtns button.on2{background:var(--good);border-color:var(--good);color:#fff}
.part{display:grid;grid-template-columns:38px 1fr;gap:4px;margin:10px 0}.part .lab{font-weight:700}.part .sub{display:grid;grid-template-columns:36px 1fr;gap:4px;margin:8px 0}
.mk{float:right;font-weight:700;margin-left:10px}.pd{margin-left:8px;vertical-align:middle}
.ansline{border-bottom:1px dotted var(--muted);height:1.6em;margin:2px 0 8px;color:var(--muted);font-size:.86rem;display:flex;justify-content:flex-end;align-items:flex-end}
.ansline.calc{justify-content:space-between}
.lor{display:inline-block;background:var(--copper);color:#fff;font-size:.74rem;font-weight:700;border-radius:5px;padding:0 6px;margin-left:6px}
figure{margin:12px 0;text-align:center}figure .paperbg{display:inline-block;background:#fff;border-radius:8px;padding:6px;max-width:100%}
figure img{max-width:100%;height:auto;vertical-align:middle}figcaption{font-weight:700;font-size:.92rem;margin-top:4px}
.structs{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 24px;align-items:flex-end}
.scheme{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px;background:#fff;border-radius:8px;padding:8px;color:#111}
.scheme .arrow{display:flex;flex-direction:column;align-items:center;font-size:.8rem;min-width:70px}.scheme .arrow b{font-size:1.6rem;line-height:1}
.scheme .it{text-align:center;font-size:.9rem}
table.dt{border-collapse:collapse;margin:10px auto;background:var(--card)}table.dt th,table.dt td{border:1px solid var(--muted);padding:5px 10px;font-size:.93rem;text-align:center}
table.dt th{background:var(--soft)}table.dt td.blank{min-width:90px;height:2.1em}
details.ms{margin-top:12px;border:1px solid var(--ms-line);background:var(--ms);border-radius:10px}
details.ms>summary{cursor:pointer;padding:8px 12px;font-weight:700;color:var(--accent);list-style:none}details.ms>summary:before{content:"▸ ";}details.ms[open]>summary:before{content:"▾ "}
table.mst{border-collapse:collapse;width:100%;font-size:.9rem}table.mst th,table.mst td{border-top:1px solid var(--ms-line);padding:6px 10px;vertical-align:top;text-align:left}
table.mst th{font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}table.mst td.ql{font-weight:700;white-space:nowrap}table.mst td.mk{font-weight:700;text-align:center}
table.mst .pt{display:flex;gap:6px;cursor:pointer;border-radius:6px;padding:1px 4px}table.mst .pt:hover{background:var(--accent-soft)}table.mst .pt.ticked{background:var(--accent-soft);text-decoration:line-through;text-decoration-color:var(--accent)}
table.mst .pt .tk{color:var(--good);font-weight:700}table.mst .guide{color:var(--muted);font-size:.86rem}table.mst .guide div{margin-bottom:3px}
.anyn{font-weight:700;font-size:.84rem;color:var(--muted)}
.mcq .opts{display:grid;gap:6px;margin:10px 0}.mcq .opt{display:flex;gap:10px;align-items:center;text-align:left;background:var(--soft);border:1.5px solid transparent;border-radius:10px;padding:8px 12px;cursor:pointer;font:inherit;color:inherit}
.mcq .opt:hover{border-color:var(--accent)}.mcq .opt b{font-family:var(--display);min-width:18px}.mcq .opt.right{border-color:var(--good);background:rgba(47,143,78,.12)}.mcq .opt.wrong{border-color:var(--bad);background:rgba(194,65,59,.10)}
.mcq .opt img{background:#fff;border-radius:6px;max-height:110px}
.mcq .fb{display:none;margin-top:6px;padding:8px 12px;border-radius:8px;background:var(--ms);border:1px solid var(--ms-line);font-size:.93rem}.mcq.done .fb{display:block}
.stmts{margin:6px 0 4px 6px}.stmts div{display:grid;grid-template-columns:24px 1fr}
table.optt{border-collapse:collapse;margin:8px 0}table.optt td,table.optt th{border:1px solid var(--line);padding:4px 10px;font-size:.92rem}
.past .crop{background:#fff;border-radius:8px;padding:4px;margin:6px 0;text-align:center}.past .crop img{max-width:100%;height:auto}
.past .acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.past .msimg{display:none;margin-top:8px}.past.showms .msimg{display:block}
.tagt{display:inline-block;font-size:.76rem;background:var(--soft);border-radius:999px;padding:1px 8px;margin:0 3px 3px 0;color:var(--muted);text-decoration:none}
table.list{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:.94rem}
table.list th,table.list td{padding:9px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}table.list th{background:var(--soft)}table.list tr:last-child td{border-bottom:0}
table.list a{font-weight:600;text-decoration:none}
.note{background:var(--accent-soft);border:1px solid var(--ms-line);border-radius:12px;padding:12px 16px;font-size:.95rem}
.timer{position:sticky;top:64px;z-index:20;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 14px;box-shadow:var(--shadow)}
.timer .clock{font-family:var(--display);font-size:1.5rem;font-weight:700}.timer .score{font-weight:700}
.markin{display:inline-flex;align-items:center;gap:6px;font-size:.88rem;margin-top:8px}.markin input{width:56px;font:inherit;padding:2px 6px;border:1px solid var(--line);border-radius:6px;background:var(--input);color:var(--ink)}
.sechead{text-align:center;font-family:var(--display);font-weight:700;font-size:1.2rem;margin:26px 0 4px}
input[type=search],select{font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}
.part{grid-template-columns:54px 1fr}.part .lab{font-family:var(--display);font-weight:700;color:var(--accent)}
.ext{display:inline-block;background:var(--copper);color:#fff;font-size:.74rem;font-weight:700;border-radius:5px;padding:0 6px;margin-left:6px}
.passage{background:var(--soft);border-radius:10px;padding:10px 16px;margin:8px 0}.passage p{display:grid;grid-template-columns:28px 1fr;margin:6px 0}.passage p b{color:var(--muted);font-size:.85rem}
.notes-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px;margin:8px 0 18px}.ncard{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit}.ncard:hover{border-color:var(--accent)}.ncard b{display:block;margin-bottom:4px}.ncard span{font-size:.85rem;color:var(--muted)}h2.nsec{margin:22px 0 6px;font-size:1.15rem}.ntoc{background:var(--soft);border-radius:10px;padding:8px 12px;margin:10px 0;font-size:.92rem}.ntoc a{margin-right:10px}
.notes h3{margin:18px 0 6px;font-size:1.08rem}.notes ul{margin:4px 0 8px;padding-left:22px}.notes li{margin:3px 0}
.keys{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}@media(max-width:700px){.keys{grid-template-columns:1fr}}
.keys div{background:var(--soft);border-radius:10px;padding:8px 12px;font-size:.93rem}.keys b{display:block;color:var(--accent)}
.mist{background:rgba(194,65,59,.07);border:1px solid rgba(194,65,59,.25);border-radius:12px;padding:10px 16px;margin-top:14px}
.mist li{margin:3px 0}
.rp{border-left:5px solid var(--copper)}
.essay{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}.essay h3{margin:0 0 4px;font-size:1.05rem}
.essay .src{font-size:.8rem;color:var(--muted)}.essay details{margin-top:6px}.essay summary{cursor:pointer;color:var(--accent);font-weight:600}
.bands td:first-child{white-space:nowrap;font-weight:700}
.partlist{font-size:.86rem;color:var(--muted);margin:2px 0 6px}
.hidden{display:none!important}.muted{color:var(--muted)}.small{font-size:.86rem}
footer{border-top:1px solid var(--line);padding:22px 0 30px;color:var(--muted);font-size:.85rem}
/* stanley-theme start */
:root{--tile:#2f7fa8;--sym:"Bi";--num:"5";--display:Space Grotesk,Inter,sans-serif;--paper:#eef2f7;--line:#e1e4ee;--soft:#eceef5;--hero-bg:#0a0c13;
  --accent:#2b769d;--accent-2:#1e5977;--accent-soft:#ebf2f6;--ms:#ebf2f6;--ms-line:#d2e2ec}
[data-theme=dark]{--paper:#0d121a;--card:#141a25;--line:#263245;--soft:#1a1e2b;--input:#0f121b;--accent:#80aec9;--accent-2:#99bed4;--accent-soft:#1a2837;--ms:#1a2837;--ms-line:#263245}
body{font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;font-size:16px}
h1,h2,h3,.brand,.num{font-family:var(--display);letter-spacing:-.015em}
header.top{background:rgba(10,12,19,.9);-webkit-backdrop-filter:saturate(160%) blur(12px);backdrop-filter:saturate(160%) blur(12px);border-bottom:1px solid color-mix(in oklab,var(--tile) 40%,transparent)}
header.top .wrap{padding-top:8px;padding-bottom:8px}
.brand{position:relative;gap:12px}.brand svg{display:none}
.brand:before{content:var(--sym);display:grid;place-items:center;width:38px;height:38px;border-radius:10px;padding:3px 0 0 3px;font:700 17px/1 Space Grotesk,sans-serif;letter-spacing:-.02em;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.28);
  background:linear-gradient(145deg,color-mix(in oklab,var(--tile) 82%,#fff),var(--tile) 55%,color-mix(in oklab,var(--tile) 75%,#000));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.25),inset 0 -2px 0 rgba(0,0,0,.2),0 6px 16px -8px var(--tile);transition:transform .22s}
.brand:after{content:var(--num);position:absolute;left:5px;top:50%;margin-top:-15px;font:500 7px/1 JetBrains Mono,monospace;color:rgba(255,255,255,.85)}
.brand:hover:before{transform:rotate(-6deg) scale(1.06)}
nav.main a{color:#c9cede;border-radius:999px;transition:background-color .15s,color .15s}
nav.main a:hover{background:rgba(255,255,255,.08);color:#fff}
nav.main a.on{background:color-mix(in oklab,var(--tile) 35%,transparent);color:#fff;box-shadow:inset 0 0 0 1px color-mix(in oklab,var(--tile) 60%,transparent)}
.tbtn{border-radius:999px}
.hero{background:radial-gradient(46rem 24rem at 8% -25%,color-mix(in oklab,var(--tile) 70%,transparent),transparent 65%),radial-gradient(40rem 26rem at 95% 110%,color-mix(in oklab,var(--tile) 38%,transparent),transparent 62%),var(--hero-bg);border-bottom:1px solid color-mix(in oklab,var(--tile) 35%,transparent)}
.hero:after{right:0;top:0;width:min(62%,760px);height:100%;transform:none;opacity:.32;background:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 600 300%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cg transform=%22rotate(-18 300 150)%22%3E%3Cpath d=%22M-20.0 114.8 L-16.0 121.4 L-12.0 128.3 L-8.0 135.4 L-4.0 142.6 L0.0 150.0 L4.0 157.4 L8.0 164.6 L12.0 171.7 L16.0 178.6 L20.0 185.2 L24.0 191.3 L28.0 197.0 L32.0 202.2 L36.0 206.8 L40.0 210.8 L44.0 214.1 L48.0 216.7 L52.0 218.6 L56.0 219.7 L60.0 220.0 L64.0 219.6 L68.0 218.3 L72.0 216.4 L76.0 213.7 L80.0 210.2 L84.0 206.2 L88.0 201.5 L92.0 196.2 L96.0 190.4 L100.0 184.2 L104.0 177.6 L108.0 170.7 L112.0 163.5 L116.0 156.2 L120.0 148.9 L124.0 141.5 L128.0 134.3 L132.0 127.2 L136.0 120.4 L140.0 113.9 L144.0 107.8 L148.0 102.1 L152.0 97.0 L156.0 92.5 L160.0 88.6 L164.0 85.4 L168.0 82.9 L172.0 81.2 L176.0 80.2 L180.0 80.0 L184.0 80.6 L188.0 81.9 L192.0 84.0 L196.0 86.8 L200.0 90.4 L204.0 94.5 L208.0 99.3 L212.0 104.7 L216.0 110.5 L220.0 116.8 L224.0 123.5 L228.0 130.4 L232.0 137.6 L236.0 144.9 L240.0 152.3 L244.0 159.6 L248.0 166.9 L252.0 173.9 L256.0 180.7 L260.0 187.1 L264.0 193.1 L268.0 198.7 L272.0 203.7 L276.0 208.1 L280.0 211.9 L284.0 215.0 L288.0 217.4 L292.0 219.0 L296.0 219.9 L300.0 219.9 L304.0 219.3 L308.0 217.8 L312.0 215.6 L316.0 212.7 L320.0 209.0 L324.0 204.8 L328.0 199.9 L332.0 194.4 L336.0 188.5 L340.0 182.2 L344.0 175.5 L348.0 168.5 L352.0 161.3 L356.0 153.9 L360.0 146.6 L364.0 139.3 L368.0 132.0 L372.0 125.0 L376.0 118.3 L380.0 111.9 L384.0 106.0 L388.0 100.5 L392.0 95.6 L396.0 91.2 L400.0 87.6 L404.0 84.6 L408.0 82.3 L412.0 80.8 L416.0 80.1 L420.0 80.1 L424.0 80.9 L428.0 82.5 L432.0 84.8 L436.0 87.8 L440.0 91.6 L444.0 96.0 L448.0 100.9 L452.0 106.4 L456.0 112.4 L460.0 118.9 L464.0 125.6 L468.0 132.6 L472.0 139.9 L476.0 147.2 L480.0 154.6 L484.0 161.9 L488.0 169.1 L492.0 176.0 L496.0 182.7 L500.0 189.0 L504.0 194.9 L508.0 200.3 L512.0 205.1 L516.0 209.4 L520.0 212.9 L524.0 215.8 L528.0 218.0 L532.0 219.3 L536.0 220.0 L540.0 219.8 L544.0 218.9 L548.0 217.2 L552.0 214.8 L556.0 211.6 L560.0 207.8 L564.0 203.3 L568.0 198.3 L572.0 192.7 L576.0 186.6 L580.0 180.1 L584.0 173.3 L588.0 166.2 L592.0 159.0 L596.0 151.7 L600.0 144.3 L604.0 137.0 L608.0 129.8 L612.0 122.9 L616.0 116.3%22/%3E%3Cpath d=%22M-20.0 185.2 L-16.0 178.6 L-12.0 171.7 L-8.0 164.6 L-4.0 157.4 L0.0 150.0 L4.0 142.6 L8.0 135.4 L12.0 128.3 L16.0 121.4 L20.0 114.8 L24.0 108.7 L28.0 103.0 L32.0 97.8 L36.0 93.2 L40.0 89.2 L44.0 85.9 L48.0 83.3 L52.0 81.4 L56.0 80.3 L60.0 80.0 L64.0 80.4 L68.0 81.7 L72.0 83.6 L76.0 86.3 L80.0 89.8 L84.0 93.8 L88.0 98.5 L92.0 103.8 L96.0 109.6 L100.0 115.8 L104.0 122.4 L108.0 129.3 L112.0 136.5 L116.0 143.8 L120.0 151.1 L124.0 158.5 L128.0 165.7 L132.0 172.8 L136.0 179.6 L140.0 186.1 L144.0 192.2 L148.0 197.9 L152.0 203.0 L156.0 207.5 L160.0 211.4 L164.0 214.6 L168.0 217.1 L172.0 218.8 L176.0 219.8 L180.0 220.0 L184.0 219.4 L188.0 218.1 L192.0 216.0 L196.0 213.2 L200.0 209.6 L204.0 205.5 L208.0 200.7 L212.0 195.3 L216.0 189.5 L220.0 183.2 L224.0 176.5 L228.0 169.6 L232.0 162.4 L236.0 155.1 L240.0 147.7 L244.0 140.4 L248.0 133.1 L252.0 126.1 L256.0 119.3 L260.0 112.9 L264.0 106.9 L268.0 101.3 L272.0 96.3 L276.0 91.9 L280.0 88.1 L284.0 85.0 L288.0 82.6 L292.0 81.0 L296.0 80.1 L300.0 80.1 L304.0 80.7 L308.0 82.2 L312.0 84.4 L316.0 87.3 L320.0 91.0 L324.0 95.2 L328.0 100.1 L332.0 105.6 L336.0 111.5 L340.0 117.8 L344.0 124.5 L348.0 131.5 L352.0 138.7 L356.0 146.1 L360.0 153.4 L364.0 160.7 L368.0 168.0 L372.0 175.0 L376.0 181.7 L380.0 188.1 L384.0 194.0 L388.0 199.5 L392.0 204.4 L396.0 208.8 L400.0 212.4 L404.0 215.4 L408.0 217.7 L412.0 219.2 L416.0 219.9 L420.0 219.9 L424.0 219.1 L428.0 217.5 L432.0 215.2 L436.0 212.2 L440.0 208.4 L444.0 204.0 L448.0 199.1 L452.0 193.6 L456.0 187.6 L460.0 181.1 L464.0 174.4 L468.0 167.4 L472.0 160.1 L476.0 152.8 L480.0 145.4 L484.0 138.1 L488.0 130.9 L492.0 124.0 L496.0 117.3 L500.0 111.0 L504.0 105.1 L508.0 99.7 L512.0 94.9 L516.0 90.6 L520.0 87.1 L524.0 84.2 L528.0 82.0 L532.0 80.7 L536.0 80.0 L540.0 80.2 L544.0 81.1 L548.0 82.8 L552.0 85.2 L556.0 88.4 L560.0 92.2 L564.0 96.7 L568.0 101.7 L572.0 107.3 L576.0 113.4 L580.0 119.9 L584.0 126.7 L588.0 133.8 L592.0 141.0 L596.0 148.3 L600.0 155.7 L604.0 163.0 L608.0 170.2 L612.0 177.1 L616.0 183.7%22/%3E%3Cpath d=%22M0 150.0 L0 150.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M15 176.9 L15 123.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M30 199.7 L30 100.3%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M45 214.8 L45 85.2%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M60 220.0 L60 80.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M75 214.4 L75 85.6%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M90 198.9 L90 101.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M105 175.9 L105 124.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M120 148.9 L120 151.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M135 122.0 L135 178.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M150 99.5 L150 200.5%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M165 84.7 L165 215.3%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M180 80.0 L180 220.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M195 86.1 L195 213.9%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M210 101.9 L210 198.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M225 125.2 L225 174.8%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M240 152.3 L240 147.7%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M255 179.0 L255 121.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M270 201.3 L270 98.7%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M285 215.7 L285 84.3%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M300 219.9 L300 80.1%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M315 213.5 L315 86.5%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M330 197.2 L330 102.8%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M345 173.7 L345 126.3%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M360 146.6 L360 153.4%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M375 120.0 L375 180.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M390 98.0 L390 202.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M405 84.0 L405 216.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M420 80.1 L420 219.9%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M435 87.0 L435 213.0%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M450 103.6 L450 196.4%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M465 127.3 L465 172.7%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M480 154.6 L480 145.4%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M495 181.1 L495 118.9%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M510 202.8 L510 97.2%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M525 216.4 L525 83.6%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M540 219.8 L540 80.2%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M555 212.5 L555 87.5%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M570 195.5 L570 104.5%22 stroke-opacity=%22.55%22/%3E%3Cpath d=%22M585 171.6 L585 128.4%22 stroke-opacity=%22.55%22/%3E%3Ccircle cx=%220%22 cy=%22150.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%220%22 cy=%22150.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2230%22 cy=%22199.7%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2230%22 cy=%22100.3%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2260%22 cy=%22220.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2260%22 cy=%2280.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2290%22 cy=%22198.9%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%2290%22 cy=%22101.1%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22120%22 cy=%22148.9%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22120%22 cy=%22151.1%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22150%22 cy=%2299.5%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22150%22 cy=%22200.5%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22180%22 cy=%2280.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22180%22 cy=%22220.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22210%22 cy=%22101.9%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22210%22 cy=%22198.1%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22240%22 cy=%22152.3%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22240%22 cy=%22147.7%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22270%22 cy=%22201.3%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22270%22 cy=%2298.7%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22300%22 cy=%22219.9%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22300%22 cy=%2280.1%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22330%22 cy=%22197.2%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22330%22 cy=%22102.8%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22360%22 cy=%22146.6%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22360%22 cy=%22153.4%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22390%22 cy=%2298.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22390%22 cy=%22202.0%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22420%22 cy=%2280.1%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22420%22 cy=%22219.9%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22450%22 cy=%22103.6%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22450%22 cy=%22196.4%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22480%22 cy=%22154.6%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22480%22 cy=%22145.4%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22510%22 cy=%22202.8%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22510%22 cy=%2297.2%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22540%22 cy=%22219.8%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22540%22 cy=%2280.2%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22570%22 cy=%22195.5%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3Ccircle cx=%22570%22 cy=%22104.5%22 r=%223.2%22 fill=%22%23fff%22 stroke=%22none%22/%3E%3C/g%3E%3C/svg%3E") right center/auto 118% no-repeat;-webkit-mask:linear-gradient(90deg,transparent 12%,#000 78%);mask:linear-gradient(90deg,transparent 12%,#000 78%)}
.hero.small:after{opacity:.22}
.hero h1{font-size:clamp(1.9rem,4.6vw,2.8rem);line-height:1.05}.hero.small h1{font-size:clamp(1.5rem,3.6vw,2rem)}
.hero p{color:#b9bfd0}.crumbs{color:#9aa1b5}
.pill{font-family:JetBrains Mono,monospace;font-size:.74rem;border-color:color-mix(in oklab,var(--tile) 45%,rgba(255,255,255,.2));background:color-mix(in oklab,var(--tile) 18%,transparent)}
h2.sec:before{content:"";width:10px;height:10px;border-radius:3px;background:var(--tile);flex:none}
.card,a.trow,.q,.filters,table.list,.essay{border-radius:16px}
a.trow{transition:transform .22s cubic-bezier(.2,.8,.2,1),box-shadow .22s,border-color .22s}
a.trow:hover,a.trow:focus-visible{transform:translateY(-2px);border-color:color-mix(in oklab,var(--mc,var(--accent)) 55%,var(--line));box-shadow:0 14px 34px -18px color-mix(in oklab,var(--mc,var(--accent)) 75%,transparent)}
a.trow .code{font-family:JetBrains Mono,ui-monospace,monospace;font-weight:500;font-size:.88rem}
.modhead .tag{border-radius:9px;background:linear-gradient(145deg,color-mix(in oklab,var(--mc) 82%,#fff),var(--mc) 55%,color-mix(in oklab,var(--mc) 75%,#000));box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -2px 0 rgba(0,0,0,.18)}
.btn{border-radius:10px;transition:transform .15s,background-color .15s}.btn:hover{transform:translateY(-1px)}
[data-theme=dark] .btn:not(.ghost){color:#0b0d14!important}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (max-width:640px){.hero:after{width:100%;opacity:.18}}
@media (prefers-reduced-motion:reduce){a.trow,.btn,.brand:before{transition:none}a.trow:hover,.btn:hover,.brand:hover:before{transform:none}}
.hero h1{letter-spacing:-.04em}
/* stanley-theme end */
@media print{header.top,.hero,.filters,.tabs,.stbtns,footer,.timer,.acts{display:none!important}.panel{display:block!important}details.ms{display:none}body{background:#fff}.q{box-shadow:none;break-inside:avoid}}
"""

JS = r"""
(function(){
const LS={get(k,d){try{const v=localStorage.getItem('aqabio:'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},
          set(k,v){try{localStorage.setItem('aqabio:'+k,JSON.stringify(v))}catch(e){}}};
window.LS=LS;
// theme
const th=LS.get('theme',null)||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
document.documentElement.dataset.theme=th;
document.addEventListener('DOMContentLoaded',()=>{
  const tb=document.getElementById('themebtn');
  if(tb){tb.onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;LS.set('theme',t)}}
  bind(document);
  // tabs
  document.querySelectorAll('.tabs').forEach(t=>{const bs=t.querySelectorAll('button');bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.panel').forEach(p=>p.classList.toggle('on',p.id===b.dataset.p));LS.set('tab',b.dataset.p)});
    const last=LS.get('tab',null); const want=location.hash&&document.querySelector(location.hash)?document.querySelector(location.hash).closest('.panel'):null;
    const pick=want?want.id:last; const b=[...bs].find(x=>x.dataset.p===pick); if(b)b.click();});
  // filters
  document.querySelectorAll('.filters').forEach(f=>{const run=()=>filt(f);f.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',run));run()});
  bars();
  if(document.querySelector('.exam'))exam();
  if(window.QDATA&&document.getElementById('qf'))quickfire();
  if(window.QDATA&&document.getElementById('srch'))search();
  if(window.QDATA&&document.getElementById('bform'))builder();
});
function bind(root){
  // status buttons
  root.querySelectorAll('.q[data-id]').forEach(q=>{
    const id=q.dataset.id, st=LS.get('st:'+id,0); setSt(q,st);
    q.querySelectorAll('.stbtns button').forEach(b=>b.onclick=()=>{const v=+b.dataset.v; const cur=LS.get('st:'+id,0); const nv=cur===v?0:v; LS.set('st:'+id,nv); setSt(q,nv); bars()});
  });
  // mark-scheme ticks
  root.querySelectorAll('table.mst .pt').forEach(p=>p.onclick=()=>{p.classList.toggle('ticked');const q=p.closest('.q');if(q){const ti=q.querySelectorAll('.pt.ticked').length;const inp=q.querySelector('.markin input');if(inp&&!inp.dataset.touched){inp.value=Math.min(ti,+inp.max);inp.dispatchEvent(new Event('input'))}}});
  // MCQs
  root.querySelectorAll('.mcq').forEach(m=>{
    m.querySelectorAll('.opt').forEach(o=>o.onclick=()=>{
      if(m.classList.contains('done')&&!m.closest('.exam'))return;
      const ok=o.dataset.l===m.dataset.ans;
      if(m.closest('.exam')){m.querySelectorAll('.opt').forEach(x=>x.classList.remove('sel'));o.classList.add('sel');m.dataset.chosen=o.dataset.l;o.style.borderColor='var(--accent)';m.querySelectorAll('.opt').forEach(x=>{if(x!==o)x.style.borderColor=''});examScore();return}
      m.classList.add('done');o.classList.add(ok?'right':'wrong');
      m.querySelector(`.opt[data-l="${m.dataset.ans}"]`).classList.add('right');
      const q=m.closest('.q'); if(q){const id=q.dataset.id; LS.set('st:'+id, ok?2:1); setSt(q, ok?2:1); bars()}
    });
  });
  // past question MS toggles
  root.querySelectorAll('.past .showms-btn').forEach(b=>b.onclick=()=>{const p=b.closest('.past');p.classList.toggle('showms');const im=p.querySelector('.msimg img');if(im&&!im.src)im.src=im.dataset.src;b.textContent=p.classList.contains('showms')?'Hide mark scheme':'Mark scheme'});
}
window.bindQ=bind;
function setSt(q,st){q.dataset.st=st;q.querySelectorAll('.stbtns button').forEach(b=>{b.className=(+b.dataset.v===st)?'on'+st:''})}
function bars(){document.querySelectorAll('[data-ids]').forEach(el=>{const ids=el.dataset.ids.split(' ').filter(Boolean);if(!ids.length)return;const s=ids.filter(i=>LS.get('st:'+i,0)===2).length;const bar=el.querySelector('.bar i');if(bar)bar.style.width=(100*s/ids.length)+'%';const t=el.querySelector('.prog');if(t)t.textContent=s+'/'+ids.length+' secure'})}
function filt(f){const scope=document.getElementById(f.dataset.scope)||document;const ds=[...f.querySelectorAll('input[name=d]:checked')].map(x=>x.value);
  const kw=(f.querySelector('input[type=search]')||{}).value||'';const st=(f.querySelector('select[name=st]')||{}).value||'';const ty=(f.querySelector('select[name=ty]')||{}).value||'';
  let n=0;scope.querySelectorAll('.q').forEach(q=>{let show=ds.includes(q.dataset.d);if(kw&&!q.textContent.toLowerCase().includes(kw.toLowerCase()))show=false;
    if(st!==''){const s=LS.get('st:'+q.dataset.id,0);if(String(s)!==st)show=false}
    if(ty&&!(q.dataset.ty||'').split(' ').includes(ty))show=false;q.classList.toggle('hidden',!show);if(show)n++});
  const c=f.querySelector('.count');if(c)c.textContent=n+' shown'}
// ---------------------------------------------------------------- exam mode
let examState=null;
function exam(){const ex=document.querySelector('.exam');const id=ex.dataset.id;const secs=+ex.dataset.secs;
  examState=LS.get('exam:'+id,{left:secs,run:false});const clk=document.getElementById('clock');const go=document.getElementById('go');let timer=null;
  const draw=()=>{const s=Math.max(0,examState.left);clk.textContent=`${Math.floor(s/3600)}:${String(Math.floor(s%3600/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`;clk.style.color=s<600?'var(--bad)':''};
  const tick=()=>{examState.left--;draw();LS.set('exam:'+id,examState);if(examState.left<=0){stop();alert('Time is up.')}};
  const start=()=>{examState.run=true;timer=setInterval(tick,1000);go.textContent='Pause';LS.set('exam:'+id,examState)};
  const stop=()=>{examState.run=false;clearInterval(timer);go.textContent='Start';LS.set('exam:'+id,examState)};
  go.onclick=()=>examState.run?stop():start();document.getElementById('reset').onclick=()=>{if(!confirm('Reset the timer?'))return;stop();examState.left=secs;draw();LS.set('exam:'+id,examState)};
  draw();if(examState.run)start();
  document.querySelectorAll('.markin input').forEach(i=>{const k='mk:'+id+':'+i.dataset.q;const v=LS.get(k,'');if(v!=='')i.value=v;i.addEventListener('input',()=>{i.dataset.touched=1;let v=Math.max(0,Math.min(+i.max,+i.value||0));LS.set(k,i.value===''?'':v);examScore()})});
  document.getElementById('revealmcq').onclick=()=>{document.querySelectorAll('.exam .mcq').forEach(m=>{m.classList.add('done');m.querySelector(`.opt[data-l="${m.dataset.ans}"]`).classList.add('right');if(m.dataset.chosen&&m.dataset.chosen!==m.dataset.ans)m.querySelector(`.opt[data-l="${m.dataset.chosen}"]`).classList.add('wrong')});examScore()};
  examScore()}
function examScore(){const ex=document.querySelector('.exam');if(!ex)return;let a=0;document.querySelectorAll('.exam .mcq').forEach(m=>{if(m.dataset.chosen===m.dataset.ans)a++});
  let b=0;document.querySelectorAll('.markin input').forEach(i=>b+=(+i.value||0));const tot=+ex.dataset.total;const s=a+b;
  const el=document.getElementById('score');if(el)el.textContent=`Score: ${s} / ${tot}`+(document.querySelector('.exam .mcq')?` (Section A ${a})`:'');LS.set('score:'+ex.dataset.id,s)}
// ---------------------------------------------------------------- quick-fire
function diffHtml(d){const L=['','Foundation','Core','Standard','Hard','Stretch'];let s=`<span class="diff d${d}" title="Difficulty ${d}/5">`;for(let i=1;i<=5;i++)s+=`<i class="${i<=d?'on':''}"></i>`;return s+` ${L[d]}</span>`}
function quickfire(){const D=window.QDATA;const qs=new URLSearchParams(location.search);const sel={paper:document.getElementById('fpaper'),topic:document.getElementById('ftopic'),src:document.getElementById('fsrc'),d:document.getElementById('fdiff')};
  if(qs.get('topic'))sel.topic.value=qs.get('topic');
  const box=document.getElementById('qf');let cur=null;
  function pool(){return D.items.filter(it=>(!sel.paper.value||it.p.includes(+sel.paper.value))&&(!sel.topic.value||it.t.includes(sel.topic.value))&&(!sel.src.value||it.k===sel.src.value)&&(!sel.d.value||String(it.d)===sel.d.value))}
  function next(){const P=pool();document.getElementById('qfn').textContent=P.length+' in pool';if(!P.length){box.innerHTML='<p class="muted">Nothing matches these filters.</p>';return}
    const w=P.map(it=>{const s=LS.get('st:'+it.id,0);return s===1?3:s===2?0.35:1});let r=Math.random()*w.reduce((a,b)=>a+b,0);let i=0;while(r>w[i]){r-=w[i];i++}cur=P[Math.min(i,P.length-1)];
    box.innerHTML=cur.h;box.querySelectorAll('img[data-src]').forEach(im=>im.src=im.dataset.src);
    bind(box)}
  Object.values(sel).forEach(s=>s.onchange=next);document.getElementById('qfnext').onclick=next;
  document.addEventListener('keydown',e=>{if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')return;if(e.key==='n'||e.key===' '){e.preventDefault();next()}});next()}
// ---------------------------------------------------------------- search
function search(){const D=window.QDATA;const inp=document.getElementById('srch');const out=document.getElementById('res');
  const run=()=>{const q=inp.value.trim().toLowerCase();if(q.length<2){out.innerHTML='';return}const terms=q.split(/\s+/);
    const hits=D.items.filter(it=>terms.every(t=>it.s.includes(t))).slice(0,80);
    out.innerHTML=`<p class="muted">${hits.length===80?'80+':hits.length} matches</p>`+hits.map(it=>`<a class="trow" href="${it.u}"><div><div class="nm">${it.n}</div><div class="meta">${it.s.slice(0,220).replace(/</g,'&lt;')}…</div></div><div style="margin-left:auto">${diffHtml(it.d)}</div></a>`).join('')};
  inp.addEventListener('input',run);const q0=new URLSearchParams(location.search).get('q');if(q0){inp.value=q0;run()}}
})();
"""

from .builder_js import JS as _BJS, CSS as _BCSS
i = JS.rindex("})();")
JS = JS[:i] + _BJS + JS[i:]
CSS = CSS + _BCSS
