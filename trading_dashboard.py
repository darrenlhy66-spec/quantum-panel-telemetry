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
        --purple: #b537f2;
        --pink: #ff2a6d;
        --emerald: #10b981;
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
        height: 12px;
        background: #0f172a;
        border-left: 1px solid #1e293b;
        border-right: 1px solid #1e293b;
        cursor: ns-resize;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: background 0.15s;
        user-select: none;
        touch-action: none;
    }
    .drag-divider:hover, .drag-divider.active-drag { background: rgba(0, 240, 255, 0.35); }
    .drag-divider::after {
        content: '•••';
        font-size: 10px;
        line-height: 1;
        letter-spacing: 4px;
        color: #00f0ff;
    }
    body.is-dragging * { cursor: ns-resize !important; }
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.3); border-radius: 4px; }
</style>
</head>
<body class="flex flex-col min-h-screen w-full p-3 gap-3">

    <!-- TOP COMMAND BAR -->
    <header class="glass-panel px-4 py-2.5 flex flex-col gap-2 shrink-0">
        <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-3">
                <div class="w-8 h-8 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.25)] shrink-0">
                    <span class="text-cyan-400 font-orbitron font-bold text-xs">Q//T</span>
                </div>
                <div>
                    <div class="flex flex-wrap items-center gap-2">
                        <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // MT5 &amp; RISK TELEMETRY HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">💡 PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">PANEL 1: UNIFIED SYNC TF + REAL-TIME GOLD STREAM + CHOP(12) + MTS-ALL • MYT <span id="mytClock" class="text-cyan-300">--:--:--</span></p>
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
                <button id="simExecBtn" onclick="resolveMt5Trade()" class="px-2.5 py-0.5 rounded bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-bold transition">⚡ RESOLVE DEAL</button>
                <button onclick="resetState()" class="px-2 py-0.5 rounded bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400 transition">RESET SESSION</button>
            </div>
        </div>
    </header>

    <!-- ROW 1: PANEL 1 + PANEL 2 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel p-3.5 md:col-span-8 flex flex-col justify-between gap-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex items-center gap-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // INDICATOR ANALYSIS CHART</span>
                    <span id="wsStatusBadge" class="text-[9px] font-mono-tech text-emerald-400 font-bold">● CONNECTING STREAM...</span>
                    <span class="text-[9px] font-mono-tech px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300">CHOP <strong id="p1ChopPill">--.--</strong></span>
                </div>
                <div class="flex flex-wrap items-center gap-1 font-mono-tech text-[9px]">
                    <span class="text-slate-400 mr-1">SYNC TF:</span>
                    <button id="tfBtn1m" onclick="changeTimeframe('1m', '1')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">1m</button>
                    <button id="tfBtn5m" onclick="changeTimeframe('5m', '5')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">5m</button>
                    <button id="tfBtn15m" onclick="changeTimeframe('15m', '15')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">15m</button>
                    <button id="tfBtn30m" onclick="changeTimeframe('30m', '30')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">30m</button>
                    <button id="tfBtn1h" onclick="changeTimeframe('1h', '60')" class="px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold">1h</button>
                    <button id="tfBtn4h" onclick="changeTimeframe('4h', '240')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">4h</button>
                    <button id="tfBtn1d" onclick="changeTimeframe('1d', '1D')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">1D</button>
                    <span class="text-slate-700">|</span>
                    <button onclick="setPanePreset('candles')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">MAX CANDLES</button>
                    <button onclick="setPanePreset('balanced')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-cyan-400/50 text-cyan-300">BALANCED</button>
                    <button onclick="setPanePreset('indicators')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">STRETCH INDS</button>
                </div>
            </div>

            <div class="flex flex-col rounded-lg border border-slate-800 overflow-hidden bg-[#0d1117]">
                <div id="tvPaneBox" style="height: 300px;" class="w-full">
                    <div id="tv_clean_chart" style="width:100%; height:100%;"></div>
                </div>
                <div id="dragBar1" onmousedown="startDrag(event, 'tvPaneBox', 'chopPaneBox', 'dragBar1')" ontouchstart="startDrag(event, 'tvPaneBox', 'chopPaneBox', 'dragBar1')" class="drag-divider"></div>
                <div id="chopPaneBox" style="height: 85px;" class="w-full bg-black p-1">
                    <div class="flex justify-between text-[8px] font-mono-tech text-slate-400 px-1">
                        <span>CHOP (12, 0) <strong id="p1ChopVal" class="text-white">--.--</strong> <span id="p1ChopStateTag">(Transition)</span></span>
                        <span>61.8 Upper • 50.0 Mid • 38.2 Lower</span>
                    </div>
                    <div class="h-14"><canvas id="chop12Canvas"></canvas></div>
                </div>
                <div id="dragBar2" onmousedown="startDrag(event, 'chopPaneBox', 'mtsPaneBox', 'dragBar2')" ontouchstart="startDrag(event, 'chopPaneBox', 'mtsPaneBox', 'dragBar2')" class="drag-divider"></div>
                <div id="mtsPaneBox" style="height: 95px;" class="w-full bg-black p-1">
                    <div class="flex justify-between text-[8px] font-mono-tech text-slate-400 px-1">
                        <span id="mtsStatusLine">MTS-ALL --.-- --.-- --.-- --.-- --.-- --.--</span>
                        <span>DI+ • DI- • ADX</span>
                    </div>
                    <div class="h-16"><canvas id="mtsAllCanvas"></canvas></div>
                </div>
            </div>

            <div class="overflow-x-auto rounded border border-slate-800 bg-slate-950/80 font-mono-tech text-[8.5px]">
                <table class="w-full text-left border-collapse">
                    <tbody class="divide-y divide-slate-800/80">
                        <tr>
                            <td id="tblCross" class="p-1 text-emerald-400 font-bold">Bullish Cross: DI+ ↑ above DI-</td>
                            <td class="p-1">Vol: Normal</td><td id="tblVrState" class="p-1">VR: Mean-Rev</td>
                            <td id="tblHurstState" class="p-1">Hurst: Mean-Rev</td><td id="tblChopState" class="p-1 text-amber-300">CHOP: Transition</td>
                        </tr>
                        <tr class="text-slate-400">
                            <td id="tblAdx" class="p-1">ADX --.- | Weak</td>
                            <td id="tblAtr" class="p-1">ATR 14: --.--</td><td id="tblVrVal" class="p-1">VR --.--</td>
                            <td id="tblHurstVal" class="p-1">H --.--</td><td id="tblChopVal" class="p-1">CHOP --.--</td>
                        </tr>
                        <tr class="text-slate-400">
                            <td id="tblDi" class="p-1">DI+ --.- | DI- --.-</td>
                            <td id="tblRatio" class="p-1">Ratio: --.--x</td><td id="tblEr" class="p-1">ER --.-- (--%)</td>
                            <td class="p-1">&lt;0.35 MR | &gt;0.65 TR</td><td class="p-1">&lt;38.2 TR | &gt;61.8 CH</td>
                        </tr>
                        <tr class="text-slate-400">
                            <td id="tblSlope" class="p-1">Slope --.---</td>
                            <td id="tblMult" class="p-1">Mult: --.--</td><td class="p-1">q=5 | ER=10</td>
                            <td class="p-1">Lag 2/10</td><td class="p-1">Len 14</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <section class="glass-panel md:col-span-4 p-3.5 flex flex-col justify-between gap-2">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 2 // ACCOUNT MATH</span>
                    <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
                </div>
                <table class="w-full text-left font-mono-tech text-[10.5px] border-collapse">
                    <thead>
                        <tr class="border-b border-slate-800 text-slate-500 text-[9px]">
                            <th class="py-1.5">VARIABLE</th><th class="py-1.5 text-right">VALUE</th><th class="py-1.5 text-right">RULE</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-900">
                        <tr><td class="py-1">BASELINE</td><td id="p2Base" class="text-right">$100,000.00</td><td class="text-right text-slate-400">Rule 1.1</td></tr>
                        <tr><td class="py-1">CURRENT EQUITY</td><td id="p2CurEq" class="text-right text-white">$101,044.20</td><td class="text-right text-slate-400">Live Bal</td></tr>
                        <tr><td class="py-1">PEAK EQUITY</td><td id="p2PeakEq" class="text-right text-cyan-300">$101,044.20</td><td class="text-right text-slate-400">HWM</td></tr>
                        <tr><td class="py-1">BANKED PROFIT</td><td id="p2Banked" class="text-right text-emerald-400">$1,044.20</td><td class="text-right text-slate-400">Gains</td></tr>
                        <tr><td class="py-1">50% FLOOR</td><td id="p2Floor" class="text-right text-amber-300">$522.10</td><td class="text-right text-slate-400">Rule 3.1</td></tr>
                        <tr><td class="py-1">ALLOWANCE</td><td id="p2Allowance" class="text-right text-cyan-300">$522.10</td><td class="text-right text-slate-400">Buffer</td></tr>
                        <tr><td class="py-1">BRACKET CAP</td><td id="p2BracketCap" class="text-right text-white">$500.00</td><td class="text-right text-slate-400">Rule 3.4</td></tr>
                        <tr><td class="py-1">LOW TRIGGER</td><td id="p2LowTrigger" class="text-right text-rose-400">$130.53</td><td class="text-right text-slate-400">Rule 3.2</td></tr>
                    </tbody>
                </table>
            </div>
            <div class="grid grid-cols-2 gap-2 font-mono-tech text-[10px] bg-slate-950/80 border border-slate-800 rounded p-2.5">
                <div><span class="text-slate-500 text-[9px] block">EQUITY TIER</span><strong class="text-cyan-300">$100k – $105k</strong></div>
                <div><span class="text-slate-500 text-[9px] block">NEXT TIER UP</span><strong class="text-purple-300">$105,000 ($525)</strong></div>
            </div>
        </section>
    </div>

    <!-- ROW 2: PANEL 3 + PANEL 4 -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-3">
        <section class="glass-panel lg:col-span-5 p-3.5 relative overflow-hidden flex flex-col gap-2.5">
            <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center backdrop-blur-sm">
                <div class="text-rose-300 font-orbitron text-xs font-bold mb-1">⛔ SYSTEM JAMMED // CIRCUIT BREAKER ACTIVE</div>
                <div id="jamReasonText" class="text-[10px] font-mono-tech text-slate-200 mb-3">RULE 2.2 BREACHED</div>
                <button onclick="resetState()" class="px-3 py-1 rounded bg-rose-500/30 border border-rose-400 text-white font-mono-tech text-[10px] font-bold">SIMULATE NEXT SESSION RESET</button>
            </div>
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-cyan-300">PANEL 3 // MT5 EXECUTION &amp; CIRCUIT BREAKER</span>
                <span class="text-[9px] font-mono-tech text-emerald-400">● LINKED TO PANELS 2, 4, 5, 6</span>
            </div>
            <div class="h-36 bg-slate-950/80 rounded-lg border border-slate-800 p-1.5">
                <canvas id="mt5ExecChart"></canvas>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-center">
                <button id="btnMt5Sell" onclick="resolveMt5Trade()" class="p-2 rounded-lg bg-rose-500/15 border border-rose-500/40 hover:bg-rose-500/25">
                    <div class="text-[9px] text-rose-300">MT5 SELL (BID)</div>
                    <div id="mt5Bid" class="text-sm font-bold text-white">3591.34</div>
                </button>
                <div class="p-2 rounded-lg bg-slate-950/80 border border-cyan-500/40 flex flex-col justify-center">
                    <div class="text-[9px] text-cyan-300">AUTO-SIZED LOTS</div>
                    <div id="mt5AutoLots" class="text-sm font-bold text-white">0.42</div>
                </div>
                <button id="btnMt5Buy" onclick="resolveMt5Trade()" class="p-2 rounded-lg bg-emerald-500/15 border border-emerald-500/40 hover:bg-emerald-500/25">
                    <div class="text-[9px] text-emerald-300">MT5 BUY (ASK)</div>
                    <div id="mt5Ask" class="text-sm font-bold text-white">3591.64</div>
                </button>
            </div>
            <div class="flex justify-between font-mono-tech text-[9.5px] text-slate-400">
                <span>SYMBOL: <strong class="text-white">XAUUSD.M1</strong></span>
                <span>AUTO-COMMISSION: <strong class="text-amber-300">$8.88/lot</strong></span>
                <span>GATEKEEPER: <strong id="mt5GateStatus" class="text-emerald-400">ARMED (OPEN)</strong></span>
            </div>
        </section>

        <section class="glass-panel lg:col-span-7 p-3.5 flex flex-col gap-2.5">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-purple-300">PANEL 4 // RISK TELEMETRY (AUTO-FORMULA)</span>
                <span class="font-mono-tech text-[10px] text-slate-300">BAL: <strong id="p4Bal" class="text-white">$101,044.20</strong></span>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px]">
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-amber-300 font-bold mb-1">0.25% RISK</div>
                    <div id="list025" class="space-y-0.5 text-slate-300"></div>
                </div>
                <div class="bg-slate-950/75 border border-cyan-500/40 rounded p-2">
                    <div class="text-cyan-300 font-bold mb-1">0.50% RISK</div>
                    <div id="list050" class="space-y-0.5 text-slate-300"></div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-purple-300 font-bold mb-1">1.00% RISK</div>
                    <div id="list100" class="space-y-0.5 text-slate-300"></div>
                </div>
            </div>
            <div class="grid grid-cols-3 sm:grid-cols-6 gap-2 font-mono-tech text-[9.5px] bg-slate-950/80 border border-slate-800 rounded p-2">
                <div><span class="text-slate-500 block">Daily DD Limit</span><span id="p4DdLimit" class="text-rose-400">$2,000.00</span></div>
                <div><span class="text-slate-500 block">1% Target</span><span id="p4Target1" class="text-emerald-400">$1,000.00</span></div>
                <div><span class="text-slate-500 block">Risk ($)</span><span id="p4RiskDollar" class="text-white">$500.00</span></div>
                <div><span class="text-slate-500 block">Next Risk %</span><span id="p4NextRiskPct" class="text-cyan-300">0.49%</span></div>
                <div><span class="text-slate-500 block">Daily PnL</span><span id="p4DailyPnl" class="text-emerald-400">$1,044.20</span></div>
                <div><span class="text-slate-500 block">Streak</span><span id="p4Streak" class="text-white">1W / 0L</span></div>
            </div>
            <div class="flex items-center justify-between bg-emerald-500/10 border border-emerald-500/30 rounded px-3 py-2 font-mono-tech text-[10px]">
                <div>
                    <span id="p4SysHeadline" class="font-bold text-emerald-300">💡 PROFIT LOCK: Target Hit</span>
                    <span id="p4SysSub" class="text-slate-300 ml-2">✅ +1% Target Reached! ➡️ 💠 Defense Telemetry</span>
                </div>
                <span id="p4TradeCounter" class="text-cyan-300 font-bold">1 / 3 USED</span>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 5 + PANEL 6 -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-3">
        <section class="glass-panel lg:col-span-7 p-3.5 flex flex-col gap-2">
            <div class="flex items-center justify-between">
                <div>
                    <div class="font-orbitron text-xs font-bold text-emerald-300">PANEL 5 // AUTOLOGGED PNL LEDGER</div>
                    <div class="text-[9.5px] font-mono-tech text-slate-400">Auto-synced from deals + fees • Max 10 recent trades</div>
                </div>
                <span id="p5CountBadge" class="text-[9.5px] font-mono-tech px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300">1 / 3 TRADES</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-[10px] font-mono-tech">
                    <thead>
                        <tr class="text-slate-500 border-b border-slate-800 text-left">
                            <th class="py-1 pr-2">#</th><th class="py-1 pr-2">Date</th><th class="py-1 pr-2">Gross</th>
                            <th class="py-1 pr-2">Fees</th><th class="py-1 pr-2">Net PnL</th><th class="py-1 pr-2">Balance</th>
                            <th class="py-1 pr-2">Peak</th><th class="py-1 pr-2">Daily PnL</th><th class="py-1 pr-2">Risk ($)</th>
                            <th class="py-1">System Action / Alert</th>
                        </tr>
                    </thead>
                    <tbody id="pnlLedgerBody" class="divide-y divide-slate-900"></tbody>
                </table>
            </div>
        </section>

        <section class="glass-panel lg:col-span-5 p-3.5 relative overflow-hidden flex flex-col gap-2.5">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex items-center justify-center p-4 font-mono-tech text-xs font-bold text-rose-200">
                🔒 DEFENSE MATRIX LOCKED — SESSION HALTED
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                    <div id="defHeader" class="font-orbitron text-xs font-bold text-purple-300">3 POINT STOP // BULLETS LEFT: 3</div>
                    <div class="text-[9px] font-mono-tech text-slate-400">DIST: <strong id="defDistLabel" class="text-white">3 pts</strong> • Pip Val: $100</div>
                </div>
                <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-purple-500/40 rounded px-2 py-0.5 font-mono-tech text-[10px] text-purple-200">
                    <option value="1">1 pt stop</option><option value="2">2 pt stop</option><option value="3" selected>3 pt stop</option>
                    <option value="4">4 pt stop</option><option value="5">5 pt stop</option><option value="6">6 pt stop</option>
                    <option value="7">7 pt stop</option><option value="8">8 pt stop</option><option value="9">9 pt stop</option><option value="10">10 pt stop</option>
                </select>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px]">
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 1 (25% Buffer)</div>
                    <div id="b1Dollar" class="text-white font-bold">$130.53</div>
                    <div id="b1Lots" class="text-cyan-300">0.42 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 2 (25% Buffer)</div>
                    <div id="b2Dollar" class="text-white font-bold">$130.53</div>
                    <div id="b2Lots" class="text-cyan-300">0.42 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 3 (50% Buffer)</div>
                    <div id="b3Dollar" class="text-white font-bold">$261.05</div>
                    <div id="b3Lots" class="text-purple-300">0.84 lots</div>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px] bg-slate-950/80 border border-slate-800 rounded p-2">
                <div><span class="text-slate-500 text-[9px] block">TODAY'S GROSS GAIN</span><span id="defGrossGain" class="text-emerald-400">$1,044.20</span></div>
                <div><span class="text-slate-500 text-[9px] block">50% RETENTION FLOOR</span><span id="defRetFloor" class="text-amber-300">$522.10</span></div>
                <div><span class="text-slate-500 text-[9px] block">AVAILABLE BUFFER</span><span id="defAvailBuf" class="text-cyan-300">$522.10</span></div>
            </div>
            <div id="miniStopGrid" class="grid grid-cols-5 gap-1 font-mono-tech text-[9px]"></div>
        </section>
    </div>

    <!-- RULE FOOTER -->
    <footer class="grid grid-cols-2 lg:grid-cols-4 gap-2 font-mono-tech text-[10px]">
        <div class="glass-panel p-2.5"><div class="text-cyan-300 font-bold">RULE 1.2 / 1.3</div><div class="text-slate-400">3L → 0.25%; 2W → 0.50%</div></div>
        <div class="glass-panel p-2.5"><div class="text-emerald-300 font-bold">RULE 2.1 LOCK</div><div class="text-slate-400">+1% sets +0.5% floor</div></div>
        <div class="glass-panel p-2.5"><div class="text-purple-300 font-bold">MAX 3 SETUPS</div><div class="text-slate-400">Locks after 3 daily trades</div></div>
        <div class="glass-panel p-2.5"><div class="text-rose-300 font-bold">RULE 2.2 JAM</div><div class="text-slate-400">-2% shuts down panel</div></div>
    </footer>

<script>
function renderTradingView(tvInterval) {
    const el = document.getElementById('tv_clean_chart');
    if (!el) return;
    el.innerHTML = '';
    if (typeof TradingView !== 'undefined' && TradingView.widget) {
        new TradingView.widget({
            autosize: true, symbol: 'PEPPERSTONE:XAUUSD', interval: tvInterval,
            timezone: 'Asia/Kuala_Lumpur', theme: 'dark', style: '1', locale: 'en',
            backgroundColor: '#0d1117', gridColor: 'rgba(255, 255, 255, 0.04)',
            hide_top_toolbar: true, hide_side_toolbar: false, hide_legend: false,
            allow_symbol_change: false, save_image: true, withdateranges: true,
            container_id: 'tv_clean_chart'
        });
    }
}
renderTradingView('60');

setInterval(() => {
    const now = new Date();
    document.getElementById('mytClock').textContent = now.toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur' });
}, 1000);

function setPanePreset(mode) {
    const tv = document.getElementById('tvPaneBox');
    const chop = document.getElementById('chopPaneBox');
    const mts = document.getElementById('mtsPaneBox');
    if (mode === 'candles') { tv.style.height = '490px'; chop.style.height = '50px'; mts.style.height = '50px'; }
    else if (mode === 'indicators') { tv.style.height = '220px'; chop.style.height = '170px'; mts.style.height = '210px'; }
    else { tv.style.height = '300px'; chop.style.height = '85px'; mts.style.height = '95px'; }
    chopChart.resize();
    mtsChart.resize();
}

function startDrag(e, topId, botId, barId) {
    e.preventDefault();
    document.body.classList.add('is-dragging');
    const barEl = document.getElementById(barId);
    if (barEl) barEl.classList.add('active-drag');
    const topEl = document.getElementById(topId);
    const botEl = document.getElementById(botId);
    const startY = e.touches ? e.touches[0].clientY : e.clientY;
    const startTopH = topEl.offsetHeight, startBotH = botEl.offsetHeight;
    function onMove(ev) {
        const curY = ev.touches ? ev.touches[0].clientY : ev.clientY;
        const total = startTopH + startBotH;
        const newTop = Math.max(45, Math.min(total - 45, startTopH + (curY - startY)));
        topEl.style.height = newTop + 'px';
        botEl.style.height = (total - newTop) + 'px';
        chopChart.resize();
        mtsChart.resize();
    }
    function onEnd() {
        document.body.classList.remove('is-dragging');
        if (barEl) barEl.classList.remove('active-drag');
        window.removeEventListener('mousemove', onMove); window.removeEventListener('mouseup', onEnd);
        window.removeEventListener('touchmove', onMove); window.removeEventListener('touchend', onEnd);
    }
    window.addEventListener('mousemove', onMove); window.addEventListener('mouseup', onEnd);
    window.addEventListener('touchmove', onMove, { passive: false }); window.addEventListener('touchend', onEnd);
}

let liveBars = [];
let goldSocket = null;

const chopChart = new Chart(document.getElementById('chop12Canvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            { data: [], borderColor: '#d1d4dc', borderWidth: 1.5, tension: 0.2, pointRadius: 0 },
            { data: [], borderColor: '#787b86', borderWidth: 1, borderDash: [3, 3], pointRadius: 0 },
            { data: [], borderColor: '#787b86', borderWidth: 1, borderDash: [3, 3], fill: '-1', backgroundColor: 'rgba(33, 150, 243, 0.14)', pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } },
        scales: { x: { display: false }, y: { position: 'right', min: 15, max: 80, grid: { color: '#131722' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, stepSize: 20 } } }
    }
});

const mtsChart = new Chart(document.getElementById('mtsAllCanvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            { data: [], borderColor: '#2962ff', borderWidth: 1.5, tension: 0.3, pointRadius: 0 },
            { data: [], borderColor: '#ff9800', borderWidth: 1.5, tension: 0.3, pointRadius: 0 },
            { data: [], borderColor: '#f23645', borderWidth: 1.7, tension: 0.3, pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: '#131722' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, maxRotation: 0, autoSkip: true, maxTicksLimit: 8 } },
            y: { position: 'right', min: 80, max: 100, grid: { color: '#131722' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, stepSize: 10 } }
        }
    }
});

function rmaJS(arr, len) {
    const out = [arr[0]];
    const a = 1.0 / len;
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
    const m = vals.reduce((a, b) => a + b, 0) / vals.length;
    return vals.reduce((acc, v) => acc + Math.pow(v - m, 2), 0) / Math.max(1, vals.length - 1);
}

function runPineMathOnBars(bars) {
    if (!bars || bars.length < 60) return;
    const n = bars.length;
    const high = bars.map(b => b.h), low = bars.map(b => b.l), close = bars.map(b => b.c), times = bars.map(b => b.t);
    const tr = [high[0] - low[0]];
    for (let i = 1; i < n; i++) tr.push(Math.max(high[i] - low[i], Math.abs(high[i] - close[i - 1]), Math.abs(low[i] - close[i - 1])));
    const plusDM = [0], minusDM = [0];
    for (let i = 1; i < n; i++) {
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
    const ratioMult = atrAvg[n - 1] ? rawAtr[n - 1] / atrAvg[n - 1] : 1.0;
    const multAtr = ratioMult * rawAtr[n - 1];

    const logR1 = [], logRq = [];
    for (let i = 1; i < n; i++) logR1.push(Math.log(close[i] / close[i - 1]));
    for (let i = 5; i < n; i++) logRq.push(Math.log(close[i] / close[i - 5]));
    const var1 = sampleVar(logR1.slice(-50)), varq = sampleVar(logRq.slice(-50));
    const vr = var1 > 0 ? (varq / (var1 * 5.0)) : 1.0;

    const priceChg = Math.abs(close[n - 1] - close[n - 11]);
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
    const chop12 = calcChop(12), chop14 = calcChop(14), tail = 32, tLabels = times.slice(-tail);

    chopChart.data.labels = tLabels;
    chopChart.data.datasets[0].data = chop12.slice(-tail).map(v => +v.toFixed(2));
    chopChart.data.datasets[1].data = Array(tail).fill(61.8);
    chopChart.data.datasets[2].data = Array(tail).fill(38.2);
    chopChart.update('none');

    mtsChart.data.labels = tLabels;
    mtsChart.data.datasets[0].data = diPlus.slice(-tail).map(v => +(80 + (v / 100) * 20).toFixed(2));
    mtsChart.data.datasets[1].data = diMinus.slice(-tail).map(v => +(80 + (v / 100) * 20).toFixed(2));
    mtsChart.data.datasets[2].data = adx.slice(-tail).map(v => +(80 + (v / 100) * 20).toFixed(2));
    mtsChart.update('none');

    const adxNow = adx[n - 1], adxSlope = adx[n - 1] - adx[n - 2];
    const diPNow = diPlus[n - 1], diMNow = diMinus[n - 1];
    const c12Now = chop12[n - 1], c14Now = chop14[n - 1];

    document.getElementById('p1ChopVal').textContent = c12Now.toFixed(2);
    document.getElementById('p1ChopPill').textContent = c12Now.toFixed(2);
    document.getElementById('p1ChopStateTag').textContent = c12Now >= 61.8 ? '(Choppy)' : (c12Now <= 38.2 ? '(Trending)' : '(Transition)');
    document.getElementById('mtsStatusLine').textContent = `MTS-ALL ${adxNow.toFixed(2)} ${adxSlope.toFixed(2)} ${diPNow.toFixed(2)} ${diMNow.toFixed(2)} ${rawAtr[n - 1].toFixed(2)} ${c14Now.toFixed(2)}`;
    document.getElementById('tblCross').textContent = diPNow >= diMNow ? 'Bullish Cross: DI+ ↑ above DI-' : 'Bearish Cross: DI- ↑ above DI+';
    document.getElementById('tblAdx').textContent = `ADX ${adxNow.toFixed(1)} | ${adxSlope > 0 ? 'Rising' : 'Falling'} | ${adxNow > 25 ? 'Strong' : 'Weak'}`;
    document.getElementById('tblDi').textContent = `DI+ ${diPNow.toFixed(1)} | DI- ${diMNow.toFixed(1)}`;
    document.getElementById('tblSlope').textContent = `Slope ${adxSlope.toFixed(3)} ${adxSlope >= 0 ? '↑' : '↓'}`;
    document.getElementById('tblAtr').textContent = `ATR 14: ${rawAtr[n - 1].toFixed(2)}`;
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
    if (goldSocket) {
        try { goldSocket.close(); } catch (e) {}
        goldSocket = null;
    }
    const badge = document.getElementById('wsStatusBadge');
    badge.textContent = `● LOADING ${tf.toUpperCase()}...`;
    badge.className = 'text-[9px] font-mono-tech text-amber-300 font-bold';
    try {
        const res = await fetch(`https://api.binance.com/api/v3/klines?symbol=PAXGUSDT&interval=${tf}&limit=500`);
        const klines = await res.json();
        liveBars = klines.map(k => {
            const d = new Date(k[0]);
            const tStr = d.toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' });
            return { openTime: k[0], t: tStr, h: parseFloat(k[2]), l: parseFloat(k[3]), c: parseFloat(k[4]) };
        });
        runPineMathOnBars(liveBars);
        goldSocket = new WebSocket(`wss://stream.binance.com:9443/ws/paxgusdt@kline_${tf}`);
        goldSocket.onopen = () => {
            badge.textContent = `● LIVE WS (${tf.toUpperCase()})`;
            badge.className = 'text-[9px] font-mono-tech text-emerald-400 font-bold';
        };
        goldSocket.onmessage = (event) => {
            const msg = JSON.parse(event.data);
            if (!msg.k || liveBars.length < 60) return;
            const k = msg.k;
            const d = new Date(k.t);
            const tStr = d.toLocaleTimeString('en-GB', { timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' });
            const barObj = { openTime: k.t, t: tStr, h: parseFloat(k.h), l: parseFloat(k.l), c: parseFloat(k.c) };
            if (liveBars[liveBars.length - 1].openTime === k.t) liveBars[liveBars.length - 1] = barObj;
            else { liveBars.push(barObj); if (liveBars.length > 500) liveBars.shift(); }
            runPineMathOnBars(liveBars);
            document.getElementById('mt5Bid').textContent = barObj.c.toFixed(2);
            document.getElementById('mt5Ask').textContent = (barObj.c + 0.30).toFixed(2);
        };
    } catch (err) {
        badge.textContent = '○ STREAM RETRYING...';
        setTimeout(() => connectLiveGoldStream(tf), 3000);
    }
}

function changeTimeframe(streamTf, tvTf) {
    ['1m', '5m', '15m', '30m', '1h', '4h', '1d'].forEach(id => {
        const btn = document.getElementById('tfBtn' + id);
        if (btn) {
            btn.className = id === streamTf
                ? 'px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold'
                : 'px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400';
        }
    });
    renderTradingView(tvTf);
    connectLiveGoldStream(streamTf);
}

connectLiveGoldStream('1h');

new Chart(document.getElementById('mt5ExecChart').getContext('2d'), {
    type: 'line',
    data: {
        labels: ['07:36','07:37','07:38','07:39','07:40','07:41','07:42'],
        datasets: [{
            label: 'XAUUSD M1', data: [3596.40, 3595.10, 3594.20, 3593.55, 3592.80, 3591.90, 3591.34],
            borderColor: '#00f0ff', backgroundColor: 'rgba(0, 240, 255, 0.12)',
            borderWidth: 2, tension: 0.3, fill: true, pointRadius: 2
        }]
    },
    options: {
        responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } },
            y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } }
        }
    }
});

const COMM_PER_LOT = 8.88, PIP_VALUE = 100.0;
const INITIAL_STATE = () => ({
    baseline: 100000.00, milestoneBase: 100000.00, balance: 101044.20,
    peakEquity: 101044.20, dailyPnl: 1044.20, riskModePct: 0.50,
    winStreak: 1, lossStreak: 0, dailyTrades: 1, bulletsLeft: 3,
    profitLocked: true, halted: false, jamReason: '', stopPts: 3,
    ledger: [{
        id: 1, date: '2026-12-28', gross: 1062.85, fees: -18.65, net: 1044.20,
        bal: 101044.20, peak: 101044.20, daily: 1044.20, riskDollar: 500.00,
        alert: '💡 PROFIT LOCK: Target Hit. 💠 Defense Telemetry.'
    }]
});

let state = INITIAL_STATE();

function fmt(n) {
    const sign = n < 0 ? '-' : '';
    return sign + '$' + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
function calcLots(riskDollar, distPts) {
    if (riskDollar <= 0) return 0;
    return Math.floor((riskDollar / ((distPts * PIP_VALUE) + COMM_PER_LOT)) * 100) / 100;
}
function syncStop(val) {
    state.stopPts = parseInt(val, 10);
    document.getElementById('simStopPts').value = val;
    document.getElementById('defStopSelect').value = val;
    recalculateAll();
}

function recalculateAll() {
    const tierStep = 5000, activeTierBase = Math.floor(state.balance / tierStep) * tierStep;
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
    const nextRiskDollar = state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50;
    const nextRiskPctActual = (nextRiskDollar / state.balance) * 100;
    const bankedProfit = state.balance - state.baseline;
    const floor50 = state.profitLocked && state.dailyPnl > 0 ? state.dailyPnl * 0.50 : 0;
    const profitAllowance = state.profitLocked && state.dailyPnl > 0 ? state.dailyPnl - floor50 : 0;
    const lowBufferTrigger = profitAllowance * 0.25;

    document.getElementById('topEquity').textContent = fmt(state.balance);
    const topDaily = document.getElementById('topDailyPnl');
    topDaily.textContent = (state.dailyPnl >= 0 ? '+' : '') + fmt(state.dailyPnl);
    topDaily.className = 'font-mono-tech text-xs md:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = `${fmt(nextRiskDollar)} (${nextRiskPctActual.toFixed(2)}%)`;

    document.getElementById('p2Base').textContent = fmt(state.baseline);
    document.getElementById('p2CurEq').textContent = fmt(state.balance);
    document.getElementById('p2PeakEq').textContent = fmt(state.peakEquity);
    document.getElementById('p2Banked').textContent = fmt(bankedProfit);
    document.getElementById('p2Floor').textContent = fmt(floor50);
    document.getElementById('p2Allowance').textContent = fmt(profitAllowance);
    document.getElementById('p2BracketCap').textContent = fmt(bracketCap50);
    document.getElementById('p2LowTrigger').textContent = fmt(lowBufferTrigger);
    document.getElementById('p4Bal').textContent = fmt(state.balance);

    const distances = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    const r025 = state.balance * 0.0025, r050 = state.balance * 0.0050, r100 = state.balance * 0.0100;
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

    const activeLot = state.profitLocked ? b1Lot : calcLots(nextRiskDollar, state.stopPts);
    document.getElementById('mt5AutoLots').textContent = activeLot.toFixed(2);

    document.getElementById('miniStopGrid').innerHTML = distances.map(d => {
        const active = d === state.stopPts ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold' : 'border-slate-800 bg-slate-950/70 text-slate-400';
        return `<button onclick="syncStop(${d})" class="border rounded py-1 text-center ${active}"><span class="block">${d}pt</span><span class="text-[7.5px] text-purple-300">${calcLots(b1Cash, d).toFixed(2)}</span></button>`;
    }).join('');

    document.getElementById('pnlLedgerBody').innerHTML = state.ledger.slice(0, 10).map(row => {
        const netCls = row.net >= 0 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold';
        return `<tr><td class="py-1 pr-2">#${row.id}</td><td class="py-1 pr-2 text-slate-400">${row.date}</td><td class="py-1 pr-2">${fmt(row.gross)}</td><td class="py-1 pr-2 text-slate-400">${fmt(row.fees)}</td><td class="py-1 pr-2 ${netCls}">${fmt(row.net)}</td><td class="py-1 pr-2">${fmt(row.bal)}</td><td class="py-1 pr-2">${fmt(row.peak)}</td><td class="py-1 pr-2">${fmt(row.daily)}</td><td class="py-1 pr-2">${fmt(row.riskDollar)}</td><td class="py-1 text-slate-300">${row.alert}</td></tr>`;
    }).join('');

    const jamOverlay = document.getElementById('mt5JamOverlay'), defJamOverlay = document.getElementById('defenseJamOverlay');
    const topBadge = document.getElementById('globalModeBadge'), p2Badge = document.getElementById('p2PassBadge');
    const btnBuy = document.getElementById('btnMt5Buy'), btnSell = document.getElementById('btnMt5Sell'), btnSim = document.getElementById('simExecBtn');

    if (state.halted) {
        jamOverlay.classList.remove('hidden'); defJamOverlay.classList.remove('hidden');
        document.getElementById('jamReasonText').textContent = state.jamReason;
        topBadge.textContent = '⛔ SYSTEM JAMMED // HALTED';
        topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-rose-600/30 border border-rose-500 text-rose-300 font-bold animate-pulse';
        p2Badge.textContent = 'HALTED'; p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-rose-500/20 border border-rose-500 text-rose-300 font-bold';
        document.getElementById('mt5GateStatus').textContent = 'JAMMED (LOCKED)'; document.getElementById('mt5GateStatus').className = 'text-rose-400 font-bold';
        document.getElementById('p4SysHeadline').textContent = '⛔ CIRCUIT BREAKER TRIGGERED'; document.getElementById('p4SysSub').textContent = state.jamReason;
        btnBuy.disabled = true; btnSell.disabled = true; btnSim.disabled = true; btnSim.classList.add('opacity-40', 'pointer-events-none');
    } else {
        jamOverlay.classList.add('hidden'); defJamOverlay.classList.add('hidden');
        btnBuy.disabled = false; btnSell.disabled = false; btnSim.disabled = false; btnSim.classList.remove('opacity-40', 'pointer-events-none');
        document.getElementById('mt5GateStatus').textContent = 'ARMED (OPEN)'; document.getElementById('mt5GateStatus').className = 'text-emerald-400';
        p2Badge.textContent = 'PASS'; p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
        if (state.profitLocked) {
            topBadge.textContent = '💡 PROFIT LOCK: TARGET HIT';
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = '💡 PROFIT LOCK: Target Hit'; document.getElementById('p4SysSub').textContent = '✅ +1% Target Reached! ➡️ 💠 Defense Telemetry';
        } else {
            topBadge.textContent = `STANDARD (${state.riskModePct.toFixed(2)}% RISK)`;
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = 'STANDARD OPERATIONS'; document.getElementById('p4SysSub').textContent = `Sizing at ${state.riskModePct.toFixed(2)}% bracket cap.`;
        }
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
    if (net > 0) {
        state.winStreak += 1; state.lossStreak = 0;
        if (state.riskModePct === 0.25 && state.winStreak >= 2) { state.riskModePct = 0.50; alertText = 'RULE 1.3: 2 Wins -> Restored 0.50% Risk'; }
    } else if (net < 0) {
        state.lossStreak += 1; state.winStreak = 0;
        if (state.lossStreak >= 3 || state.balance < state.baseline) { state.riskModePct = 0.25; alertText = 'RULE 1.2: Scaled Down to 0.25% Risk'; }
    } else {
        alertText = 'RULE 3.3: Breakeven Streak Freeze';
    }

    const target1Pct = state.milestoneBase * 0.01, trailFloor = state.milestoneBase * 0.005;
    if (!state.profitLocked && state.dailyPnl >= target1Pct) { state.profitLocked = true; alertText = '💡 PROFIT LOCK: Target Hit. 💠 Defense Telemetry.'; }
    else if (state.profitLocked && state.dailyPnl <= trailFloor) { state.halted = true; state.jamReason = 'RULE 2.1 TRAILING FLOOR BREACHED (+0.50%). Session Locked Green.'; alertText = '⛔ RULE 2.1: Trailing Floor Hit -> Terminal Jammed'; }
    if (state.dailyPnl <= -(state.milestoneBase * 0.02)) { state.halted = true; state.jamReason = 'RULE 2.2 DAILY LOSS BREAKER (-2.00%) HIT. MT5 & Dashboard Locked.'; alertText = '⛔ RULE 2.2: -2% Daily Breaker -> Terminal Jammed'; }
    const maxTrades = state.riskModePct === 0.25 ? 6 : 3;
    if (!state.halted && state.dailyTrades >= maxTrades) { state.halted = true; state.jamReason = `MAX DAILY SETUPS (${maxTrades}/${maxTrades}) REACHED. Terminal Locked.`; alertText = `⛔ MAX CAP: ${maxTrades} Setups Reached -> Terminal Jammed`; }

    const nextId = state.ledger.length > 0 ? state.ledger[0].id + 1 : 1;
    const dateStr = new Date().toISOString().substring(0, 10);
    state.ledger.unshift({ id: nextId, date: dateStr, gross, fees, net, bal: state.balance, peak: state.peakEquity, daily: state.dailyPnl, riskDollar, alert: alertText });
    recalculateAll();
}

function resetState() {
    state = INITIAL_STATE();
    recalculateAll();
}

recalculateAll();
</script>
</body>
</html>
"""

components.html(dashboard_html, height=1440, scrolling=True)
