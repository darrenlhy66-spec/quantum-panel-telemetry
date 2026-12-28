import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QUANTUM // MTS-ALL & Risk Telemetry Hub",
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
            rgba(15, 23, 42, 0.92) 12px,
            rgba(15, 23, 42, 0.92) 24px
        );
    }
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
                        <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // MTS-ALL &amp; RISK TELEMETRY HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">PANEL 1: MTS-ALL + CHOP(12) NATIVE ENGINE • PANELS 2–6: MT5 LIVE FORMULAS • UTC <span id="utcClock" class="text-cyan-300">--:--:--</span></p>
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
                <span class="text-cyan-400 font-bold">MT5 BRIDGE SIMULATOR:</span>
                <span>Resolve closed MT5 deal → auto-updates Panels 2, 4, 5 &amp; 6</span>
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
                <button id="simExecBtn" onclick="resolveMt5Trade()" class="px-2.5 py-0.5 rounded bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-bold transition">⚡ RESOLVE MT5 DEAL</button>
                <button onclick="resetState()" class="px-2 py-0.5 rounded bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400 transition">RESET SESSION</button>
            </div>
        </div>
    </header>

    <!-- ROW 1: PANEL 1 (MTS-ALL + CHOP 12) + PANEL 2 (ACCOUNT MATH) -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
        <section class="glass-panel p-3.5 flex flex-col gap-2">
            <div class="flex flex-wrap items-center justify-between gap-1">
                <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // MTS-ALL &amp; CHOP(12) TELEMETRY</span>
                <div class="flex items-center gap-1.5 font-mono-tech text-[9px]">
                    <span class="px-1.5 py-0.5 rounded bg-cyan-500/15 border border-cyan-400/40 text-cyan-300">XAUUSD 1H</span>
                    <span id="p1LivePrice" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-emerald-400 font-bold">3,596.18</span>
                </div>
            </div>

            <div class="overflow-x-auto rounded-lg border border-slate-700/80 bg-[#1e222d]">
                <table class="w-full text-left font-mono-tech text-[8.5px] border-collapse">
                    <tbody class="divide-y divide-slate-700/80">
                        <tr class="font-bold">
                            <td id="mtsCross" class="p-1.5 border-r border-slate-700/80 text-white">Bullish Cross: DI+ ↑</td>
                            <td id="mtsVolState" class="p-1.5 border-r border-slate-700/80 text-white">Vol: Normal</td>
                            <td id="mtsVrState" class="p-1.5 border-r border-slate-700/80 text-rose-400">VR: Mean-Rev</td>
                            <td class="p-1.5 border-r border-slate-700/80 text-slate-300">Hurst: Random Walk</td>
                            <td id="mtsChop14Val" class="p-1.5 text-cyan-300">CHOP 48.27</td>
                        </tr>
                        <tr class="text-slate-300">
                            <td class="p-1.5 border-r border-slate-700/80">ADX 30.69 | Rising</td>
                            <td class="p-1.5 border-r border-slate-700/80">ATR 14: 7.26</td>
                            <td class="p-1.5 border-r border-slate-700/80">VR 0.72 • H 0.51</td>
                            <td class="p-1.5 border-r border-slate-700/80">DI+ 35.8 | DI- 25.6</td>
                            <td class="p-1.5">ER 0.42 (42.0%)</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="grid grid-cols-1 gap-2">
                <div class="h-28 bg-slate-950/80 rounded-lg border border-slate-800 p-1.5">
                    <div class="text-[8px] font-mono-tech text-slate-400 mb-0.5">MTS-ALL (SDMI • ATR • VR/ER • HURST)</div>
                    <div class="h-20"><canvas id="mtsChart"></canvas></div>
                </div>
                <div class="h-28 bg-slate-950/80 rounded-lg border border-slate-800 p-1.5">
                    <div class="flex justify-between text-[8px] font-mono-tech text-slate-400 mb-0.5">
                        <span>CHOPPINESS INDEX (LEN 12)</span>
                        <span id="chop12LiveBadge" class="text-cyan-300">CHOP(12): 48.27</span>
                    </div>
                    <div class="h-20"><canvas id="chop12Chart"></canvas></div>
                </div>
            </div>
        </section>

        <section class="glass-panel p-3.5 flex flex-col justify-between">
            <div class="flex items-center justify-between mb-2">
                <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 2 // ACCOUNT MATH OVERVIEW</span>
                <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-left font-mono-tech text-[10.5px] border-collapse">
                    <thead>
                        <tr class="border-b border-slate-800 text-slate-500 text-[9px]">
                            <th class="py-1.5">VARIABLE</th>
                            <th class="py-1.5 text-right">LIVE VALUE</th>
                            <th class="py-1.5 text-right">FORMULA / RULE</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-900">
                        <tr><td class="py-1">BASELINE</td><td class="text-right">$100,000.00</td><td class="text-right text-slate-400">Rule 1.1 Starting Anchor</td></tr>
                        <tr><td class="py-1">CURRENT EQUITY</td><td id="p2CurEq" class="text-right text-white">$101,044.20</td><td class="text-right text-slate-400">Live Balance (Dynamic PnL Sum)</td></tr>
                        <tr><td class="py-1">PEAK EQUITY</td><td id="p2PeakEq" class="text-right text-cyan-300">$101,044.20</td><td class="text-right text-slate-400">All-Time High Watermark</td></tr>
                        <tr><td class="py-1">BANKED PROFIT</td><td id="p2Banked" class="text-right text-emerald-400">$1,044.20</td><td class="text-right text-slate-400">Lifetime Profit (Banked Gains)</td></tr>
                        <tr><td class="py-1">50% PROFIT FLOOR</td><td id="p2Floor" class="text-right text-amber-300">$522.10</td><td class="text-right text-slate-400">Locked Hard Floor (Rule 3.1)</td></tr>
                        <tr><td class="py-1">PROFIT ALLOWANCE</td><td id="p2Allowance" class="text-right text-cyan-300">$522.10</td><td class="text-right text-slate-400">Buffer Left (Cash Above Floor)</td></tr>
                        <tr><td class="py-1">ACTIVE BRACKET CAP</td><td id="p2BracketCap" class="text-right text-white">$500.00</td><td class="text-right text-slate-400">Tier Max ($) (Rule 3.4 Lock)</td></tr>
                        <tr><td class="py-1">LOW BUFFER TRIGGER</td><td id="p2LowTrigger" class="text-right text-rose-400">$130.53</td><td class="text-right text-slate-400">Trigger Point (Rule 3.2)</td></tr>
                    </tbody>
                </table>
            </div>
        </section>
    </div>

    <!-- ROW 2: PANEL 3 (MT5 EXECUTION) + PANEL 4 (RISK TELEMETRY) -->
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
                <span>SYMBOL: XAUUSD.M1</span>
                <span>AUTO-COMMISSION: $8.88/lot</span>
                <span>GATEKEEPER: <span id="mt5GateStatus" class="text-emerald-400">ARMED (OPEN)</span></span>
            </div>
        </section>

        <section class="glass-panel lg:col-span-7 p-3.5 flex flex-col gap-2.5">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold text-purple-300">PANEL 4 // RISK TELEMETRY (AUTO-FORMULA)</span>
                <span class="font-mono-tech text-[10px] text-slate-300">BAL: <span id="p4Bal" class="text-white font-bold">$101,044.20</span></span>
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
                <div><span class="text-slate-500 block">Daily DD Limit</span><span id="p4DdLimit" class="text-rose-400">$2,020.88</span></div>
                <div><span class="text-slate-500 block">1% Target</span><span id="p4Target1" class="text-emerald-400">$1,010.44</span></div>
                <div><span class="text-slate-500 block">Risk ($)</span><span id="p4RiskDollar" class="text-white">$500.00</span></div>
                <div><span class="text-slate-500 block">Next Risk %</span><span id="p4NextRiskPct" class="text-cyan-300">0.49%</span></div>
                <div><span class="text-slate-500 block">Daily PnL</span><span id="p4DailyPnl" class="text-emerald-400">$1,044.20</span></div>
                <div><span class="text-slate-500 block">Streak</span><span id="p4Streak" class="text-white">1W / 0L</span></div>
            </div>
            <div class="flex items-center justify-between bg-emerald-500/10 border border-emerald-500/30 rounded px-3 py-2 font-mono-tech text-[10px]">
                <div>
                    <span id="p4SysHeadline" class="font-bold text-emerald-300">💡 PROFIT LOCK: Target Hit</span>
                    <span id="p4SysSub" class="text-slate-300 ml-2">✅ Target Achieved: +1% Profit Reached! ➡️ 💠 Defense Telemetry</span>
                </div>
                <span id="p4TradeCounter" class="text-cyan-300 font-bold">1 / 3 USED</span>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 5 (LEDGER) + PANEL 6 (DEFENSE MATRIX) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-3">
        <section class="glass-panel lg:col-span-7 p-3.5 flex flex-col gap-2">
            <div class="flex items-center justify-between">
                <div>
                    <div class="font-orbitron text-xs font-bold text-emerald-300">PANEL 5 // AUTOLOGGED PNL LEDGER</div>
                    <div class="text-[9.5px] font-mono-tech text-slate-400">Auto-synced from MT5 deals + fees • Max 10 recent trades</div>
                </div>
                <span id="p5CountBadge" class="text-[9.5px] font-mono-tech px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300">1 / 3 TRADES</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-[10px] font-mono-tech">
                    <thead>
                        <tr class="text-slate-500 border-b border-slate-800 text-left">
                            <th class="py-1 pr-2">#</th><th class="py-1 pr-2">Date</th><th class="py-1 pr-2">Gross</th>
                            <th class="py-1 pr-2">Fees</th><th class="py-1 pr-2">Net PnL</th><th class="py-1 pr-2">Balance</th>
                            <th class="py-1 pr-2">Peak</th><th class="py-1 pr-2">Daily</th><th class="py-1 pr-2">Risk ($)</th>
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
                    <div class="text-[9px] font-mono-tech text-slate-400">DIST: <span id="defDistLabel">3 pts</span> • Pip Val: $100</div>
                </div>
                <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-purple-500/40 rounded px-2 py-0.5 font-mono-tech text-[10px] text-purple-200">
                    <option value="1">1 pt stop</option><option value="2">2 pt stop</option><option value="3" selected>3 pt stop</option>
                    <option value="4">4 pt stop</option><option value="5">5 pt stop</option><option value="6">6 pt stop</option>
                    <option value="7">7 pt stop</option><option value="8">8 pt stop</option><option value="9">9 pt stop</option><option value="10">10 pt stop</option>
                </select>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px]">
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 1 (25%)</div>
                    <div id="b1Dollar" class="text-white font-bold">$130.53</div>
                    <div id="b1Lots" class="text-cyan-300">0.42 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 2 (25%)</div>
                    <div id="b2Dollar" class="text-white font-bold">$130.53</div>
                    <div id="b2Lots" class="text-cyan-300">0.42 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded p-2">
                    <div class="text-slate-400 text-[9px]">Bullet 3 (50%)</div>
                    <div id="b3Dollar" class="text-white font-bold">$261.05</div>
                    <div id="b3Lots" class="text-purple-300">0.84 lots</div>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px] bg-slate-950/80 border border-slate-800 rounded p-2">
                <div><span class="text-slate-500 text-[9px] block">GROSS GAIN</span><span id="defGrossGain" class="text-emerald-400">$1,044.20</span></div>
                <div><span class="text-slate-500 text-[9px] block">50% FLOOR</span><span id="defRetFloor" class="text-amber-300">$522.10</span></div>
                <div><span class="text-slate-500 text-[9px] block">AVAIL BUFFER</span><span id="defAvailBuf" class="text-cyan-300">$522.10</span></div>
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
function updateUtcClock() {
    const el = document.getElementById('utcClock');
    if (el) el.textContent = new Date().toISOString().substring(11, 19);
}
updateUtcClock();
setInterval(updateUtcClock, 1000);

const barLabels = ['08:00','09:00','10:00','11:00','12:00','13:00','14:00','15:00','16:00','17:00','18:00','19:00','20:00','21:00','22:00','23:00'];
const sdmiAdxSeries = [84.2, 85.0, 85.8, 86.1, 86.5, 86.0, 85.7, 86.3, 86.9, 87.2, 87.5, 87.1, 86.8, 87.4, 87.9, 88.2];
const atrMultSeries = [64.5, 66.0, 68.2, 70.1, 69.0, 67.5, 66.8, 69.4, 71.2, 72.0, 70.5, 68.9, 69.8, 71.5, 72.4, 71.8];
const vrSeries      = [46.0, 45.2, 44.8, 46.5, 48.0, 47.2, 46.1, 45.5, 46.8, 47.5, 46.9, 46.2, 45.8, 46.4, 47.1, 46.5];
const hurstSeries   = [28.5, 29.0, 29.8, 30.2, 29.5, 28.9, 29.1, 30.0, 30.5, 30.1, 29.6, 29.2, 29.8, 30.3, 30.1, 29.9];
const chop12Series  = [58.4, 55.1, 51.8, 46.2, 42.5, 39.8, 41.2, 44.6, 49.0, 53.4, 56.2, 52.8, 49.5, 47.1, 48.8, 48.27];

new Chart(document.getElementById('mtsChart').getContext('2d'), {
    type: 'line',
    data: {
        labels: barLabels,
        datasets: [
            { label: 'SDMI ADX (80-100)', data: sdmiAdxSeries, borderColor: '#ff2a6d', borderWidth: 1.8, tension: 0.35, pointRadius: 0 },
            { label: 'Mult ATR (60-78)',  data: atrMultSeries, borderColor: '#00f0ff', borderWidth: 1.8, tension: 0.35, pointRadius: 0 },
            { label: 'VR (40-58)',        data: vrSeries,      borderColor: '#b537f2', borderWidth: 1.8, tension: 0.35, pointRadius: 0 },
            { label: 'Hurst (20-38)',     data: hurstSeries,   borderColor: '#10b981', borderWidth: 1.8, tension: 0.35, pointRadius: 0 }
        ]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
            x: { display: false },
            y: { min: 20, max: 100, grid: { color: 'rgba(148,163,184,0.12)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 7 }, stepSize: 20 } }
        }
    }
});

new Chart(document.getElementById('chop12Chart').getContext('2d'), {
    type: 'line',
    data: {
        labels: barLabels,
        datasets: [
            { label: 'CHOP (12)', data: chop12Series, borderColor: '#2962FF', backgroundColor: 'rgba(41, 98, 255, 0.16)', borderWidth: 2, tension: 0.35, fill: true, pointRadius: 1.5 },
            { label: 'Upper 61.8', data: Array(16).fill(61.8), borderColor: 'rgba(120,123,134,0.6)', borderWidth: 1, borderDash: [4,4], pointRadius: 0 },
            { label: 'Lower 38.2', data: Array(16).fill(38.2), borderColor: 'rgba(120,123,134,0.6)', borderWidth: 1, borderDash: [4,4], pointRadius: 0 }
        ]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
            x: { grid: { display: false }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 7 } } },
            y: { min: 20, max: 80, grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 7 }, stepSize: 20 } }
        }
    }
});

new Chart(document.getElementById('mt5ExecChart').getContext('2d'), {
    type: 'line',
    data: {
        labels: ['07:36','07:37','07:38','07:39','07:40','07:41','07:42'],
        datasets: [{
            label: 'XAUUSD M1',
            data: [3596.40, 3595.10, 3594.20, 3593.55, 3592.80, 3591.90, 3591.34],
            borderColor: '#00f0ff',
            backgroundColor: 'rgba(0, 240, 255, 0.12)',
            borderWidth: 2,
            tension: 0.3,
            fill: true,
            pointRadius: 2
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } },
            y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } }
        }
    }
});

const COMM_PER_LOT = 8.88;
const PIP_VALUE = 100.0;

const INITIAL_STATE = () => ({
    baseline: 100000.00,
    milestoneBase: 100000.00,
    balance: 101044.20,
    peakEquity: 101044.20,
    dailyPnl: 1044.20,
    riskModePct: 0.50,
    winStreak: 1,
    lossStreak: 0,
    dailyTrades: 1,
    bulletsLeft: 3,
    profitLocked: true,
    halted: false,
    jamReason: '',
    stopPts: 3,
    ledger: [
        {
            id: 1, date: '2026-12-28', gross: 1062.85, fees: -18.65, net: 1044.20,
            bal: 101044.20, peak: 101044.20, daily: 1044.20, riskDollar: 500.00,
            alert: '💡 PROFIT LOCK: Target Hit. 💠 Defense Telemetry.'
        }
    ]
});

let state = INITIAL_STATE();

setInterval(() => {
    if (state.halted) return;
    const delta = (Math.random() - 0.5) * 0.35;
    const bid = +(3591.34 + delta).toFixed(2);
    const ask = +(bid + 0.30).toFixed(2);
    document.getElementById('mt5Bid').textContent = bid.toFixed(2);
    document.getElementById('mt5Ask').textContent = ask.toFixed(2);
    document.getElementById('p1LivePrice').textContent = bid.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const newChop = +(48.27 + (Math.random() - 0.5) * 1.8).toFixed(2);
    document.getElementById('chop12LiveBadge').textContent = `CHOP(12): ${newChop}`;
    document.getElementById('mtsChop14Val').textContent = `CHOP ${newChop}`;
}, 1500);

function fmt(n) {
    const sign = n < 0 ? '-' : '';
    return sign + '$' + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function calcLots(riskDollar, distPts) {
    const raw = riskDollar / ((distPts * PIP_VALUE) + COMM_PER_LOT);
    return Math.floor(raw * 100) / 100;
}

function syncStop(val) {
    state.stopPts = parseInt(val, 10);
    document.getElementById('simStopPts').value = val;
    document.getElementById('defStopSelect').value = val;
    recalculateAll();
}

function recalculateAll() {
    const tierStep = 5000;
    const activeTierBase = Math.floor(state.balance / tierStep) * tierStep;
    const bracketCap50 = activeTierBase * 0.005;
    const nextRiskDollar = state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50;
    const nextRiskPctActual = (nextRiskDollar / state.balance) * 100;
    const bankedProfit = state.balance - state.baseline;
    const floor50 = state.dailyPnl >= (state.milestoneBase * 0.01) ? state.dailyPnl * 0.50 : 0;
    const profitAllowance = state.dailyPnl > 0 ? state.dailyPnl - floor50 : 0;
    const lowBufferTrigger = profitAllowance * 0.25;

    document.getElementById('topEquity').textContent = fmt(state.balance);
    const topDaily = document.getElementById('topDailyPnl');
    topDaily.textContent = (state.dailyPnl >= 0 ? '+' : '') + fmt(state.dailyPnl);
    topDaily.className = 'font-mono-tech text-xs md:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = `${fmt(nextRiskDollar)} (${nextRiskPctActual.toFixed(2)}%)`;

    document.getElementById('p2CurEq').textContent = fmt(state.balance);
    document.getElementById('p2PeakEq').textContent = fmt(state.peakEquity);
    document.getElementById('p2Banked').textContent = fmt(bankedProfit);
    document.getElementById('p2Floor').textContent = fmt(floor50);
    document.getElementById('p2Allowance').textContent = fmt(profitAllowance);
    document.getElementById('p2BracketCap').textContent = fmt(bracketCap50);
    document.getElementById('p2LowTrigger').textContent = fmt(lowBufferTrigger);
    document.getElementById('p4Bal').textContent = fmt(state.balance);

    const distances = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    const r025 = state.balance * 0.0025;
    const r050 = state.balance * 0.0050;
    const r100 = state.balance * 0.0100;
    document.getElementById('list025').innerHTML = distances.map(d =>
        `<div class="flex justify-between ${d === state.stopPts ? 'text-amber-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r025, d).toFixed(2)}</span></div>`
    ).join('');
    document.getElementById('list050').innerHTML = distances.map(d =>
        `<div class="flex justify-between ${d === state.stopPts ? 'text-cyan-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r050, d).toFixed(2)}</span></div>`
    ).join('');
    document.getElementById('list100').innerHTML = distances.map(d =>
        `<div class="flex justify-between ${d === state.stopPts ? 'text-purple-300 font-bold' : ''}"><span>${d} pt</span><span>${calcLots(r100, d).toFixed(2)}</span></div>`
    ).join('');

    const maxTradesAllowed = state.riskModePct === 0.25 ? 6 : 3;
    document.getElementById('p4DdLimit').textContent = fmt(state.milestoneBase * 0.02);
    document.getElementById('p4Target1').textContent = fmt(state.milestoneBase * 0.01);
    document.getElementById('p4RiskDollar').textContent = fmt(nextRiskDollar);
    document.getElementById('p4NextRiskPct').textContent = `${nextRiskPctActual.toFixed(2)}%`;
    document.getElementById('p4DailyPnl').textContent = fmt(state.dailyPnl);
    document.getElementById('p4Streak').textContent = `${state.winStreak}W / ${state.lossStreak}L`;
    document.getElementById('p4TradeCounter').textContent = `${state.dailyTrades} / ${maxTradesAllowed} USED`;
    document.getElementById('p5CountBadge').textContent = `${state.dailyTrades} / ${maxTradesAllowed} TRADES`;

    const b1Cash = profitAllowance * 0.25;
    const b2Cash = profitAllowance * 0.25;
    const b3Cash = profitAllowance * 0.50;
    const b1Lot = calcLots(b1Cash, state.stopPts);
    const b2Lot = calcLots(b2Cash, state.stopPts);
    const b3Lot = calcLots(b3Cash, state.stopPts);

    document.getElementById('defHeader').textContent = `${state.stopPts} POINT STOP // BULLETS LEFT: ${state.bulletsLeft}`;
    document.getElementById('defDistLabel').textContent = `${state.stopPts} pts`;
    document.getElementById('b1Dollar').textContent = fmt(b1Cash);
    document.getElementById('b1Lots').textContent = `${b1Lot.toFixed(2)} lots`;
    document.getElementById('b2Dollar').textContent = fmt(b2Cash);
    document.getElementById('b2Lots').textContent = `${b2Lot.toFixed(2)} lots`;
    document.getElementById('b3Dollar').textContent = fmt(b3Cash);
    document.getElementById('b3Lots').textContent = `${b3Lot.toFixed(2)} lots`;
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
        return `
            <tr>
                <td class="py-1 pr-2">#${row.id}</td>
                <td class="py-1 pr-2 text-slate-400">${row.date}</td>
                <td class="py-1 pr-2">${fmt(row.gross)}</td>
                <td class="py-1 pr-2 text-slate-400">${fmt(row.fees)}</td>
                <td class="py-1 pr-2 ${netCls}">${fmt(row.net)}</td>
                <td class="py-1 pr-2">${fmt(row.bal)}</td>
                <td class="py-1 pr-2">${fmt(row.peak)}</td>
                <td class="py-1 pr-2">${fmt(row.daily)}</td>
                <td class="py-1 pr-2">${fmt(row.riskDollar)}</td>
                <td class="py-1 text-slate-300">${row.alert}</td>
            </tr>
        `;
    }).join('');

    const jamOverlay = document.getElementById('mt5JamOverlay');
    const defJamOverlay = document.getElementById('defenseJamOverlay');
    const topBadge = document.getElementById('globalModeBadge');
    const p2Badge = document.getElementById('p2PassBadge');
    const btnBuy = document.getElementById('btnMt5Buy');
    const btnSell = document.getElementById('btnMt5Sell');
    const btnSim = document.getElementById('simExecBtn');

    if (state.halted) {
        jamOverlay.classList.remove('hidden');
        defJamOverlay.classList.remove('hidden');
        document.getElementById('jamReasonText').textContent = state.jamReason;
        topBadge.textContent = '⛔ SYSTEM JAMMED // HALTED';
        topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-rose-600/30 border border-rose-500 text-rose-300 font-bold animate-pulse';
        p2Badge.textContent = 'HALTED';
        p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-rose-500/20 border border-rose-500 text-rose-300 font-bold';
        document.getElementById('mt5GateStatus').textContent = 'JAMMED (LOCKED)';
        document.getElementById('mt5GateStatus').className = 'text-rose-400 font-bold';
        document.getElementById('p4SysHeadline').textContent = '⛔ CIRCUIT BREAKER TRIGGERED';
        document.getElementById('p4SysSub').textContent = state.jamReason;
        btnBuy.disabled = true;
        btnSell.disabled = true;
        btnSim.disabled = true;
        btnSim.classList.add('opacity-40', 'pointer-events-none');
    } else {
        jamOverlay.classList.add('hidden');
        defJamOverlay.classList.add('hidden');
        btnBuy.disabled = false;
        btnSell.disabled = false;
        btnSim.disabled = false;
        btnSim.classList.remove('opacity-40', 'pointer-events-none');
        document.getElementById('mt5GateStatus').textContent = 'ARMED (OPEN)';
        document.getElementById('mt5GateStatus').className = 'text-emerald-400';
        p2Badge.textContent = 'PASS';
        p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
        if (state.profitLocked) {
            topBadge.textContent = '💡 PROFIT LOCK: TARGET HIT';
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = '💡 PROFIT LOCK: Target Hit';
            document.getElementById('p4SysSub').textContent = '✅ Target Achieved: +1% Profit Reached! ➡️ 💠 Defense Telemetry';
        } else {
            topBadge.textContent = `STANDARD (${state.riskModePct.toFixed(2)}% RISK)`;
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = 'STANDARD OPERATIONS';
            document.getElementById('p4SysSub').textContent = `Sizing at ${state.riskModePct.toFixed(2)}% bracket cap.`;
        }
    }
}

function resolveMt5Trade() {
    if (state.halted) return;
    const outcomeVal = document.getElementById('simOutcome').value;
    const activeTierBase = Math.floor(state.balance / 5000) * 5000;
    const bracketCap50 = activeTierBase * 0.005;
    const riskDollar = state.profitLocked
        ? Math.max(0, (state.dailyPnl * 0.50) * 0.25)
        : (state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50);
    const lots = Math.max(0.01, calcLots(riskDollar, state.stopPts));
    const fees = -(lots * COMM_PER_LOT);
    const gross = outcomeVal === 'breaker'
        ? -(state.milestoneBase * 0.02) - state.dailyPnl - fees
        : riskDollar * parseFloat(outcomeVal);
    const net = gross + fees;

    state.balance += net;
    state.dailyPnl += net;
    if (state.balance > state.peakEquity) state.peakEquity = state.balance;
    state.dailyTrades += 1;
    if (state.profitLocked && state.bulletsLeft > 0) state.bulletsLeft -= 1;

    let alertText = 'STANDARD OPERATIONS';
    if (net > 0) {
        state.winStreak += 1;
        state.lossStreak = 0;
        if (state.riskModePct === 0.25 && state.winStreak >= 2) {
            state.riskModePct = 0.50;
            alertText = 'RULE 1.3: 2 Wins -> Restored 0.50% Risk';
        }
    } else if (net < 0) {
        state.lossStreak += 1;
        state.winStreak = 0;
        if (state.lossStreak >= 3 || state.balance < state.baseline) {
            state.riskModePct = 0.25;
            alertText = 'RULE 1.2: Scaled Down to 0.25% Risk';
        }
    } else {
        alertText = 'RULE 3.3: Breakeven Streak Freeze';
    }

    const target1Pct = state.milestoneBase * 0.01;
    const trailFloor = state.milestoneBase * 0.005;
    if (!state.profitLocked && state.dailyPnl >= target1Pct) {
        state.profitLocked = true;
        alertText = '💡 PROFIT LOCK: Target Hit. 💠 Defense Telemetry.';
    } else if (state.profitLocked && state.dailyPnl <= trailFloor) {
        state.halted = true;
        state.jamReason = 'RULE 2.1 TRAILING FLOOR BREACHED (+0.50%). Session Locked Green.';
        alertText = '⛔ RULE 2.1: Trailing Floor Hit -> Terminal Jammed';
    }

    if (state.dailyPnl <= -(state.milestoneBase * 0.02)) {
        state.halted = true;
        state.jamReason = 'RULE 2.2 DAILY LOSS BREAKER (-2.00%) HIT. MT5 & Dashboard Locked.';
        alertText = '⛔ RULE 2.2: -2% Daily Breaker -> Terminal Jammed';
    }

    const maxTrades = state.riskModePct === 0.25 ? 6 : 3;
    if (!state.halted && state.dailyTrades >= maxTrades) {
        state.halted = true;
        state.jamReason = `MAX DAILY SETUPS (${maxTrades}/${maxTrades}) REACHED. Terminal Locked.`;
        alertText = `⛔ MAX CAP: ${maxTrades} Setups Reached -> Terminal Jammed`;
    }

    const nextId = state.ledger.length + 1;
    const dateStr = new Date().toISOString().substring(0, 10);
    state.ledger.unshift({
        id: nextId, date: dateStr, gross, fees, net,
        bal: state.balance, peak: state.peakEquity, daily: state.dailyPnl,
        riskDollar, alert: alertText
    });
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

components.html(dashboard_html, height=1260, scrolling=True)
