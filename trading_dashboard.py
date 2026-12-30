import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QUANTUM // Elev8-Demo2 & Risk Telemetry Hub",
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

SB_URL = st.secrets.get("SUPABASE_URL", "https://YOUR-PROJECT-REF.supabase.co")
SB_ANON = st.secrets.get("SUPABASE_ANON_KEY", "sb_publishable_eoy7MAXmow-gIRkiIw-Vlg_iwtuazMQ")

TW_URL = "https://cdn.tailwindcss.com"
CJ_URL = "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"
LWC_URL = "https://unpkg.com/lightweight-charts@4.1.3/dist/lightweight-charts.standalone.production.js"
SB_JS_URL = "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"
GF_URL = "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap"

page_code = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>QUANTUM // Elev8-Demo2 & Risk Telemetry Hub</title>
<script src="__TW_URL__"></script>
<script src="__CJ_URL__"></script>
<script src="__LWC_URL__"></script>
<script src="__SB_JS_URL__"></script>
<link href="__GF_URL__" rel="stylesheet">
<style>
    :root {
        --bg-dark: #050811;
        --panel-bg: rgba(11, 17, 32, 0.92);
        --border-glow: rgba(0, 240, 255, 0.24);
        --cyan: #00f0ff;
        --purple: #b537f2;
        --pink: #ff2a6d;
        --emerald: #10b981;
    }
    * { box-sizing: border-box; }
    html { font-size: 16px; }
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
            rgba(255, 42, 109, 0.22),
            rgba(255, 42, 109, 0.22) 12px,
            rgba(10, 14, 26, 0.94) 12px,
            rgba(10, 14, 26, 0.94) 24px
        );
        backdrop-filter: blur(4px);
    }
    @keyframes cyanDefensePulse3x {
        0%   { box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03); border-color: rgba(0, 240, 255, 0.24); }
        50%  { box-shadow: 0 0 50px rgba(0, 240, 255, 0.95), inset 0 0 32px rgba(0, 240, 255, 0.42); border-color: #00f0ff; }
        100% { box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03); border-color: rgba(0, 240, 255, 0.24); }
    }
    .defense-glow-3x {
        animation: cyanDefensePulse3x 0.85s ease-in-out 3;
        border-color: rgba(0, 240, 255, 0.85) !important;
        box-shadow: 0 0 34px rgba(0, 240, 255, 0.38), inset 0 0 20px rgba(0, 240, 255, 0.16) !important;
    }
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.3); border-radius: 4px; }
</style>
</head>
<body class="flex flex-col min-h-screen w-full p-3 gap-3">
    <header class="glass-panel px-4 py-2.5 flex flex-wrap items-center justify-between gap-3 shrink-0">
        <div class="flex items-center gap-3">
            <div class="w-9 h-9 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shrink-0">
                <span class="text-cyan-400 font-orbitron font-bold text-xs">Q//A</span>
            </div>
            <div>
                <div class="flex flex-wrap items-center gap-2">
                    <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // ELEV8 MARKETS LTD (DEMO2)</h1>
                    <span class="text-[10px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold">ACCOUNT A • PURE DEMO ($0 FEES)</span>
                    <span id="globalModeBadge" class="text-[10px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold">STANDARD (0.50% RISK)</span>
                </div>
                <p class="text-[11px] text-slate-400 font-mono-tech">
                    REALIZED +1% LOCK ONLY • MYT <span id="mytClock" class="text-cyan-300">--:--:--</span> • RESET IN <span id="nextResetClock" class="text-amber-300">--:--:--</span>
                </p>
            </div>
        </div>
        <div class="flex flex-wrap items-center gap-4 font-mono-tech">
            <div><div class="text-[10px] text-slate-500">EQUITY</div><div id="topEquity" class="text-sm font-bold text-cyan-400">$100,000.00</div></div>
            <div><div class="text-[10px] text-slate-500">DAILY PNL</div><div id="topDailyPnl" class="text-sm font-bold text-emerald-400">+$0.00</div></div>
            <div><div class="text-[10px] text-slate-500">ACTIVE RISK</div><div id="topNextRisk" class="text-sm font-bold text-purple-400">$500.00 (0.50%)</div></div>
        </div>
    </header>

    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel p-3.5 md:col-span-8 flex flex-col gap-2">
            <div class="flex flex-wrap items-center justify-between gap-2 font-mono-tech text-[11px]">
                <div class="flex items-center gap-2">
                    <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 1 // 1:1 LOCKED STACK</span>
                    <span id="wsStatusBadge" class="text-amber-400 font-bold">● CONNECTING...</span>
                </div>
                <div class="flex flex-wrap items-center gap-1">
                    <button id="tfBtn1m" onclick="changeTimeframe('1m')" class="px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold">1m</button>
                    <button id="tfBtn5m" onclick="changeTimeframe('5m')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">5m</button>
                    <button id="tfBtn15m" onclick="changeTimeframe('15m')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">15m</button>
                    <button id="tfBtn30m" onclick="changeTimeframe('30m')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">30m</button>
                    <button id="tfBtn1h" onclick="changeTimeframe('1h')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">1h</button>
                    <button id="tfBtn4h" onclick="changeTimeframe('4h')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">4h</button>
                    <button id="tfBtn1d" onclick="changeTimeframe('1d')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">1D</button>
                    <button onclick="resetAllScales()" class="ml-1 px-2 py-0.5 rounded bg-slate-800 border border-slate-600 text-slate-200">RESET</button>
                </div>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2 font-mono-tech text-[11px] text-slate-300">
                <div id="priceReadoutBar">XAUUSD • O: -- • H: -- • L: -- • C: -- [LIVE]</div>
                <div class="flex items-center gap-2">
                    <span>BARS: <span id="barZoomVal">130</span></span>
                    <input id="barZoomSlider" type="range" min="30" max="350" value="130" oninput="setBarZoom(this.value)" class="w-24">
                </div>
            </div>
            <div id="lwcPricePane" class="w-full rounded border border-slate-800 overflow-hidden"></div>
            <div class="flex items-center justify-between font-mono-tech text-[11px]">
                <div>CHOP 12: <span id="p1ChopVal" class="text-cyan-300">--.--</span> <span id="p1ChopPill" class="px-1.5 py-0.5 rounded bg-slate-800">--.--</span> <span id="p1ChopStateTag" class="text-slate-400">(Transition)</span></div>
                <button onclick="resetYAxis('chop')" class="text-slate-400 hover:text-cyan-300">AUTO Y</button>
            </div>
            <div id="lwcChopPane" class="w-full rounded border border-slate-800 overflow-hidden"></div>
            <div class="flex items-center justify-between font-mono-tech text-[11px]">
                <div id="mtsStatusLine">MTS-ALL --.--</div>
                <button onclick="resetYAxis('mts')" class="text-slate-400 hover:text-cyan-300">AUTO Y</button>
            </div>
            <div id="lwcMtsPane" class="w-full rounded border border-slate-800 overflow-hidden"></div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 font-mono-tech text-[11px] pt-1">
                <div id="tblCross">Bearish Cross</div>
                <div id="tblAdx">ADX --.--</div>
                <div id="tblDi">DI+ --.- | DI- --.-</div>
                <div id="tblSlope">Slope --.---</div>
                <div id="tblVol">Vol: Normal</div>
                <div id="tblAtr">ATR 14: --.--</div>
                <div id="tblRatio">Ratio: --.--x</div>
                <div id="tblMult">Mult: --.--</div>
                <div id="tblVrState">VR: --</div>
                <div id="tblVrVal">VR --.--</div>
                <div id="tblEr">ER --.--</div>
                <div id="tblHurstState">Hurst: --</div>
                <div id="tblHurstVal">H --.--</div>
                <div id="tblChopState">CHOP: --</div>
                <div id="tblChopVal">CHOP --.--</div>
            </div>
        </section>

        <section class="glass-panel p-3.5 md:col-span-4 flex flex-col gap-3 font-mono-tech text-xs relative">
            <div class="flex items-center justify-between">
                <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 2 // ACCOUNT MATH</h2>
                <span id="p2PassBadge" class="text-[10px] px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
            </div>
            <div class="grid grid-cols-2 gap-2 text-[11px]">
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">BASELINE</div><div id="p2Base" class="text-white font-bold">$100,000.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">EQUITY</div><div id="p2CurEq" class="text-cyan-300 font-bold">$100,000.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">PEAK CLOSED</div><div id="p2PeakEq" class="text-white font-bold">$100,000.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">BANKED</div><div id="p2Banked" class="text-emerald-400 font-bold">$0.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">50% FLOOR</div><div id="p2Floor" class="text-amber-300 font-bold">$0.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">ALLOWANCE</div><div id="p2Allowance" class="text-purple-300 font-bold">$0.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">BRACKET CAP</div><div id="p2BracketCap" class="text-cyan-300 font-bold">$500.00</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-slate-500">LOW TRIGGER</div><div id="p2LowTrigger" class="text-slate-300 font-bold">$0.00</div></div>
            </div>

            <div class="border-t border-slate-800 pt-3 relative">
                <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 rounded-lg flex flex-col items-center justify-center p-3 text-center">
                    <div class="font-orbitron text-xs font-bold text-rose-300">TERMINAL JAMMED</div>
                    <div id="jamReasonText" class="text-[11px] text-rose-200 mt-1">Lockout active</div>
                    <div class="text-[10px] text-amber-300 mt-1">UNLOCK IN <span id="jamCountdown">--:--:--</span></div>
                </div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 3 // MT5 BRIDGE</span>
                    <span id="mt5BridgeStatus" class="text-[10px] text-amber-400 font-bold">● WAITING</span>
                </div>
                <div class="grid grid-cols-2 gap-2 mb-2">
                    <button id="btnMt5Sell" onclick="queueMt5Order('SELL')" class="p-2 rounded bg-rose-500/20 border border-rose-500 text-rose-200 font-bold">SELL <span id="mt5Bid">3567.16</span></button>
                    <button id="btnMt5Buy" onclick="queueMt5Order('BUY')" class="p-2 rounded bg-emerald-500/20 border border-emerald-500 text-emerald-200 font-bold">BUY <span id="mt5Ask">3567.46</span></button>
                </div>
                <div class="flex items-center justify-between text-[11px] mb-2">
                    <span>LOTS: <strong id="mt5AutoLots" class="text-cyan-300">1.66</strong></span>
                    <span id="mt5OrderFeedback" class="text-slate-400 truncate">SL: 3.0 pts</span>
                </div>
                <div class="h-32"><canvas id="mt5ExecChart"></canvas></div>
                <div class="mt-2 text-[11px]">
                    <div class="flex justify-between text-slate-400"><span>OPEN POSITIONS</span><span id="openPosCount">0 ACTIVE</span></div>
                    <div id="openPositionsList" class="text-slate-500 mt-1">No open positions on Elev8-Demo2</div>
                </div>
                <div class="mt-2 text-[11px]">GATEKEEPER: <span id="mt5GateStatus" class="text-emerald-400 font-bold">ARMED (OPEN)</span></div>
            </div>
        </section>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-12 gap-3 font-mono-tech text-xs">
        <section class="glass-panel p-3.5 md:col-span-6 relative">
            <div id="p4MatrixLockOverlay" class="hidden jammed-overlay absolute inset-0 z-10 rounded-lg flex items-center justify-center font-orbitron text-xs font-bold text-emerald-300">PROFIT LOCK ACTIVE — USE PANEL 6 BULLETS</div>
            <div class="flex items-center justify-between mb-2">
                <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 4 // RISK TELEMETRY</h2>
                <span id="p4Bal" class="text-cyan-300">BAL: $100,000.00</span>
            </div>
            <div id="p4MatrixGrid" class="grid grid-cols-3 gap-2 text-[11px] mb-3">
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-cyan-300 font-bold mb-1">0.25%</div><div id="list025"></div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-cyan-300 font-bold mb-1">0.50%</div><div id="list050"></div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div class="text-purple-300 font-bold mb-1">1.00%</div><div id="list100"></div></div>
            </div>
            <div class="grid grid-cols-2 gap-2 text-[11px]">
                <div>DD Limit (-2%): <span id="p4DdLimit" class="text-rose-300">$2,000.00</span></div>
                <div>+1% Lock: <span id="p4Target1" class="text-emerald-300">$1,000.00</span></div>
                <div>Next Risk ($): <span id="p4RiskDollar" class="text-cyan-300">$500.00</span></div>
                <div>Next Risk %: <span id="p4NextRiskPct" class="text-cyan-300">0.50%</span></div>
                <div>Daily PnL: <span id="p4DailyPnl" class="text-emerald-300">$0.00</span></div>
                <div>Streak: <span id="p4Streak" class="text-white">0W / 0L</span></div>
                <div>Setups: <span id="p4TradeCounter" class="text-slate-300">0 TAKEN (UNLIMITED)</span></div>
                <div id="p4SysHeadline" class="text-cyan-300 font-bold">STANDARD OPERATIONS</div>
                <div id="p4SysSub" class="col-span-2 text-slate-400">Sizing at 0.50% bracket cap.</div>
            </div>
        </section>

        <section id="panel6Card" class="glass-panel p-3.5 md:col-span-6 relative">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-10 rounded-lg flex items-center justify-center font-orbitron text-xs font-bold text-rose-300">DEFENSE MATRIX LOCKED</div>
            <div class="flex items-center justify-between mb-2">
                <h2 id="defHeader" class="font-orbitron text-xs font-bold text-cyan-300">3 POINT STOP // BULLETS LEFT: 3</h2>
                <span id="defDistLabel" class="text-slate-400">DIST: 3 pts</span>
            </div>
            <div class="flex items-center gap-2 mb-2 text-[11px]">
                <label for="defStopSelect" class="text-slate-400">STOP PTS:</label>
                <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-slate-700 rounded px-2 py-1 text-white">
                    <option value="1">1</option><option value="2">2</option><option value="3" selected>3</option>
                    <option value="4">4</option><option value="5">5</option><option value="6">6</option>
                    <option value="7">7</option><option value="8">8</option><option value="9">9</option><option value="10">10</option>
                </select>
            </div>
            <div class="grid grid-cols-3 gap-2 text-[11px] mb-2">
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div>B1 (25%)</div><div id="b1Dollar" class="text-emerald-300 font-bold">$0.00</div><div id="b1Lots" class="text-slate-400">0.00 lots</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div>B2 (25%)</div><div id="b2Dollar" class="text-emerald-300 font-bold">$0.00</div><div id="b2Lots" class="text-slate-400">0.00 lots</div></div>
                <div class="p-2 rounded bg-slate-950/70 border border-slate-800"><div>B3 (50%)</div><div id="b3Dollar" class="text-emerald-300 font-bold">$0.00</div><div id="b3Lots" class="text-slate-400">0.00 lots</div></div>
            </div>
            <div class="grid grid-cols-3 gap-2 text-[11px] mb-2">
                <div>Peak Gain: <span id="defGrossGain" class="text-white">$0.00</span></div>
                <div>Floor: <span id="defRetFloor" class="text-amber-300">$0.00</span></div>
                <div>Buffer: <span id="defAvailBuf" class="text-cyan-300">$0.00</span></div>
            </div>
            <div id="miniStopGrid" class="grid grid-cols-5 gap-1 text-[10px]"></div>
        </section>
    </div>

    <section class="glass-panel p-3.5 font-mono-tech text-xs">
        <div class="flex items-center justify-between mb-2">
            <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 5 // AUTOLOGGED PNL LEDGER</h2>
            <span id="p5CountBadge" class="text-slate-400">0 TRADES • NO CAP</span>
        </div>
        <div class="overflow-x-auto">
            <table class="w-full text-left text-[11px]">
                <thead class="text-slate-400 border-b border-slate-800">
                    <tr><th>#</th><th>Date</th><th>Gross</th><th>Fees</th><th>Net</th><th>Balance</th><th>Peak</th><th>Daily</th><th>Risk</th><th>Alert</th></tr>
                </thead>
                <tbody id="pnlLedgerBody"></tbody>
            </table>
        </div>
    </section>

<script>
const SB_URL = "__SB_URL__";
const SB_ANON = "__SB_ANON__";
const ACCOUNT_ID = "account_a";
const TF_ROW_MAP = { '1m': 1, '5m': 5, '15m': 15, '30m': 30, '1h': 60, '4h': 240, '1d': 1440 };
const MYT_OFFSET_SEC = 8 * 3600;

function playProfitLockChime() {
    try {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        const ctx = new AudioCtx();
        [0, 0.22, 0.44].forEach((offset, idx) => {
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.type = 'sine';
            osc.frequency.value = 660 + (idx * 165);
            gain.gain.setValueAtTime(0.08, ctx.currentTime + offset);
            gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + offset + 0.18);
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start(ctx.currentTime + offset);
            osc.stop(ctx.currentTime + offset + 0.19);
        });
    } catch (e) {}
}

setInterval(() => {
    const now = new Date();
    document.getElementById('mytClock').textContent = now.toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur' });
    const mytNow = new Date(now.toLocaleString('en-US', { timeZone: 'Asia/Kuala_Lumpur' }));
    const nextOpen = new Date(mytNow);
    nextOpen.setHours(6, 0, 0, 0);
    if (mytNow >= nextOpen) nextOpen.setDate(nextOpen.getDate() + 1);
    const diffSec = Math.max(0, Math.floor((nextOpen - mytNow) / 1000));
    const hh = String(Math.floor(diffSec / 3600)).padStart(2, '0');
    const mm = String(Math.floor((diffSec % 3600) / 60)).padStart(2, '0');
    const ss = String(diffSec % 60).padStart(2, '0');
    const cdStr = hh + ':' + mm + ':' + ss;
    document.getElementById('nextResetClock').textContent = cdStr;
    const jamCd = document.getElementById('jamCountdown');
    if (jamCd) jamCd.textContent = cdStr;
}, 1000);

let barWindowCount = 130;
let lastTvPayload = null;
let liveBars = [];
let fullMetricsByTime = new Map();
let latestMetricsObj = null;
let goldSocket = null;
let currentTf = '1m';
let tvSyncedActive = false;
let mt5LiveTickActive = false;
let prevProfitLocked = false;
let isSyncingRange = false;
let initialZoomApplied = false;

const baseChartOpts = (showTimeAxis) => ({
    layout: {
        background: { type: 'solid', color: '#0d1117' },
        textColor: '#9598a1',
        fontFamily: 'JetBrains Mono, monospace',
        fontSize: 10
    },
    grid: {
        vertLines: { color: 'rgba(255, 255, 255, 0.04)' },
        horzLines: { color: 'rgba(255, 255, 255, 0.04)' }
    },
    crosshair: {
        mode: LightweightCharts.CrosshairMode.Normal,
        vertLine: { color: 'rgba(0, 240, 255, 0.45)', width: 1, style: 2, labelVisible: showTimeAxis },
        horzLine: { color: 'rgba(0, 240, 255, 0.35)', width: 1, style: 2 }
    },
    rightPriceScale: { borderColor: '#1e293b', minimumWidth: 66 },
    timeScale: { borderColor: '#1e293b', visible: showTimeAxis, timeVisible: true, secondsVisible: false, rightOffset: 6 },
    handleScroll: { mouseWheel: true, pressedMouseMove: true, horzTouchDrag: true, vertTouchDrag: false },
    handleScale: { axisPressedMouseMove: true, mouseWheel: true, pinch: true }
});

const priceEl = document.getElementById('lwcPricePane');
const chopEl = document.getElementById('lwcChopPane');
const mtsEl = document.getElementById('lwcMtsPane');

const priceChart = LightweightCharts.createChart(priceEl, { ...baseChartOpts(false), width: priceEl.clientWidth || 600, height: 320 });
const candleSeries = priceChart.addCandlestickSeries({
    upColor: '#00bcd4', downColor: '#ff7043', borderUpColor: '#00bcd4',
    borderDownColor: '#ff7043', wickUpColor: '#00bcd4', wickDownColor: '#ff7043'
});

const chopChart = LightweightCharts.createChart(chopEl, { ...baseChartOpts(false), width: chopEl.clientWidth || 600, height: 110 });
const chopBandSeries = chopChart.addBaselineSeries({
    baseValue: { type: 'price', price: 38.2 },
    topLineColor: 'rgba(234, 179, 8, 0.75)', topFillColor1: 'rgba(15, 42, 94, 0.42)', topFillColor2: 'rgba(15, 42, 94, 0.42)',
    bottomLineColor: 'rgba(226, 232, 240, 0.65)', bottomFillColor1: 'rgba(0, 0, 0, 0)', bottomFillColor2: 'rgba(0, 0, 0, 0)',
    lineWidth: 1, priceLineVisible: false, lastValueVisible: false
});
const chopLineSeries = chopChart.addLineSeries({ color: '#ffffff', lineWidth: 2, priceLineVisible: false, lastValueVisible: true });
chopLineSeries.createPriceLine({ price: 61.8, color: '#eab308', lineWidth: 1, lineStyle: 0, axisLabelVisible: false });
chopLineSeries.createPriceLine({ price: 50.0, color: '#787b86', lineWidth: 1, lineStyle: 2, axisLabelVisible: false });
chopLineSeries.createPriceLine({ price: 38.2, color: '#e2e8f0', lineWidth: 1, lineStyle: 0, axisLabelVisible: false });

const mtsChart = LightweightCharts.createChart(mtsEl, { ...baseChartOpts(true), width: mtsEl.clientWidth || 600, height: 135 });
const diPlusSeries = mtsChart.addLineSeries({ color: '#2962ff', lineWidth: 1.5, priceLineVisible: false, lastValueVisible: false });
const diMinusSeries = mtsChart.addLineSeries({ color: '#ff9800', lineWidth: 1.5, priceLineVisible: false, lastValueVisible: false });
const adxSeries = mtsChart.addLineSeries({ color: '#f43f5e', lineWidth: 2.0, priceLineVisible: false, lastValueVisible: true });
adxSeries.createPriceLine({ price: 25.0, color: 'rgba(255, 255, 255, 0.35)', lineWidth: 1, lineStyle: 2, axisLabelVisible: true });

const allCharts = [priceChart, chopChart, mtsChart];
allCharts.forEach((srcChart, srcIdx) => {
    srcChart.timeScale().subscribeVisibleLogicalRangeChange((logicalRange) => {
        if (isSyncingRange || !logicalRange) return;
        isSyncingRange = true;
        allCharts.forEach((dstChart, dstIdx) => {
            if (srcIdx !== dstIdx) dstChart.timeScale().setVisibleLogicalRange(logicalRange);
        });
        const span = Math.round(logicalRange.to - logicalRange.from);
        if (span > 10 && span <= 500) {
            const clamped = Math.min(350, Math.max(30, span));
            barWindowCount = clamped;
            document.getElementById('barZoomSlider').value = clamped;
            document.getElementById('barZoomVal').textContent = clamped;
        }
        isSyncingRange = false;
    });
});

function syncCrosshair(sourceChart, param) {
    const t = param && param.time ? param.time : null;
    allCharts.forEach((c) => {
        if (c === sourceChart) return;
        if (!t) { c.clearCrosshairPosition(); return; }
        const m = fullMetricsByTime.get(t);
        if (!m) return;
        if (c === priceChart) c.setCrosshairPosition(m.close, t, candleSeries);
        else if (c === chopChart) c.setCrosshairPosition(m.chop12, t, chopLineSeries);
        else if (c === mtsChart) c.setCrosshairPosition(m.adx, t, adxSeries);
    });
    if (t && fullMetricsByTime.has(t)) {
        const m = fullMetricsByTime.get(t);
        const hhmm = new Date(t * 1000).toISOString().slice(11, 16);
        document.getElementById('priceReadoutBar').innerHTML =
            `XAUUSD • O: <span class="text-white">${m.open.toFixed(2)}</span> • H: <span class="text-emerald-300">${m.high.toFixed(2)}</span> • L: <span class="text-rose-300">${m.low.toFixed(2)}</span> • C: <span class="text-cyan-300">${m.close.toFixed(2)}</span> <span class="text-amber-300 ml-1">[${hhmm} MYT]</span>`;
        updateIndicatorTableAndHeaders(m);
    } else if (latestMetricsObj) {
        document.getElementById('priceReadoutBar').innerHTML =
            `XAUUSD • O: <span class="text-white">${latestMetricsObj.open.toFixed(2)}</span> • H: <span class="text-emerald-300">${latestMetricsObj.high.toFixed(2)}</span> • L: <span class="text-rose-300">${latestMetricsObj.low.toFixed(2)}</span> • C: <span class="text-cyan-300">${latestMetricsObj.close.toFixed(2)}</span> <span class="text-cyan-300 ml-1">[LIVE]</span>`;
        updateIndicatorTableAndHeaders(latestMetricsObj);
    }
}

priceChart.subscribeCrosshairMove((p) => syncCrosshair(priceChart, p));
chopChart.subscribeCrosshairMove((p) => syncCrosshair(chopChart, p));
mtsChart.subscribeCrosshairMove((p) => syncCrosshair(mtsChart, p));

new ResizeObserver(() => {
    const w = priceEl.clientWidth;
    if (w > 0) {
        priceChart.applyOptions({ width: w });
        chopChart.applyOptions({ width: w });
        mtsChart.applyOptions({ width: w });
    }
}).observe(priceEl);

function setBarZoom(val) {
    barWindowCount = parseInt(val, 10);
    document.getElementById('barZoomVal').textContent = barWindowCount;
    const total = liveBars.length;
    if (total > 0) {
        priceChart.timeScale().setVisibleLogicalRange({ from: Math.max(0, total - barWindowCount), to: total + 5 });
    }
}

function resetYAxis(which) {
    if (which === 'chop') chopChart.priceScale('right').applyOptions({ autoScale: true });
    if (which === 'mts') mtsChart.priceScale('right').applyOptions({ autoScale: true });
}

function resetAllScales() {
    priceChart.priceScale('right').applyOptions({ autoScale: true });
    chopChart.priceScale('right').applyOptions({ autoScale: true });
    mtsChart.priceScale('right').applyOptions({ autoScale: true });
    document.getElementById('barZoomSlider').value = 130;
    setBarZoom(130);
    priceChart.timeScale().scrollToRealTime();
}

function updateIndicatorTableAndHeaders(vals) {
    const c12 = Number(vals.chop12) || 0;
    const c14 = Number(vals.chop14) || 0;
    const adx = Number(vals.adx) || 0;
    const slope = Number(vals.adx_slope) || 0;
    const diP = Number(vals.di_plus) || 0;
    const diM = Number(vals.di_minus) || 0;
    const atr = Number(vals.atr14) || 0;
    const ratio = Number(vals.atr_ratio) || 1;
    const mult = Number(vals.atr_mult) || 0;
    const vr = Number(vals.vr) || 1;
    const er = Number(vals.er) || 0;
    const hurst = Number(vals.hurst) || 0.5;

    document.getElementById('p1ChopVal').textContent = c12.toFixed(2);
    document.getElementById('p1ChopPill').textContent = c12.toFixed(2);
    document.getElementById('p1ChopStateTag').textContent = c12 >= 61.8 ? '(Choppy)' : (c12 <= 38.2 ? '(Trending)' : '(Transition)');
    document.getElementById('mtsStatusLine').innerHTML =
        `MTS-ALL <span style="color:#f43f5e">${adx.toFixed(2)}</span> + <span style="color:${slope >= 0 ? '#22c55e' : '#ef4444'}">${slope.toFixed(2)}</span> + <span style="color:#3b82f6">${diP.toFixed(2)}</span> + <span style="color:#f59e0b">${diM.toFixed(2)}</span> + <span style="color:#60a5fa">${atr.toFixed(2)}</span> + <span style="color:#4ade80">${ratio.toFixed(2)}</span> + <span style="color:#38bdf8">${mult.toFixed(2)}</span> + <span style="color:#10b981">${er.toFixed(2)}</span> + <span style="color:#eab308">${c14.toFixed(2)}</span>`;

    document.getElementById('tblCross').textContent = diP >= diM ? 'Bullish Cross: DI+ ↑ above DI-' : 'Bearish Cross: DI- ↑ above DI+';
    document.getElementById('tblAdx').textContent = `ADX ${adx.toFixed(2)} | ${slope > 0 ? 'Rising' : 'Falling'} | ${adx > 25 ? 'Strong' : 'Weak'}`;
    document.getElementById('tblDi').textContent = `DI+ ${diP.toFixed(1)} | DI- ${diM.toFixed(1)}`;
    document.getElementById('tblSlope').textContent = `Slope ${slope.toFixed(3)} ${slope >= 0 ? '↑' : '↓'}`;
    document.getElementById('tblVol').textContent = ratio >= 1.2 ? 'Vol: High' : (ratio <= 0.8 ? 'Vol: Low' : 'Vol: Normal');
    document.getElementById('tblAtr').textContent = `ATR 14: ${atr.toFixed(2)}`;
    document.getElementById('tblRatio').textContent = `Ratio: ${ratio.toFixed(2)}x`;
    document.getElementById('tblMult').textContent = `Mult: ${mult.toFixed(2)}`;
    document.getElementById('tblVrState').textContent = vr > 1.0 ? 'VR: Trending' : (vr < 1.0 ? 'VR: Mean-Rev' : 'VR: Random Walk');
    document.getElementById('tblVrVal').textContent = `VR ${vr.toFixed(2)}`;
    document.getElementById('tblEr').textContent = `ER ${er.toFixed(2)} (${(er * 100).toFixed(1)}%)`;
    document.getElementById('tblHurstState').textContent = hurst > 0.55 ? 'Hurst: Trending' : (hurst < 0.45 ? 'Hurst: Mean-Rev' : 'Hurst: Random Walk');
    document.getElementById('tblHurstVal').textContent = `H ${hurst.toFixed(2)}`;
    document.getElementById('tblChopState').textContent = c14 >= 61.8 ? 'CHOP: Choppy' : (c14 <= 38.2 ? 'CHOP: Trending' : 'CHOP: Transition');
    document.getElementById('tblChopVal').textContent = `CHOP ${c14.toFixed(2)}`;
}

function renderFromTvWebhook(row) {
    lastTvPayload = row;
    if (liveBars.length === 0) { updateIndicatorTableAndHeaders(row); return; }
    const lastBar = liveBars.at(-1);
    const existing = fullMetricsByTime.get(lastBar.time) || { open: lastBar.open, high: lastBar.high, low: lastBar.low, close: lastBar.close };
    const patchedLatest = {
        ...existing,
        chop12: Number(row.chop12), chop14: Number(row.chop14), adx: Number(row.adx), adx_slope: Number(row.adx_slope),
        di_plus: Number(row.di_plus), di_minus: Number(row.di_minus), atr14: Number(row.atr14), atr_ratio: Number(row.atr_ratio),
        atr_mult: Number(row.atr_mult), vr: Number(row.vr), er: Number(row.er), hurst: Number(row.hurst)
    };
    fullMetricsByTime.set(lastBar.time, patchedLatest);
    latestMetricsObj = patchedLatest;
    chopLineSeries.update({ time: lastBar.time, value: patchedLatest.chop12 });
    diPlusSeries.update({ time: lastBar.time, value: patchedLatest.di_plus });
    diMinusSeries.update({ time: lastBar.time, value: patchedLatest.di_minus });
    adxSeries.update({ time: lastBar.time, value: patchedLatest.adx });
    updateIndicatorTableAndHeaders(patchedLatest);
}

async function pollTradingViewWebhook() {
    try {
        const rowId = TF_ROW_MAP[currentTf] || 1;
        const url = `${SB_URL}/rest/v1/tv_indicators?id=eq.${rowId}&select=*`;
        const res = await fetch(url, { headers: { apikey: SB_ANON, Authorization: `Bearer ${SB_ANON}` } });
        if (!res.ok) return;
        const rows = await res.json();
        if (Array.isArray(rows) && rows.length > 0) {
            const row = rows.at(0);
            const ageSec = (Date.now() - new Date(row.updated_at).getTime()) / 1000;
            if (ageSec < 4200 && Number(row.adx) > 0) {
                tvSyncedActive = true;
                const badge = document.getElementById('wsStatusBadge');
                badge.textContent = `● TV 1:1 LOCKED (${currentTf.toUpperCase()})`;
                badge.className = 'text-emerald-400 font-bold';
                renderFromTvWebhook(row);
                return;
            }
        }
        tvSyncedActive = false;
    } catch (e) { tvSyncedActive = false; }
}
pollTradingViewWebhook();
setInterval(pollTradingViewWebhook, 8000);

function rmaJS(arr, len) {
    const out = [arr.at(0)];
    const a = 1.0 / len;
    for (let i = 1; i < arr.length; i++) out.push(a * arr.at(i) + (1 - a) * out.at(i - 1));
    return out;
}
function smaJS(arr, len) {
    const out = [];
    for (let i = 0; i < arr.length; i++) {
        let s = 0, c = 0;
        for (let j = Math.max(0, i - len + 1); j <= i; j++) { s += arr.at(j); c++; }
        out.push(s / c);
    }
    return out;
}
function sampleVar(vals) {
    const m = vals.reduce((a, b) => a + b, 0) / vals.length;
    return vals.reduce((acc, v) => acc + Math.pow(v - m, 2), 0) / Math.max(1, vals.length - 1);
}

function runPineMathOnBars(bars) {
    if (!bars || bars.length < 60) return;
    const n = bars.length;
    const open = bars.map(b => b.open), high = bars.map(b => b.high), low = bars.map(b => b.low), close = bars.map(b => b.close), times = bars.map(b => b.time);
    const tr = [high.at(0) - low.at(0)];
    for (let i = 1; i < n; i++) tr.push(Math.max(high.at(i) - low.at(i), Math.abs(high.at(i) - close.at(i - 1)), Math.abs(low.at(i) - close.at(i - 1))));
    const plusDM = [], minusDM = [];
    for (let i = 1; i < n; i++) {
        const up = high.at(i) - high.at(i - 1), dn = low.at(i - 1) - low.at(i);
        plusDM.push((up > dn && up > 0) ? up : 0);
        minusDM.push((dn > up && dn > 0) ? dn : 0);
    }
    const trur = rmaJS(tr, 14), rmaP = rmaJS(plusDM, 14), rmaM = rmaJS(minusDM, 14);
    const diPlus = smaJS(rmaP.map((p, i) => trur.at(i) ? (100 * p / trur.at(i)) : 0), 5);
    const diMinus = smaJS(rmaM.map((m, i) => trur.at(i) ? (100 * m / trur.at(i)) : 0), 5);
    const dx = diPlus.map((p, i) => (p + diMinus.at(i)) ? (100 * Math.abs(p - diMinus.at(i)) / (p + diMinus.at(i))) : 0);
    const adx = rmaJS(dx, 14), rawAtr = rmaJS(tr, 14), atrAvg = smaJS(rawAtr, 50);

    function calcChop(len) {
        const out = new Array(n).fill(50);
        for (let i = len; i < n; i++) {
            let hi = -Infinity, lo = Infinity, trSum = 0;
            for (let j = i - len + 1; j <= i; j++) {
                if (high.at(j) > hi) hi = high.at(j);
                if (low.at(j) < lo) lo = low.at(j);
                trSum += tr.at(j);
            }
            if (hi - lo > 0 && trSum > 0) out[i] = 100 * Math.log10(trSum / (hi - lo)) / Math.log10(len);
        }
        return out;
    }
    const chop12 = calcChop(12), chop14 = calcChop(14);

    fullMetricsByTime.clear();
    const chopSeriesData = [], chopBandData = [], diPlusData = [], diMinusData = [], adxData = [];
    for (let i = 0; i < n; i++) {
        const t = times.at(i), c12 = +chop12.at(i).toFixed(2), c14 = +chop14.at(i).toFixed(2);
        const aVal = +adx.at(i).toFixed(2), aSlope = i > 0 ? +(adx.at(i) - adx.at(i - 1)).toFixed(3) : 0;
        const dp = +diPlus.at(i).toFixed(2), dm = +diMinus.at(i).toFixed(2), atrVal = +rawAtr.at(i).toFixed(2);
        const rMult = atrAvg.at(i) ? +(rawAtr.at(i) / atrAvg.at(i)).toFixed(2) : 1.0;
        const mObj = {
            open: open.at(i), high: high.at(i), low: low.at(i), close: close.at(i),
            chop12: c12, chop14: c14, adx: aVal, adx_slope: aSlope, di_plus: dp, di_minus: dm,
            atr14: atrVal, atr_ratio: rMult, atr_mult: +(rMult * atrVal).toFixed(2), vr: 1.0, er: 0.0, hurst: 0.5
        };
        fullMetricsByTime.set(t, mObj);
        chopSeriesData.push({ time: t, value: c12 });
        chopBandData.push({ time: t, value: 61.8 });
        diPlusData.push({ time: t, value: dp });
        diMinusData.push({ time: t, value: dm });
        adxData.push({ time: t, value: aVal });
    }
    candleSeries.setData(bars);
    chopBandSeries.setData(chopBandData);
    chopLineSeries.setData(chopSeriesData);
    diPlusSeries.setData(diPlusData);
    diMinusSeries.setData(diMinusData);
    adxSeries.setData(adxData);
    latestMetricsObj = fullMetricsByTime.get(times.at(-1));
    if (tvSyncedActive && lastTvPayload) renderFromTvWebhook(lastTvPayload);
    else if (latestMetricsObj) updateIndicatorTableAndHeaders(latestMetricsObj);
    if (!initialZoomApplied) { initialZoomApplied = true; setBarZoom(barWindowCount); }
}

async function connectLiveGoldStream(tf) {
    currentTf = tf;
    initialZoomApplied = false;
    if (goldSocket) { try { goldSocket.close(); } catch (e) {} goldSocket = null; }
    try {
        const res = await fetch(`https://api.binance.com/api/v3/klines?symbol=PAXGUSDT&interval=${tf}&limit=500`);
        const klines = await res.json();
        liveBars = klines.map(k => ({
            time: Math.floor(k[0] / 1000) + MYT_OFFSET_SEC,
            open: parseFloat(k[1]), high: parseFloat(k[2]), low: parseFloat(k[3]), close: parseFloat(k[4])
        }));
        runPineMathOnBars(liveBars);
        goldSocket = new WebSocket(`wss://stream.binance.com:9443/ws/paxgusdt@kline_${tf}`);
        goldSocket.onopen = () => {
            if (!tvSyncedActive) {
                const badge = document.getElementById('wsStatusBadge');
                badge.textContent = `● 1:1 LOCKED STREAM (${tf.toUpperCase()})`;
                badge.className = 'text-cyan-300 font-bold';
            }
        };
        goldSocket.onmessage = (event) => {
            const msg = JSON.parse(event.data);
            if (!msg.k || liveBars.length < 60) return;
            const k = msg.k;
            const barObj = {
                time: Math.floor(k.t / 1000) + MYT_OFFSET_SEC,
                open: parseFloat(k.o), high: parseFloat(k.h), low: parseFloat(k.l), close: parseFloat(k.c)
            };
            if (liveBars.at(-1).time === barObj.time) liveBars[liveBars.length - 1] = barObj;
            else { liveBars.push(barObj); if (liveBars.length > 500) liveBars.shift(); }
            runPineMathOnBars(liveBars);
            if (!mt5LiveTickActive) {
                document.getElementById('mt5Bid').textContent = barObj.close.toFixed(2);
                document.getElementById('mt5Ask').textContent = (barObj.close + 0.30).toFixed(2);
            }
        };
    } catch (err) {}
}

function changeTimeframe(streamTf) {
    ['1m', '5m', '15m', '30m', '1h', '4h', '1d'].forEach(id => {
        const btn = document.getElementById('tfBtn' + id);
        if (!btn) return;
        btn.className = id === streamTf
            ? 'px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold'
            : 'px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300';
    });
    lastTvPayload = null;
    connectLiveGoldStream(streamTf);
    pollTradingViewWebhook();
}
connectLiveGoldStream('1m');

const mt5ExecChart = new Chart(document.getElementById('mt5ExecChart').getContext('2d'), {
    type: 'line',
    data: { labels: ['Start'], datasets: [{ label: 'Elev8-Demo2 Equity', data: [100000.00], borderColor: '#00f0ff', backgroundColor: 'rgba(0, 240, 255, 0.12)', borderWidth: 2, tension: 0.25, fill: true, pointRadius: 3 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } } }
});

const PIP_VALUE = 100.0;
let state = {
    commPerLot: 0.0, baseline: 100000.0, milestoneBase: 100000.0, balance: 100000.0, peakEquity: 100000.0,
    dailyPnl: 0.0, riskModePct: 0.5, winStreak: 0, lossStreak: 0, dailyTrades: 0, bulletsLeft: 3,
    profitLocked: false, halted: false, jamReason: '', stopPts: 3, openPositions: [], ledger: []
};

function fmt(n) {
    return (n < 0 ? '-' : '') + '$' + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
function calcLots(riskDollar, distPts) {
    if (riskDollar <= 0 || distPts <= 0) return 0;
    return Math.floor((riskDollar / ((distPts * PIP_VALUE) + state.commPerLot)) * 100) / 100;
}
async function syncStop(val) {
    state.stopPts = parseInt(val, 10);
    document.getElementById('defStopSelect').value = val;
    recalculateAll();
    try {
        await fetch(`${SB_URL}/rest/v1/account_state?account_id=eq.${ACCOUNT_ID}`, {
            method: 'PATCH',
            headers: { apikey: SB_ANON, Authorization: `Bearer ${SB_ANON}`, 'Content-Type': 'application/json' },
            body: JSON.stringify({ stop_pts: state.stopPts, updated_at: new Date().toISOString() })
        });
    } catch (e) {}
}

function recalculateAll() {
    const activeTierBase = Math.floor(state.balance / 5000) * 5000;
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
    const nextRiskDollarStandard = state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50;
    const bankedProfit = state.balance - state.baseline;
    const realizedDailyPnl = state.balance - state.milestoneBase;
    const realizedProfitLocked = state.profitLocked && realizedDailyPnl > 0;
    const peakIntradayProfit = Math.max(0, state.peakEquity - state.milestoneBase);
    const floor50 = realizedProfitLocked && peakIntradayProfit > 0 ? peakIntradayProfit * 0.50 : 0;
    const profitAllowance = realizedProfitLocked && realizedDailyPnl > floor50 ? realizedDailyPnl - floor50 : 0;
    const b1Cash = profitAllowance * 0.25, b2Cash = profitAllowance * 0.25, b3Cash = profitAllowance * 0.50;
    const activeRiskDollar = realizedProfitLocked ? (state.bulletsLeft === 1 ? b3Cash : b1Cash) : nextRiskDollarStandard;
    const activeRiskPctActual = (activeRiskDollar / state.balance) * 100;
    const activeLot = calcLots(activeRiskDollar, state.stopPts);

    document.getElementById('topEquity').textContent = fmt(state.balance);
    document.getElementById('topDailyPnl').textContent = (realizedDailyPnl >= 0 ? '+' : '') + fmt(realizedDailyPnl);
    document.getElementById('topNextRisk').textContent = `${fmt(activeRiskDollar)} (${activeRiskPctActual.toFixed(2)}%)`;
    document.getElementById('p2Base').textContent = fmt(state.baseline);
    document.getElementById('p2CurEq').textContent = fmt(state.balance);
    document.getElementById('p2PeakEq').textContent = fmt(state.peakEquity);
    document.getElementById('p2Banked').textContent = fmt(bankedProfit);
    document.getElementById('p2Floor').textContent = fmt(floor50);
    document.getElementById('p2Allowance').textContent = fmt(profitAllowance);
    document.getElementById('p2BracketCap').textContent = fmt(bracketCap50);
    document.getElementById('p2LowTrigger').textContent = fmt(profitAllowance * 0.25);
    document.getElementById('p4Bal').textContent = 'BAL: ' + fmt(state.balance);

    const distances = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    const r025 = state.balance * 0.0025, r050 = state.balance * 0.005, r100 = state.balance * 0.01;
    document.getElementById('list025').innerHTML = distances.map(d => `<div class="flex justify-between"><span>${d} pt</span><span>${calcLots(r025, d).toFixed(2)}</span></div>`).join('');
    document.getElementById('list050').innerHTML = distances.map(d => `<div class="flex justify-between"><span>${d} pt</span><span>${calcLots(r050, d).toFixed(2)}</span></div>`).join('');
    document.getElementById('list100').innerHTML = distances.map(d => `<div class="flex justify-between"><span>${d} pt</span><span>${calcLots(r100, d).toFixed(2)}</span></div>`).join('');

    document.getElementById('p4DdLimit').textContent = fmt(state.milestoneBase * 0.02);
    document.getElementById('p4Target1').textContent = fmt(state.milestoneBase * 0.01);
    document.getElementById('p4RiskDollar').textContent = fmt(activeRiskDollar);
    document.getElementById('p4NextRiskPct').textContent = activeRiskPctActual.toFixed(2) + '%';
    document.getElementById('p4DailyPnl').textContent = fmt(realizedDailyPnl);
    document.getElementById('p4Streak').textContent = `${state.winStreak}W / ${state.lossStreak}L`;
    document.getElementById('p4TradeCounter').textContent = `${state.dailyTrades} TAKEN (UNLIMITED)`;
    document.getElementById('p5CountBadge').textContent = `${state.dailyTrades} TRADES • NO CAP`;
    document.getElementById('defHeader').textContent = `${state.stopPts} POINT STOP // BULLETS LEFT: ${state.bulletsLeft}`;
    document.getElementById('defDistLabel').textContent = `DIST: ${state.stopPts} pts`;
    document.getElementById('b1Dollar').textContent = fmt(b1Cash); document.getElementById('b1Lots').textContent = calcLots(b1Cash, state.stopPts).toFixed(2) + ' lots';
    document.getElementById('b2Dollar').textContent = fmt(b2Cash); document.getElementById('b2Lots').textContent = calcLots(b2Cash, state.stopPts).toFixed(2) + ' lots';
    document.getElementById('b3Dollar').textContent = fmt(b3Cash); document.getElementById('b3Lots').textContent = calcLots(b3Cash, state.stopPts).toFixed(2) + ' lots';
    document.getElementById('defGrossGain').textContent = fmt(peakIntradayProfit);
    document.getElementById('defRetFloor').textContent = fmt(floor50);
    document.getElementById('defAvailBuf').textContent = fmt(profitAllowance);
    document.getElementById('mt5AutoLots').textContent = activeLot.toFixed(2);
    document.getElementById('mt5OrderFeedback').textContent = `SL: ${state.stopPts}.0 pts • Risk: ${fmt(activeRiskDollar)}`;

    document.getElementById('miniStopGrid').innerHTML = distances.map(d => {
        const active = d === state.stopPts ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold' : 'border-slate-800 bg-slate-950/70 text-slate-400';
        const refCash = realizedProfitLocked ? b1Cash : nextRiskDollarStandard;
        return `<button onclick="syncStop(${d})" class="rounded border px-1.5 py-1 text-center ${active}">${d}pt<br>${calcLots(refCash, d).toFixed(2)}</button>`;
    }).join('');

    document.getElementById('pnlLedgerBody').innerHTML = state.ledger.slice(0, 10).map(row => `
        <tr class="border-b border-slate-900">
            <td>#${row.id}</td><td>${row.date}</td><td>${fmt(Number(row.gross))}</td><td>$0.00</td>
            <td>${fmt(Number(row.net))}</td><td>${fmt(Number(row.bal))}</td><td>${fmt(Number(row.peak))}</td>
            <td>${fmt(Number(row.daily))}</td><td>${fmt(Number(row.riskDollar))}</td><td>${row.alert || ''}</td>
        </tr>
    `).join('');

    const chrono = [...state.ledger].reverse();
    mt5ExecChart.data.labels = ['Base', ...chrono.map(r => '#' + r.id)];
    mt5ExecChart.data.datasets[0].data = [state.baseline, ...chrono.map(r => Number(r.bal))];
    mt5ExecChart.update('none');

    const p6Card = document.getElementById('panel6Card');
    document.getElementById('p4MatrixLockOverlay').classList.toggle('hidden', !realizedProfitLocked);
    if (realizedProfitLocked && !prevProfitLocked) {
        p6Card.classList.remove('defense-glow-3x'); void p6Card.offsetWidth; p6Card.classList.add('defense-glow-3x');
        playProfitLockChime();
    }
    prevProfitLocked = realizedProfitLocked;

    const btnBuy = document.getElementById('btnMt5Buy'), btnSell = document.getElementById('btnMt5Sell');
    document.getElementById('mt5JamOverlay').classList.toggle('hidden', !state.halted);
    document.getElementById('defenseJamOverlay').classList.toggle('hidden', !state.halted);
    btnBuy.disabled = btnSell.disabled = state.halted;
    if (state.halted) document.getElementById('jamReasonText').textContent = state.jamReason;
}

async function queueMt5Order(side) {
    if (state.halted) return;
    const lots = parseFloat(document.getElementById('mt5AutoLots').textContent);
    if (lots <= 0) return;
    const fb = document.getElementById('mt5OrderFeedback');
    fb.textContent = `Sending ${side} ${lots.toFixed(2)} lots...`;
    try {
        const res = await fetch(`${SB_URL}/rest/v1/mt5_commands`, {
            method: 'POST',
            headers: { apikey: SB_ANON, Authorization: `Bearer ${SB_ANON}`, 'Content-Type': 'application/json' },
            body: JSON.stringify({ account_id: ACCOUNT_ID, symbol: 'XAUUSD', side, lots, stop_pts: state.stopPts, status: 'PENDING' })
        });
        fb.textContent = res.ok ? `QUEUED: ${side} ${lots.toFixed(2)} lots` : 'Queue error — check Supabase';
    } catch (e) { fb.textContent = 'Network error queuing order'; }
}

function applyDbRowToState(row) {
    if (!row) return;
    Object.assign(state, {
        commPerLot: Number(row.comm_per_lot) || 0, baseline: Number(row.baseline), milestoneBase: Number(row.milestone_base),
        balance: Number(row.balance), peakEquity: Number(row.peak_equity), dailyPnl: Number(row.daily_pnl),
        riskModePct: Number(row.risk_mode_pct), winStreak: Number(row.win_streak), lossStreak: Number(row.loss_streak),
        dailyTrades: Number(row.daily_trades), bulletsLeft: Number(row.bullets_left), profitLocked: Boolean(row.profit_locked),
        halted: Boolean(row.halted), jamReason: String(row.jam_reason || ''), stopPts: Number(row.stop_pts) || 3,
        openPositions: Array.isArray(row.open_positions_json) ? row.open_positions_json : [],
        ledger: Array.isArray(row.ledger_json) ? row.ledger_json : []
    });
    document.getElementById('defStopSelect').value = String(state.stopPts);
    const ageSec = (Date.now() - new Date(row.updated_at).getTime()) / 1000;
    const bridgeBadge = document.getElementById('mt5BridgeStatus');
    bridgeBadge.textContent = ageSec < 30 ? '● ELEV8-DEMO2 MT5 LIVE' : '● DB SYNCED';
    mt5LiveTickActive = ageSec < 30;
    recalculateAll();
}

async function pollAccountState() {
    try {
        const res = await fetch(`${SB_URL}/rest/v1/account_state?account_id=eq.${ACCOUNT_ID}&select=*`, {
            headers: { apikey: SB_ANON, Authorization: `Bearer ${SB_ANON}` }
        });
        if (!res.ok) return;
        const rows = await res.json();
        if (Array.isArray(rows) && rows.length > 0) applyDbRowToState(rows.at(0));
    } catch (e) {}
}
pollAccountState();
setInterval(pollAccountState, 5000);

if (window.supabase && window.supabase.createClient) {
    const sbClient = window.supabase.createClient(SB_URL, SB_ANON);
    sbClient.channel('quantum-realtime-all')
        .on('postgres_changes', { event: '*', schema: 'public', table: 'tv_indicators' }, (payload) => {
            const row = payload.new;
            if (row && Number(row.id) === (TF_ROW_MAP[currentTf] || 1) && Number(row.adx) > 0) {
                tvSyncedActive = true;
                renderFromTvWebhook(row);
            }
        })
        .on('postgres_changes', { event: '*', schema: 'public', table: 'account_state' }, (payload) => {
            if (payload.new && payload.new.account_id === ACCOUNT_ID) applyDbRowToState(payload.new);
        })
        .subscribe();
}
recalculateAll();
</script>
</body>
</html>
"""

page_code = (
    page_code.replace("__SB_URL__", SB_URL)
    .replace("__SB_ANON__", SB_ANON)
    .replace("__TW_URL__", TW_URL)
    .replace("__CJ_URL__", CJ_URL)
    .replace("__LWC_URL__", LWC_URL)
    .replace("__SB_JS_URL__", SB_JS_URL)
    .replace("__GF_URL__", GF_URL)
)

components.html(page_code, height=1480, scrolling=True)
