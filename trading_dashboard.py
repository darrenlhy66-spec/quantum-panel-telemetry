import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QUANTUM // MT5 & Risk Telemetry Hub",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
    #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
    }
    .stApp { background-color: #050811 !important; }
    .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
    iframe { display: block; border: none; width: 100vw; height: 100vh; }
</style>
""",
    unsafe_allow_html=True,
)

dashboard_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<script src="https://s3.tradingview.com/tv.js"></script>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<style>
    :root {
        --bg-dark: #050811;
        --panel-bg: rgba(11, 17, 32, 0.90);
        --border-glow: rgba(0, 240, 255, 0.24);
        --cyan: #00f0ff;
    }
    * { box-sizing: border-box; }
    body {
        margin: 0;
        background-color: var(--bg-dark);
        background-image:
            radial-gradient(circle at 12% 18%, rgba(0, 240, 255, 0.07) 0%, transparent 45%),
            radial-gradient(circle at 88% 82%, rgba(181, 55, 242, 0.08) 0%, transparent 45%),
            linear-gradient(rgba(0, 240, 255, 0.025) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 240, 255, 0.025) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 28px 28px, 28px 28px;
        color: #e2e8f0;
        font-family: 'Rajdhani', sans-serif;
        min-height: 100vh;
        overflow-x: hidden;
        overflow-y: auto;
    }
    .font-orbitron { font-family: 'Orbitron', sans-serif; }
    .font-mono-tech { font-family: 'JetBrains Mono', monospace; }
    .glass-panel {
        background: var(--panel-bg);
        backdrop-filter: blur(12px);
        border: 1px solid var(--border-glow);
        box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03);
        border-radius: 12px;
        position: relative;
    }
    .glass-panel::before {
        content: '';
        position: absolute;
        top: -1px; left: 20px; right: 20px; height: 1px;
        background: linear-gradient(90deg, transparent, var(--cyan), transparent);
        opacity: 0.6;
    }
    .cyan-glow { text-shadow: 0 0 10px rgba(0, 240, 255, 0.5); }
    .jammed-overlay {
        background: repeating-linear-gradient(
            -45deg,
            rgba(255, 42, 109, 0.16),
            rgba(255, 42, 109, 0.16) 12px,
            rgba(15, 23, 42, 0.90) 12px,
            rgba(15, 23, 42, 0.90) 24px
        );
    }
    .drag-divider {
        height: 11px;
        background: #0f172a;
        border-left: 1px solid #1e293b;
        border-right: 1px solid #1e293b;
        cursor: ns-resize;
        display: flex;
        align-items: center;
        justify-content: center;
        user-select: none;
        touch-action: none;
    }
    .drag-divider:hover, .drag-divider.active-drag { background: rgba(0, 240, 255, 0.35); }
    .drag-divider::after { content: '•••'; font-size: 10px; letter-spacing: 4px; color: #00f0ff; }
    .y-axis-grip {
        position: absolute;
        top: 18px; right: 0; bottom: 14px; width: 42px;
        cursor: ns-resize; z-index: 15; touch-action: none;
    }
    .y-axis-grip:hover { background: rgba(0, 240, 255, 0.08); border-left: 1px dashed rgba(0, 240, 255, 0.4); }
    body.is-dragging iframe { pointer-events: none !important; }
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.3); border-radius: 4px; }
</style>
</head>
<body class="flex flex-col min-h-screen w-full p-3 gap-3">

    <header class="glass-panel px-4 py-2.5 flex flex-col gap-2 shrink-0">
        <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-3">
                <div class="w-8 h-8 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shrink-0">
                    <span class="text-cyan-400 font-orbitron font-bold text-xs">Q//T</span>
                </div>
                <div>
                    <div class="flex flex-wrap items-center gap-2">
                        <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // MT5 &amp; RISK TELEMETRY HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">PANEL 1: FREE-STRETCH PANES + RIGHT-AXIS Y-ZOOM + LIVE GOLD STREAM • MYT <span id="mytClock" class="text-cyan-300">--:--:--</span></p>
                </div>
            </div>

            <div class="flex flex-wrap items-center gap-4">
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">CURRENT EQUITY</div>
                    <div id="topEquity" class="font-mono-tech text-xs md:text-sm font-bold text-cyan-400">$101,044.20</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">DAILY PNL</div>
                    <div id="topDailyPnl" class="font-mono-tech text-xs md:text-sm font-bold text-emerald-400">+$1,044.20</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">COMM / LOT</div>
                    <div class="font-mono-tech text-xs md:text-sm font-bold text-amber-300">$8.88</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">NEXT RISK</div>
                    <div id="topNextRisk" class="font-mono-tech text-xs md:text-sm font-bold text-purple-400">$500.00 (0.49%)</div>
                </div>
            </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 font-mono-tech text-[10px]">
            <div class="flex items-center gap-2 text-slate-400">
                <span class="text-cyan-400 font-bold">DEAL SIMULATOR:</span>
                <span>Test auto-recalculation across Panels 2, 4, 5 &amp; 6</span>
            </div>
            <div class="flex flex-wrap items-center gap-1.5">
                <label class="text-slate-400">Stop:</label>
                <select id="simStopPts" onchange="syncStop(this.value)" class="bg-slate-900 border border-cyan-500/40 rounded px-1.5 py-0.5 text-cyan-300">
                    <option value="1">1.0 pt</option><option value="2">2.0 pts</option><option value="3" selected>3.0 pts</option>
                    <option value="4">4.0 pts</option><option value="5">5.0 pts</option><option value="6">6.0 pts</option>
                    <option value="8">8.0 pts</option><option value="10">10.0 pts</option>
                </select>
                <label class="text-slate-400">Result:</label>
                <select id="simOutcome" class="bg-slate-900 border border-purple-500/40 rounded px-1.5 py-0.5 text-purple-300">
                    <option value="2.0">+2.0R (Win)</option><option value="1.0" selected>+1.0R (Win)</option>
                    <option value="0">0.0R (BE)</option><option value="-1.0">-1.0R (Loss)</option>
                    <option value="breaker">Force -2.0% Breaker (Jam Test)</option>
                </select>
                <button id="simExecBtn" onclick="resolveMt5Trade()" class="px-2.5 py-0.5 rounded bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-bold">RESOLVE DEAL</button>
                <button onclick="resetState()" class="px-2 py-0.5 rounded bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400">RESET SESSION</button>
            </div>
        </div>
    </header>

    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel p-3.5 md:col-span-8 flex flex-col gap-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex items-center gap-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // INDICATOR ANALYSIS CHART</span>
                    <span id="wsStatusBadge" class="text-[9px] font-mono-tech text-emerald-400 font-bold">CONNECTING STREAM...</span>
                </div>
                <div class="flex flex-wrap items-center gap-1 font-mono-tech text-[9px]">
                    <button id="tfBtn1m" onclick="changeTimeframe('1m','1')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">1m</button>
                    <button id="tfBtn5m" onclick="changeTimeframe('5m','5')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">5m</button>
                    <button id="tfBtn15m" onclick="changeTimeframe('15m','15')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">15m</button>
                    <button id="tfBtn30m" onclick="changeTimeframe('30m','30')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">30m</button>
                    <button id="tfBtn1h" onclick="changeTimeframe('1h','60')" class="px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold">1h</button>
                    <button id="tfBtn4h" onclick="changeTimeframe('4h','240')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">4h</button>
                    <button id="tfBtn1d" onclick="changeTimeframe('1d','1D')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">1D</button>
                    <span class="px-1 text-slate-600">|</span>
                    <span class="text-slate-400">BARS:</span>
                    <input id="barZoomSlider" type="range" min="30" max="240" value="95" oninput="setBarZoom(this.value)" class="w-16 accent-cyan-400">
                    <span id="barZoomVal" class="text-cyan-300">95</span>
                    <button onclick="resetAllScales()" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">AUTO</button>
                </div>
            </div>

            <div id="tvPaneBox" style="height: 370px;" class="rounded border border-slate-800 overflow-hidden bg-slate-950">
                <div id="tv_clean_chart" class="w-full h-full"></div>
            </div>

            <div id="splitBar1" onmousedown="startSplitDrag(event,'tvPaneBox','chopPaneBox','splitBar1')" ontouchstart="startSplitDrag(event,'tvPaneBox','chopPaneBox','splitBar1')" class="drag-divider"></div>

            <div id="chopPaneBox" style="height: 105px;" class="relative rounded border border-slate-800 bg-slate-950/90 p-1.5" onwheel="handleWheelZoom(event)">
                <div class="flex items-center justify-between text-[9px] font-mono-tech text-slate-400 px-1">
                    <span>CHOP (12, 0) <strong id="p1ChopVal" class="text-white">--.--</strong> <span id="p1ChopStateTag">(Transition)</span></span>
                    <button onclick="resetYAxis('chop')" class="text-cyan-300"><span id="p1ChopPill">--.--</span> <span id="chopScaleMode">[AUTO]</span></button>
                </div>
                <div class="h-[calc(100%-18px)] relative">
                    <canvas id="chop12Canvas"></canvas>
                    <div class="y-axis-grip" onmousedown="startYAxisDrag(event,'chop')" ontouchstart="startYAxisDrag(event,'chop')"></div>
                </div>
            </div>

            <div id="splitBar2" onmousedown="startSingleDrag(event,'mtsPaneBox','splitBar2')" ontouchstart="startSingleDrag(event,'mtsPaneBox','splitBar2')" class="drag-divider"></div>

            <div id="mtsPaneBox" style="height: 130px;" class="relative rounded border border-slate-800 bg-slate-950/90 p-1.5" onwheel="handleWheelZoom(event)">
                <div class="flex items-center justify-between text-[9px] font-mono-tech text-slate-400 px-1">
                    <span id="mtsStatusLine">MTS-ALL --.-- --.-- --.-- --.-- --.-- --.--</span>
                    <button onclick="resetYAxis('mts')" class="text-cyan-300">DI+ • DI- • ADX <span id="mtsScaleMode">[AUTO]</span></button>
                </div>
                <div class="h-[calc(100%-18px)] relative">
                    <canvas id="mtsAllCanvas"></canvas>
                    <div class="y-axis-grip" onmousedown="startYAxisDrag(event,'mts')" ontouchstart="startYAxisDrag(event,'mts')"></div>
                </div>
            </div>

            <div class="grid grid-cols-2 md:grid-cols-4 gap-2 text-[9px] font-mono-tech bg-slate-950/70 border border-slate-800/80 rounded p-2">
                <div><div id="tblCross" class="text-emerald-300">Bullish Cross: DI+ above DI-</div><div id="tblAdx">ADX --.- | Weak</div><div id="tblDi">DI+ --.- | DI- --.-</div><div id="tblSlope">Slope --.---</div></div>
                <div><div id="tblAtr">ATR 14: --.--</div><div id="tblRatio">Ratio: --.--x</div><div id="tblMult">Mult: --.--</div><div class="text-slate-500">q=5 | ER=10</div></div>
                <div><div id="tblVrVal">VR --.--</div><div id="tblVrState">VR: Mean-Rev</div><div id="tblEr">ER --.-- (--%)</div><div class="text-slate-500">&lt;0.35 MR | &gt;0.65 TR</div></div>
                <div><div id="tblHurstVal">H --.--</div><div id="tblHurstState">Hurst: Mean-Rev</div><div id="tblChopVal">CHOP --.--</div><div id="tblChopState">CHOP: Transition</div></div>
            </div>
        </section>

        <section class="glass-panel p-3.5 md:col-span-4 flex flex-col justify-between gap-2">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 2 // ACCOUNT MATH</span>
                <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
            </div>
            <table class="w-full text-[10px] font-mono-tech border-collapse">
                <thead><tr class="text-slate-500 border-b border-slate-800"><th class="text-left py-1">VARIABLE</th><th class="text-right py-1">VALUE</th><th class="text-right py-1">RULE</th></tr></thead>
                <tbody class="divide-y divide-slate-800/60">
                    <tr><td>BASELINE</td><td id="p2Base" class="text-right">$100,000.00</td><td class="text-right text-slate-500">Rule 1.1</td></tr>
                    <tr><td>CURRENT EQUITY</td><td id="p2CurEq" class="text-right text-cyan-300">$101,044.20</td><td class="text-right text-slate-500">Live Bal</td></tr>
                    <tr><td>PEAK EQUITY</td><td id="p2PeakEq" class="text-right">$101,044.20</td><td class="text-right text-slate-500">HWM</td></tr>
                    <tr><td>BANKED PROFIT</td><td id="p2Banked" class="text-right text-emerald-400">$1,044.20</td><td class="text-right text-slate-500">Gains</td></tr>
                    <tr><td>50% FLOOR</td><td id="p2Floor" class="text-right">$522.10</td><td class="text-right text-slate-500">Rule 3.1</td></tr>
                    <tr><td>ALLOWANCE</td><td id="p2Allowance" class="text-right">$522.10</td><td class="text-right text-slate-500">Buffer</td></tr>
                    <tr><td>BRACKET CAP</td><td id="p2BracketCap" class="text-right">$500.00</td><td class="text-right text-slate-500">Rule 3.4</td></tr>
                    <tr><td>LOW TRIGGER</td><td id="p2LowTrigger" class="text-right">$130.53</td><td class="text-right text-slate-500">Rule 3.2</td></tr>
                </tbody>
            </table>
            <div class="text-[10px] font-mono-tech bg-slate-950/70 border border-slate-800 rounded p-2 flex justify-between">
                <span>TIER: $100k - $105k</span>
                <span class="text-cyan-300">NEXT: $105k ($525)</span>
            </div>
        </section>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel p-3.5 md:col-span-5 relative overflow-hidden flex flex-col gap-2">
            <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-xs font-bold text-rose-300">SYSTEM JAMMED // CIRCUIT BREAKER ACTIVE</div>
                <p id="jamReasonText" class="text-[10px] font-mono-tech text-rose-200 mt-1"></p>
                <button onclick="resetState()" class="mt-3 px-3 py-1 rounded bg-rose-600/30 border border-rose-400 text-white text-[10px] font-mono-tech">SIMULATE NEXT SESSION RESET</button>
            </div>
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 3 // MT5 EXECUTION</span>
                <span class="text-[9px] font-mono-tech text-emerald-400">LINKED TO PANELS 2, 4, 5, 6</span>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-center">
                <button id="btnMt5Sell" onclick="resolveMt5Trade()" class="rounded border border-rose-500/50 bg-rose-500/15 py-2"><span class="block text-[9px] text-rose-300">SELL (BID)</span><span id="mt5Bid" class="text-sm font-bold text-white">3591.34</span></button>
                <div class="rounded border border-cyan-500/40 bg-slate-950/80 py-2"><span class="block text-[9px] text-cyan-300">AUTO LOTS</span><span id="mt5AutoLots" class="text-sm font-bold text-cyan-300">0.42</span></div>
                <button id="btnMt5Buy" onclick="resolveMt5Trade()" class="rounded border border-emerald-500/50 bg-emerald-500/15 py-2"><span class="block text-[9px] text-emerald-300">BUY (ASK)</span><span id="mt5Ask" class="text-sm font-bold text-white">3591.64</span></button>
            </div>
            <div class="h-32 rounded border border-slate-800 bg-slate-950/80 p-1.5"><canvas id="mt5ExecChart"></canvas></div>
            <div class="flex justify-between text-[9px] font-mono-tech text-slate-400">
                <span>SYMBOL: XAUUSD.M1 • $8.88/lot</span>
                <span>GATE: <strong id="mt5GateStatus" class="text-emerald-400">ARMED (OPEN)</strong></span>
            </div>
        </section>

        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col gap-2 font-mono-tech text-[10px]">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 4 // RISK TELEMETRY</span>
                <span>BAL: <strong id="p4Bal" class="text-cyan-300">$101,044.20</strong></span>
            </div>
            <div class="grid grid-cols-3 gap-2">
                <div class="rounded border border-amber-500/30 bg-slate-950/70 p-2"><div class="text-amber-300 mb-1">0.25% RISK</div><div id="list025" class="space-y-0.5 text-[9px]"></div></div>
                <div class="rounded border border-cyan-500/30 bg-slate-950/70 p-2"><div class="text-cyan-300 mb-1">0.50% RISK</div><div id="list050" class="space-y-0.5 text-[9px]"></div></div>
                <div class="rounded border border-purple-500/30 bg-slate-950/70 p-2"><div class="text-purple-300 mb-1">1.00% RISK</div><div id="list100" class="space-y-0.5 text-[9px]"></div></div>
            </div>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-2 bg-slate-950/70 border border-slate-800 rounded p-2">
                <div>DD Limit: <strong id="p4DdLimit">$2,000.00</strong></div>
                <div>1% Target: <strong id="p4Target1">$1,000.00</strong></div>
                <div>Risk ($): <strong id="p4RiskDollar">$500.00</strong></div>
                <div>Next %: <strong id="p4NextRiskPct">0.49%</strong></div>
                <div>Daily PnL: <strong id="p4DailyPnl" class="text-emerald-400">$1,044.20</strong></div>
                <div>Streak: <strong id="p4Streak">1W / 0L</strong></div>
                <div>Trades: <strong id="p4TradeCounter">1 / 3 USED</strong></div>
                <div id="p4SysHeadline" class="text-emerald-300 font-bold">PROFIT LOCK</div>
            </div>
            <div id="p4SysSub" class="text-[9px] text-slate-400">+1% Target Reached! Defense Telemetry active.</div>
        </section>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col gap-2">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 5 // AUTOLOGGED PNL LEDGER</span>
                <span id="p5CountBadge" class="text-[10px] font-mono-tech text-cyan-300">1 / 3 TRADES</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-[9px] font-mono-tech border-collapse">
                    <thead><tr class="text-slate-500 border-b border-slate-800"><th class="text-left py-1">#</th><th class="text-left">Date</th><th class="text-right">Gross</th><th class="text-right">Fees</th><th class="text-right">Net</th><th class="text-right">Balance</th><th class="text-right">Peak</th><th class="text-right">Daily</th><th class="text-right">Risk</th><th class="text-left pl-2">Alert</th></tr></thead>
                    <tbody id="pnlLedgerBody" class="divide-y divide-slate-800/60"></tbody>
                </table>
            </div>
        </section>

        <section class="glass-panel p-3.5 md:col-span-5 relative overflow-hidden flex flex-col gap-2 font-mono-tech text-[10px]">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex items-center justify-center text-xs font-orbitron font-bold text-rose-200">DEFENSE MATRIX LOCKED</div>
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 6 // PROFIT DEFENSE</span>
                <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-slate-700 rounded px-1.5 py-0.5 text-cyan-300">
                    <option value="1">1 pt</option><option value="2">2 pt</option><option value="3" selected>3 pt</option>
                    <option value="4">4 pt</option><option value="5">5 pt</option><option value="6">6 pt</option>
                    <option value="7">7 pt</option><option value="8">8 pt</option><option value="9">9 pt</option><option value="10">10 pt</option>
                </select>
            </div>
            <div class="flex justify-between text-[9px] text-slate-400">
                <span id="defHeader">3 POINT STOP // BULLETS LEFT: 3</span>
                <span>DIST: <strong id="defDistLabel">3 pts</strong></span>
            </div>
            <div class="grid grid-cols-3 gap-2 text-center">
                <div class="rounded border border-slate-800 bg-slate-950/70 p-1.5"><div class="text-[8px] text-slate-400">B1 (25%)</div><div id="b1Dollar" class="text-cyan-300">$130.53</div><div id="b1Lots" class="text-[8px]">0.42 lots</div></div>
                <div class="rounded border border-slate-800 bg-slate-950/70 p-1.5"><div class="text-[8px] text-slate-400">B2 (25%)</div><div id="b2Dollar" class="text-cyan-300">$130.53</div><div id="b2Lots" class="text-[8px]">0.42 lots</div></div>
                <div class="rounded border border-slate-800 bg-slate-950/70 p-1.5"><div class="text-[8px] text-slate-400">B3 (50%)</div><div id="b3Dollar" class="text-purple-300">$261.05</div><div id="b3Lots" class="text-[8px]">0.84 lots</div></div>
            </div>
            <div class="grid grid-cols-3 gap-2 text-[9px] bg-slate-950/70 border border-slate-800 rounded p-1.5">
                <div>Gross: <strong id="defGrossGain">$1,044.20</strong></div>
                <div>Floor: <strong id="defRetFloor">$522.10</strong></div>
                <div>Buffer: <strong id="defAvailBuf">$522.10</strong></div>
            </div>
            <div id="miniStopGrid" class="grid grid-cols-5 gap-1 text-[8px]"></div>
        </section>
    </div>

<script>
function renderTradingView(tvInterval) {
    const el = document.getElementById('tv_clean_chart');
    el.innerHTML = '';
    if (typeof TradingView === 'undefined') return;
    new TradingView.widget({
        autosize: true,
        symbol: "PEPPERSTONE:XAUUSD",
        interval: tvInterval,
        timezone: "Asia/Kuala_Lumpur",
        theme: "dark",
        style: "1",
        locale: "en",
        backgroundColor: "#0d1117",
        gridColor: "rgba(255, 255, 255, 0.04)",
        hide_top_toolbar: true,
        hide_side_toolbar: false,
        hide_legend: false,
        allow_symbol_change: false,
        save_image: true,
        withdateranges: true,
        container_id: "tv_clean_chart"
    });
}
renderTradingView("60");
setInterval(() => {
    document.getElementById('mytClock').textContent =
        new Date().toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur' });
}, 1000);

function startSplitDrag(e, topId, botId, barId) {
    e.preventDefault();
    document.body.classList.add('is-dragging');
    const barEl = document.getElementById(barId);
    barEl.classList.add('active-drag');
    const topEl = document.getElementById(topId);
    const botEl = document.getElementById(botId);
    const startY = e.touches ? e.touches[0].clientY : e.clientY;
    const startTopH = topEl.offsetHeight;
    const total = startTopH + botEl.offsetHeight;
    function onMove(ev) {
        const curY = ev.touches ? ev.touches[0].clientY : ev.clientY;
        const newTop = Math.max(45, Math.min(total - 45, startTopH + (curY - startY)));
        topEl.style.height = newTop + 'px';
        botEl.style.height = (total - newTop) + 'px';
        chopChart.resize(); mtsChart.resize();
    }
    function onEnd() {
        document.body.classList.remove('is-dragging');
        barEl.classList.remove('active-drag');
        window.removeEventListener('mousemove', onMove); window.removeEventListener('mouseup', onEnd);
        window.removeEventListener('touchmove', onMove); window.removeEventListener('touchend', onEnd);
    }
    window.addEventListener('mousemove', onMove); window.addEventListener('mouseup', onEnd);
    window.addEventListener('touchmove', onMove, { passive: false }); window.addEventListener('touchend', onEnd);
}

function startSingleDrag(e, boxId, barId) {
    e.preventDefault();
    document.body.classList.add('is-dragging');
    const barEl = document.getElementById(barId);
    barEl.classList.add('active-drag');
    const boxEl = document.getElementById(boxId);
    const startY = e.touches ? e.touches[0].clientY : e.clientY;
    const startH = boxEl.offsetHeight;
    function onMove(ev) {
        const curY = ev.touches ? ev.touches[0].clientY : ev.clientY;
        boxEl.style.height = Math.max(55, Math.min(480, startH + (curY - startY))) + 'px';
        mtsChart.resize();
    }
    function onEnd() {
        document.body.classList.remove('is-dragging');
        barEl.classList.remove('active-drag');
        window.removeEventListener('mousemove', onMove); window.removeEventListener('mouseup', onEnd);
        window.removeEventListener('touchmove', onMove); window.removeEventListener('touchend', onEnd);
    }
    window.addEventListener('mousemove', onMove); window.addEventListener('mouseup', onEnd);
    window.addEventListener('touchmove', onMove, { passive: false }); window.addEventListener('touchend', onEnd);
}

let barWindowCount = 95, chopYRange = null, mtsYRange = null;
function setBarZoom(val) {
    barWindowCount = parseInt(val, 10);
    document.getElementById('barZoomVal').textContent = barWindowCount;
    if (liveBars.length >= 60) runPineMathOnBars(liveBars);
}
function handleWheelZoom(e) {
    e.preventDefault();
    const next = Math.max(30, Math.min(240, barWindowCount + (e.deltaY > 0 ? 12 : -12)));
    document.getElementById('barZoomSlider').value = next;
    setBarZoom(next);
}
function startYAxisDrag(e, which) {
    e.preventDefault();
    document.body.classList.add('is-dragging');
    const chart = which === 'chop' ? chopChart : mtsChart;
    const mid = (chart.scales.y.min + chart.scales.y.max) / 2.0;
    const halfSpan = Math.max(1.0, (chart.scales.y.max - chart.scales.y.min) / 2.0);
    const startY = e.touches ? e.touches[0].clientY : e.clientY;
    function onMove(ev) {
        const curY = ev.touches ? ev.touches[0].clientY : ev.clientY;
        const newHalf = halfSpan * Math.max(0.15, Math.min(5.0, Math.exp((curY - startY) * 0.012)));
        const rangeObj = { min: mid - newHalf, max: mid + newHalf };
        if (which === 'chop') { chopYRange = rangeObj; document.getElementById('chopScaleMode').textContent = '[MANUAL]'; }
        else { mtsYRange = rangeObj; document.getElementById('mtsScaleMode').textContent = '[MANUAL]'; }
        applyCustomScales();
    }
    function onEnd() {
        document.body.classList.remove('is-dragging');
        window.removeEventListener('mousemove', onMove); window.removeEventListener('mouseup', onEnd);
        window.removeEventListener('touchmove', onMove); window.removeEventListener('touchend', onEnd);
    }
    window.addEventListener('mousemove', onMove); window.addEventListener('mouseup', onEnd);
    window.addEventListener('touchmove', onMove, { passive: false }); window.addEventListener('touchend', onEnd);
}
function resetYAxis(which) {
    if (which === 'chop') { chopYRange = null; document.getElementById('chopScaleMode').textContent = '[AUTO]'; }
    else { mtsYRange = null; document.getElementById('mtsScaleMode').textContent = '[AUTO]'; }
    applyCustomScales();
}
function applyCustomScales() {
    if (chopYRange) { chopChart.options.scales.y.min = chopYRange.min; chopChart.options.scales.y.max = chopYRange.max; }
    else { delete chopChart.options.scales.y.min; delete chopChart.options.scales.y.max; }
    chopChart.update('none');
    if (mtsYRange) { mtsChart.options.scales.y.min = mtsYRange.min; mtsChart.options.scales.y.max = mtsYRange.max; }
    else { delete mtsChart.options.scales.y.min; delete mtsChart.options.scales.y.max; }
    mtsChart.update('none');
}
function resetAllScales() {
    document.getElementById('tvPaneBox').style.height = '370px';
    document.getElementById('chopPaneBox').style.height = '105px';
    document.getElementById('mtsPaneBox').style.height = '130px';
    resetYAxis('chop'); resetYAxis('mts');
    document.getElementById('barZoomSlider').value = 95;
    setBarZoom(95);
    chopChart.resize(); mtsChart.resize();
}

let liveBars = [], goldSocket = null, currentTf = '1h';
const chopChart = new Chart(document.getElementById('chop12Canvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            { data: [], borderColor: '#ffffff', borderWidth: 1.4, tension: 0.12, pointRadius: 0 },
            { data: [], borderColor: '#64748b', borderWidth: 1, borderDash: [4, 4], pointRadius: 0 },
            { data: [], borderColor: '#64748b', borderWidth: 1, borderDash: [4, 4], fill: '-1', backgroundColor: 'rgba(33, 150, 243, 0.14)', pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } },
        scales: {
            x: { display: false },
            y: { position: 'right', grace: '12%', grid: { color: '#131722' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 7.5 }, maxTicksLimit: 4 } }
        }
    }
});
const mtsChart = new Chart(document.getElementById('mtsAllCanvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            { data: [], borderColor: '#2962ff', borderWidth: 1.4, tension: 0.22, pointRadius: 0 },
            { data: [], borderColor: '#ff9800', borderWidth: 1.4, tension: 0.22, pointRadius: 0 },
            { data: [], borderColor: '#f23645', borderWidth: 1.6, tension: 0.22, pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: '#131722' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, maxRotation: 0, autoSkip: true, maxTicksLimit: 9 } },
            y: { position: 'right', grace: '15%', grid: { color: '#131722' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 7.5 }, maxTicksLimit: 4 } }
        }
    }
});

function rmaJS(arr, len) {
    const out = [arr[0]], a = 1.0 / len;
    for (let i = 1; i < arr.length; i++) out.push(a * arr[i] + (1 - a) * out[i - 1]);
    return out;
}
function smaJS(arr, len) {
    const out = [];
    for (let i = 0; i < arr.length; i++) {
        let s = 0, c = 0;
        for (let j = Math.max(0, i - len + 1); j <= i; j++) { s += arr[j]; c++; }
        out.push(s / c);
    }
    return out;
}
function sampleVar(vals) {
    if (!vals.length) return 0;
    const m = vals.reduce((a, b) => a + b, 0) / vals.length;
    return vals.reduce((acc, v) => acc + Math.pow(v - m, 2), 0) / Math.max(1, vals.length - 1);
}
function runPineMathOnBars(bars) {
    if (!bars || bars.length < 60) return;
    const n = bars.length;
    const high = bars.map(b => b.h), low = bars.map(b => b.l), close = bars.map(b => b.c), times = bars.map(b => b.t);
    const tr = [high[0] - low[0]], plusDM = [], minusDM = [];
    for (let i = 1; i < n; i++) {
        tr.push(Math.max(high[i] - low[i], Math.abs(high[i] - close[i - 1]), Math.abs(low[i] - close[i - 1])));
        const up = high[i] - high[i - 1], dn = low[i - 1] - low[i];
        plusDM.push((up > dn && up > 0) ? up : 0);
        minusDM.push((dn > up && dn > 0) ? dn : 0);
    }
    const trur = rmaJS(tr, 14), rmaP = rmaJS(plusDM, 14), rmaM = rmaJS(minusDM, 14);
    const diPlus = smaJS(rmaP.map((p, i) => trur[i] ? (100 * p / trur[i]) : 0), 5);
    const diMinus = smaJS(rmaM.map((m, i) => trur[i] ? (100 * m / trur[i]) : 0), 5);
    const dx = diPlus.map((p, i) => (p + diMinus[i]) ? (100 * Math.abs(p - diMinus[i]) / (p + diMinus[i])) : 0);
    const adx = rmaJS(dx, 14);
    const rawAtr = rmaJS(tr, 14), atrAvg = smaJS(rawAtr, 50);
    const ratioMult = atrAvg.at(-1) ? rawAtr.at(-1) / atrAvg.at(-1) : 1.0;
    const multAtr = ratioMult * rawAtr.at(-1);
    const logR1 = [], logRq = [];
    for (let i = 1; i < n; i++) logR1.push(Math.log(close[i] / close[i - 1]));
    for (let i = 5; i < n; i++) logRq.push(Math.log(close[i] / close[i - 5]));
    const var1 = sampleVar(logR1.slice(-50)), varq = sampleVar(logRq.slice(-50));
    const vr = var1 > 0 ? (varq / (var1 * 5.0)) : 1.0;
    const priceChg = Math.abs(close.at(-1) - close.at(-11));
    let volSum = 0;
    for (let i = n - 10; i < n; i++) volSum += Math.abs(close[i] - close[i - 1]);
    const er = volSum > 0 ? (priceChg / volSum) : 0;
    const diffS = [], diffL = [];
    for (let i = 2; i < n; i++) diffS.push(close[i] - close[i - 2]);
    for (let i = 10; i < n; i++) diffL.push(close[i] - close[i - 10]);
    const stdS = Math.sqrt(sampleVar(diffS.slice(-50))), stdL = Math.sqrt(sampleVar(diffL.slice(-50)));
    const hurst = (stdS > 0 && stdL > 0) ? Math.max(0, Math.min(1, Math.log(stdL / stdS) / Math.log(5.0))) : 0.5;
    function calcChop(len) {
        const out = new Array(n).fill(50);
        for (let i = len; i < n; i++) {
            let hi = -Infinity, lo = Infinity, trSum = 0;
            for (let j = i - len + 1; j <= i; j++) {
                if (high[j] > hi) hi = high[j];
                if (low[j] < lo) lo = low[j];
                trSum += tr[j];
            }
            if (hi - lo > 0 && trSum > 0) out[i] = 100 * Math.log10(trSum / (hi - lo)) / Math.log10(len);
        }
        return out;
    }
    const chop12 = calcChop(12), chop14 = calcChop(14);
    const tail = Math.min(barWindowCount, n);
    chopChart.data.labels = times.slice(-tail);
    chopChart.data.datasets[0].data = chop12.slice(-tail).map(v => +v.toFixed(2));
    chopChart.data.datasets[1].data = new Array(tail).fill(61.8);
    chopChart.data.datasets[2].data = new Array(tail).fill(38.2);
    chopChart.update('none');
    mtsChart.data.labels = times.slice(-tail);
    mtsChart.data.datasets[0].data = diPlus.slice(-tail).map(v => +v.toFixed(2));
    mtsChart.data.datasets[1].data = diMinus.slice(-tail).map(v => +v.toFixed(2));
    mtsChart.data.datasets[2].data = adx.slice(-tail).map(v => +v.toFixed(2));
    mtsChart.update('none');

    const adxNow = adx.at(-1), adxSlope = adx.at(-1) - adx.at(-2), diPNow = diPlus.at(-1), diMNow = diMinus.at(-1), c12Now = chop12.at(-1), c14Now = chop14.at(-1);
    document.getElementById('p1ChopVal').textContent = c12Now.toFixed(2);
    document.getElementById('p1ChopPill').textContent = c12Now.toFixed(2);
    document.getElementById('p1ChopStateTag').textContent = c12Now >= 61.8 ? '(Choppy)' : (c12Now <= 38.2 ? '(Trending)' : '(Transition)');
    document.getElementById('mtsStatusLine').textContent = `MTS-ALL ${adxNow.toFixed(2)} ${adxSlope.toFixed(2)} ${diPNow.toFixed(2)} ${diMNow.toFixed(2)} ${rawAtr.at(-1).toFixed(2)} ${ratioMult.toFixed(2)} ${multAtr.toFixed(2)} ${er.toFixed(2)} ${c14Now.toFixed(2)}`;
    document.getElementById('tblCross').textContent = diPNow >= diMNow ? 'Bullish Cross: DI+ above DI-' : 'Bearish Cross: DI- above DI+';
    document.getElementById('tblAdx').textContent = `ADX ${adxNow.toFixed(1)} | ${adxSlope > 0 ? 'Rising' : 'Falling'} | ${adxNow > 25 ? 'Strong' : 'Weak'}`;
    document.getElementById('tblDi').textContent = `DI+ ${diPNow.toFixed(1)} | DI- ${diMNow.toFixed(1)}`;
    document.getElementById('tblSlope').textContent = `Slope ${adxSlope.toFixed(3)} ${adxSlope >= 0 ? '↑' : '↓'}`;
    document.getElementById('tblAtr').textContent = `ATR 14: ${rawAtr.at(-1).toFixed(2)}`;
    document.getElementById('tblRatio').textContent = `Ratio: ${ratioMult.toFixed(2)}x`;
    document.getElementById('tblMult').textContent = `Mult: ${multAtr.toFixed(2)}`;
    document.getElementById('tblVrVal').textContent = `VR ${vr.toFixed(2)}`;
    document.getElementById('tblVrState').textContent = vr > 1.15 ? 'VR: Trending' : (vr < 0.85 ? 'VR: Mean-Rev' : 'VR: Random');
    document.getElementById('tblEr').textContent = `ER ${er.toFixed(2)} (${(er * 100).toFixed(1)}%)`;
    document.getElementById('tblHurstVal').textContent = `H ${hurst.toFixed(2)}`;
    document.getElementById('tblHurstState').textContent = hurst > 0.65 ? 'Hurst: Trending' : (hurst < 0.35 ? 'Hurst: Strong MR' : 'Hurst: Mean-Rev');
    document.getElementById('tblChopVal').textContent = `CHOP ${c14Now.toFixed(2)}`;
    document.getElementById('tblChopState').textContent = c14Now >= 61.8 ? 'CHOP: Choppy' : (c14Now <= 38.2 ? 'CHOP: Trending' : 'CHOP: Transition');
}

async function connectLiveGoldStream(tf) {
    currentTf = tf;
    if (goldSocket) { try { goldSocket.close(); } catch (e) {} goldSocket = null; }
    const badge = document.getElementById('wsStatusBadge');
    badge.textContent = `LOADING ${tf.toUpperCase()}...`;
    badge.className = 'text-[9px] font-mono-tech text-amber-300 font-bold';
    try {
        const res = await fetch(`https://api.binance.com/api/v3/klines?symbol=PAXGUSDT&interval=${tf}&limit=500`);
        const klines = await res.json();
        liveBars = klines.map(k => ({
            openTime: k[0],
            t: new Date(k[0]).toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }),
            h: parseFloat(k[2]), l: parseFloat(k[3]), c: parseFloat(k[4])
        }));
        runPineMathOnBars(liveBars);
        goldSocket = new WebSocket(`wss://stream.binance.com:9443/ws/paxgusdt@kline_${tf}`);
        goldSocket.onopen = () => { badge.textContent = `LIVE WS (${tf.toUpperCase()})`; badge.className = 'text-[9px] font-mono-tech text-emerald-400 font-bold'; };
        goldSocket.onmessage = (event) => {
            const msg = JSON.parse(event.data);
            if (!msg.k || liveBars.length < 60) return;
            const k = msg.k;
            const barObj = {
                openTime: k.t,
                t: new Date(k.t).toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }),
                h: parseFloat(k.h), l: parseFloat(k.l), c: parseFloat(k.c)
            };
            if (liveBars.at(-1).openTime === k.t) liveBars[liveBars.length - 1] = barObj;
            else { liveBars.push(barObj); if (liveBars.length > 500) liveBars.shift(); }
            runPineMathOnBars(liveBars);
            document.getElementById('mt5Bid').textContent = barObj.c.toFixed(2);
            document.getElementById('mt5Ask').textContent = (barObj.c + 0.30).toFixed(2);
        };
    } catch (err) {
        badge.textContent = 'STREAM RETRYING...';
        setTimeout(() => connectLiveGoldStream(currentTf), 3000);
    }
}
function changeTimeframe(streamTf, tvTf) {
    ['1m', '5m', '15m', '30m', '1h', '4h', '1d'].forEach(id => {
        const btn = document.getElementById('tfBtn' + id);
        if (!btn) return;
        btn.className = id === streamTf
            ? 'px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold'
            : 'px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300';
    });
    renderTradingView(tvTf);
    connectLiveGoldStream(streamTf);
}
connectLiveGoldStream('1h');

new Chart(document.getElementById('mt5ExecChart').getContext('2d'), {
    type: 'line',
    data: {
        labels: ['07:36','07:37','07:38','07:39','07:40','07:41','07:42'],
        datasets: [{ label: 'XAUUSD M1', data: [3596.40, 3595.10, 3594.20, 3593.55, 3592.80, 3591.90, 3591.34], borderColor: '#00f0ff', backgroundColor: 'rgba(0, 240, 255, 0.12)', borderWidth: 2, tension: 0.3, fill: true, pointRadius: 2 }]
    },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } } }
});

const COMM_PER_LOT = 8.88, PIP_VALUE = 100.0;
const INITIAL_STATE = {
    baseline: 100000.00, milestoneBase: 100000.00, balance: 101044.20, peakEquity: 101044.20,
    dailyPnl: 1044.20, riskModePct: 0.50, winStreak: 1, lossStreak: 0, dailyTrades: 1,
    bulletsLeft: 3, profitLocked: true, halted: false, jamReason: '', stopPts: 3,
    ledger: [{ id: 1, date: '2026-12-28', gross: 1062.85, fees: -18.65, net: 1044.20, bal: 101044.20, peak: 101044.20, daily: 1044.20, riskDollar: 500.00, alert: 'PROFIT LOCK: Target Hit.' }]
};
let state = JSON.parse(JSON.stringify(INITIAL_STATE));

function fmt(n) { return (n < 0 ? '-' : '') + '$' + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
function calcLots(riskDollar, distPts) { return riskDollar <= 0 ? 0 : Math.floor((riskDollar / ((distPts * PIP_VALUE) + COMM_PER_LOT)) * 100) / 100; }
function syncStop(val) { state.stopPts = parseInt(val, 10); document.getElementById('simStopPts').value = val; document.getElementById('defStopSelect').value = val; recalculateAll(); }

function recalculateAll() {
    const activeTierBase = Math.floor(state.balance / 5000) * 5000;
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
    const nextRiskDollar = state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50;
    const nextRiskPctActual = (nextRiskDollar / state.balance) * 100;
    const floor50 = state.profitLocked && state.dailyPnl > 0 ? state.dailyPnl * 0.50 : 0;
    const profitAllowance = state.profitLocked && state.dailyPnl > 0 ? state.dailyPnl - floor50 : 0;

    document.getElementById('topEquity').textContent = fmt(state.balance);
    document.getElementById('topDailyPnl').textContent = (state.dailyPnl >= 0 ? '+' : '') + fmt(state.dailyPnl);
    document.getElementById('topDailyPnl').className = 'font-mono-tech text-xs md:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = `${fmt(nextRiskDollar)} (${nextRiskPctActual.toFixed(2)}%)`;

    document.getElementById('p2Base').textContent = fmt(state.baseline);
    document.getElementById('p2CurEq').textContent = fmt(state.balance);
    document.getElementById('p2PeakEq').textContent = fmt(state.peakEquity);
    document.getElementById('p2Banked').textContent = fmt(state.balance - state.baseline);
    document.getElementById('p2Floor').textContent = fmt(floor50);
    document.getElementById('p2Allowance').textContent = fmt(profitAllowance);
    document.getElementById('p2BracketCap').textContent = fmt(bracketCap50);
    document.getElementById('p2LowTrigger').textContent = fmt(profitAllowance * 0.25);

    const distances = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    const r025 = state.balance * 0.0025, r050 = state.balance * 0.0050, r100 = state.balance * 0.0100;
    document.getElementById('p4Bal').textContent = fmt(state.balance);
    document.getElementById('list025').innerHTML = distances.map(d => `<div class="flex justify-between ${d === state.stopPts ? 'text-amber-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r025, d).toFixed(2)}</span></div>`).join('');
    document.getElementById('list050').innerHTML = distances.map(d => `<div class="flex justify-between ${d === state.stopPts ? 'text-cyan-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r050, d).toFixed(2)}</span></div>`).join('');
    document.getElementById('list100').innerHTML = distances.map(d => `<div class="flex justify-between ${d === state.stopPts ? 'text-purple-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r100, d).toFixed(2)}</span></div>`).join('');

    const maxTradesAllowed = state.riskModePct === 0.25 ? 6 : 3;
    document.getElementById('p4DdLimit').textContent = fmt(state.milestoneBase * 0.02);
    document.getElementById('p4Target1').textContent = fmt(state.milestoneBase * 0.01);
    document.getElementById('p4RiskDollar').textContent = fmt(nextRiskDollar);
    document.getElementById('p4NextRiskPct').textContent = `${nextRiskPctActual.toFixed(2)}%`;
    document.getElementById('p4DailyPnl').textContent = fmt(state.dailyPnl);
    document.getElementById('p4Streak').textContent = `${state.winStreak}W / ${state.lossStreak}L`;
    document.getElementById('p4TradeCounter').textContent = `${state.dailyTrades} / ${maxTradesAllowed} USED`;
    document.getElementById('p5CountBadge').textContent = `${state.dailyTrades} / ${maxTradesAllowed} TRADES`;

    const b1Cash = profitAllowance * 0.25, b2Cash = profitAllowance * 0.25, b3Cash = profitAllowance * 0.50;
    const b1Lot = calcLots(b1Cash, state.stopPts), b2Lot = calcLots(b2Cash, state.stopPts), b3Lot = calcLots(b3Cash, state.stopPts);
    document.getElementById('defHeader').textContent = `${state.stopPts} POINT STOP // BULLETS LEFT: ${state.bulletsLeft}`;
    document.getElementById('defDistLabel').textContent = `${state.stopPts} pts`;
    document.getElementById('b1Dollar').textContent = fmt(b1Cash); document.getElementById('b1Lots').textContent = `${b1Lot.toFixed(2)} lots`;
    document.getElementById('b2Dollar').textContent = fmt(b2Cash); document.getElementById('b2Lots').textContent = `${b2Lot.toFixed(2)} lots`;
    document.getElementById('b3Dollar').textContent = fmt(b3Cash); document.getElementById('b3Lots').textContent = `${b3Lot.toFixed(2)} lots`;
    document.getElementById('defGrossGain').textContent = fmt(state.dailyPnl);
    document.getElementById('defRetFloor').textContent = fmt(floor50);
    document.getElementById('defAvailBuf').textContent = fmt(profitAllowance);
    document.getElementById('mt5AutoLots').textContent = (state.profitLocked ? b1Lot : calcLots(nextRiskDollar, state.stopPts)).toFixed(2);
    document.getElementById('miniStopGrid').innerHTML = distances.map(d => {
        const active = d === state.stopPts ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold' : 'border-slate-800 bg-slate-950/70 text-slate-400';
        return `<button onclick="syncStop(${d})" class="border rounded py-1 text-center ${active}"><span class="block">${d}pt</span><span class="text-[7.5px] text-purple-300">${calcLots(b1Cash, d).toFixed(2)}</span></button>`;
    }).join('');
    document.getElementById('pnlLedgerBody').innerHTML = state.ledger.slice(0, 10).map(row => `
        <tr>
            <td>#${row.id}</td><td>${row.date}</td><td class="text-right">${fmt(row.gross)}</td><td class="text-right">${fmt(row.fees)}</td>
            <td class="text-right ${row.net >= 0 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold'}">${fmt(row.net)}</td>
            <td class="text-right">${fmt(row.bal)}</td><td class="text-right">${fmt(row.peak)}</td>
            <td class="text-right ${row.daily >= 0 ? 'text-emerald-300' : 'text-rose-300'}">${fmt(row.daily)}</td>
            <td class="text-right">${fmt(row.riskDollar)}</td><td class="pl-2">${row.alert}</td>
        </tr>`).join('');

    const jammed = state.halted;
    document.getElementById('mt5JamOverlay').classList.toggle('hidden', !jammed);
    document.getElementById('defenseJamOverlay').classList.toggle('hidden', !jammed);
    document.getElementById('btnMt5Buy').disabled = jammed;
    document.getElementById('btnMt5Sell').disabled = jammed;
    document.getElementById('simExecBtn').disabled = jammed;
    document.getElementById('simExecBtn').classList.toggle('opacity-40', jammed);
    if (jammed) {
        document.getElementById('jamReasonText').textContent = state.jamReason;
        document.getElementById('globalModeBadge').textContent = 'SYSTEM JAMMED // HALTED';
        document.getElementById('p2PassBadge').textContent = 'HALTED';
        document.getElementById('mt5GateStatus').textContent = 'JAMMED (LOCKED)';
        document.getElementById('p4SysHeadline').textContent = 'CIRCUIT BREAKER TRIGGERED';
        document.getElementById('p4SysSub').textContent = state.jamReason;
    } else {
        document.getElementById('p2PassBadge').textContent = 'PASS';
        document.getElementById('mt5GateStatus').textContent = 'ARMED (OPEN)';
        document.getElementById('globalModeBadge').textContent = state.profitLocked ? 'PROFIT LOCK: TARGET HIT' : `STANDARD (${state.riskModePct.toFixed(2)}% RISK)`;
        document.getElementById('p4SysHeadline').textContent = state.profitLocked ? 'PROFIT LOCK: Target Hit' : 'STANDARD OPERATIONS';
        document.getElementById('p4SysSub').textContent = state.profitLocked ? '+1% Target Reached! Defense Telemetry active.' : `Sizing at ${state.riskModePct.toFixed(2)}% bracket cap.`;
    }
}

function resolveMt5Trade() {
    if (state.halted) return;
    const outcomeVal = document.getElementById('simOutcome').value;
    const activeTierBase = Math.floor(state.balance / 5000) * 5000;
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
    const riskDollar = state.profitLocked ? Math.max(0, (state.dailyPnl * 0.50) * 0.25) : (state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50);
    const lots = Math.max(0.01, calcLots(riskDollar, state.stopPts));
    const fees = -(lots * COMM_PER_LOT);
    const gross = outcomeVal === 'breaker' ? -(state.milestoneBase * 0.02) - state.dailyPnl - fees : riskDollar * parseFloat(outcomeVal);
    const net = gross + fees;
    state.balance += net; state.dailyPnl += net;
    if (state.balance > state.peakEquity) state.peakEquity = state.balance;
    state.dailyTrades += 1;
    if (state.profitLocked && state.bulletsLeft > 0) state.bulletsLeft -= 1;

    let alertText = 'STANDARD OPERATIONS';
    if (net > 0) { state.winStreak += 1; state.lossStreak = 0; if (state.riskModePct === 0.25 && state.winStreak >= 2) { state.riskModePct = 0.50; alertText = 'RULE 1.3: Restored 0.50% Risk'; } }
    else if (net < 0) { state.lossStreak += 1; state.winStreak = 0; if (state.lossStreak >= 3 || state.balance < state.baseline) { state.riskModePct = 0.25; alertText = 'RULE 1.2: Scaled to 0.25% Risk'; } }
    else alertText = 'RULE 3.3: Breakeven';

    const target1Pct = state.milestoneBase * 0.01, trailFloor = state.milestoneBase * 0.005;
    if (!state.profitLocked && state.dailyPnl >= target1Pct) { state.profitLocked = true; alertText = 'PROFIT LOCK: Target Hit.'; }
    else if (state.profitLocked && state.dailyPnl <= trailFloor) { state.halted = true; state.jamReason = 'RULE 2.1 TRAILING FLOOR BREACHED (+0.50%).'; alertText = 'RULE 2.1: Terminal Jammed'; }
    if (state.dailyPnl <= -(state.milestoneBase * 0.02)) { state.halted = true; state.jamReason = 'RULE 2.2 DAILY LOSS BREAKER (-2.00%) HIT.'; alertText = 'RULE 2.2: Terminal Jammed'; }
    const maxTrades = state.riskModePct === 0.25 ? 6 : 3;
    if (!state.halted && state.dailyTrades >= maxTrades) { state.halted = true; state.jamReason = `MAX DAILY SETUPS (${maxTrades}/${maxTrades}) REACHED.`; alertText = 'MAX CAP: Terminal Jammed'; }

    state.ledger.unshift({ id: state.ledger.length + 1, date: new Date().toISOString().substring(0, 10), gross, fees, net, bal: state.balance, peak: state.peakEquity, daily: state.dailyPnl, riskDollar, alert: alertText });
    recalculateAll();
}

function resetState() { state = JSON.parse(JSON.stringify(INITIAL_STATE)); recalculateAll(); }
recalculateAll();
</script>
</body>
</html>
"""

components.html(dashboard_html, height=1480, scrolling=True)
