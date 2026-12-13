"""Premium landing page for the existing Streamlit interview application."""

import streamlit as st
import streamlit.components.v1 as components


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hunter Interview</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --purple:#6d28d9; --purple-dark:#5b21b6; --purple-bright:#7c3aed;
      --purple-soft:#f5f3ff; --purple-tint:#ede9fe; --purple-border:#c4b5fd;
      --rgb-red:#ef4444; --rgb-blue:#38bdf8; --rgb-violet:#a855f7;
      --navy:#0f172a; --navy-mid:#1e293b; --navy-indigo:#1e1b4b;
      --slate:#475569; --slate-muted:#64748b; --line:#cbd5e1; --line-soft:#e2e8f0;
      --soft:#f8fafc; --white:#fff;
      --in-oklab: ;
    }
    @supports (background: linear-gradient(in oklab, white, black)) {
      :root { --in-oklab: in oklab; }
    }
    @keyframes hunterBrandFlow { to { background-position: 200% 50%; } }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; font-family:"Manrope",Arial,sans-serif; color:var(--navy); background:var(--white); -webkit-font-smoothing:antialiased; }
    a { color:inherit; text-decoration:none; }
    button { font:inherit; }
    .container { width:min(1180px, calc(100% - 48px)); margin-inline:auto; }
    .nav { height:76px; border-bottom:1px solid var(--line-soft); background:rgba(255,255,255,.94); position:sticky; top:0; z-index:50; backdrop-filter:blur(14px); box-shadow:0 1px 0 rgba(168,85,247,.08), 0 5px 20px rgba(56,189,248,.04); }
    .nav-inner { height:100%; display:grid; grid-template-columns:1fr auto 1fr; align-items:center; }
    .brand { display:inline-flex; align-items:center; gap:10px; font-size:18px; font-weight:800; letter-spacing:-.4px; }
    .brand-text { display:inline-block; color:transparent; background:linear-gradient(100deg, #475569 0%, #ef4444 20%, #7c3aed 42%, #22c55e 62%, #2563eb 82%, #475569 100%); background-size:200% 100%; background-clip:text; -webkit-background-clip:text; animation:hunterBrandFlow 8s ease-in-out infinite; filter:drop-shadow(0 1px 6px rgba(124,58,237,.22)); }
    .brand-h { color:#ff2a2a; -webkit-text-fill-color:#ff2a2a; text-shadow:0 0 8px rgba(255,42,42,.45), 0 0 18px rgba(239,68,68,.24); }
    .brand-mark { width:36px; height:36px; border-radius:10px; background:linear-gradient(135deg, #ef4444, var(--purple-bright) 52%, #2563eb); display:grid; place-items:center; box-shadow:0 8px 20px rgba(109,40,217,.18), 0 0 14px rgba(239,68,68,.12); }
    .brand-mark svg { width:20px; height:20px; }
    .nav-links { display:flex; align-items:center; gap:32px; font-size:14px; font-weight:700; color:var(--slate); }
    .nav-links a { transition:.2s ease; }
    .nav-links a:hover { color:var(--purple); }
    .nav-action { justify-self:end; display:flex; align-items:center; gap:9px; }
    .btn { min-height:48px; border-radius:9px; display:inline-flex; align-items:center; justify-content:center; gap:9px; padding:0 20px; border:1px solid transparent; font-weight:800; font-size:14px; cursor:pointer; transition:transform .18s ease, box-shadow .18s ease, background .18s ease, border-color .18s ease, color .18s ease; }
    .btn:hover { transform:translateY(-2px); }
    .btn-primary { color:#fff; background:linear-gradient(110deg, #db374f, var(--purple-bright) 52%, #2563eb); box-shadow:0 10px 24px rgba(109,40,217,.18), 0 3px 12px rgba(239,68,68,.10); }
    .btn-primary:hover { background:linear-gradient(110deg, #c92f49, var(--purple) 52%, #1d4ed8); box-shadow:0 14px 28px rgba(91,33,182,.24), 0 4px 14px rgba(56,189,248,.12); }
    .btn-secondary { background:#fff; border-color:var(--line); color:var(--navy); }
    .btn-secondary:hover { border-color:var(--purple-border); color:var(--purple-dark); box-shadow:0 10px 24px rgba(15,23,42,.08); }
    .menu-button { display:none; width:44px; height:44px; border:1px solid var(--line); border-radius:9px; background:#fff; align-items:center; justify-content:center; cursor:pointer; }
    .hero { overflow:hidden; background:linear-gradient(180deg var(--in-oklab), #fff 0%, #f8fafc 60%, var(--purple-soft) 100%); }
    .hero-inner { min-height:690px; display:grid; grid-template-columns:.92fr 1.08fr; gap:54px; align-items:center; padding-top:56px; padding-bottom:68px; }
    .badge { display:inline-flex; align-items:center; gap:9px; height:34px; padding:0 12px; border:1px solid var(--purple-border); border-radius:999px; background:var(--purple-soft); color:var(--purple-dark); font-size:11px; font-weight:800; letter-spacing:.08em; }
    .badge-dot { width:7px; height:7px; border-radius:50%; background:var(--purple); box-shadow:0 0 0 4px var(--purple-tint); }
    h1 { margin:22px 0 22px; max-width:620px; font-size:64px; line-height:1.02; letter-spacing:-3.5px; font-weight:800; color:var(--navy); }
    h1 span { color:var(--purple); }
    .hero-copy { max-width:590px; margin:0; color:var(--slate); font-size:18px; line-height:1.75; }
    .hero-actions { display:flex; gap:12px; margin-top:30px; }
    .support { margin:16px 0 0; color:var(--slate-muted); font-size:12px; line-height:1.6; font-weight:600; }
    .mock-shell { position:relative; }
    .mock-shell::before { content:""; position:absolute; width:440px; height:440px; border-radius:50%; background:radial-gradient(circle, rgba(124,58,237,.16) 0%, rgba(124,58,237,0) 70%); right:-60px; bottom:-80px; z-index:-1; }
    .browser { border:1px solid var(--line); border-radius:16px; background:#fff; box-shadow:0 28px 70px rgba(15,23,42,.16), 0 6px 16px rgba(109,40,217,.08), 0 0 0 1px rgba(56,189,248,.16); overflow:hidden; }
    .browser-bar { height:54px; border-bottom:1px solid var(--navy-mid); display:flex; align-items:center; justify-content:space-between; padding:0 16px; background:var(--navy); color:#f8fafc; }
    .browser-title { display:flex; align-items:center; gap:9px; font-size:12px; font-weight:800; color:#f8fafc; }
    .window-dots { display:flex; gap:5px; }
    .window-dots i { width:7px; height:7px; border-radius:50%; background:#64748b; }
    .timer { color:#ede9fe; font-size:11px; font-weight:800; background:rgba(124,58,237,.28); border:1px solid rgba(167,139,250,.45); border-radius:6px; padding:7px 9px; }
    .session { display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px; background:#f1f5f9; }
    .video-panel { height:230px; border-radius:10px; border:1px solid var(--line); background:var(--navy); position:relative; overflow:hidden; }
    .video-panel.ai { background:linear-gradient(145deg var(--in-oklab), var(--navy-indigo), var(--navy)); border-color:var(--navy-mid); }
    .video-panel.ai::after { content:""; position:absolute; width:170px; height:170px; border-radius:50%; left:50%; bottom:-95px; transform:translateX(-50%); background:#334155; }
    .avatar-head { position:absolute; width:66px; height:66px; border-radius:50%; background:#ede9fe; left:50%; top:54px; transform:translateX(-50%); z-index:2; }
    .avatar-head::before { content:""; position:absolute; width:42px; height:42px; border:5px solid #a78bfa; border-bottom:0; border-radius:50% 50% 20% 20%; left:7px; top:-18px; }
    .avatar-head::after { content:""; position:absolute; width:9px; height:9px; border-radius:50%; background:var(--navy); left:18px; top:28px; box-shadow:21px 0 var(--navy); }
    .video-label { position:absolute; left:10px; bottom:9px; z-index:3; color:#fff; font-size:9px; font-weight:800; background:rgba(15,23,42,.82); border:1px solid rgba(255,255,255,.14); border-radius:5px; padding:5px 7px; }
    .candidate-view { background:linear-gradient(145deg var(--in-oklab), #cbd5e1, #94a3b8); }
    .candidate-view::before { content:""; position:absolute; width:58px; height:58px; border-radius:50%; background:#f1f5f9; left:50%; top:64px; transform:translateX(-50%); }
    .candidate-view::after { content:""; position:absolute; width:150px; height:100px; border-radius:50% 50% 0 0; background:#475569; left:50%; bottom:-45px; transform:translateX(-50%); }
    .question-card { margin:0 12px 12px; border:1px solid var(--line-soft); border-radius:10px; padding:13px 14px; background:#fff; }
    .question-card small { color:var(--purple); font-weight:800; }
    .question-card p { margin:7px 0 0; font-size:11px; line-height:1.55; font-weight:700; color:var(--navy); }
    .mode-row { display:flex; align-items:center; justify-content:space-between; padding:0 12px 12px; }
    .mode-toggle { display:flex; background:#e2e8f0; border-radius:7px; padding:3px; font-size:9px; font-weight:800; color:var(--slate); }
    .mode-toggle span { padding:6px 9px; border-radius:5px; }
    .mode-toggle .active { background:#fff; color:var(--purple-dark); box-shadow:0 1px 4px rgba(15,23,42,.08); }
    .live { display:flex; align-items:center; gap:6px; color:var(--slate); font-size:9px; font-weight:800; }
    .live i { width:7px; height:7px; border-radius:50%; background:#16a34a; box-shadow:0 0 0 3px #dcfce7; }
    .score-float { position:absolute; right:-28px; bottom:-30px; width:174px; border:1px solid var(--purple-border); border-radius:12px; background:var(--navy); color:#fff; padding:12px 14px; box-shadow:0 20px 44px rgba(15,23,42,.24); }
    .score-float small { color:#c4b5fd; font-size:9px; font-weight:800; letter-spacing:.04em; text-transform:uppercase; }
    .score-float strong { display:block; margin-top:4px; font-size:20px; color:#fff; }
    .value-strip { border-top:1px solid var(--navy-mid); border-bottom:1px solid var(--navy-mid); background:var(--navy); color:#f8fafc; }
    .values { min-height:88px; display:grid; grid-template-columns:repeat(4,1fr); align-items:center; }
    .value { display:flex; align-items:center; justify-content:center; gap:10px; min-height:38px; border-right:1px solid rgba(148,163,184,.22); font-size:13px; font-weight:800; color:#f8fafc; }
    .value:last-child { border-right:0; }
    .value svg { width:18px; height:18px; color:#a78bfa; }
    section { scroll-margin-top:76px; }
    .section { padding:112px 0; }
    .section-alt { background:linear-gradient(180deg var(--in-oklab), #f8fafc 0%, var(--purple-soft) 100%); }
    .section-head { max-width:720px; margin:0 auto 50px; text-align:center; }
    .section-head h2 { margin:0 0 14px; font-size:44px; line-height:1.12; letter-spacing:-2.2px; color:var(--navy); }
    .section-head p { margin:0; color:var(--slate); font-size:17px; line-height:1.7; }
    .problem-grid, .feature-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
    .card { border:1px solid var(--line-soft); border-radius:13px; background:#fff; padding:28px; transition:.22s ease; }
    .card:hover { transform:translateY(-5px); border-color:var(--purple-border); box-shadow:0 18px 40px rgba(15,23,42,.08), 0 0 0 1px rgba(239,68,68,.08), 0 4px 12px rgba(34,197,94,.05), 0 4px 16px rgba(56,189,248,.08), 0 4px 12px rgba(109,40,217,.06); }
    .icon-box { width:44px; height:44px; border-radius:10px; background:var(--purple-soft); border:1px solid var(--purple-tint); color:var(--purple); display:grid; place-items:center; margin-bottom:22px; }
    .icon-box svg { width:21px; height:21px; }
    .card h3 { margin:0 0 10px; font-size:18px; letter-spacing:-.4px; color:var(--navy); }
    .card p { margin:0; color:var(--slate); line-height:1.7; font-size:14px; }
    .process { position:relative; display:grid; grid-template-columns:repeat(3,1fr); gap:28px; }
    .process::before { content:""; position:absolute; height:1px; background:var(--purple-border); left:16.66%; right:16.66%; top:52px; }
    .step { position:relative; z-index:2; }
    .step-num { width:104px; height:104px; margin:0 auto 24px; border:1px solid var(--purple-border); border-radius:50%; background:#fff; display:grid; place-items:center; box-shadow:0 0 0 8px #f6f4fe; }
    .step-num strong { width:58px; height:58px; border-radius:50%; background:linear-gradient(135deg var(--in-oklab), var(--purple-bright), var(--purple-dark)); color:#fff; display:grid; place-items:center; font-size:17px; }
    .step-copy { text-align:center; min-height:145px; }
    .step-copy small { color:var(--purple); font-size:11px; font-weight:800; letter-spacing:.08em; }
    .step-copy h3 { margin:8px 0 10px; font-size:20px; color:var(--navy); }
    .step-copy p { margin:0; color:var(--slate); font-size:14px; line-height:1.68; }
    .step-visual { height:238px; border:1px solid var(--line-soft); border-radius:13px; background:#fff; padding:18px; box-shadow:0 12px 30px rgba(15,23,42,.06), 0 1px 8px rgba(168,85,247,.04); }
    .upload-ui { height:100%; border:1.5px dashed var(--purple-border); border-radius:10px; background:var(--purple-soft); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
    .pdf-icon { width:50px; height:58px; border:1px solid var(--purple-border); border-radius:7px; background:#fff; display:grid; place-items:center; color:var(--purple); box-shadow:0 8px 18px rgba(109,40,217,.10); }
    .upload-ui strong { margin-top:12px; font-size:12px; color:var(--navy); }
    .upload-ui span { margin-top:5px; color:var(--slate); font-size:10px; }
    .upload-success { margin-top:11px; color:#166534; background:#dcfce7; border:1px solid #86efac; border-radius:6px; padding:6px 8px; font-size:9px; font-weight:800; }
    .compact-interview { height:100%; display:flex; flex-direction:column; }
    .compact-head { height:32px; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line-soft); color:var(--slate); font-size:9px; font-weight:800; }
    .compact-body { flex:1; display:grid; grid-template-columns:90px 1fr; gap:10px; padding-top:10px; }
    .compact-avatar { border-radius:8px; background:linear-gradient(145deg var(--in-oklab), var(--navy-indigo), var(--navy)); position:relative; }
    .compact-avatar::after { content:""; position:absolute; width:36px; height:36px; border-radius:50%; background:#ddd6fe; left:50%; top:32px; transform:translateX(-50%); }
    .compact-question { border:1px solid var(--line-soft); border-radius:8px; padding:11px; font-size:9px; line-height:1.5; color:var(--navy); }
    .compact-question b { display:block; color:var(--purple); margin-bottom:5px; }
    .mini-score { height:100%; }
    .mini-score-head { display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line-soft); padding-bottom:10px; }
    .mini-score-head strong { font-size:10px; color:var(--navy); }
    .mini-score-ring { width:54px; height:54px; border-radius:50%; background:conic-gradient(var(--purple) 85%,#e2e8f0 0); display:grid; place-items:center; }
    .mini-score-ring span { width:42px; height:42px; border-radius:50%; background:#fff; display:grid; place-items:center; font-size:10px; font-weight:800; color:var(--navy); }
    .mini-row { display:grid; grid-template-columns:1fr 1fr; gap:7px; margin-top:9px; }
    .mini-box { border:1px solid var(--line-soft); border-radius:7px; padding:8px; font-size:8px; line-height:1.5; color:var(--slate); }
    .mini-box b { display:block; color:var(--navy); font-size:9px; margin-bottom:4px; }
    .feature-grid { grid-template-columns:repeat(3,1fr); }
    .feature-grid .card { min-height:205px; }
    .score-section { background:linear-gradient(180deg var(--in-oklab), #f8fafc, #fff); }
    .score-layout { display:grid; grid-template-columns:.82fr 1.18fr; gap:80px; align-items:center; }
    .score-copy h2 { margin:0 0 18px; font-size:44px; line-height:1.12; letter-spacing:-2.1px; color:var(--navy); }
    .score-copy > p { color:var(--slate); line-height:1.75; font-size:16px; }
    .check-list { list-style:none; padding:0; margin:24px 0 30px; }
    .check-list li { display:flex; align-items:center; gap:10px; margin:12px 0; font-size:14px; font-weight:700; color:var(--navy); }
    .check { width:20px; height:20px; border-radius:50%; background:var(--purple-tint); color:var(--purple-dark); display:grid; place-items:center; font-size:11px; font-weight:800; }
    .dashboard-card { border:1px solid var(--line); border-radius:16px; background:#fff; padding:18px; box-shadow:0 24px 60px rgba(15,23,42,.12), 0 0 0 1px rgba(56,189,248,.07), 0 5px 18px rgba(168,85,247,.05); }
    .demo-label { display:inline-flex; margin-bottom:10px; padding:5px 8px; border-radius:5px; background:var(--purple-tint); color:var(--purple-dark); font-size:9px; font-weight:800; }
    .dashboard-head { display:flex; align-items:flex-end; justify-content:space-between; border-bottom:1px solid var(--line-soft); padding:4px 0 14px; }
    .dashboard-head h3 { margin:0; font-size:16px; color:var(--navy); }
    .overall { display:flex; align-items:center; gap:8px; }
    .overall-ring { width:58px; height:58px; border-radius:50%; background:conic-gradient(var(--purple) 85%,#e2e8f0 0); display:grid; place-items:center; }
    .overall-ring span { width:46px; height:46px; border-radius:50%; background:#fff; display:grid; place-items:center; font-size:13px; font-weight:800; color:var(--navy); }
    .metrics { display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin:12px 0; }
    .metric { border:1px solid var(--line-soft); border-radius:8px; padding:10px; background:var(--soft); }
    .metric span { display:block; color:var(--slate); font-size:8px; font-weight:700; }
    .metric strong { display:block; margin-top:4px; font-size:12px; color:var(--navy); }
    .answer-feedback { border:1px solid var(--line-soft); border-radius:8px; padding:12px; }
    .answer-feedback h4, .recommendation h4 { margin:0 0 7px; font-size:10px; color:var(--navy); }
    .answer-feedback b { display:block; font-size:9px; margin-bottom:5px; color:var(--navy); }
    .answer-feedback p { margin:0; color:var(--slate); font-size:9px; line-height:1.55; }
    .lower-grid { display:grid; grid-template-columns:.72fr 1.28fr; gap:10px; margin-top:10px; }
    .skills { border:1px solid var(--line-soft); border-radius:8px; padding:12px; }
    .skills h4 { margin:0 0 8px; font-size:10px; color:var(--navy); }
    .tags { display:flex; flex-wrap:wrap; gap:5px; }
    .tags span { border-radius:5px; background:var(--purple-tint); color:var(--purple-dark); padding:5px 7px; font-size:8px; font-weight:800; }
    .recommendation { border:1px solid var(--purple-border); border-radius:8px; background:var(--purple-soft); padding:12px; }
    .recommendation h4 { color:var(--purple-dark); }
    .recommendation strong { display:block; font-size:9px; color:var(--navy); }
    .recommendation p { margin:5px 0 0; color:var(--slate); font-size:8px; line-height:1.5; }
    .comparison-grid { display:grid; grid-template-columns:1fr 1fr; gap:18px; max-width:900px; margin:0 auto; }
    .comparison { border:1px solid var(--line-soft); border-radius:13px; padding:28px; background:#fff; }
    .comparison.traditional { background:#f8fafc; }
    .comparison.ai { border-color:var(--purple-border); box-shadow:0 0 0 1px rgba(239,68,68,.08), 0 4px 12px rgba(56,189,248,.08), 0 18px 42px rgba(109,40,217,.10); }
    .comparison h3 { margin:0 0 18px; font-size:17px; color:var(--navy); }
    .comparison ul { list-style:none; margin:0; padding:0; }
    .comparison li { display:flex; align-items:flex-start; gap:10px; padding:10px 0; border-bottom:1px solid var(--line-soft); color:var(--slate); font-size:13px; }
    .comparison li:last-child { border-bottom:0; }
    .comparison.ai li { color:var(--navy); font-weight:500; }
    .comparison li::before { content:""; width:7px; height:7px; border-radius:50%; background:var(--slate-muted); margin-top:6px; flex:none; }
    .comparison.ai li::before { background:var(--purple); box-shadow:0 0 0 3px var(--purple-tint); }
    .final-cta { padding:84px 0 100px; background:#fff; }
    .cta-box { position:relative; overflow:hidden; border-radius:18px; background:linear-gradient(135deg var(--in-oklab), var(--navy) 0%, var(--navy-indigo) 48%, var(--purple-dark) 100%); min-height:330px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; color:#fff; padding:48px 24px; box-shadow:0 24px 60px rgba(15,23,42,.22); }
    .cta-box::before, .cta-box::after { content:""; position:absolute; border:1px solid rgba(196,181,253,.20); border-radius:50%; }
    .cta-box::before { width:280px; height:280px; right:-120px; top:-150px; }
    .cta-box::after { width:220px; height:220px; left:-120px; bottom:-150px; }
    .cta-box h2 { margin:0 0 14px; max-width:780px; font-size:46px; line-height:1.1; letter-spacing:-2px; position:relative; z-index:2; color:#fff; }
    .cta-box p { margin:0 0 24px; max-width:650px; color:#e2e8f0; line-height:1.7; position:relative; z-index:2; }
    .cta-box .btn-primary { background:#fff; color:var(--purple-dark); box-shadow:0 14px 30px rgba(15,23,42,.28); position:relative; z-index:2; }
    .cta-box .btn-primary:hover { background:var(--purple-soft); color:var(--navy); }
    .cta-support { margin:14px 0 0; color:#ddd6fe; font-size:11px; position:relative; z-index:2; }
    footer { border-top:1px solid var(--navy-mid); background:var(--navy); color:#f8fafc; }
    .footer-main { min-height:150px; display:flex; align-items:center; justify-content:space-between; }
    .footer-brand .brand { color:#fff; }
    .footer-brand p { margin:8px 0 0; color:#cbd5e1; font-size:12px; }
    .footer-links { display:flex; gap:28px; color:#e2e8f0; font-size:13px; font-weight:700; }
    .footer-links a:hover, .footer-links button:hover { color:#c4b5fd !important; }
    .footer-bottom { height:62px; border-top:1px solid rgba(148,163,184,.22); display:flex; align-items:center; color:#cbd5e1; font-size:11px; }
    .reveal { opacity:0; transform:translateY(14px); transition:opacity .55s ease, transform .55s ease; }
    .reveal.visible { opacity:1; transform:none; }
    @media (forced-colors: active) {
      .btn, .card, .browser, .dashboard-card, .comparison, .cta-box, .value { border:1px solid CanvasText; }
    }
    @media (prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } .reveal { opacity:1; transform:none; transition:none; } .btn,.card { transition:none; } .brand-text { animation:none; } }
    @media (max-width:980px) {
      .container { width:min(100% - 36px, 900px); }
      .nav-inner { grid-template-columns:1fr auto; }
      .nav-links { display:none; position:absolute; left:18px; right:18px; top:68px; background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px; box-shadow:0 16px 40px rgba(15,23,42,.12); flex-direction:column; gap:0; align-items:stretch; }
      .nav-links.open { display:flex; }
      .nav-links a { padding:13px 8px; }
      .nav-action { display:none; }
      .menu-button { display:flex; }
      .hero-inner { grid-template-columns:1fr; padding-top:48px; }
      h1 { max-width:760px; font-size:58px; }
      .hero-copy { max-width:680px; }
      .mock-shell { max-width:680px; width:100%; margin:10px auto 0; }
      .values { grid-template-columns:repeat(2,1fr); padding:12px 0; }
      .value:nth-child(2) { border-right:0; }
      .problem-grid,.feature-grid { grid-template-columns:repeat(2,1fr); }
      .score-layout { grid-template-columns:1fr; gap:44px; }
      .score-copy { max-width:650px; }
    }
    @media (max-width:700px) {
      .container { width:calc(100% - 32px); }
      .nav { height:68px; }
      .brand { font-size:16px; }
      .brand-mark { width:34px; height:34px; }
      .hero-inner { min-height:auto; gap:38px; padding-top:38px; padding-bottom:52px; }
      h1 { font-size:43px; line-height:1.06; letter-spacing:-2.2px; }
      .hero-copy { font-size:16px; }
      .hero-actions { flex-direction:column; }
      .hero-actions .btn { width:100%; }
      .mock-shell { width:calc(100% - 12px); }
      .score-float { right:-12px; bottom:-40px; }
      .session { grid-template-columns:1fr 1fr; }
      .video-panel { height:180px; }
      .value { justify-content:flex-start; padding-left:20px; border-right:0; border-bottom:1px solid rgba(148,163,184,.22); }
      .value:nth-last-child(2) { border-bottom:0; }
      .value:last-child { border-bottom:0; }
      .section { padding:78px 0; }
      .section-head { margin-bottom:34px; }
      .section-head h2,.score-copy h2 { font-size:34px; letter-spacing:-1.5px; }
      .section-head p { font-size:15px; }
      .problem-grid,.feature-grid,.process { grid-template-columns:1fr; }
      .process { gap:30px; }
      .process::before { width:1px; height:calc(100% - 150px); top:52px; bottom:98px; left:50%; right:auto; }
      .step-num { width:88px; height:88px; box-shadow:0 0 0 7px #f6f4fe; }
      .step-num strong { width:50px; height:50px; }
      .step-copy { min-height:auto; margin-bottom:18px; }
      .step-visual { max-width:420px; margin:0 auto; }
      .comparison-grid { grid-template-columns:1fr; }
      .dashboard-card { padding:12px; }
      .metrics { grid-template-columns:1fr; }
      .metric { display:flex; align-items:center; justify-content:space-between; }
      .metric strong { margin:0; }
      .lower-grid { grid-template-columns:1fr; }
      .cta-box { min-height:360px; }
      .cta-box h2 { font-size:36px; }
      .footer-main { min-height:190px; flex-direction:column; align-items:flex-start; justify-content:center; gap:24px; }
      .footer-links { flex-wrap:wrap; gap:18px; }
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="container nav-inner">
      <a class="brand" href="#home" aria-label="Hunter Interview home">
        <span class="brand-mark">
          <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg>
        </span>
        <span class="brand-text"><span class="brand-h">H</span>unter Interview</span>
      </a>
      <nav class="nav-links" id="navLinks" aria-label="Main navigation">
        <a href="#home">Home</a>
        <a href="#how">How It Works</a>
        <a href="#features">Features</a>
        <a href="#why">Why Hunter Interview</a>
      </nav>
      <div class="nav-action">
        <button type="button" class="btn btn-secondary login-link">Log in</button>
        <button type="button" class="btn btn-primary demo-link">Try Demo <span>→</span></button>
      </div>
      <button type="button" class="menu-button" id="menuButton" aria-label="Open navigation" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/></svg>
      </button>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="container hero-inner">
        <div class="hero-content reveal">
          <div class="badge"><span class="badge-dot"></span> AI-POWERED MOCK INTERVIEWS</div>
          <h1>Your Next Opportunity Starts With <span>One Interview.</span></h1>
          <p class="hero-copy">Practice smarter, prepare better, and discover what you're missing. Hunter Interview conducts personalized mock interviews based on your resume and target job role, then delivers actionable feedback to help you become job-ready.</p>
          <div class="hero-actions">
            <button type="button" class="btn btn-primary interview-link">Create Your Account <span>→</span></button>
            <button type="button" class="btn btn-secondary demo-link">Try Demo</button>
          </div>
          <p class="support">5-minute AI-powered interviews. Personalized feedback. A clearer path to your dream job.</p>
        </div>
        <div class="mock-shell reveal" aria-label="Hunter Interview product preview">
          <div class="browser">
            <div class="browser-bar">
              <div class="browser-title"><span class="window-dots"><i></i><i></i><i></i></span> Hunter Interview Session</div>
              <div class="timer">04:32</div>
            </div>
            <div class="session">
              <div class="video-panel ai"><div class="avatar-head"></div><span class="video-label">Hunter Interview</span></div>
              <div class="video-panel candidate-view"><span class="video-label">Candidate</span></div>
            </div>
            <div class="question-card"><small>QUESTION 2 OF 3</small><p>Tell me about a challenging project you've worked on.</p></div>
            <div class="mode-row">
              <div class="live"><i></i> Interview in progress</div>
              <div class="mode-toggle"><span class="active">Video</span><span>Text</span></div>
            </div>
          </div>
          <div class="score-float"><small>Overall Score</small><strong>85/100</strong></div>
        </div>
      </div>
    </section>

    <div class="value-strip">
      <div class="container values">
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M15 3v4h4M9 12h6M9 16h5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>Resume-Based Questions</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Video &amp; Text Interviews</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M4 13h4l2-6 4 10 2-4h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>Instant AI Feedback</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M5 20V8l7-4 7 4v12M9 20v-7h6v7" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M12 13v7" stroke="currentColor" stroke-width="1.7"/></svg>Personalized Learning Roadmap</div>
      </div>
    </div>

    <section class="section" id="why">
      <div class="container">
        <div class="section-head reveal">
          <h2>Preparing for Interviews Shouldn't Feel Like Guesswork.</h2>
          <p>Knowing your skills isn't the same as knowing how to communicate them. Most students struggle to identify their weaknesses, practice relevant questions, and understand what to improve.</p>
        </div>
        <div class="problem-grid">
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="9" y="3" width="6" height="11" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Lack of Real Practice</h3><p>Reading interview questions isn't enough. You need an opportunity to practice answering questions in a realistic interview environment.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Unclear Skill Gaps</h3><p>Without personalized analysis, it's difficult to understand which important skills your resume is missing for your target role.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>No Clear Next Step</h3><p>Generic advice doesn't tell you what to do next. You need specific feedback and practical projects that help you improve.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="how">
      <div class="container">
        <div class="section-head reveal"><h2>From Resume to Interview-Ready in 5 Minutes.</h2><p>Three simple steps to understand your strengths, improve your answers, and prepare for your next opportunity.</p></div>
        <div class="process">
          <article class="step reveal">
            <div class="step-num"><strong>01</strong></div>
            <div class="step-copy"><small>UPLOAD YOUR RESUME</small><h3>Start With Your Resume</h3><p>Enter your name and target job role, then upload your resume. Hunter Interview uses your background and target role to personalize your interview experience.</p></div>
            <div class="step-visual"><div class="upload-ui"><div class="pdf-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M6 3h8l4 4v14H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M14 3v5h4M9 14h6M9 17h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg></div><strong>Resume.pdf</strong><span>PDF • 842 KB</span><div class="upload-success">✓ Upload successful</div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>02</strong></div>
            <div class="step-copy"><small>TAKE YOUR HUNTER INTERVIEW</small><h3>Meet Your Hunter Interviewer</h3><p>Take a focused 5-minute mock interview through video or text. Answer role-relevant questions designed around your experience and career goals.</p></div>
            <div class="step-visual"><div class="compact-interview"><div class="compact-head"><span>Hunter Interview Session</span><span>03:18</span></div><div class="compact-body"><div class="compact-avatar"></div><div class="compact-question"><b>Question 2 of 3</b>Describe a challenging project and explain your individual contribution.</div></div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>03</strong></div>
            <div class="step-copy"><small>GET YOUR PERSONALIZED SCORECARD</small><h3>Discover How to Improve</h3><p>Receive an AI-generated scorecard with feedback on every answer, missing skills identified from your resume, and one recommended project to help you grow.</p></div>
            <div class="step-visual"><div class="mini-score"><div class="mini-score-head"><strong>Interview Performance</strong><div class="mini-score-ring"><span>85</span></div></div><div class="mini-row"><div class="mini-box"><b>Answer Feedback</b>Good structure. Add measurable results.</div><div class="mini-box"><b>Skills to Improve</b>System Design<br>API Development</div></div></div></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="features">
      <div class="container">
        <div class="section-head reveal"><h2>Everything You Need to Prepare With Confidence.</h2><p>More than a list of interview questions. A personalized preparation experience designed to help you understand where you stand.</p></div>
        <div class="feature-grid">
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.8"/><path d="M15 3v4h4M9 12h6M9 16h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Resume-Based Personalization</h3><p>Upload your resume and target job role to receive interview questions tailored to your experience and career direction.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="4" y="5" width="16" height="14" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M9 10h6M9 14h4M8 19v2M16 19v2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Hunter Interview Practice</h3><p>Practice with Hunter Interview's virtual interviewer for a focused, realistic interview experience.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>Video &amp; Text Interview Modes</h3><p>Choose between video-based and text-based interviews depending on how you prefer to practice.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M5 4h14v12H9l-4 4V4Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 8h6M9 12h4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Answer-by-Answer Feedback</h3><p>Understand what worked, what could be improved, and how to communicate your answers more effectively.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Missing Skills Detection</h3><p>Identify important skills that are missing from your resume compared with your target job role.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M9 18h6M10 21h4M8 14c-1.2-1-2-2.5-2-4a6 6 0 1 1 12 0c0 1.5-.8 3-2 4-.7.6-1 1.3-1 2H9c0-.7-.3-1.4-1-2Z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Personalized Project Recommendation</h3><p>Get one practical project recommendation to help develop relevant skills and strengthen your portfolio.</p></article>
        </div>
      </div>
    </section>

    <section class="section score-section">
      <div class="container score-layout">
        <div class="score-copy reveal">
          <h2>Don't Just Finish an Interview. Understand Your Performance.</h2>
          <p>Every interview ends with a personalized AI-generated scorecard that turns your answers into actionable insights.</p>
          <ul class="check-list">
            <li><span class="check">✓</span> Understand your overall interview performance</li>
            <li><span class="check">✓</span> Receive feedback on every answer</li>
            <li><span class="check">✓</span> Identify skills missing from your resume</li>
            <li><span class="check">✓</span> Discover what to improve next</li>
          </ul>
          <button type="button" class="btn btn-primary interview-link">Create Your Account <span>→</span></button>
        </div>
        <div class="dashboard-card reveal">
          <span class="demo-label">SAMPLE SCORECARD • DEMO DATA</span>
          <div class="dashboard-head"><h3>Interview Performance</h3><div class="overall"><div class="overall-ring"><span>85</span></div></div></div>
          <div class="metrics"><div class="metric"><span>Communication</span><strong>88/100</strong></div><div class="metric"><span>Technical Knowledge</span><strong>82/100</strong></div><div class="metric"><span>Problem Solving</span><strong>86/100</strong></div></div>
          <div class="answer-feedback"><h4>Answer Feedback</h4><b>Question: Tell me about a challenging project.</b><p>Good explanation of the problem and your approach. Improve your answer by highlighting measurable results and your individual contribution.</p></div>
          <div class="lower-grid"><div class="skills"><h4>Skills to Improve</h4><div class="tags"><span>System Design</span><span>API Development</span><span>Testing</span></div></div><div class="recommendation"><h4>Recommended Next Project</h4><strong>Build a Role-Based Task Management API</strong><p>A practical project to strengthen backend development, authentication, and API design skills.</p></div></div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="comparison">
      <div class="container">
        <div class="section-head reveal"><h2>A Smarter Way to Prepare for Your Next Interview.</h2></div>
        <div class="comparison-grid">
          <article class="comparison traditional reveal"><h3>Traditional Preparation</h3><ul><li>Generic interview questions.</li><li>Limited personalized practice.</li><li>Difficult to identify skill gaps.</li><li>Feedback is often unavailable.</li><li>No clear recommended next project.</li></ul></article>
          <article class="comparison ai reveal"><h3>Hunter Interview</h3><ul><li>Resume-based personalized questions.</li><li>Focused 5-minute interview sessions.</li><li>AI-powered answer-by-answer feedback.</li><li>Resume skill-gap identification.</li><li>One practical project recommendation.</li></ul></article>
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="cta-box reveal">
          <h2>Your Next Interview Could Be Your Best One Yet.</h2>
          <p>Stop guessing what interviewers expect. Start practicing, discover your gaps, and take the next step toward becoming job-ready.</p>
          <button type="button" class="btn btn-primary interview-link">Create Your Account <span>→</span></button>
          <div class="cta-support">Upload your resume. Choose your role. Take your first 5-minute Hunter Interview.</div>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <div class="container footer-main">
      <div class="footer-brand"><a class="brand" href="#home"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg></span><span class="brand-text"><span class="brand-h">H</span>unter Interview</span></a><p>Practice smarter. Interview better. Grow faster.</p></div>
      <nav class="footer-links" aria-label="Footer navigation"><a href="#home">Home</a><a href="#how">How It Works</a><a href="#features">Features</a><button type="button" class="login-link" style="border:0;background:none;padding:0;color:inherit;font:inherit;font-weight:700;cursor:pointer">Log in</button></nav>
    </div>
    <div class="container footer-bottom">© 2026 Hunter Interview. All rights reserved.</div>
  </footer>

  <script>
    const menuButton = document.getElementById('menuButton');
    const navLinks = document.getElementById('navLinks');
    menuButton.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    document.querySelectorAll('a[href^="#"]').forEach(link => {
      link.addEventListener('click', (e) => {
        const targetId = link.getAttribute('href').slice(1);
        const target = document.getElementById(targetId);
        if (target) {
          e.preventDefault();
          navLinks.classList.remove('open');
          menuButton.setAttribute('aria-expanded', 'false');
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    });

    function getAppBaseUrl() {
      try {
        if (window.top && window.top.location && window.top.location.href) {
          return window.top.location.href;
        }
      } catch (err) {}
      if (document.referrer) {
        return document.referrer;
      }
      return 'http://localhost:8501/';
    }

    function navigateTo(view, demo) {
      const url = new URL(getAppBaseUrl());
      url.searchParams.set('view', view);
      if (demo) {
        url.searchParams.set('demo', '1');
      } else {
        url.searchParams.delete('demo');
      }
      window.open(url.toString(), '_blank', 'noopener,noreferrer');
    }

    document.querySelectorAll('.interview-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('signup', false));
    });
    document.querySelectorAll('.login-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('login', false));
    });
    document.querySelectorAll('.demo-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('interview', true));
    });

    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
  </script>
</body>
</html>
"""


def render_landing():
    """Render the marketing landing page in an isolated HTML component."""
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] > .main { padding: 0; }
        [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
        [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none; }
        .block-container { padding: 0 !important; max-width: none !important; }
        iframe { width: 100% !important; height: 100vh !important; border: none !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(LANDING_HTML, height=900, scrolling=True)