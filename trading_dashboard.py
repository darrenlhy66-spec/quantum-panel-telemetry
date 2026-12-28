import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QUANTUM // XAUUSD 6-Panel Telemetry Hub",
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
        --panel-bg: rgba(11, 17, 32, 0.88);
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
    .top-tab {
        transition: all 0.2s ease;
        border-bottom: 2px solid transparent;
    }
    .top-tab:hover, .top-tab.active {
        background: linear-gradient(180deg, transparent, rgba(0, 240, 255, 0.14));
        border-bottom: 2px solid var(--cyan);
        color: #fff;
        text-shadow: 0 0 8px rgba(0, 240, 255, 0.6);
    }
    .cyan-glow { text-shadow: 0 0 10px rgba(0, 240, 255, 0.5); }

    @keyframes pulse-ring {
        0% { transform: scale(0.8); opacity: 0.9; }
        100% { transform: scale(2.4); opacity: 0; }
    }
    .ping-dot::after {
        content: '';
        position: absolute;
        inset: -4px;
        border-radius: 50%;
        border: 1px solid var(--cyan);
        animation: pulse-ring 2s infinite ease-out;
    }
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.3); border-radius: 4px; }
</style>
</head>
<body class="flex flex-col min-h-screen w-full p-3 gap-3">

    <!-- HORIZONTAL TOP COMMAND BAR -->
    <header class="glass-panel px-4 py-2.5 flex flex-col gap-2 shrink-0">
        <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-3">
                <div class="w-8 h-8 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.25)] shrink-0">
                    <span class="text-cyan-400 font-orbitron font-bold text-xs">Q//T</span>
                </div>
                <div>
                    <div class="flex flex-wrap items-center gap-2">
                        <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM RISK // XAUUSD TELEMETRY HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">GOLD SPOT / U.S. DOLLAR • 1H REGIME + M1 EXECUTION • UTC <span id="utcClock" class="text-cyan-300">--:--:--</span></p>
                </div>
            </div>

            <div class="flex flex-wrap items-center gap-4">
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">CURRENT EQUITY</div>
                    <div id="topEquity" class="font-mono-tech text-xs md:text-sm font-bold text-cyan-400">$102,050.00</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">DAILY PNL</div>
                    <div id="topDailyPnl" class="font-mono-tech text-xs md:text-sm font-bold text-emerald-400">+$2,050.00</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">NEXT RISK</div>
                    <div id="topNextRisk" class="font-mono-tech text-xs md:text-sm font-bold text-purple-400">$500.00 (0.50%)</div>
                </div>
                <div class="h-6 w-px bg-slate-800 hidden sm:block"></div>
                <div class="hidden sm:flex items-center gap-2 px-2.5 py-1 rounded-full bg-cyan-500/10 border border-cyan-400/40">
                    <span class="relative w-2 h-2 rounded-full bg-cyan-400 ping-dot"></span>
                    <span class="font-mono-tech text-[10px] font-bold text-cyan-300">LIVE</span>
                </div>
            </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80">
            <nav class="flex flex-wrap items-center gap-1 text-[11px] font-mono-tech text-slate-400">
                <button type="button" onclick="scrollToRow('row1', this)" class="top-tab active px-2.5 py-1 rounded-t"><span class="text-cyan-400">01-02</span> CHARTS</button>
                <button type="button" onclick="scrollToRow('row2', this)" class="top-tab px-2.5 py-1 rounded-t"><span class="text-purple-400">03-04</span> EQUITY &amp; SIZING</button>
                <button type="button" onclick="scrollToRow('row3', this)" class="top-tab px-2.5 py-1 rounded-t"><span class="text-emerald-400">05-06</span> PNL &amp; DEFENSE</button>
            </nav>

            <div class="flex flex-wrap items-center gap-1.5 bg-slate-950/80 border border-slate-800 rounded-lg px-2 py-1 font-mono-tech text-[10px]">
                <span class="text-slate-500 font-bold">SIM:</span>
                <select id="simStopPts" onchange="syncStopSelection()" class="bg-slate-900 border border-cyan-500/30 rounded px-1.5 py-0.5 text-cyan-300 focus:outline-none">
                    <option value="1">1.0 pt</option>
                    <option value="2">2.0 pts</option>
                    <option value="3" selected>3.0 pts</option>
                    <option value="4">4.0 pts</option>
                    <option value="5">5.0 pts</option>
                    <option value="6">6.0 pts</option>
                    <option value="8">8.0 pts</option>
                    <option value="10">10.0 pts</option>
                </select>
                <select id="simOutcomeR" class="bg-slate-900 border border-purple-500/30 rounded px-1.5 py-0.5 text-purple-300 focus:outline-none">
                    <option value="2.0">+2.0R</option>
                    <option value="1.5">+1.5R</option>
                    <option value="1.0" selected>+1.0R</option>
                    <option value="0">0.0R (BE)</option>
                    <option value="-1.0">-1.0R</option>
                </select>
                <button type="button" onclick="logSimulatedTrade()" class="px-2 py-0.5 rounded bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-bold transition">
                    + LOG TRADE
                </button>
                <button type="button" onclick="resetSession()" class="px-2 py-0.5 rounded bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400 transition">
                    RESET
                </button>
            </div>

            <div class="hidden xl:flex items-center gap-2 font-mono-tech text-[9px]">
                <span class="px-2 py-0.5 rounded bg-emerald-500/10 border border-emerald-500/30 text-emerald-300">R2.1: +1% LOCK / +0.5% FLR</span>
                <span class="px-2 py-0.5 rounded bg-rose-500/10 border border-rose-500/30 text-rose-300">R2.2: -2.0% HALT</span>
                <span id="sidebarTradeCap" class="px-2 py-0.5 rounded bg-cyan-500/10 border border-cyan-500/30 text-cyan-300">SETUPS: 2 / 3</span>
            </div>
        </div>
    </header>

    <!-- ROW 1: PANEL 01 & PANEL 02 (SIDE BY SIDE) -->
    <div id="row1" class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 01: XAUUSD 1H REGIME TELEMETRY -->
        <section id="panel1" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold text-cyan-300">01 // XAUUSD 1H REGIME TELEMETRY</span>
                    <span class="font-mono-tech text-[10px] text-emerald-400">3,636.38 (+0.00%)</span>
                </div>
                <div class="h-44 w-full bg-slate-950/70 border border-slate-800/90 rounded-lg p-2 mb-3">
                    <canvas id="xauChart1H"></canvas>
                </div>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-3 gap-2 font-mono-tech text-[10px]">
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">CHOP (12,1)</span><span class="text-cyan-300">48.27</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">CHOP STATE</span><span class="text-amber-300">Transition</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">HURST</span><span class="text-slate-200">Random Walk</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">CROSS</span><span class="text-emerald-400">Bullish (DI+ &gt; DI-)</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">VOL / VR</span><span class="text-slate-200">Normal / Mean-Rev</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">ADX (14)</span><span class="text-cyan-300">30.69 | Strong</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">ATR 14 / TR</span><span class="text-slate-200">7.26 / +38.2</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">DI+ / DI-</span><span class="text-slate-200">35.8 / 25.6</span></div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 flex justify-between"><span class="text-slate-500">MTS-ALL</span><span class="text-purple-300">30.69 • 25.82 • 52.61</span></div>
            </div>
        </section>

        <!-- PANEL 02: XAUUSD M1 EXECUTION -->
        <section id="panel2" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold text-purple-300">02 // XAUUSD M1 EXECUTION</span>
                    <span class="font-mono-tech text-[10px] text-cyan-300">BAR TIMER: <span id="m1Timer">00:06</span></span>
                </div>
                <div class="h-44 w-full bg-slate-950/70 border border-slate-800/90 rounded-lg p-2 mb-3">
                    <canvas id="xauChartM1"></canvas>
                </div>
                <div class="grid grid-cols-3 gap-2.5 font-mono-tech text-center">
                    <button type="button" onclick="executeQuickOrder('sell')" class="bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/40 rounded-lg py-2.5 transition">
                        <div class="text-[9px] text-rose-300">SELL (BID)</div>
                        <div id="m1Bid" class="text-base font-bold text-rose-400">3591.34</div>
                    </button>
                    <div class="bg-slate-950/80 border border-cyan-500/30 rounded-lg py-2.5 flex flex-col justify-center">
                        <div class="text-[9px] text-slate-400">ACTIVE LOTS</div>
                        <div id="m1ActiveLots" class="text-base font-bold text-cyan-300">0.85</div>
                    </div>
                    <button type="button" onclick="executeQuickOrder('buy')" class="bg-emerald-500/15 hover:bg-emerald-500/25 border border-emerald-500/40 rounded-lg py-2.5 transition">
                        <div class="text-[9px] text-emerald-300">BUY (ASK)</div>
                        <div id="m1Ask" class="text-base font-bold text-emerald-400">3591.64</div>
                    </button>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px]">
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 text-center"><span class="text-slate-500 block text-[8px]">SPREAD</span>0.30 pts</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 text-center"><span class="text-slate-500 block text-[8px]">SESSION</span>28 Dec 07:42</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 text-center"><span class="text-slate-500 block text-[8px]">MODE</span><span id="m1ModeTag" class="text-emerald-300">DEFENSE B1</span></div>
            </div>
        </section>
    </div>

    <!-- ROW 2: PANEL 03 & PANEL 04 (SIDE BY SIDE) -->
    <div id="row2" class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 03: EQUITY & HWM PROTECTION -->
        <section id="panel3" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-3">
                    <span class="font-orbitron text-xs font-bold text-emerald-300">03 // EQUITY &amp; HWM PROTECTION</span>
                    <span class="font-mono-tech text-[9px] px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full font-mono-tech text-[11px] border-collapse">
                        <thead>
                            <tr class="text-slate-500 border-b border-slate-800 text-left">
                                <th class="py-1.5 pr-2">METRIC</th>
                                <th class="py-1.5 px-2 text-right">VALUE</th>
                                <th class="py-1.5 pl-2 text-right">RULE / STATE</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-800/70">
                            <tr><td class="py-2 text-slate-400">BASELINE</td><td class="py-2 text-right text-slate-200">$100,000.00</td><td class="py-2 text-right text-slate-500">Rule 1.1 Anchor</td></tr>
                            <tr><td class="py-2 text-slate-400">CURRENT EQUITY</td><td id="p3CurEq" class="py-2 text-right text-cyan-300 font-bold">$102,050.00</td><td class="py-2 text-right text-slate-500">Live Balance</td></tr>
                            <tr><td class="py-2 text-slate-400">PEAK EQUITY</td><td id="p3PeakEq" class="py-2 text-right text-emerald-300">$102,050.00</td><td class="py-2 text-right text-slate-500">High Watermark</td></tr>
                            <tr><td class="py-2 text-slate-400">BANKED PROFIT</td><td id="p3Banked" class="py-2 text-right text-emerald-400">$2,050.00</td><td class="py-2 text-right text-slate-500">Lifetime Gains</td></tr>
                            <tr><td class="py-2 text-slate-400">50% PROFIT FLOOR</td><td id="p3Floor" class="py-2 text-right text-amber-300">$1,025.00</td><td class="py-2 text-right text-slate-500">Rule 2.1 / 3.1 Protection</td></tr>
                            <tr><td class="py-2 text-slate-400">PROFIT ALLOWANCE</td><td id="p3Allowance" class="py-2 text-right text-cyan-300">$1,025.00</td><td class="py-2 text-right text-slate-500">Cash Above Floor</td></tr>
                            <tr><td class="py-2 text-slate-400">ACTIVE BRACKET CAP</td><td id="p3BracketCap" class="py-2 text-right text-purple-300">$500.00</td><td class="py-2 text-right text-slate-500">Rule 3.4 Tier Lock</td></tr>
                            <tr><td class="py-2 text-slate-400">LOW BUFFER TRIGGER</td><td id="p3LowTrigger" class="py-2 text-right text-rose-300">$255.13</td><td class="py-2 text-right text-slate-500">Rule 3.2 Threshold</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </section>

        <!-- PANEL 04: SIZING & DAILY LIMITS -->
        <section id="panel4" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-3">
                    <span class="font-orbitron text-xs font-bold text-cyan-300">04 // SIZING &amp; DAILY LIMITS</span>
                    <span class="font-mono-tech text-[10px] text-slate-300">BAL: <span id="p2Balance">$102,050.00</span></span>
                </div>
                <div class="grid grid-cols-2 gap-2.5 font-mono-tech text-[10px] mb-3">
                    <div id="table025" class="bg-slate-950/70 border border-slate-800 rounded-lg p-2.5">
                        <div class="text-amber-300 font-bold mb-1.5">0.25% RISK ($250) • 6 max</div>
                        <div class="space-y-1 text-slate-400">
                            <div class="flex justify-between"><span>1.0 pts</span><span class="text-slate-200">2.50 lots</span></div>
                            <div class="flex justify-between"><span>1.5 pts</span><span class="text-slate-200">1.67 lots</span></div>
                            <div class="flex justify-between"><span>2.0 pts</span><span class="text-slate-200">1.25 lots</span></div>
                            <div class="flex justify-between"><span>2.5 pts</span><span class="text-slate-200">1.00 lots</span></div>
                            <div class="flex justify-between"><span>3.0 pts</span><span class="text-slate-200">0.83 lots</span></div>
                            <div class="flex justify-between"><span>4.0 pts</span><span class="text-slate-200">0.63 lots</span></div>
                            <div class="flex justify-between"><span>5.0 pts</span><span class="text-slate-200">0.50 lots</span></div>
                            <div class="flex justify-between"><span>6.0 pts</span><span class="text-slate-200">0.42 lots</span></div>
                            <div class="flex justify-between"><span>8.0 pts</span><span class="text-slate-200">0.31 lots</span></div>
                            <div class="flex justify-between"><span>10.0 pts</span><span class="text-slate-200">0.25 lots</span></div>
                        </div>
                    </div>
                    <div id="table050" class="bg-slate-950/70 border border-cyan-500/40 rounded-lg p-2.5">
                        <div class="text-cyan-300 font-bold mb-1.5">0.50% RISK ($500) • 3 max</div>
                        <div class="space-y-1 text-slate-400">
                            <div class="flex justify-between"><span>1.0 pts</span><span class="text-slate-200">5.00 lots</span></div>
                            <div class="flex justify-between"><span>1.5 pts</span><span class="text-slate-200">3.33 lots</span></div>
                            <div class="flex justify-between"><span>2.0 pts</span><span class="text-slate-200">2.50 lots</span></div>
                            <div class="flex justify-between"><span>2.5 pts</span><span class="text-slate-200">2.00 lots</span></div>
                            <div class="flex justify-between"><span>3.0 pts</span><span class="text-slate-200">1.67 lots</span></div>
                            <div class="flex justify-between"><span>4.0 pts</span><span class="text-slate-200">1.25 lots</span></div>
                            <div class="flex justify-between"><span>5.0 pts</span><span class="text-slate-200">1.00 lots</span></div>
                            <div class="flex justify-between"><span>6.0 pts</span><span class="text-slate-200">0.83 lots</span></div>
                            <div class="flex justify-between"><span>8.0 pts</span><span class="text-slate-200">0.63 lots</span></div>
                            <div class="flex justify-between"><span>10.0 pts</span><span class="text-slate-200">0.50 lots</span></div>
                        </div>
                    </div>
                </div>
                <div class="bg-slate-950/80 border border-emerald-500/30 rounded-lg p-2.5 font-mono-tech text-[10px] space-y-1">
                    <div class="flex justify-between"><span class="text-slate-500">DD Limit</span><span class="text-rose-400">-$2,000 (2%)</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">1% Target</span><span class="text-emerald-400">+$1,000.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Risk ($)</span><span id="p2RiskDollar" class="text-purple-300">$500.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Next Risk</span><span id="p2NextRisk" class="text-cyan-300">0.50%</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Daily PnL</span><span id="p2DailyPnl" class="text-emerald-400">$2,050.00</span></div>
                    <div class="flex justify-between"><span class="text-slate-500">Streak</span><span id="p2Streak" class="text-slate-200">1W / 0L</span></div>
                    <div id="p2SysHeadline" class="pt-1 text-emerald-300 font-bold">PROFIT LOCK: Target Hit</div>
                    <div id="p2SysSub" class="text-slate-400 text-[9px]">Target Achieved: +1% Profit Reached!</div>
                </div>
            </div>
            <div class="flex items-center justify-between font-mono-tech text-[10px]">
                <span class="text-slate-500">SETUPS</span>
                <span id="p2TradesLeft" class="text-cyan-300 font-bold">1 / 3 LEFT</span>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 05 & PANEL 06 (SIDE BY SIDE) -->
    <div id="row3" class="grid grid-cols-1 md:grid-cols-2 gap-3">

        <!-- PANEL 05: AUTOLOGGED PNL LEDGER -->
        <section id="panel5" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-1">
                    <span class="font-orbitron text-xs font-bold text-purple-300">05 // AUTOLOGGED PNL LEDGER</span>
                    <span id="ledgerCapBadge" class="font-mono-tech text-[9px] px-2 py-0.5 rounded bg-purple-500/20 border border-purple-400/40 text-purple-300">2 / 3 TRADES</span>
                </div>
                <p class="font-mono-tech text-[9px] text-slate-500 mb-2.5">Fees &amp; commissions included • Max 10 recent trades</p>
                <div class="overflow-x-auto">
                    <table class="w-full font-mono-tech text-[10px] border-collapse">
                        <thead>
                            <tr class="text-slate-500 border-b border-slate-800 text-left">
                                <th class="py-1.5 pr-1.5">#</th>
                                <th class="py-1.5 px-1.5">Date</th>
                                <th class="py-1.5 px-1.5 text-right">Gross</th>
                                <th class="py-1.5 px-1.5 text-right">Fees</th>
                                <th class="py-1.5 px-1.5 text-right">Net PnL</th>
                                <th class="py-1.5 px-1.5 text-right">Balance</th>
                                <th class="py-1.5 px-1.5 text-right">Daily</th>
                                <th class="py-1.5 px-1.5 text-right">Risk</th>
                                <th class="py-1.5 pl-1.5">System Action / Alert</th>
                            </tr>
                        </thead>
                        <tbody id="pnlTableBody" class="divide-y divide-slate-800/60"></tbody>
                    </table>
                </div>
            </div>
            <div class="grid grid-cols-2 gap-2 font-mono-tech text-[9px]">
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 text-slate-400">RULE 1.2 / 1.3: 3L → 0.25%; 2W → 0.50%</div>
                <div class="bg-slate-950/70 border border-slate-800 rounded px-2.5 py-1.5 text-slate-400">RULE 2.1 WIN-CAP: +1% locks +0.5% trailing floor</div>
            </div>
        </section>

        <!-- PANEL 06: PROFIT DEFENSE TELEMETRY -->
        <section id="panel6" class="glass-panel p-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold text-emerald-300">06 // PROFIT DEFENSE TELEMETRY</span>
                    <div class="flex items-center gap-1.5 font-mono-tech text-[10px]">
                        <span class="text-slate-500">STOP:</span>
                        <select id="defenseStopSelect" onchange="selectStopPt(parseInt(this.value, 10))" class="bg-slate-900 border border-emerald-500/40 rounded px-1.5 py-0.5 text-emerald-300 focus:outline-none">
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
                </div>
                <div class="flex items-center justify-between font-mono-tech text-[10px] mb-2">
                    <span id="defTitle" class="text-cyan-300 font-bold">3 POINT STOP // PROFIT DEFENSE</span>
                    <span class="text-slate-500">PIP VAL: $100 • 3-BULLET SCALING (25/25/50%)</span>
                </div>
                <table class="w-full font-mono-tech text-[10px] border-collapse mb-3">
                    <thead>
                        <tr class="text-slate-500 border-b border-slate-800 text-left">
                            <th class="py-1.5">BULLETS IN MAGAZINE</th>
                            <th class="py-1.5 text-right">BUFFER ($)</th>
                            <th class="py-1.5 text-right">LOT SIZE</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-800/70">
                        <tr><td class="py-1.5 text-slate-300">Bullet 1 (25% Buffer)</td><td id="defB1Cash" class="py-1.5 text-right text-cyan-300">$256.25</td><td id="defB1Lot" class="py-1.5 text-right text-purple-300">0.85 lots</td></tr>
                        <tr><td class="py-1.5 text-slate-300">Bullet 2 (25% Buffer)</td><td id="defB2Cash" class="py-1.5 text-right text-cyan-300">$256.25</td><td id="defB2Lot" class="py-1.5 text-right text-purple-300">0.85 lots</td></tr>
                        <tr><td class="py-1.5 text-slate-300">Bullet 3 (50% Buffer)</td><td id="defB3Cash" class="py-1.5 text-right text-cyan-300">$512.50</td><td id="defB3Lot" class="py-1.5 text-right text-purple-300">1.71 lots</td></tr>
                    </tbody>
                </table>
                <div class="grid grid-cols-3 gap-2 font-mono-tech text-[10px] text-center mb-3">
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-2"><span class="text-slate-500 block text-[8px]">GROSS GAIN</span><span id="defGross" class="text-emerald-400 font-bold">$2,050.00</span></div>
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-2"><span class="text-slate-500 block text-[8px]">50% FLOOR</span><span id="defFloor" class="text-amber-300 font-bold">$1,025.00</span></div>
                    <div class="bg-slate-950/70 border border-slate-800 rounded p-2"><span class="text-slate-500 block text-[8px]">AVAIL BUFFER</span><span id="defAvail" class="text-cyan-300 font-bold">$1,025.00</span></div>
                </div>
            </div>
            <div>
                <div class="font-mono-tech text-[9px] text-slate-500 mb-1.5">1–10 PT STOP MATRIX (BULLET 1 LOTS):</div>
                <div id="stopMiniGrid" class="grid grid-cols-5 gap-1.5 font-mono-tech text-[9px]"></div>
            </div>
        </section>
    </div>

<script>
function scrollToRow(rowId, btn) {
    document.querySelectorAll('.top-tab').forEach(el => el.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(rowId).scrollIntoView({ behavior: 'smooth', block: 'start' });
}

setInterval(() => {
    document.getElementById('utcClock').textContent = new Date().toISOString().substring(11, 19);
}, 1000);

// M1 Candle Countdown & Live Tick Simulation
let m1Sec = 6;
setInterval(() => {
    m1Sec = m1Sec > 0 ? m1Sec - 1 : 59;
    document.getElementById('m1Timer').textContent = '00:' + String(m1Sec).padStart(2, '0');
    const jitter = (Math.random() - 0.5) * 0.4;
    const bid = (3591.34 + jitter).toFixed(2);
    const ask = (parseFloat(bid) + 0.30).toFixed(2);
    document.getElementById('m1Bid').textContent = bid;
    document.getElementById('m1Ask').textContent = ask;
}, 1000);

// 1H Regime Chart
new Chart(document.getElementById('xauChart1H').getContext('2d'), {
    type: 'line',
    data: {
        labels: ['22:00','00:00','02:00','04:00','06:00','08:00','10:00','12:00','14:00','16:00'],
        datasets: [{
            label: 'XAUUSD 1H',
            data: [3704, 3691, 3678, 3664, 3655, 3648, 3642, 3639, 3637, 3636.38],
            borderColor: '#00f0ff',
            backgroundColor: 'rgba(0, 240, 255, 0.12)',
            borderWidth: 2,
            tension: 0.35,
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

// M1 Execution Chart
new Chart(document.getElementById('xauChartM1').getContext('2d'), {
    type: 'line',
    data: {
        labels: ['01:24','02:27','03:30','04:33','05:36','06:39','07:42'],
        datasets: [{
            label: 'XAUUSD M1',
            data: [3661.2, 3648.5, 3635.0, 3622.4, 3608.9, 3598.1, 3591.34],
            borderColor: '#b537f2',
            backgroundColor: 'rgba(181, 55, 242, 0.14)',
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

function createInitialState() {
    return {
        baseline: 100000.00,
        equity: 102050.00,
        peakEquity: 102050.00,
        dailyPnl: 2050.00,
        riskPct: 0.50,
        winStreak: 1,
        lossStreak: 0,
        sessionTrades: 2,
        profitLockActive: true,
        halted: false,
        trades: [
            { id: 10, date: '12-28 07:42', gross: 1272.00, fees: -22.00, net: 1250.00, bal: 102050.00, daily: 2050.00, riskDollar: 500.00, riskPct: 0.50, alert: 'PROFIT LOCK: +1% Target -> Defense Telemetry' },
            { id: 9,  date: '12-28 04:33', gross: 818.00,  fees: -18.00, net: 800.00,  bal: 100800.00, daily: 800.00,  riskDollar: 500.00, riskPct: 0.50, alert: 'STANDARD: +1.6R Mean-Reversion' }
        ]
    };
}

let state = createInitialState();

function fmtMoney(val) {
    const sign = val < 0 ? '-' : '';
    return sign + '$' + Math.abs(val).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function syncStopSelection() {
    const val = document.getElementById('simStopPts').value;
    document.getElementById('defenseStopSelect').value = val;
    renderDefenseMatrix();
}

function renderAll() {
    const floorProfit = state.dailyPnl > 0 ? state.dailyPnl * 0.50 : 0;
    const availBuffer = state.dailyPnl > 0 ? state.dailyPnl - floorProfit : 0;
    const lowTrigger = availBuffer * 0.25;
    const bracketCap = Math.floor(state.equity / 5000) * 5000 * 0.005;
    const nextRiskDollar = bracketCap * (state.riskPct / 0.50);

    document.getElementById('topEquity').textContent = fmtMoney(state.equity);
    document.getElementById('topDailyPnl').textContent = (state.dailyPnl >= 0 ? '+' : '') + fmtMoney(state.dailyPnl);
    document.getElementById('topDailyPnl').className = 'font-mono-tech text-xs md:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = `${fmtMoney(nextRiskDollar)} (${state.riskPct.toFixed(2)}%)`;

    document.getElementById('p2Balance').textContent = fmtMoney(state.equity);
    document.getElementById('p2RiskDollar').textContent = fmtMoney(nextRiskDollar);
    document.getElementById('p2NextRisk').textContent = `${state.riskPct.toFixed(2)}%`;
    document.getElementById('p2DailyPnl').textContent = fmtMoney(state.dailyPnl);
    document.getElementById('p2Streak').textContent = `${state.winStreak}W / ${state.lossStreak}L`;
    document.getElementById('p2TradesLeft').textContent = `${Math.max(0, 3 - state.sessionTrades)} / 3 LEFT`;
    document.getElementById('sidebarTradeCap').textContent = `SETUPS: ${state.sessionTrades} / 3`;
    document.getElementById('ledgerCapBadge').textContent = `${state.sessionTrades} / 3 TRADES`;

    const t025 = document.getElementById('table025');
    const t050 = document.getElementById('table050');
    if (state.riskPct === 0.25) {
        t025.classList.add('border-amber-400');
        t050.classList.remove('border-cyan-500/40');
    } else {
        t050.classList.add('border-cyan-500/40');
        t025.classList.remove('border-amber-400');
    }

    const badge = document.getElementById('globalModeBadge');
    const head = document.getElementById('p2SysHeadline');
    const sub = document.getElementById('p2SysSub');
    if (state.halted) {
        badge.textContent = 'TERMINAL LOCKED';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-rose-500/20 border border-rose-400/50 text-rose-300 font-bold';
        head.textContent = 'SESSION TERMINATED';
        sub.textContent = 'Daily limit or 3-setup cap reached.';
    } else if (state.profitLockActive) {
        badge.textContent = 'PROFIT LOCK: TARGET HIT';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
        head.textContent = 'PROFIT LOCK: Target Hit';
        sub.textContent = 'Target Achieved: +1% Profit Reached!';
    } else {
        badge.textContent = 'STANDARD OPERATION';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold';
        head.textContent = 'STANDARD OPERATION';
        sub.textContent = `Operating at ${state.riskPct.toFixed(2)}% risk.`;
    }

    document.getElementById('p3CurEq').textContent = fmtMoney(state.equity);
    document.getElementById('p3PeakEq').textContent = fmtMoney(state.peakEquity);
    document.getElementById('p3Banked').textContent = fmtMoney(state.equity - state.baseline);
    document.getElementById('p3Floor').textContent = fmtMoney(floorProfit);
    document.getElementById('p3Allowance').textContent = fmtMoney(availBuffer);
    document.getElementById('p3BracketCap').textContent = fmtMoney(bracketCap);
    document.getElementById('p3LowTrigger').textContent = fmtMoney(lowTrigger);

    renderDefenseMatrix(availBuffer, floorProfit);

    const tbody = document.getElementById('pnlTableBody');
    tbody.innerHTML = '';
    state.trades.slice(0, 10).forEach(t => {
        const netColor = t.net >= 0 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold';
        tbody.innerHTML += `
            <tr>
                <td class="py-1.5 pr-1.5 text-slate-500">#${t.id}</td>
                <td class="py-1.5 px-1.5 text-slate-300 whitespace-nowrap">${t.date}</td>
                <td class="py-1.5 px-1.5 text-right text-slate-200">${fmtMoney(t.gross)}</td>
                <td class="py-1.5 px-1.5 text-right text-amber-300">${fmtMoney(t.fees)}</td>
                <td class="py-1.5 px-1.5 text-right ${netColor}">${fmtMoney(t.net)}</td>
                <td class="py-1.5 px-1.5 text-right text-cyan-300">${fmtMoney(t.bal)}</td>
                <td class="py-1.5 px-1.5 text-right text-slate-200">${fmtMoney(t.daily)}</td>
                <td class="py-1.5 px-1.5 text-right text-purple-300 whitespace-nowrap">${fmtMoney(t.riskDollar)} (${t.riskPct.toFixed(2)}%)</td>
                <td class="py-1.5 pl-1.5 text-slate-400">${t.alert}</td>
            </tr>`;
    });
}

function renderDefenseMatrix(availBufferOverride, floorProfitOverride) {
    const floorProfit = floorProfitOverride !== undefined ? floorProfitOverride : (state.dailyPnl > 0 ? state.dailyPnl * 0.50 : 0);
    const availBuffer = availBufferOverride !== undefined ? availBufferOverride : (state.dailyPnl > 0 ? state.dailyPnl - floorProfit : 0);
    const stopPts = parseInt(document.getElementById('defenseStopSelect').value, 10);
    const pipVal = 100;
    const b1Cash = availBuffer * 0.25;
    const b2Cash = availBuffer * 0.25;
    const b3Cash = availBuffer * 0.50;
    const b1Lots = (b1Cash / (stopPts * pipVal)).toFixed(2);

    document.getElementById('defTitle').textContent = `${stopPts} POINT STOP // PROFIT DEFENSE`;
    document.getElementById('defB1Cash').textContent = fmtMoney(b1Cash);
    document.getElementById('defB2Cash').textContent = fmtMoney(b2Cash);
    document.getElementById('defB3Cash').textContent = fmtMoney(b3Cash);
    document.getElementById('defB1Lot').textContent = `${b1Lots} lots`;
    document.getElementById('defB2Lot').textContent = `${(b2Cash / (stopPts * pipVal)).toFixed(2)} lots`;
    document.getElementById('defB3Lot').textContent = `${(b3Cash / (stopPts * pipVal)).toFixed(2)} lots`;
    document.getElementById('defGross').textContent = fmtMoney(state.dailyPnl);
    document.getElementById('defFloor').textContent = fmtMoney(floorProfit);
    document.getElementById('defAvail').textContent = fmtMoney(availBuffer);

    document.getElementById('m1ActiveLots').textContent = state.profitLockActive ? b1Lots : (500 / (stopPts * pipVal)).toFixed(2);
    document.getElementById('m1ModeTag').textContent = state.profitLockActive ? 'DEFENSE B1' : 'STANDARD';

    const mini = document.getElementById('stopMiniGrid');
    mini.innerHTML = '';
    for (let p = 1; p <= 10; p++) {
        const active = p === stopPts ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold' : 'border-slate-800 bg-slate-950/70 text-slate-400 hover:border-slate-600';
        const lot1 = (b1Cash / (p * pipVal)).toFixed(2);
        mini.innerHTML += `<button type="button" onclick="selectStopPt(${p})" class="border rounded py-1.5 text-center transition ${active}"><span class="block">${p}pt</span><span class="text-[7.5px] text-purple-300">${lot1}L</span></button>`;
    }
}

function selectStopPt(p) {
    document.getElementById('defenseStopSelect').value = p;
    document.getElementById('simStopPts').value = p;
    renderDefenseMatrix();
}

function executeQuickOrder(side) {
    logSimulatedTrade();
}

function logSimulatedTrade() {
    if (state.halted || state.sessionTrades >= 3) {
        state.halted = true;
        renderAll();
        return;
    }
    const stopPts = parseFloat(document.getElementById('simStopPts').value);
    const rMult = parseFloat(document.getElementById('simOutcomeR').value);
    const bracketCap = Math.floor(state.equity / 5000) * 5000 * 0.005;
    const riskDollar = bracketCap * (state.riskPct / 0.50);
    const lots = riskDollar / (stopPts * 100);
    const fees = -(lots * 7.0);
    const gross = riskDollar * rMult;
    const net = gross + fees;

    state.equity += net;
    state.dailyPnl += net;
    if (state.equity > state.peakEquity) state.peakEquity = state.equity;
    state.sessionTrades += 1;

    let alertMsg = 'STANDARD EXECUTION';
    if (rMult > 0) {
        state.winStreak += 1;
        state.lossStreak = 0;
        if (state.riskPct === 0.25 && state.winStreak >= 2) {
            state.riskPct = 0.50;
            alertMsg = 'RULE 1.3: 2 Wins -> Restored 0.50% Risk';
        }
    } else if (rMult < 0) {
        state.lossStreak += 1;
        state.winStreak = 0;
        if (state.lossStreak >= 3 || state.equity < state.baseline) {
            state.riskPct = 0.25;
            alertMsg = 'RULE 1.2: Scaled Down to 0.25% Risk';
        }
    } else {
        alertMsg = 'RULE 3.3: Breakeven Streak Freeze';
    }

    if (state.dailyPnl >= 1000) {
        state.profitLockActive = true;
        alertMsg = 'RULE 2.1: Profit Lock (+0.5% Trailing Floor)';
    }
    if (state.dailyPnl <= -2000) {
        state.halted = true;
        alertMsg = 'RULE 2.2: -2% Daily Loss Breaker HALT';
    } else if (state.sessionTrades >= 3) {
        state.halted = true;
        alertMsg = 'MAX CAP: 3 Setups Reached -> Terminal Locked';
    }

    const nextId = state.trades.length > 0 ? state.trades[0].id + 1 : 1;
    const nowStr = new Date().toISOString().substring(5, 16).replace('T', ' ');
    state.trades.unshift({
        id: nextId,
        date: nowStr,
        gross: gross,
        fees: fees,
        net: net,
        bal: state.equity,
        daily: state.dailyPnl,
        riskDollar: riskDollar,
        riskPct: state.riskPct,
        alert: alertMsg
    });
    renderAll();
}

function resetSession() {
    state = createInitialState();
    renderAll();
}

renderAll();
</script>
</body>
</html>
"""

components.html(dashboard_html, height=1180, scrolling=True)
