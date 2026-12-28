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
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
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
    *, *::before, *::after { box-sizing: border-box; }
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
            rgba(255, 42, 109, 0.14),
            rgba(255, 42, 109, 0.14) 12px,
            rgba(15, 23, 42, 0.88) 12px,
            rgba(15, 23, 42, 0.88) 24px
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
                        <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // MT5 &amp; RISK TELEMETRY HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">PANEL 1: TRADINGVIEW (INDEPENDENT) • PANELS 2–6: MT5 LIVE FORMULA ENGINE • UTC <span id="utcClock" class="text-cyan-300">--:--:--</span></p>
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

        <!-- MT5 Deal Resolution Simulator Bar -->
        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 font-mono-tech text-[10px]">
            <div class="flex items-center gap-2 text-slate-400">
                <span class="text-cyan-400 font-bold">MT5 BRIDGE SIMULATOR:</span>
                <span>Resolve a closed MT5 deal to test auto-recalculation across Panels 2, 4, 5 &amp; 6</span>
            </div>
            <div class="flex flex-wrap items-center gap-1.5">
                <label class="text-slate-400">Stop:</label>
                <select id="simStopPts" onchange="syncStop(this.value)" class="bg-slate-900 border border-cyan-500/40 rounded px-1.5 py-0.5 text-cyan-300">
                    <option value="1">1.0 pt</option>
                    <option value="2">2.0 pts</option>
                    <option value="3" selected>3.0 pts</option>
                    <option value="4">4.0 pts</option>
                    <option value="5">5.0 pts</option>
                    <option value="6">6.0 pts</option>
                    <option value="8">8.0 pts</option>
                    <option value="10">10.0 pts</option>
                </select>
                <label class="text-slate-400">Result:</label>
                <select id="simOutcome" class="bg-slate-900 border border-purple-500/40 rounded px-1.5 py-0.5 text-purple-300">
                    <option value="2.0">+2.0R (Win)</option>
                    <option value="1.0" selected>+1.0R (Win)</option>
                    <option value="0">0.0R (BE)</option>
                    <option value="-1.0">-1.0R (Loss)</option>
                    <option value="breaker">Force -2.0% Breaker (Jam Test)</option>
                </select>
                <button type="button" id="simExecBtn" onclick="resolveMt5Trade()" class="px-2.5 py-0.5 rounded bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-bold transition">
                    ⚡ RESOLVE MT5 DEAL
                </button>
                <button type="button" onclick="resetState()" class="px-2 py-0.5 rounded bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400 transition">
                    RESET SESSION
                </button>
            </div>
        </div>
    </header>

    <!-- ROW 1: PANEL 1 (TRADINGVIEW INDEPENDENT) + PANEL 2 (ACCOUNT MATH OVERVIEW) -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 1: TRADINGVIEW INDICATOR ANALYSIS CHART (INDEPENDENT) -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2">
            <div class="flex items-center justify-between">
                <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // TRADINGVIEW INDICATOR ANALYSIS (INDEPENDENT)</span>
                <span class="text-[9.5px] font-mono-tech px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-400">ISOLATED FEED</span>
            </div>
            <div class="w-full h-72 rounded-lg overflow-hidden border border-slate-800 bg-slate-950">
                <iframe
                    src="https://www.tradingview.com/chart/"
                    style="width:100%; height:100%; border:none;"
                    allowtransparency="true">
                </iframe>
            </div class="w-full h-72 rounded-lg overflow-hidden border border-slate-800 bg-slate-950">
    <iframe
        src="https://tradingview.com"
        style="width:100%; height:100%; border:none;"
        allowtransparency="true"
        scrolling="no">
    </iframe>
</div>

        </section>

        <!-- PANEL 2: ACCOUNT MATH OVERVIEW -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 2 // ACCOUNT MATH OVERVIEW</span>
                    <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full font-mono-tech text-[10px] border-collapse">
                        <thead>
                            <tr class="text-slate-500 border-b border-slate-800 text-left">
                                <th class="py-1 pr-2">VARIABLE</th>
                                <th class="py-1 px-2 text-right">LIVE VALUE</th>
                                <th class="py-1 pl-2 text-right">FORMULA / RULE</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-800/70">
                            <tr><td class="py-1.5 text-slate-400">BASELINE</td><td class="py-1.5 text-right text-slate-200">$100,000.00</td><td class="py-1.5 text-right text-slate-500">Rule 1.1 Starting Anchor</td></tr>
                            <tr><td class="py-1.5 text-slate-400">CURRENT EQUITY</td><td id="p2CurEq" class="py-1.5 text-right text-cyan-300 font-bold">$101,044.20</td><td class="py-1.5 text-right text-slate-500">Live Balance (Dynamic PnL Sum)</td></tr>
                            <tr><td class="py-1.5 text-slate-400">PEAK EQUITY</td><td id="p2PeakEq" class="py-1.5 text-right text-emerald-300">$101,044.20</td><td class="py-1.5 text-right text-slate-500">All-Time High Watermark</td></tr>
                            <tr><td class="py-1.5 text-slate-400">BANKED PROFIT</td><td id="p2Banked" class="py-1.5 text-right text-emerald-400">$1,044.20</td><td class="py-1.5 text-right text-slate-500">Lifetime Profit (Banked Gains)</td></tr>
                            <tr><td class="py-1.5 text-slate-400">50% PROFIT FLOOR</td><td id="p2Floor" class="py-1.5 text-right text-amber-300">$522.10</td><td class="py-1.5 text-right text-slate-500">Locked Hard Floor (Rule 3.1)</td></tr>
                            <tr><td class="py-1.5 text-slate-400">PROFIT ALLOWANCE</td><td id="p2Allowance" class="py-1.5 text-right text-cyan-300">$522.10</td><td class="py-1.5 text-right text-slate-500">Buffer Left (Cash Above Floor)</td></tr>
                            <tr><td class="py-1.5 text-slate-400">ACTIVE BRACKET CAP</td><td id="p2BracketCap" class="py-1.5 text-right text-purple-300">$500.00</td><td class="py-1.5 text-right text-slate-500">Tier Max ($) (Rule 3.4 Lock)</td></tr>
                            <tr><td class="py-1.5 text-slate-400">LOW BUFFER TRIGGER</td><td id="p2LowTrigger" class="py-1.5 text-right text-rose-300">$252.61</td><td class="py-1.5 text-right text-slate-500">Trigger Point (Rule 3.2)</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </section>
    </div>

    <!-- ROW 2: PANEL 3 (MT5 EXECUTION & BREAKER) + PANEL 4 (RISK TELEMETRY) -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 3: MT5 EXECUTION & CIRCUIT BREAKER -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2.5 overflow-hidden">
            <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 rounded-xl flex flex-col items-center justify-center p-4 text-center backdrop-blur-sm">
                <div class="font-orbitron text-sm font-bold text-rose-300 mb-1">⛔ SYSTEM JAMMED // CIRCUIT BREAKER ACTIVE</div>
                <p id="jamReasonText" class="font-mono-tech text-[10px] text-rose-200 mb-3 max-w-md">RULE 2.2 BREACHED (-2.0% Daily Loss) OR MAX DAILY SETUPS REACHED.</p>
                <button type="button" onclick="resetState()" class="px-3 py-1.5 rounded bg-rose-500/30 hover:bg-rose-500/40 border border-rose-400 text-white font-mono-tech text-[10px] font-bold">
                    SIMULATE NEXT SESSION RESET
                </button>
            </div>
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 3 // MT5 EXECUTION &amp; CIRCUIT BREAKER</span>
                    <span class="text-[9.5px] font-mono-tech text-emerald-300">● LINKED TO PANELS 2, 4, 5, 6</span>
                </div>
                <div class="h-36 w-full bg-slate-950/70 border border-slate-800 rounded-lg p-1.5 mb-2.5">
                    <canvas id="mt5ExecChart"></canvas>
                </div>
                <div class="grid grid-cols-3 gap-2 font-mono-tech text-center">
                    <button type="button" id="btnMt5Sell" onclick="resolveMt5Trade()" class="bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/40 rounded-lg py-2 transition disabled:opacity-40">
                        <div class="text-[9px] text-rose-300">MT5 SELL (BID)</div>
                        <div id="mt5Bid" class="text-sm font-bold text-rose-400">3591.34</div>
                    </button>
                    <div class="bg-slate-950/80 border border-cyan-500/30 rounded-lg py-2 flex flex-col justify-center">
                        <div class="text-[9px] text-slate-400">AUTO-SIZED LOTS</div>
                        <div id="mt5AutoLots" class="text-sm font-bold text-cyan-300">0.43</div>
                    </div>
                    <button type="button" id="btnMt5Buy" onclick="resolveMt5Trade()" class="bg-emerald-500/15 hover:bg-emerald-500/25 border border-emerald-500/40 rounded-lg py-2 transition disabled:opacity-40">
                        <div class="text-[9px] text-emerald-300">MT5 BUY (ASK)</div>
                        <div id="mt5Ask" class="text-sm font-bold text-emerald-400">3591.64</div>
                    </button>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-1.5 font-mono-tech text-[10px]">
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-center"><span class="text-slate-500 block text-[8px]">SYMBOL</span>XAUUSD.M1</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-center"><span class="text-slate-500 block text-[8px]">AUTO-COMM</span>$8.88/lot</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-center"><span class="text-slate-500 block text-[8px]">GATEKEEPER</span><span id="mt5GateStatus" class="text-emerald-400">ARMED (OPEN)</span></div>
            </div>
        </section>

        <!-- PANEL 4: RISK TELEMETRY (AUTO-FORMULA) -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2.5">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 4 // RISK TELEMETRY (AUTO-FORMULA)</span>
                    <span class="font-mono-tech text-[10px] text-slate-300">BAL: <span id="p4Bal">$101,044.20</span></span>
                </div>
                <div class="grid grid-cols-3 gap-2 font-mono-tech text-[9.5px] mb-2.5">
                    <div class="bg-slate-950/70 border border-slate-800 rounded-lg p-2">
                        <div class="text-amber-300 font-bold mb-1">0.25% RISK</div>
                        <div id="list025" class="space-y-0.5 text-slate-400"></div>
                    </div>
                    <div class="bg-slate-950/70 border border-cyan-500/40 rounded-lg p-2">
                        <div class="text-cyan-300 font-bold mb-1">0.50% RISK</div>
                        <div id="list050" class="space-y-0.5 text-slate-400"></div>
                    </div>
                    <div class="bg-slate-950/70 border border-purple-500/40 rounded-lg p-2">
                        <div class="text-purple-300 font-bold mb-1">1.00% RISK</div>
                        <div id="list100" class="space-y-0.5 text-slate-400"></div>
                    </div>
                </div>
                <div class="bg-slate-950/80 border border-emerald-500/30 rounded-lg p-2.5 font-mono-tech text-[10px] space-y-1">
                    <div class="flex justify-between"><span class="text-slate-500">Daily DD Limit</span><span id="p4DdLimit" class="text-rose-400">$2,000.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">1% Target</span><span id="p4Target1" class="text-emerald-400">$1,000.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Risk ($)</span><span id="p4RiskDollar" class="text-purple-300">$500.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Next Risk %</span><span id="p4NextRiskPct" class="text-cyan-300">0.49%</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Daily PnL</span><span id="p4DailyPnl" class="text-emerald-400">$1,044.20</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Win / Loss Streak</span><span id="p4Streak" class="text-slate-200">1W / 0L</span></div>
                    <div id="p4SysHeadline" class="pt-1 text-emerald-300 font-bold">💡 PROFIT LOCK: Target Hit</div>
                    <div id="p4SysSub" class="text-slate-400 text-[9px]">✅ +1% Target Reached! ➡️ 💠 Defense Telemetry</div>
                </div>
            </div>
            <div class="flex items-center justify-between font-mono-tech text-[10px]">
                <span class="text-slate-500">Max Trades:</span>
                <span id="p4TradeCounter" class="text-cyan-300 font-bold">1 / 3 USED</span>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 5 (PNL LEDGER) + PANEL 6 (PROFIT DEFENSE TELEMETRY) -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 5: AUTOLOGGED PNL LEDGER -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2.5">
            <div>
                <div class="flex items-center justify-between mb-1">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 5 // AUTOLOGGED PNL LEDGER</span>
                    <span id="p5CountBadge" class="font-mono-tech text-[9px] px-2 py-0.5 rounded bg-purple-500/20 border border-purple-400/40 text-purple-300">1 / 3 TRADES</span>
                </div>
                <p class="font-mono-tech text-[9px] text-slate-500 mb-2">Auto-synced from MT5 deals + fees • Max 10 recent trades</p>
                <div class="overflow-x-auto">
                    <table class="w-full font-mono-tech text-[9.5px] border-collapse">
                        <thead>
                            <tr class="text-slate-500 border-b border-slate-800 text-left">
                                <th class="py-1 pr-1">#</th>
                                <th class="py-1 px-1">Date</th>
                                <th class="py-1 px-1 text-right">Gross</th>
                                <th class="py-1 px-1 text-right">Fees</th>
                                <th class="py-1 px-1 text-right">Net PnL</th>
                                <th class="py-1 px-1 text-right">Balance</th>
                                <th class="py-1 px-1 text-right">Peak</th>
                                <th class="py-1 px-1 text-right">Daily PnL</th>
                                <th class="py-1 px-1 text-right">Risk ($)</th>
                                <th class="py-1 pl-1">Alert</th>
                            </tr>
                        </thead>
                        <tbody id="pnlLedgerBody" class="divide-y divide-slate-800/60"></tbody>
                    </table>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-1.5 font-mono-tech text-[8.5px]">
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-slate-400">RULE 1.2 / 1.3: 3L → 0.25%; 2W → 0.50%</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-slate-400">RULE 2.1 LOCK: +1% sets +0.5% floor</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2 py-1 text-slate-400">RULE 2.2 JAM: -2% shuts down panel</div>
            </div>
        </section>

        <!-- PANEL 6: PROFIT DEFENSE TELEMETRY -->
        <section class="glass-panel p-3.5 flex flex-col justify-between gap-2.5 overflow-hidden">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 rounded-xl flex flex-col items-center justify-center p-4 text-center backdrop-blur-sm">
                <div class="font-orbitron text-xs font-bold text-rose-300">🔒 DEFENSE MATRIX LOCKED — SESSION HALTED</div>
            </div>
            <div>
                <div class="flex items-center justify-between mb-1.5">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-emerald-300">PANEL 6 // PROFIT DEFENSE TELEMETRY</span>
                    <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-emerald-500/40 rounded px-1.5 py-0.5 font-mono-tech text-[10px] text-emerald-300">
                        <option value="1">1 pt stop</option>
                        <option value="2">2 pt stop</option>
                        <option value="3" selected>3 pt stop</option>
                        <option value="4">4 pt stop</option>
                        <option value="5">5 pt stop</option>
                        <option value="6">6 pt stop</option>
                        <option value="7">7 pt stop</option>
                        <option value="8">8 pt stop</option>
                        <option value="9">9 pt stop</option>
                        <option value="10">10 pt stop</option>
                    </select>
                </div>
                <p class="font-mono-tech text-[9px] text-slate-500 mb-2">Excel 3-Bullet Formula (25% / 25% / 50%) • Pip Val: $100</p>
                <div class="flex items-center justify-between font-mono-tech text-[10px] mb-2">
                    <span id="defHeader" class="text-cyan-300 font-bold">3 POINT STOP // BULLETS LEFT: 3</span>
                    <span class="text-slate-500">DIST: <span id="defDistLabel">3 pts</span></span>
                </div>
                <table class="w-full font-mono-tech text-[10px] border-collapse mb-2.5">
                    <thead>
                        <tr class="text-slate-500 border-b border-slate-800 text-left">
                            <th class="py-1">BULLET</th>
                            <th class="py-1 text-right">BUFFER ($)</th>
                            <th class="py-1 text-right">LOT SIZE</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-800/70">
                        <tr><td class="py-1 text-slate-300">Bullet 1 (25% Buffer)</td><td id="b1Dollar" class="py-1 text-right text-cyan-300">$130.53</td><td id="b1Lots" class="py-1 text-right text-purple-300">0.43 lots</td></tr>
                        <tr><td class="py-1 text-slate-300">Bullet 2 (25% Buffer)</td><td id="b2Dollar" class="py-1 text-right text-cyan-300">$130.53</td><td id="b2Lots" class="py-1 text-right text-purple-300">0.43 lots</td></tr>
                        <tr><td class="py-1 text-slate-300">Bullet 3 (50% Buffer)</td><td id="b3Dollar" class="py-1 text-right text-cyan-300">$261.05</td><td id="b3Lots" class="py-1 text-right text-purple-300">0.86 lots</td></tr>
                    </tbody>
                </table>
                <div class="grid grid-cols-3 gap-2 font-mono-tech text-[9.5px] text-center mb-2">
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-1.5"><span class="text-slate-500 block text-[8px]">TODAY'S GROSS GAIN</span><span id="defGrossGain" class="text-emerald-400 font-bold">$1,044.20</span></div>
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-1.5"><span class="text-slate-500 block text-[8px]">50% RETENTION FLOOR</span><span id="defRetFloor" class="text-amber-300 font-bold">$522.10</span></div>
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-1.5"><span class="text-slate-500 block text-[8px]">AVAILABLE BUFFER</span><span id="defAvailBuf" class="text-cyan-300 font-bold">$522.10</span></div>
                </div>
            </div>
            <div>
                <div class="font-mono-tech text-[9px] text-slate-500 mb-1">1–10 PT STOP MATRIX (CLICK TO LOAD):</div>
                <div id="miniStopGrid" class="grid grid-cols-5 gap-1 font-mono-tech text-[9px]"></div>
            </div>
        </section>
    </div>

<script>
setInterval(() => {
    document.getElementById('utcClock').textContent = new Date().toISOString().substring(11, 19);
}, 1000);

// MT5 M1 Live Price Chart
const mt5Ctx = document.getElementById('mt5ExecChart').getContext('2d');
new Chart(mt5Ctx, {
    type: 'line',
    data: {
        labels: ['07:36','07:37','07:38','07:39','07:40','07:41','07:42'],
        datasets: [{
            label: 'XAUUSD M1',
            data: [3598.40, 3596.10, 3594.85, 3593.20, 3592.50, 3591.80, 3591.34],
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

// Live Tick Jitter (Stops when system is jammed)
setInterval(() => {
    if (state.halted) return;
    const delta = (Math.random() - 0.5) * 0.35;
    const bid = +(3591.34 + delta).toFixed(2);
    const ask = +(bid + 0.30).toFixed(2);
    document.getElementById('mt5Bid').textContent = bid.toFixed(2);
    document.getElementById('mt5Ask').textContent = ask.toFixed(2);
}, 1200);

const COMM_PER_LOT = 8.88;
const PIP_VALUE = 100.0;

function createInitialState() {
    return {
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
                id: 1,
                date: '2026-12-28',
                gross: 1062.85,
                fees: -18.65,
                net: 1044.20,
                bal: 101044.20,
                peak: 101044.20,
                daily: 1044.20,
                riskDollar: 500.00,
                alert: '💡 PROFIT LOCK: Target Hit. 💠 Defense Telemetry.'
            }
        ]
    };
}

let state = createInitialState();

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
    document.getElementById('topDailyPnl').textContent = (state.dailyPnl >= 0 ? '+' : '') + fmt(state.dailyPnl);
    document.getElementById('topDailyPnl').className = 'font-mono-tech text-xs md:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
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
        return `<button type="button" onclick="syncStop(${d})" class="border rounded py-1 text-center ${active}"><span class="block">${d}pt</span><span class="text-[7.5px] text-purple-300">${calcLots(b1Cash, d).toFixed(2)}</span></button>`;
    }).join('');

    document.getElementById('pnlLedgerBody').innerHTML = state.ledger.slice(0, 10).map(row => {
        const netCls = row.net >= 0 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold';
        return `
            <tr>
                <td class="py-1 pr-1 text-slate-500">#${row.id}</td>
                <td class="py-1 px-1 text-slate-300 whitespace-nowrap">${row.date}</td>
                <td class="py-1 px-1 text-right text-slate-200">${fmt(row.gross)}</td>
                <td class="py-1 px-1 text-right text-amber-300">${fmt(row.fees)}</td>
                <td class="py-1 px-1 text-right ${netCls}">${fmt(row.net)}</td>
                <td class="py-1 px-1 text-right text-cyan-300">${fmt(row.bal)}</td>
                <td class="py-1 px-1 text-right text-emerald-300">${fmt(row.peak)}</td>
                <td class="py-1 px-1 text-right text-slate-200">${fmt(row.daily)}</td>
                <td class="py-1 px-1 text-right text-purple-300">${fmt(row.riskDollar)}</td>
                <td class="py-1 pl-1 text-slate-400">${row.alert}</td>
            </tr>`;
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
            document.getElementById('p4SysSub').textContent = '✅ +1% Target Reached! ➡️ 💠 Defense Telemetry';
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
    let gross = 0;
    if (outcomeVal === 'breaker') {
        gross = -(state.milestoneBase * 0.02) - state.dailyPnl - fees;
    } else {
        gross = riskDollar * parseFloat(outcomeVal);
    }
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
        id: nextId,
        date: dateStr,
        gross: gross,
        fees: fees,
        net: net,
        bal: state.balance,
        peak: state.peakEquity,
        daily: state.dailyPnl,
        riskDollar: riskDollar,
        alert: alertText
    });
    recalculateAll();
}

function resetState() {
    state = createInitialState();
    recalculateAll();
}

recalculateAll();
</script>
</body>
</html>
"""

components.html(dashboard_html, height=1220, scrolling=True)
