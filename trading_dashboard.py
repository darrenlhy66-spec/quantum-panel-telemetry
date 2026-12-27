import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QUANTUM // Trading & Risk Telemetry Hub",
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
        --panel-bg: rgba(11, 17, 32, 0.88);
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
    .nav-item {
        transition: all 0.2s ease;
        border-left: 3px solid transparent;
    }
    .nav-item:hover, .nav-item.active {
        background: linear-gradient(90deg, rgba(0, 240, 255, 0.16), transparent);
        border-left: 3px solid var(--cyan);
        color: #fff;
        text-shadow: 0 0 8px rgba(0, 240, 255, 0.6);
    }
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.3); border-radius: 4px; }
</style>
</head>
<body class="flex flex-col lg:flex-row min-h-screen w-full p-2.5 lg:p-3 gap-3">

    <!-- MOBILE BACKDROP -->
    <div id="mobileBackdrop" onclick="toggleSidebar()" class="fixed inset-0 bg-black/75 z-30 hidden lg:hidden backdrop-blur-sm"></div>

    <!-- SIDEBAR -->
    <aside id="sidebarDrawer" class="glass-panel fixed lg:static inset-y-2.5 left-2.5 z-40 w-64 lg:w-60 flex flex-col justify-between p-4 shrink-0 transform -translate-x-[115%] lg:translate-x-0 transition-transform duration-300 ease-out">
        <div>
            <div class="flex items-center justify-between pb-4 border-b border-slate-800/80">
                <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.25)]">
                        <span class="text-cyan-400 font-orbitron font-bold text-sm">Q//T</span>
                    </div>
                    <div>
                        <div class="font-orbitron font-bold text-sm tracking-wider text-white">QUANTUM RISK</div>
                        <div class="text-[10px] tracking-[0.18em] text-cyan-400 font-semibold">TELEMETRY TERMINAL</div>
                    </div>
                </div>
                <button onclick="toggleSidebar()" class="lg:hidden text-slate-400 hover:text-white p-1 text-lg">✕</button>
            </div>

            <div class="mt-4">
                <div class="text-[10px] font-mono-tech text-slate-500 tracking-widest mb-2 px-2">PANEL NAVIGATION</div>
                <nav class="space-y-1 text-xs font-semibold tracking-wide text-slate-400">
                    <button onclick="scrollToPanel('panel1', this)" class="nav-item active w-full text-left px-3 py-2 rounded-r-lg flex items-center gap-2">
                        <span class="text-cyan-400">01</span> Market Regime &amp; Chart
                    </button>
                    <button onclick="scrollToPanel('panel2', this)" class="nav-item w-full text-left px-3 py-2 rounded-r-lg flex items-center gap-2">
                        <span class="text-purple-400">02</span> Sizing &amp; Daily Limits
                    </button>
                    <button onclick="scrollToPanel('panel3', this)" class="nav-item w-full text-left px-3 py-2 rounded-r-lg flex items-center gap-2">
                        <span class="text-cyan-400">03</span> Equity &amp; HWM Locks
                    </button>
                    <button onclick="scrollToPanel('panel4', this)" class="nav-item w-full text-left px-3 py-2 rounded-r-lg flex items-center gap-2">
                        <span class="text-purple-400">04</span> Profit Defense Matrix
                    </button>
                    <button onclick="scrollToPanel('panel5', this)" class="nav-item w-full text-left px-3 py-2 rounded-r-lg flex items-center gap-2">
                        <span class="text-emerald-400">05</span> Autologged PnL Ledger
                    </button>
                </nav>
            </div>

            <!-- INTERACTIVE TRADE SIMULATOR -->
            <div class="mt-5 pt-4 border-t border-slate-800/80">
                <div class="text-[10px] font-mono-tech text-slate-500 tracking-widest mb-2 px-1">EXECUTION SIMULATOR</div>
                <div class="space-y-2">
                    <div class="grid grid-cols-2 gap-1.5">
                        <div>
                            <label class="text-[9px] font-mono-tech text-slate-400 block">STOP (PTS)</label>
                            <select id="simStopPts" class="w-full bg-slate-900 border border-cyan-500/30 rounded px-2 py-1 text-xs font-mono-tech text-cyan-300">
                                <option value="1">1.0 pt</option>
                                <option value="2">2.0 pts</option>
                                <option value="3" selected>3.0 pts</option>
                                <option value="4">4.0 pts</option>
                                <option value="5">5.0 pts</option>
                                <option value="6">6.0 pts</option>
                                <option value="8">8.0 pts</option>
                                <option value="10">10.0 pts</option>
                            </select>
                        </div>
                        <div>
                            <label class="text-[9px] font-mono-tech text-slate-400 block">OUTCOME (R)</label>
                            <select id="simOutcomeR" class="w-full bg-slate-900 border border-purple-500/30 rounded px-2 py-1 text-xs font-mono-tech text-purple-300">
                                <option value="2.0">+2.0R (Win)</option>
                                <option value="1.5">+1.5R (Win)</option>
                                <option value="1.0" selected>+1.0R (Win)</option>
                                <option value="0">0.0R (BE)</option>
                                <option value="-1.0">-1.0R (Loss)</option>
                            </select>
                        </div>
                    </div>
                    <button onclick="logSimulatedTrade()" class="w-full py-1.5 rounded-lg bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/60 text-cyan-300 font-mono-tech text-[11px] font-bold tracking-wider transition">
                        + EXECUTE &amp; AUTOLOG
                    </button>
                    <button onclick="resetSession()" class="w-full py-1 rounded-lg bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-400 font-mono-tech text-[10px] transition">
                        RESET TO $102,050 STATE
                    </button>
                </div>
            </div>
        </div>

        <div class="bg-slate-950/85 border border-slate-800/90 rounded-lg p-3 text-[10px] font-mono-tech space-y-1 mt-4">
            <div class="flex justify-between"><span class="text-slate-500">RULE 2.1:</span><span class="text-emerald-400">+1% LOCK / +0.5% FLR</span></div>
            <div class="flex justify-between"><span class="text-slate-500">RULE 2.2:</span><span class="text-rose-400">-2.0% HARD HALT</span></div>
            <div class="flex justify-between"><span class="text-slate-500">MAX SETUPS:</span><span id="sidebarTradeCap" class="text-cyan-300">2 / 3 USED</span></div>
            <div class="flex justify-between"><span class="text-slate-500">UTC:</span><span id="utcClock" class="text-slate-300">--:--:--</span></div>
        </div>
    </aside>

    <!-- MAIN CONTENT -->
    <main class="flex-1 flex flex-col gap-3 min-w-0">
        <!-- HEADER -->
        <header class="glass-panel px-4 py-3 flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-3">
                <button onclick="toggleSidebar()" class="lg:hidden px-2.5 py-1.5 rounded bg-slate-900 border border-cyan-500/40 text-cyan-300 text-xs font-mono-tech">☰ MENU</button>
                <div>
                    <div class="flex items-center gap-2 flex-wrap">
                        <h1 class="font-orbitron font-bold text-sm sm:text-base tracking-wider text-white">XAUUSD // RISK &amp; PROFIT DEFENSE HUB</h1>
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PROFIT LOCK: TARGET HIT</span>
                    </div>
                    <div class="text-[11px] font-mono-tech text-slate-400">GOLD SPOT / U.S. DOLLAR • 1H REGIME • PEPPERSTONE • <span class="text-emerald-400">LIVE</span></div>
                </div>
            </div>
            <div class="flex items-center gap-4 text-right">
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">CURRENT EQUITY</div>
                    <div id="topEquity" class="font-mono-tech text-xs sm:text-sm font-bold text-white">$102,050.00</div>
                </div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">DAILY PNL</div>
                    <div id="topDailyPnl" class="font-mono-tech text-xs sm:text-sm font-bold text-emerald-400">+$2,050.00</div>
                </div>
                <div>
                    <div class="text-[9px] font-mono-tech text-slate-500">NEXT RISK</div>
                    <div id="topNextRisk" class="font-mono-tech text-xs sm:text-sm font-bold text-cyan-300">$500.00 (0.50%)</div>
                </div>
            </div>
        </header>

        <!-- PANEL 1: REGIME & CHART -->
        <section id="panel1" class="glass-panel p-4">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
                <div class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">01 // XAUUSD REGIME TELEMETRY</div>
                <div class="font-mono-tech text-sm font-bold text-white">3,636.38 <span class="text-emerald-400 text-xs">(+0.00%)</span></div>
            </div>
            <div class="grid grid-cols-1 lg:grid-cols-3 gap-3">
                <div class="lg:col-span-2 h-56 bg-slate-950/70 rounded-lg border border-slate-800/80 p-2">
                    <canvas id="xauChart"></canvas>
                </div>
                <div class="bg-slate-950/70 rounded-lg border border-slate-800/80 p-3 font-mono-tech text-xs space-y-1.5">
                    <div class="text-cyan-300 font-semibold">CHOP (12, 1): 48.27</div>
                    <div class="text-slate-400">CHOP: Transition • Hurst: Random Walk</div>
                    <div class="text-emerald-400">Cross: Bullish (DI+ &gt; DI-)</div>
                    <div class="text-slate-400">Vol / VR: Normal / Mean-Rev</div>
                    <div class="text-slate-300">ADX (14): 30.69 | Existing | Strong</div>
                    <div class="text-slate-300">ATR 14: 7.26 | TR: +38.2</div>
                    <div class="text-slate-300">DI+ / DI-: 35.8 / 25.6</div>
                    <div class="text-purple-300 text-[11px] pt-1 border-t border-slate-800">MTS-ALL: 30.69 • 25.82 • 52.61</div>
                </div>
            </div>
        </section>

        <!-- PANEL 2: SIZING & DAILY LIMITS -->
        <section id="panel2" class="glass-panel p-4 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="font-orbitron text-xs font-bold tracking-wider text-purple-300">02 // SIZING &amp; DAILY LIMITS</div>
                <div class="font-mono-tech text-xs text-slate-300">BAL: <span id="p2Balance" class="text-white font-bold">$102,050.00</span></div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                <div id="table025" class="bg-slate-950/70 rounded-lg border border-slate-800 p-3 transition">
                    <div class="text-[11px] font-mono-tech text-amber-300 font-bold mb-2">0.25% RISK ($250)</div>
                    <table class="w-full text-xs font-mono-tech">
                        <thead><tr class="text-slate-500 border-b border-slate-800"><th class="text-left py-1">Dist (pts)</th><th class="text-right py-1">Lot Size</th></tr></thead>
                        <tbody class="divide-y divide-slate-900">
                            <tr><td>1.0</td><td class="text-right">2.50</td></tr><tr><td>1.5</td><td class="text-right">1.67</td></tr>
                            <tr><td>2.0</td><td class="text-right">1.25</td></tr><tr><td>2.5</td><td class="text-right">1.00</td></tr>
                            <tr><td>3.0</td><td class="text-right">0.83</td></tr><tr><td>4.0</td><td class="text-right">0.63</td></tr>
                            <tr><td>5.0</td><td class="text-right">0.50</td></tr><tr><td>6.0</td><td class="text-right">0.42</td></tr>
                            <tr><td>7.0</td><td class="text-right">0.36</td></tr><tr><td>8.0</td><td class="text-right">0.31</td></tr>
                            <tr><td>9.0</td><td class="text-right">0.28</td></tr><tr><td>10.0</td><td class="text-right">0.25</td></tr>
                        </tbody>
                    </table>
                </div>
                <div id="table050" class="bg-slate-950/70 rounded-lg border border-cyan-500/40 p-3 transition">
                    <div class="text-[11px] font-mono-tech text-cyan-300 font-bold mb-2">0.50% RISK ($500)</div>
                    <table class="w-full text-xs font-mono-tech">
                        <thead><tr class="text-slate-500 border-b border-slate-800"><th class="text-left py-1">Dist (pts)</th><th class="text-right py-1">Lot Size</th></tr></thead>
                        <tbody class="divide-y divide-slate-900">
                            <tr><td>1.0</td><td class="text-right">5.00</td></tr><tr><td>1.5</td><td class="text-right">3.33</td></tr>
                            <tr><td>2.0</td><td class="text-right">2.50</td></tr><tr><td>2.5</td><td class="text-right">2.00</td></tr>
                            <tr><td>3.0</td><td class="text-right">1.67</td></tr><tr><td>4.0</td><td class="text-right">1.25</td></tr>
                            <tr><td>5.0</td><td class="text-right">1.00</td></tr><tr><td>6.0</td><td class="text-right">0.83</td></tr>
                            <tr><td>7.0</td><td class="text-right">0.71</td></tr><tr><td>8.0</td><td class="text-right">0.63</td></tr>
                            <tr><td>9.0</td><td class="text-right">0.56</td></tr><tr><td>10.0</td><td class="text-right">0.50</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-6 gap-2 font-mono-tech text-xs bg-slate-950/80 border border-slate-800 rounded-lg p-3">
                <div><span class="text-slate-500 block text-[10px]">DAILY DD LIMIT</span><span class="text-rose-400">-$2,000 (2%)</span></div>
                <div><span class="text-slate-500 block text-[10px]">1% TARGET</span><span class="text-emerald-400">+$1,000.00</span></div>
                <div><span class="text-slate-500 block text-[10px]">RISK ($)</span><span id="p2RiskDollar" class="text-white">$500.00</span></div>
                <div><span class="text-slate-500 block text-[10px]">NEXT RISK</span><span id="p2NextRisk" class="text-cyan-300">$500.00 (0.50%)</span></div>
                <div><span class="text-slate-500 block text-[10px]">DAILY PNL</span><span id="p2DailyPnl" class="text-emerald-400">$2,050.00</span></div>
                <div><span class="text-slate-500 block text-[10px]">STREAK (W/L)</span><span id="p2Streak" class="text-white">1W / 0L</span></div>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2 bg-emerald-500/10 border border-emerald-500/30 rounded-lg px-3 py-2 text-xs font-mono-tech">
                <div>
                    <span id="p2SysHeadline" class="font-bold text-emerald-300">PROFIT LOCK: Target Hit</span>
                    <span id="p2SysSub" class="text-slate-300 ml-2">Target Achieved: &gt;1% Profit Reached. Defense Telemetry Active.</span>
                </div>
                <div id="p2TradesLeft" class="text-cyan-300 font-bold">1 / 3 LEFT</div>
            </div>
        </section>

        <!-- PANEL 3: EQUITY & HWM PROTECTION -->
        <section id="panel3" class="glass-panel p-4">
            <div class="flex items-center justify-between mb-3">
                <div class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">03 // EQUITY &amp; HWM PROTECTION</div>
                <span class="text-[10px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">PASS</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-xs font-mono-tech">
                    <thead><tr class="text-slate-500 border-b border-slate-800"><th class="text-left py-1.5">METRIC</th><th class="text-right py-1.5">VALUE</th><th class="text-right py-1.5">STATE / RULE</th></tr></thead>
                    <tbody class="divide-y divide-slate-900">
                        <tr><td class="py-1.5">BASELINE</td><td class="text-right">$100,000.00</td><td class="text-right text-slate-400">Rule 1.1 Anchor</td></tr>
                        <tr><td class="py-1.5">CURRENT EQUITY</td><td id="p3CurEq" class="text-right text-white">$102,050.00</td><td class="text-right text-slate-400">Live Balance</td></tr>
                        <tr><td class="py-1.5">PEAK EQUITY</td><td id="p3PeakEq" class="text-right text-cyan-300">$102,050.00</td><td class="text-right text-slate-400">High Watermark</td></tr>
                        <tr><td class="py-1.5">BANKED PROFIT</td><td id="p3Banked" class="text-right text-emerald-400">$2,050.00</td><td class="text-right text-slate-400">Lifetime Gains</td></tr>
                        <tr><td class="py-1.5">50% PROFIT FLOOR</td><td id="p3Floor" class="text-right text-amber-300">$1,025.00</td><td class="text-right text-slate-400">Rule 2.1 / 3.1 Lock</td></tr>
                        <tr><td class="py-1.5">PROFIT ALLOWANCE</td><td id="p3Allowance" class="text-right text-cyan-300">$1,025.00</td><td class="text-right text-slate-400">Cash Above Floor</td></tr>
                        <tr><td class="py-1.5">ACTIVE BRACKET CAP</td><td id="p3BracketCap" class="text-right text-white">$500.00</td><td class="text-right text-slate-400">Rule 3.2 Tier Lock</td></tr>
                        <tr><td class="py-1.5">LOW BUFFER TRIGGER</td><td id="p3LowTrigger" class="text-right text-rose-400">$255.13</td><td class="text-right text-slate-400">25% Buffer Floor</td></tr>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- PANEL 4: PROFIT DEFENSE TELEMETRY -->
        <section id="panel4" class="glass-panel p-4 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div id="defTitle" class="font-orbitron text-xs font-bold tracking-wider text-purple-300">3 POINT STOP // PROFIT DEFENSE</div>
                <div class="flex items-center gap-2 font-mono-tech text-xs">
                    <label for="defenseStopSelect" class="text-slate-400">STOP:</label>
                    <select id="defenseStopSelect" onchange="renderDefenseMatrix()" class="bg-slate-900 border border-purple-500/40 rounded px-2 py-1 text-purple-200">
                        <option value="1">1 pt stop</option><option value="2">2 pt stop</option><option value="3" selected>3 pt stop</option>
                        <option value="4">4 pt stop</option><option value="5">5 pt stop</option><option value="6">6 pt stop</option>
                        <option value="7">7 pt stop</option><option value="8">8 pt stop</option><option value="9">9 pt stop</option><option value="10">10 pt stop</option>
                    </select>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5 font-mono-tech text-xs">
                <div class="bg-slate-950/75 border border-slate-800 rounded-lg p-3">
                    <div class="text-slate-400 text-[10px]">BULLET 1 (25% BUFFER)</div>
                    <div id="defB1Cash" class="text-white font-bold text-sm mt-0.5">$256.25</div>
                    <div id="defB1Lot" class="text-cyan-300">0.85 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded-lg p-3">
                    <div class="text-slate-400 text-[10px]">BULLET 2 (25% BUFFER)</div>
                    <div id="defB2Cash" class="text-white font-bold text-sm mt-0.5">$256.25</div>
                    <div id="defB2Lot" class="text-cyan-300">0.85 lots</div>
                </div>
                <div class="bg-slate-950/75 border border-slate-800 rounded-lg p-3">
                    <div class="text-slate-400 text-[10px]">BULLET 3 (50% BUFFER)</div>
                    <div id="defB3Cash" class="text-white font-bold text-sm mt-0.5">$512.50</div>
                    <div id="defB3Lot" class="text-purple-300">1.71 lots</div>
                </div>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-xs bg-slate-950/80 border border-slate-800 rounded-lg p-2.5">
                <div><span class="text-slate-500 text-[10px] block">GROSS GAIN</span><span id="defGross" class="text-emerald-400">$2,050.00</span></div>
                <div><span class="text-slate-500 text-[10px] block">50% FLOOR</span><span id="defFloor" class="text-amber-300">$1,025.00</span></div>
                <div><span class="text-slate-500 text-[10px] block">AVAIL BUFFER</span><span id="defAvail" class="text-cyan-300">$1,025.00</span></div>
            </div>
            <div id="stopMiniGrid" class="grid grid-cols-5 sm:grid-cols-10 gap-1.5 font-mono-tech text-xs"></div>
        </section>

        <!-- PANEL 5: AUTOLOGGED PNL LEDGER -->
        <section id="panel5" class="glass-panel p-4 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="font-orbitron text-xs font-bold tracking-wider text-emerald-300">05 // AUTOLOGGED PNL LEDGER</div>
                <span id="ledgerCapBadge" class="text-[10px] font-mono-tech px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300">SESSION: 2 / 3 TRADES</span>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-xs font-mono-tech">
                    <thead>
                        <tr class="text-slate-500 border-b border-slate-800 text-left">
                            <th class="py-1.5 pr-2">Trade #</th><th class="py-1.5 pr-2">Date</th><th class="py-1.5 pr-2">Gross</th>
                            <th class="py-1.5 pr-2">Fees</th><th class="py-1.5 pr-2">Net</th><th class="py-1.5 pr-2">Bal</th>
                            <th class="py-1.5 pr-2">Daily</th><th class="py-1.5 pr-2">Risk $</th><th class="py-1.5 pr-2">Risk %</th>
                            <th class="py-1.5">System Action / Alert</th>
                        </tr>
                    </thead>
                    <tbody id="pnlTableBody" class="divide-y divide-slate-900"></tbody>
                </table>
            </div>
        </section>

        <!-- RULE FOOTER -->
        <footer class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 font-mono-tech text-[11px]">
            <div class="glass-panel p-3"><div class="text-cyan-300 font-bold">RULE 1.2 / 1.3</div><div class="text-slate-400">3 losses → 0.25% risk; 2 wins → 0.50%</div></div>
            <div class="glass-panel p-3"><div class="text-emerald-300 font-bold">RULE 2.1 WIN-CAP</div><div class="text-slate-400">+1.0% locks +0.50% trailing floor</div></div>
            <div class="glass-panel p-3"><div class="text-purple-300 font-bold">MAX 3 SETUPS</div><div class="text-slate-400">Terminal locks after 3 daily trades</div></div>
            <div class="glass-panel p-3"><div class="text-rose-300 font-bold">RULE 2.2 BREAKER</div><div class="text-slate-400">-2.0% daily PnL = hard shutdown</div></div>
        </footer>
    </main>

<script>
function toggleSidebar() {
    const drawer = document.getElementById('sidebarDrawer');
    const backdrop = document.getElementById('mobileBackdrop');
    const isClosed = drawer.classList.contains('-translate-x-[115%]');
    if (isClosed) {
        drawer.classList.remove('-translate-x-[115%]');
        backdrop.classList.remove('hidden');
    } else {
        drawer.classList.add('-translate-x-[115%]');
        backdrop.classList.add('hidden');
    }
}

function scrollToPanel(id, btn) {
    document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(id).scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (window.innerWidth < 1024) toggleSidebar();
}

function updateUtcClock() {
    const el = document.getElementById('utcClock');
    if (el) el.textContent = new Date().toISOString().substring(11, 19);
}
updateUtcClock();
setInterval(updateUtcClock, 1000);

const xauCtx = document.getElementById('xauChart').getContext('2d');
const xauLabels = ['22:00','00:00','02:00','04:00','06:00','08:00','10:00','12:00','14:00','16:00'];
const xauPrices = [3704, 3691, 3678, 3664, 3655, 3648, 3642, 3639, 3637, 3636.38];
new Chart(xauCtx, {
    type: 'line',
    data: {
        labels: xauLabels,
        datasets: [{
            label: 'XAUUSD',
            data: xauPrices,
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
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 9 } } },
            y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 9 } } }
        }
    }
});

const INITIAL_STATE = () => ({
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
        { id: 10, date: '2026-12-27 14:15', gross: 1272.00, fees: -22.00, net: 1250.00, bal: 102050.00, daily: 2050.00, riskDollar: 500.00, riskPct: 0.50, alert: 'PROFIT LOCK: +1% Target Hit -> Defense Telemetry' },
        { id: 9,  date: '2026-12-27 10:40', gross: 818.00,  fees: -18.00, net: 800.00,  bal: 100800.00, daily: 800.00,  riskDollar: 500.00, riskPct: 0.50, alert: 'STANDARD: +1.6R Mean-Reversion Execution' }
    ]
});

let state = INITIAL_STATE();

function fmtMoney(val) {
    const sign = val < 0 ? '-' : '';
    return sign + '$' + Math.abs(val).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function renderAll() {
    const floorProfit = state.dailyPnl > 0 ? state.dailyPnl * 0.50 : 0;
    const availBuffer = state.dailyPnl > 0 ? state.dailyPnl - floorProfit : 0;
    const lowTrigger = availBuffer * 0.25;
    const bracketCap = Math.floor(state.equity / 5000) * 5000 * 0.005;
    const nextRiskDollar = bracketCap * (state.riskPct / 0.50);

    document.getElementById('topEquity').textContent = fmtMoney(state.equity);
    const topDaily = document.getElementById('topDailyPnl');
    topDaily.textContent = (state.dailyPnl >= 0 ? '+' : '') + fmtMoney(state.dailyPnl);
    topDaily.className = 'font-mono-tech text-xs sm:text-sm font-bold ' + (state.dailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = `${fmtMoney(nextRiskDollar)} (${state.riskPct.toFixed(2)}%)`;

    document.getElementById('p2Balance').textContent = fmtMoney(state.equity);
    document.getElementById('p2RiskDollar').textContent = fmtMoney(nextRiskDollar);
    document.getElementById('p2NextRisk').textContent = `${fmtMoney(nextRiskDollar)} (${state.riskPct.toFixed(2)}%)`;
    document.getElementById('p2DailyPnl').textContent = fmtMoney(state.dailyPnl);
    document.getElementById('p2Streak').textContent = `${state.winStreak}W / ${state.lossStreak}L`;
    document.getElementById('p2TradesLeft').textContent = `${Math.max(0, 3 - state.sessionTrades)} / 3 LEFT`;
    document.getElementById('sidebarTradeCap').textContent = `${state.sessionTrades} / 3 USED`;
    document.getElementById('ledgerCapBadge').textContent = `SESSION: ${state.sessionTrades} / 3 TRADES`;

    const t025 = document.getElementById('table025');
    const t050 = document.getElementById('table050');
    if (state.riskPct === 0.25) {
        t025.classList.add('border-amber-400', 'shadow-[0_0_12px_rgba(251,191,36,0.15)]');
        t050.classList.remove('border-cyan-500/40', 'shadow-[0_0_12px_rgba(0,240,255,0.08)]');
    } else {
        t050.classList.add('border-cyan-500/40', 'shadow-[0_0_12px_rgba(0,240,255,0.08)]');
        t025.classList.remove('border-amber-400', 'shadow-[0_0_12px_rgba(251,191,36,0.15)]');
    }

    const badge = document.getElementById('globalModeBadge');
    const head = document.getElementById('p2SysHeadline');
    const sub = document.getElementById('p2SysSub');
    if (state.halted) {
        badge.textContent = 'TERMINAL LOCKED';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-rose-500/20 border border-rose-400/50 text-rose-300 font-bold';
        head.textContent = 'SESSION TERMINATED';
        sub.textContent = 'Daily limit or 3-setup max cap reached. Platform locked.';
    } else if (state.profitLockActive) {
        badge.textContent = 'PROFIT LOCK: TARGET HIT';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
        head.textContent = 'PROFIT LOCK: Target Hit';
        sub.textContent = `Target Achieved: >1% Profit Reached. Hard floor locked at +${fmtMoney(floorProfit)}.`;
    } else {
        badge.textContent = 'STANDARD OPERATION';
        badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold';
        head.textContent = 'STANDARD OPERATION';
        sub.textContent = `Operating at ${state.riskPct.toFixed(2)}% risk per setup.`;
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
        const netColor = t.net >= 0 ? 'text-emerald-400' : 'text-rose-400';
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td class="py-1.5 pr-2">#${t.id}</td>
            <td class="py-1.5 pr-2 text-slate-400">${t.date}</td>
            <td class="py-1.5 pr-2">${fmtMoney(t.gross)}</td>
            <td class="py-1.5 pr-2 text-slate-400">${fmtMoney(t.fees)}</td>
            <td class="py-1.5 pr-2 font-bold ${netColor}">${fmtMoney(t.net)}</td>
            <td class="py-1.5 pr-2">${fmtMoney(t.bal)}</td>
            <td class="py-1.5 pr-2">${fmtMoney(t.daily)}</td>
            <td class="py-1.5 pr-2">${fmtMoney(t.riskDollar)}</td>
            <td class="py-1.5 pr-2">${t.riskPct.toFixed(2)}%</td>
            <td class="py-1.5 text-slate-300">${t.alert}</td>
        `;
        tbody.appendChild(tr);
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
    const b1Lot = b1Cash / (stopPts * pipVal);
    const b2Lot = b2Cash / (stopPts * pipVal);
    const b3Lot = b3Cash / (stopPts * pipVal);

    document.getElementById('defTitle').textContent = `${stopPts} POINT STOP // PROFIT DEFENSE`;
    document.getElementById('defB1Cash').textContent = fmtMoney(b1Cash);
    document.getElementById('defB2Cash').textContent = fmtMoney(b2Cash);
    document.getElementById('defB3Cash').textContent = fmtMoney(b3Cash);
    document.getElementById('defB1Lot').textContent = `${b1Lot.toFixed(2)} lots`;
    document.getElementById('defB2Lot').textContent = `${b2Lot.toFixed(2)} lots`;
    document.getElementById('defB3Lot').textContent = `${b3Lot.toFixed(2)} lots`;
    document.getElementById('defGross').textContent = fmtMoney(state.dailyPnl);
    document.getElementById('defFloor').textContent = fmtMoney(floorProfit);
    document.getElementById('defAvail').textContent = fmtMoney(availBuffer);

    const mini = document.getElementById('stopMiniGrid');
    mini.innerHTML = '';
    for (let p = 1; p <= 10; p++) {
        const active = p === stopPts
            ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold'
            : 'border-slate-800 bg-slate-950/70 text-slate-400 hover:border-slate-600';
        const lot1 = (b1Cash / (p * pipVal)).toFixed(2);
        mini.innerHTML += `<button onclick="selectStopPt(${p})" class="border rounded p-1 text-center transition ${active}"><span class="block">${p}pt</span><span class="text-[8px] text-purple-300">${lot1}L</span></button>`;
    }
}

function selectStopPt(p) {
    document.getElementById('defenseStopSelect').value = p;
    renderDefenseMatrix();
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
    const nowStr = new Date().toISOString().replace('T', ' ').substring(0, 16);
    state.trades.unshift({
        id: nextId, date: nowStr, gross, fees, net,
        bal: state.equity, daily: state.dailyPnl, riskDollar,
        riskPct: state.riskPct, alert: alertMsg
    });
    renderAll();
}

function resetSession() {
    state = INITIAL_STATE();
    renderAll();
}

renderAll();
</script>
</body>
</html>
"""

components.html(dashboard_html, height=1150, scrolling=True)