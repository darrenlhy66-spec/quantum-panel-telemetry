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

SB_URL = "https://koxflndxaetxpnijsoxt.supabase.co"
SB_ANON = "sb_publishable_eoy7MAXmow-gIRkiIw-Vlg_iwtuazMQ"

TW_URL = "https://cdn.tailwindcss.com"
CJ_URL = "https://cdn.jsdelivr.net/npm/chart.js"
SB_JS_URL = "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"
LWC_URL = "https://unpkg.com/lightweight-charts@4.1.3/dist/lightweight-charts.standalone.production.js"
GF_URL = "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap"

page_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<script src="{TW_URL}"></script>
<script src="{CJ_URL}"></script>
<script src="{SB_JS_URL}"></script>
<script src="https://cdn.jsdelivr.net/npm/lightweight-charts@4.1.3/dist/lightweight-charts.standalone.production.js"></script>
<script>
if (typeof LightweightCharts === 'undefined') {{
    const s = document.createElement('script');
    s.src = 'https://unpkg.com/lightweight-charts@4.1.3/dist/lightweight-charts.standalone.production.js';
    s.async = false;
    document.head.appendChild(s);
}}
</script>
<link href="{GF_URL}" rel="stylesheet">
<style>
    :root {{
        --bg-dark: #050811;
        --panel-bg: rgba(11, 17, 32, 0.92);
        --border-glow: rgba(0, 240, 255, 0.24);
        --cyan: #00f0ff;
        --purple: #b537f2;
        --pink: #ff2a6d;
        --emerald: #10b981;
    }}
    * {{ box-sizing: border-box; }}
    html {{ font-size: 18px; }}
    body {{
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
    }}
    .font-orbitron {{ font-family: 'Orbitron', sans-serif; }}
    .font-mono-tech {{ font-family: 'JetBrains Mono', monospace; }}
    .glass-panel {{
        background: var(--panel-bg);
        backdrop-filter: blur(12px);
        border: 1px solid var(--border-glow);
        box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03);
        border-radius: 12px;
        position: relative;
    }}
    .glass-panel::before {{
        content: '';
        position: absolute;
        top: -1px; left: 20px; right: 20px; height: 1px;
        background: linear-gradient(90deg, transparent, var(--cyan), transparent);
        opacity: 0.6;
    }}
    .cyan-glow {{ text-shadow: 0 0 10px rgba(0, 240, 255, 0.5); }}
    .jammed-overlay {{
        background: repeating-linear-gradient(
            -45deg,
            rgba(255, 42, 109, 0.22),
            rgba(255, 42, 109, 0.22) 12px,
            rgba(10, 14, 26, 0.94) 12px,
            rgba(10, 14, 26, 0.94) 24px
        );
        backdrop-filter: blur(4px);
    }}
    @keyframes cyanDefensePulse3x {{
        0%   {{ box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03); border-color: rgba(0, 240, 255, 0.24); }}
        50%  {{ box-shadow: 0 0 50px rgba(0, 240, 255, 0.95), inset 0 0 32px rgba(0, 240, 255, 0.42); border-color: #00f0ff; }}
        100% {{ box-shadow: 0 0 25px rgba(0, 0, 0, 0.65), inset 0 0 15px rgba(0, 240, 255, 0.03); border-color: rgba(0, 240, 255, 0.24); }}
    }}
    .defense-glow-3x {{
        animation: cyanDefensePulse3x 0.85s ease-in-out 3;
        border-color: rgba(0, 240, 255, 0.85) !important;
        box-shadow: 0 0 34px rgba(0, 240, 255, 0.38), inset 0 0 20px rgba(0, 240, 255, 0.16) !important;
    }}
    .y-axis-grip {{
        position: absolute;
        top: 18px;
        right: 0;
        bottom: 14px;
        width: 58px;
        cursor: ns-resize;
        z-index: 15;
        touch-action: none;
    }}
    .y-axis-grip:hover {{
        background: rgba(0, 240, 255, 0.08);
        border-left: 1px dashed rgba(0, 240, 255, 0.45);
    }}
    body.is-dragging iframe {{
        pointer-events: none !important;
    }}
    ::-webkit-scrollbar {{ width: 5px; height: 5px; }}
    ::-webkit-scrollbar-thumb {{ background: rgba(0, 240, 255, 0.3); border-radius: 4px; }}
    .text-\\[8\\.5px\\] {{ font-size: 10.5px !important; line-height: 1.3 !important; }}
    .text-\\[9px\\]   {{ font-size: 11px !important;   line-height: 1.35 !important; }}
    .text-\\[9\\.5px\\] {{ font-size: 11.5px !important; line-height: 1.35 !important; }}
    .text-\\[10px\\]  {{ font-size: 12px !important;   line-height: 1.4 !important; }}
</style>
</head>
<body class="flex flex-col min-h-screen w-full p-3 gap-3">

    <!-- TOP COMMAND BAR (ACCOUNT A // ELEV8 MARKETS LTD) -->
    <header class="glass-panel px-4 py-2.5 flex flex-wrap items-center justify-between gap-3 shrink-0">
        <div class="flex items-center gap-3">
            <div class="w-9 h-9 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.25)] shrink-0">
                <span class="text-cyan-400 font-orbitron font-bold text-xs">Q//A</span>
            </div>
            <div>
                <div class="flex flex-wrap items-center gap-2">
                    <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">QUANTUM // ELEV8 MARKETS LTD (DEMO2)</h1>
                    <span class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold">ACCOUNT A • PURE DEMO ($0 FEES)</span>
                    <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold">STANDARD (0.50% RISK)</span>
                </div>
                <p class="text-[10px] text-slate-400 font-mono-tech">REALIZED +1% LOCK ONLY • UNLIMITED SETUPS • MYT <span id="mytClock" class="text-cyan-300">--:--:--</span> • NEXT SESSION RESET IN <span id="nextResetClock" class="text-amber-300">--:--:--</span></p>
            </div>
        </div>

        <div class="flex flex-wrap items-center gap-4">
            <div>
                <div class="text-[9px] font-mono-tech text-slate-500">CURRENT EQUITY</div>
                <div id="topEquity" class="font-mono-tech text-xs md:text-sm font-bold text-cyan-400">$100,000.00</div>
            </div>
            <div class="h-6 w-px bg-slate-800"></div>
            <div>
                <div class="text-[9px] font-mono-tech text-slate-500">DAILY REALIZED PNL</div>
                <div id="topDailyPnl" class="font-mono-tech text-xs md:text-sm font-bold text-emerald-400">+$0.00</div>
            </div>
            <div class="h-6 w-px bg-slate-800"></div>
            <div>
                <div class="text-[9px] font-mono-tech text-slate-500">COMM / LOT</div>
                <div class="font-mono-tech text-xs md:text-sm font-bold text-emerald-300">$0.00 (PURE)</div>
            </div>
            <div class="h-6 w-px bg-slate-800"></div>
            <div>
                <div class="text-[9px] font-mono-tech text-slate-500">ACTIVE BULLET / RISK</div>
                <div id="topNextRisk" class="font-mono-tech text-xs md:text-sm font-bold text-purple-400">$500.00 (0.50%)</div>
            </div>
        </div>
    </header>

    <!-- ROW 1: PANEL 1 + PANEL 2 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <!-- PANEL 1: FULL-WIDTH CANDLE & INDICATOR VERTICAL ALIGNMENT -->
        <section class="glass-panel p-3.5 md:col-span-8 flex flex-col justify-between gap-2">
            <div class="flex flex-wrap items-center justify-between gap-2 font-mono-tech text-[10px]">
                <div class="flex items-center gap-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // INDICATOR ANALYSIS CHART</span>
                    <span id="wsStatusBadge" class="text-[9px] font-mono-tech text-amber-400 font-bold">● CONNECTING TV REALTIME...</span>
                </div>
                <div class="flex flex-wrap items-center gap-1 font-mono-tech text-[9px]">
                    <span class="text-slate-500 mr-1">SYNC TF:</span>
                    <button id="tfBtn1m" onclick="changeTimeframe('1m','1')" class="px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold">1m</button>
                    <button id="tfBtn5m" onclick="changeTimeframe('5m','5')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">5m</button>
                    <button id="tfBtn15m" onclick="changeTimeframe('15m','15')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">15m</button>
                    <button id="tfBtn30m" onclick="changeTimeframe('30m','30')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">30m</button>
                    <button id="tfBtn1h" onclick="changeTimeframe('1h','60')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">1h</button>
                    <button id="tfBtn4h" onclick="changeTimeframe('4h','240')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">4h</button>
                    <button id="tfBtn1d" onclick="changeTimeframe('1d','D')" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400">1D</button>
                    <span class="text-slate-700 mx-1">|</span>
                    <span class="text-slate-500">BARS:</span>
                    <input id="barZoomSlider" type="range" min="20" max="240" value="130" oninput="setBarZoom(this.value)" class="w-16 accent-cyan-400 cursor-pointer">
                    <span id="barZoomVal" class="text-cyan-300 w-6">130</span>
                    <button onclick="resetAllScales()" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300 hover:border-cyan-400">AUTO</button>
                </div>
            </div>

            <div class="rounded-lg overflow-hidden border border-slate-800 bg-[#0d1117] flex flex-col">
                <div id="tvPaneBox" class="relative h-[340px] border-b border-slate-800/80">
                    <div class="absolute top-2 left-2.5 z-10 font-mono-tech text-[10px] bg-slate-950/85 px-2 py-0.5 rounded border border-slate-800 flex items-center gap-2">
                        <span class="text-cyan-300 font-bold">XAUUSD • <span id="lwcTfTag">1M</span></span>
                        <span id="lwcOhlcLegend" class="text-slate-300">O --.-- H --.-- L --.-- C --.--</span>
                    </div>
                    <div id="lwcPriceContainer" class="w-full h-full"></div>
                </div>
                <div id="chopPaneBox" class="relative h-[118px] border-b border-slate-800/80">
                    <div class="absolute top-1.5 left-2.5 z-10 font-mono-tech text-[9.5px] bg-slate-950/85 px-2 py-0.5 rounded border border-slate-800 flex items-center gap-2">
                        <span class="text-white font-bold">CHOP</span>
                        <span class="text-slate-400">12 0</span>
                        <span id="p1ChopVal" class="text-cyan-300 font-bold">--.--</span>
                        <span id="p1ChopStateTag" class="text-amber-300">(Transition)</span>
                    </div>
                    <div class="absolute top-1.5 right-[76px] z-10 font-mono-tech text-[9px] text-slate-400 flex items-center gap-1.5">
                        <span>61.8 • 50.0 • 38.2</span>
                        <button onclick="resetYAxis('chop')" id="chopScaleMode" class="text-cyan-400 hover:underline">[AUTO]</button>
                        <span id="p1ChopPill" class="px-1.5 py-0.5 rounded bg-white text-slate-950 font-bold">--.--</span>
                    </div>
                    <div id="lwcChopContainer" class="w-full h-full"></div>
                </div>
                <div id="mtsPaneBox" class="relative h-[155px]">
                    <div class="absolute top-1.5 left-2.5 z-10 font-mono-tech text-[9.5px] bg-slate-950/85 px-2 py-0.5 rounded border border-slate-800 flex items-center gap-2">
                        <span id="mtsStatusLine" class="text-slate-300">MTS-ALL --.--</span>
                        <span class="text-slate-500">DI+ • DI- • ADX • 25</span>
                        <button onclick="resetYAxis('mts')" id="mtsScaleMode" class="text-cyan-400 hover:underline">[AUTO]</button>
                    </div>
                    <div id="lwcMtsContainer" class="w-full h-full"></div>
                </div>
            </div>

            <div class="overflow-x-auto rounded-lg border border-slate-800 bg-[#131722] p-2">
                <table class="w-full border-collapse text-center font-mono-tech text-[9.5px] leading-snug">
                    <tbody class="divide-y divide-slate-800/60">
                        <tr>
                            <td id="tblCross" class="py-1 px-1.5 text-left text-white">Bearish Cross: DI- ↑ above DI+</td>
                            <td id="tblVol" class="py-1 px-1.5 text-white">Vol: Normal</td>
                            <td id="tblVrState" class="py-1 px-1.5 text-emerald-400">VR: Trending</td>
                            <td id="tblHurstState" class="py-1 px-1.5 text-slate-400">Hurst: Random Walk</td>
                            <td id="tblChopState" class="py-1 px-1.5 text-amber-400">CHOP: Transition</td>
                        </tr>
                        <tr>
                            <td id="tblAdx" class="py-1 px-1.5 text-left text-cyan-400">ADX --.-- | Weak</td>
                            <td id="tblAtr" class="py-1 px-1.5 text-blue-400">ATR 14: --.--</td>
                            <td id="tblVrVal" class="py-1 px-1.5 text-emerald-400">VR --.--</td>
                            <td id="tblHurstVal" class="py-1 px-1.5 text-slate-400">H --.--</td>
                            <td id="tblChopVal" class="py-1 px-1.5 text-blue-400">CHOP --.--</td>
                        </tr>
                        <tr>
                            <td id="tblDi" class="py-1 px-1.5 text-left text-white">DI+ --.- | DI- --.-</td>
                            <td id="tblRatio" class="py-1 px-1.5 text-lime-400">Ratio: --.--x</td>
                            <td id="tblEr" class="py-1 px-1.5 text-emerald-400">ER --.-- (--%)</td>
                            <td class="py-1 px-1.5 text-slate-500">&lt;0.35 MR | &gt;0.65 TR</td>
                            <td class="py-1 px-1.5 text-slate-500">&lt;38.2 TR | &gt;61.8 CH</td>
                        </tr>
                        <tr>
                            <td id="tblSlope" class="py-1 px-1.5 text-left text-slate-300">Slope --.---</td>
                            <td id="tblMult" class="py-1 px-1.5 text-cyan-400">Mult: --.--</td>
                            <td class="py-1 px-1.5 text-slate-500">q=5 | ER=10</td>
                            <td class="py-1 px-1.5 text-slate-500">Lag 2/10</td>
                            <td class="py-1 px-1.5 text-slate-500">Len 14</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- PANEL 2: ACCOUNT MATH -->
        <section class="glass-panel p-3.5 md:col-span-4 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 2 // ACCOUNT MATH</h2>
                    <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
                </div>
                <table class="w-full text-left font-mono-tech text-[10px] border-collapse">
                    <thead>
                        <tr class="text-slate-400 border-b border-slate-800">
                            <th class="py-1">VARIABLE</th>
                            <th class="py-1 text-right">VALUE</th>
                            <th class="py-1 text-right">RULE</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-800/60">
                        <tr><td class="py-1 text-slate-300">BASELINE</td><td id="p2Base" class="py-1 text-right text-white">$100,000.00</td><td class="py-1 text-right text-slate-500">Rule 1.1</td></tr>
                        <tr><td class="py-1 text-slate-300">CURRENT EQUITY</td><td id="p2CurEq" class="py-1 text-right text-cyan-300">$100,000.00</td><td class="py-1 text-right text-slate-500">Elev8 Live</td></tr>
                        <tr><td class="py-1 text-slate-300">PEAK CLOSED BAL</td><td id="p2PeakEq" class="py-1 text-right text-emerald-300">$100,000.00</td><td class="py-1 text-right text-slate-500">Realized HWM</td></tr>
                        <tr><td class="py-1 text-slate-300">BANKED PROFIT</td><td id="p2Banked" class="py-1 text-right text-emerald-400">$0.00</td><td class="py-1 text-right text-slate-500">Realized PnL</td></tr>
                        <tr><td class="py-1 text-slate-300">50% PROFIT FLOOR</td><td id="p2Floor" class="py-1 text-right text-amber-300">$0.00</td><td class="py-1 text-right text-slate-500">50% Peak Closed</td></tr>
                        <tr><td class="py-1 text-slate-300">ALLOWANCE</td><td id="p2Allowance" class="py-1 text-right text-cyan-300">$0.00</td><td class="py-1 text-right text-slate-500">Buffer Left</td></tr>
                        <tr><td class="py-1 text-slate-300">BRACKET CAP</td><td id="p2BracketCap" class="py-1 text-right text-purple-300">$500.00</td><td class="py-1 text-right text-slate-500">Rule 3.4</td></tr>
                        <tr><td class="py-1 text-slate-300">LOW TRIGGER</td><td id="p2LowTrigger" class="py-1 text-right text-pink-300">$0.00</td><td class="py-1 text-right text-slate-500">Rule 3.2</td></tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded-lg border border-slate-800 bg-slate-950/70 p-2.5 font-mono-tech text-[10px] space-y-1">
                <div class="flex justify-between"><span class="text-slate-400">BROKER / SERVER:</span><span class="text-cyan-300">Elev8-Demo2 ($0 Fee)</span></div>
                <div class="flex justify-between"><span class="text-slate-400">NEXT TIER UP:</span><span class="text-slate-200">$105,000 ($525 Cap)</span></div>
            </div>
        </section>
    </div>

    <!-- ROW 2: PANEL 3 + PANEL 4 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <!-- PANEL 3: ELEV8 MT5 TERMINAL & BREAKER -->
        <section class="glass-panel p-3.5 md:col-span-5 flex flex-col justify-between gap-3 relative overflow-hidden">
            <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-sm font-bold text-rose-300 mb-1">TERMINAL JAMMED // HARD LOCKOUT</div>
                <p id="jamReasonText" class="font-mono-tech text-[10px] text-rose-100 mb-2">50% Intraday Realized Profit Floor or -2.0% Daily Drawdown Breached. Execution Disabled Until Next Session Open.</p>
                <div class="font-mono-tech text-[9px] text-amber-300">AUTO-UNLOCK AT MARKET OPEN (06:00 MYT) • <span id="jamCountdown">--:--:--</span></div>
            </div>
            <div class="flex items-center justify-between">
                <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 3 // ELEV8 MT5 TERMINAL &amp; BREAKER</h2>
                <span id="mt5BridgeStatus" class="font-mono-tech text-[9px] text-amber-300 font-bold">● WAITING FOR LOCAL MT5 BRIDGE</span>
            </div>
            <div class="grid grid-cols-3 gap-2 items-center font-mono-tech">
                <button id="btnMt5Sell" onclick="queueMt5Order('SELL')" class="p-2.5 rounded-lg bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/50 text-center transition">
                    <div class="text-[9px] text-rose-300">MT5 SELL (MARKET)</div>
                    <div id="mt5Bid" class="text-sm font-bold text-white">3567.16</div>
                </button>
                <div class="p-2.5 rounded-lg bg-slate-950/90 border border-cyan-500/40 text-center">
                    <div class="text-[9px] text-cyan-300">RISK-LOCKED LOTS</div>
                    <div id="mt5AutoLots" class="text-base font-bold text-cyan-400">1.66</div>
                    <div id="mt5OrderFeedback" class="text-[8.5px] text-slate-400 truncate">SL: 3.0 pts • TP: Open</div>
                </div>
                <button id="btnMt5Buy" onclick="queueMt5Order('BUY')" class="p-2.5 rounded-lg bg-emerald-500/15 hover:bg-emerald-500/25 border border-emerald-500/50 text-center transition">
                    <div class="text-[9px] text-emerald-300">MT5 BUY (MARKET)</div>
                    <div id="mt5Ask" class="text-sm font-bold text-white">3567.46</div>
                </button>
            </div>
            <div class="rounded border border-slate-800 bg-slate-950/70 p-2 font-mono-tech text-[9px]">
                <div class="flex justify-between text-slate-400 mb-1">
                    <span>OPEN MT5 POSITIONS (ELEV8-DEMO2)</span>
                    <span id="openPosCount" class="text-cyan-300">0 ACTIVE</span>
                </div>
                <div id="openPositionsList" class="text-slate-500">No open positions on Elev8-Demo2</div>
            </div>
            <div class="h-32 w-full rounded border border-slate-800 bg-slate-950/70 p-1.5">
                <canvas id="mt5ExecChart"></canvas>
            </div>
            <div class="flex items-center justify-between font-mono-tech text-[9px] text-slate-400">
                <span>SYMBOL: XAUUSD</span>
                <span>FEES: $0.00/lot</span>
                <span>GATEKEEPER: <span id="mt5GateStatus" class="text-emerald-400 font-bold">ARMED (OPEN)</span></span>
            </div>
        </section>

        <!-- PANEL 4: RISK TELEMETRY -->
        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col justify-between gap-3 relative overflow-hidden">
            <div id="p4MatrixLockOverlay" class="hidden absolute inset-0 z-20 bg-slate-950/85 backdrop-blur-sm flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-xs font-bold text-cyan-300 mb-1">STANDARD LOT SIZES LOCKED (+1% REALIZED)</div>
                <p class="font-mono-tech text-[10px] text-slate-300">Use Panel 6 Profit Defense Bullets Only →</p>
            </div>
            <div id="p4MatrixGrid" class="flex flex-col justify-between gap-3 h-full">
                <div class="flex items-center justify-between">
                    <h2 class="font-orbitron text-xs font-bold text-purple-300">PANEL 4 // RISK TELEMETRY (PURE DEMO)</h2>
                    <span id="p4Bal" class="font-mono-tech text-[10px] text-cyan-300">BAL: $100,000.00</span>
                </div>
                <div class="grid grid-cols-3 gap-2 font-mono-tech text-[9px]">
                    <div class="rounded border border-slate-800 bg-slate-950/70 p-2">
                        <div class="text-slate-400 font-bold mb-1">0.25% RISK ($0 FEE)</div>
                        <div id="list025" class="space-y-0.5 text-slate-300"></div>
                    </div>
                    <div class="rounded border border-slate-800 bg-slate-950/70 p-2">
                        <div class="text-cyan-300 font-bold mb-1">0.50% RISK ($0 FEE)</div>
                        <div id="list050" class="space-y-0.5 text-slate-300"></div>
                    </div>
                    <div class="rounded border border-slate-800 bg-slate-950/70 p-2">
                        <div class="text-purple-300 font-bold mb-1">1.00% RISK ($0 FEE)</div>
                        <div id="list100" class="space-y-0.5 text-slate-300"></div>
                    </div>
                </div>
                <div class="grid grid-cols-2 sm:grid-cols-3 gap-2 font-mono-tech text-[10px]">
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">Daily DD Limit (-2%):</span><span id="p4DdLimit" class="text-rose-300">$2,000.00</span></div>
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">1% Realized Lock:</span><span id="p4Target1" class="text-emerald-300">$1,000.00</span></div>
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">Next Risk ($):</span><span id="p4RiskDollar" class="text-purple-300">$500.00</span></div>
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">Next Risk %:</span><span id="p4NextRiskPct" class="text-cyan-300">0.50%</span></div>
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">Realized Daily PnL:</span><span id="p4DailyPnl" class="text-emerald-400">$0.00</span></div>
                    <div class="rounded bg-slate-950/70 border border-slate-800 p-2 flex justify-between"><span class="text-slate-400">Win / Loss Streak:</span><span id="p4Streak" class="text-white">0W / 0L</span></div>
                </div>
                <div class="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-cyan-500/30 bg-cyan-500/10 px-3 py-2 font-mono-tech text-[10px]">
                    <div>
                        <div class="text-[9px] text-cyan-300 font-bold">SYSTEM ACTION</div>
                        <div id="p4SysHeadline" class="text-white font-bold">STANDARD OPERATIONS</div>
                        <div id="p4SysSub" class="text-slate-300 text-[9px]">Sizing at 0.50% bracket cap.</div>
                    </div>
                    <div class="text-right">
                        <div class="text-[9px] text-slate-400">Daily Setups:</div>
                        <div id="p4TradeCounter" class="text-cyan-300 font-bold">0 TAKEN (UNLIMITED)</div>
                    </div>
                </div>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 5 + PANEL 6 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <!-- PANEL 5: AUTOLOGGED PNL LEDGER -->
        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col justify-between gap-2.5">
            <div class="flex items-center justify-between">
                <div>
                    <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 5 // AUTOLOGGED PNL LEDGER</h2>
                    <p class="text-[10px] font-mono-tech text-slate-400">Auto-synced from Elev8-Demo2 closed deals • $0.00 commission</p>
                </div>
                <span id="p5CountBadge" class="font-mono-tech text-[10px] px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300">0 TRADES • NO CAP</span>
            </div>
            <div class="overflow-x-auto rounded border border-slate-800 bg-slate-950/70">
                <table class="w-full text-left font-mono-tech text-[9px] whitespace-nowrap">
                    <thead class="bg-slate-900/90 text-slate-400 border-b border-slate-800">
                        <tr>
                            <th class="py-1.5 px-2">#</th>
                            <th class="py-1.5 px-2">Date</th>
                            <th class="py-1.5 px-2">Gross</th>
                            <th class="py-1.5 px-2">Fees</th>
                            <th class="py-1.5 px-2">Net PnL</th>
                            <th class="py-1.5 px-2">Balance</th>
                            <th class="py-1.5 px-2">Peak</th>
                            <th class="py-1.5 px-2">Daily PnL</th>
                            <th class="py-1.5 px-2">Risk ($)</th>
                            <th class="py-1.5 px-2">System Action / Alert</th>
                        </tr>
                    </thead>
                    <tbody id="pnlLedgerBody" class="divide-y divide-slate-800/60"></tbody>
                </table>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 font-mono-tech text-[9px] text-slate-400">
                <div class="rounded bg-slate-950/60 border border-slate-800 px-2 py-1">RULE 1.2 / 1.3: 3L -> 0.25%; 2W -> 0.50%</div>
                <div class="rounded bg-slate-950/60 border border-slate-800 px-2 py-1">RULE 2.1 LOCK: Realized &gt;= +1% locks 50% peak</div>
                <div class="rounded bg-slate-950/60 border border-slate-800 px-2 py-1">RULE 2.2 JAM: 50% floor or -2% DD locks</div>
            </div>
        </section>

        <!-- PANEL 6: PROFIT DEFENSE TELEMETRY -->
        <section id="panel6Card" class="glass-panel p-3.5 md:col-span-5 flex flex-col justify-between gap-2.5 relative overflow-hidden">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-xs font-bold text-rose-300 mb-1">DEFENSE MATRIX LOCKED — SESSION HALTED</div>
                <p class="font-mono-tech text-[9px] text-rose-100">Back off and wait for next market open (06:00 MYT).</p>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                    <h2 class="font-orbitron text-xs font-bold text-emerald-300">PANEL 6 // PROFIT DEFENSE TELEMETRY</h2>
                    <p class="text-[10px] font-mono-tech text-slate-400">3-Bullet Formula (25% / 25% / 50%) • Pip Val: $100 • $0 Fees</p>
                </div>
                <select id="defStopSelect" onchange="syncStop(this.value)" class="bg-slate-900 border border-emerald-500/40 rounded px-2 py-0.5 font-mono-tech text-[10px] text-emerald-300">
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
            <div class="rounded border border-slate-800 bg-slate-950/80 p-2.5 font-mono-tech text-[10px] space-y-1.5">
                <div class="flex justify-between text-cyan-300 font-bold">
                    <span id="defHeader">3 POINT STOP // BULLETS LEFT: 3</span>
                    <span id="defDistLabel">DIST: 3 pts</span>
                </div>
                <div class="flex justify-between text-slate-300"><span>Bullet 1 (25% Buffer):</span><span><span id="b1Dollar" class="text-emerald-300">$0.00</span> • <span id="b1Lots" class="text-cyan-300">0.00 lots</span></span></div>
                <div class="flex justify-between text-slate-300"><span>Bullet 2 (25% Buffer):</span><span><span id="b2Dollar" class="text-emerald-300">$0.00</span> • <span id="b2Lots" class="text-cyan-300">0.00 lots</span></span></div>
                <div class="flex justify-between text-slate-300"><span>Bullet 3 (50% Buffer):</span><span><span id="b3Dollar" class="text-emerald-300">$0.00</span> • <span id="b3Lots" class="text-cyan-300">0.00 lots</span></span></div>
            </div>
            <div class="grid grid-cols-3 gap-2 font-mono-tech text-[9px]">
                <div class="rounded bg-slate-950/70 border border-slate-800 p-2"><div class="text-slate-400">PEAK CLOSED GAIN</div><div id="defGrossGain" class="text-emerald-400 font-bold">$0.00</div></div>
                <div class="rounded bg-slate-950/70 border border-slate-800 p-2"><div class="text-slate-400">50% RETENTION FLOOR</div><div id="defRetFloor" class="text-amber-300 font-bold">$0.00</div></div>
                <div class="rounded bg-slate-950/70 border border-slate-800 p-2"><div class="text-slate-400">AVAILABLE BUFFER</div><div id="defAvailBuf" class="text-cyan-300 font-bold">$0.00</div></div>
            </div>
            <div>
                <div class="text-[9px] font-mono-tech text-slate-400 mb-1">1–10 PT STOP MATRIX (CLICK TO LOAD STOP DISTANCE):</div>
                <div id="miniStopGrid" class="grid grid-cols-5 gap-1 font-mono-tech text-[9px]"></div>
            </div>
        </section>
    </div>

<script>
const SB_URL = "{SB_URL}";
const SB_ANON = "{SB_ANON}";
const ACCOUNT_ID = "account_a";
const TF_ROW_MAP = {{ '1m': 1, '5m': 5, '15m': 15, '30m': 30, '1h': 60, '4h': 240, '1d': 1440 }};

let barWindowCount = 130;
let chopYRange = null;
let mtsYRange = null;
let lastTvPayload = null;
let liveBars = [];
let lastComputedHistory = [];
let goldSocket = null;
let currentTf = '1m';
let tvSyncedActive = false;
let mt5LiveTickActive = false;
let prevProfitLocked = false;
let latestLiveMetrics = null;
const barLookupMap = new Map();

const baseChartOpts = {{
    layout: {{
        background: {{ type: 'solid', color: '#0d1117' }},
        textColor: '#9598a1',
        fontFamily: 'JetBrains Mono',
        fontSize: 10
    }},
    grid: {{
        vertLines: {{ color: 'rgba(255, 255, 255, 0.04)' }},
        horzLines: {{ color: '#131722' }}
    }},
    crosshair: {{
        mode: LightweightCharts.CrosshairMode.Normal,
        vertLine: {{ color: 'rgba(0, 240, 255, 0.45)', width: 1, style: 2, labelVisible: false }},
        horzLine: {{ color: 'rgba(0, 240, 255, 0.35)', width: 1, style: 2 }}
    }},
    rightPriceScale: {{
        borderColor: '#1e293b',
        minimumWidth: 68
    }},
    handleScroll: {{ mouseWheel: true, pressedMouseMove: true, horzTouchDrag: true, vertTouchDrag: false }},
    handleScale: {{ axisPressedMouseMove: true, mouseWheel: true, pinch: true }}
}};

const priceEl = document.getElementById('lwcPriceContainer');
const chopEl  = document.getElementById('lwcChopContainer');
const mtsEl   = document.getElementById('lwcMtsContainer');

let priceChart = null, chopChart = null, mtsChart = null;
let candleSeries = null, chopLineSeries = null, diPlusSeries = null, diMinusSeries = null, adxSeries = null;
let isSyncingTime = false;

if (typeof LightweightCharts !== 'undefined' && priceEl && chopEl && mtsEl) {{
    const getW = (el) => Math.max(200, el.clientWidth || el.getBoundingClientRect().width || 800);
    priceChart = LightweightCharts.createChart(priceEl, {{
        ...baseChartOpts,
        width: getW(priceEl),
        height: priceEl.clientHeight || 340,
        timeScale: {{ visible: false, borderColor: '#1e293b' }}
    }});
    chopChart = LightweightCharts.createChart(chopEl, {{
        ...baseChartOpts,
        width: getW(chopEl),
        height: chopEl.clientHeight || 118,
        timeScale: {{ visible: false, borderColor: '#1e293b' }},
        rightPriceScale: {{
            borderColor: '#1e293b',
            minimumWidth: 68,
            autoScale: false,
            scaleMargins: {{ top: 0.08, bottom: 0.08 }}
        }}
    }});
    mtsChart = LightweightCharts.createChart(mtsEl, {{
        ...baseChartOpts,
        width: getW(mtsEl),
        height: mtsEl.clientHeight || 155,
        timeScale: {{
            visible: true,
            borderColor: '#1e293b',
            timeVisible: true,
            secondsVisible: false,
            tickMarkFormatter: (ts) => {{
                const d = new Date(ts * 1000);
                return d.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }});
            }}
        }},
        localization: {{
            timeFormatter: (ts) => {{
                const d = new Date(ts * 1000);
                return d.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit' }});
            }}
        }}
    }});

    candleSeries = priceChart.addCandlestickSeries({{
        upColor: '#089981',
        downColor: '#f23645',
        borderVisible: false,
        wickUpColor: '#089981',
        wickDownColor: '#f23645'
    }});
    chopLineSeries = chopChart.addLineSeries({{
        color: '#ffffff',
        lineWidth: 1.5,
        priceLineVisible: true,
        lastValueVisible: true
    }});
    chopLineSeries.createPriceLine({{ price: 61.8, color: '#eab308', lineWidth: 1, lineStyle: 0, axisLabelVisible: false }});
    chopLineSeries.createPriceLine({{ price: 50.0, color: '#787b86', lineWidth: 1, lineStyle: 2, axisLabelVisible: false }});
    chopLineSeries.createPriceLine({{ price: 38.2, color: '#2962ff', lineWidth: 1, lineStyle: 0, axisLabelVisible: false }});
    chopChart.priceScale('right').setVisibleRange({{ from: 20, to: 80 }});

    diPlusSeries = mtsChart.addLineSeries({{ color: '#2962ff', lineWidth: 1.5, priceLineVisible: false, lastValueVisible: true }});
    diMinusSeries = mtsChart.addLineSeries({{ color: '#ff9800', lineWidth: 1.5, priceLineVisible: false, lastValueVisible: true }});
    adxSeries = mtsChart.addLineSeries({{ color: '#e11d48', lineWidth: 2.0, priceLineVisible: false, lastValueVisible: true }});
    adxSeries.createPriceLine({{ price: 25.0, color: 'rgba(255, 255, 255, 0.35)', lineWidth: 1, lineStyle: 0, axisLabelVisible: false }});

    function syncTimeScales(sourceChart, targetA, targetB) {{
        sourceChart.timeScale().subscribeVisibleLogicalRangeChange((range) => {{
            if (isSyncingTime || !range) return;
            isSyncingTime = true;
            targetA.timeScale().setVisibleLogicalRange(range);
            targetB.timeScale().setVisibleLogicalRange(range);
            isSyncingTime = false;
        }});
    }}
    syncTimeScales(priceChart, chopChart, mtsChart);
    syncTimeScales(chopChart, priceChart, mtsChart);
    syncTimeScales(mtsChart, priceChart, chopChart);

    const chartResizeObserver = new ResizeObserver(() => {{
        priceChart.applyOptions({{ width: getW(priceEl), height: priceEl.clientHeight || 340 }});
        chopChart.applyOptions({{ width: getW(chopEl), height: chopEl.clientHeight || 118 }});
        mtsChart.applyOptions({{ width: getW(mtsEl), height: mtsEl.clientHeight || 155 }});
    }});
    chartResizeObserver.observe(priceEl);
}} else if (priceEl && chopEl && mtsEl) {{
    // Self-contained Canvas 2D 3-pane fallback when LightweightCharts CDN is blocked/unavailable
    const makeCanvas = (parent) => {{
        parent.innerHTML = '';
        const c = document.createElement('canvas');
        c.className = 'w-full h-full block';
        parent.appendChild(c);
        return c;
    }};
    const pCanvas = makeCanvas(priceEl);
    const cCanvas = makeCanvas(chopEl);
    const mCanvas = makeCanvas(mtsEl);
    window.__renderCanvasFallback = function(bars, tvRow) {{
        if (!bars || bars.length < 2) return;
        const n = bars.length;
        const vis = bars.slice(-Math.min(barWindowCount, n));
        const drawPane = (canvas, drawFn) => {{
            const rect = canvas.getBoundingClientRect();
            const w = Math.max(200, Math.floor(rect.width || 700));
            const h = Math.max(60, Math.floor(rect.height || 120));
            if (canvas.width !== w || canvas.height !== h) {{ canvas.width = w; canvas.height = h; }}
            const ctx = canvas.getContext('2d');
            ctx.fillStyle = '#0d1117';
            ctx.fillRect(0, 0, w, h);
            drawFn(ctx, w - 68, h);
        }};
        drawPane(pCanvas, (ctx, pw, ph) => {{
            let lo = Infinity, hi = -Infinity;
            vis.forEach(b => {{ if (b.l < lo) lo = b.l; if (b.h > hi) hi = b.h; }});
            const span = Math.max(0.01, hi - lo);
            const step = pw / vis.length;
            vis.forEach((b, i) => {{
                const x = i * step + step * 0.5;
                const yH = ph - ((b.h - lo) / span) * (ph - 24) - 12;
                const yL = ph - ((b.l - lo) / span) * (ph - 24) - 12;
                const yO = ph - ((b.o - lo) / span) * (ph - 24) - 12;
                const yC = ph - ((b.c - lo) / span) * (ph - 24) - 12;
                const up = b.c >= b.o;
                ctx.strokeStyle = up ? '#089981' : '#f23645';
                ctx.beginPath(); ctx.moveTo(x, yH); ctx.lineTo(x, yL); ctx.stroke();
                ctx.fillStyle = up ? '#089981' : '#f23645';
                ctx.fillRect(x - Math.max(1, step * 0.32), Math.min(yO, yC), Math.max(2, step * 0.64), Math.max(1.5, Math.abs(yC - yO)));
            }});
            ctx.fillStyle = '#9598a1'; ctx.font = '10px JetBrains Mono';
            ctx.fillText(hi.toFixed(2), pw + 6, 16);
            ctx.fillText(lo.toFixed(2), pw + 6, ph - 8);
        }});
        drawPane(cCanvas, (ctx, pw, ph) => {{
            const step = pw / Math.max(1, vis.length - 1);
            const yVal = (v) => ph - ((Math.max(20, Math.min(80, v)) - 20) / 60) * (ph - 16) - 8;
            ctx.strokeStyle = '#eab308'; ctx.beginPath(); ctx.moveTo(0, yVal(61.8)); ctx.lineTo(pw, yVal(61.8)); ctx.stroke();
            ctx.strokeStyle = '#2962ff'; ctx.beginPath(); ctx.moveTo(0, yVal(38.2)); ctx.lineTo(pw, yVal(38.2)); ctx.stroke();
            ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.5; ctx.beginPath();
            vis.forEach((b, i) => {{
                const item = barLookupMap.get(b.time);
                const v = item ? item.chop12 : 50;
                const x = i * step; const y = yVal(v);
                if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
            }});
            ctx.stroke();
        }});
        drawPane(mCanvas, (ctx, pw, ph) => {{
            const step = pw / Math.max(1, vis.length - 1);
            const yVal = (v) => ph - ((Math.max(0, Math.min(70, v)) - 0) / 70) * (ph - 22) - 8;
            const drawLine = (key, color, w) => {{
                ctx.strokeStyle = color; ctx.lineWidth = w; ctx.beginPath();
                vis.forEach((b, i) => {{
                    const item = barLookupMap.get(b.time);
                    const v = item ? item[key] : 20;
                    const x = i * step; const y = yVal(v);
                    if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
                }});
                ctx.stroke();
            }};
            drawLine('di_plus', '#2962ff', 1.4);
            drawLine('di_minus', '#ff9800', 1.4);
            drawLine('adx', '#e11d48', 2.0);
        }});
    }};
    window.__loadLwcFallback();
}}

function syncCrosshairAcrossPanes(sourceChart, param) {{
    if (!param || !param.time) {{
        priceChart.clearCrosshairPosition();
        chopChart.clearCrosshairPosition();
        mtsChart.clearCrosshairPosition();
        if (latestLiveMetrics) updateIndicatorTableAndHeaders(latestLiveMetrics);
        return;
    }}
    const ts = param.time;
    const item = barLookupMap.get(ts);
    if (!item) return;
    if (sourceChart !== priceChart) priceChart.setCrosshairPosition(item.c, ts, candleSeries);
    if (sourceChart !== chopChart)  chopChart.setCrosshairPosition(item.chop12, ts, chopLineSeries);
    if (sourceChart !== mtsChart)   mtsChart.setCrosshairPosition(item.adx, ts, adxSeries);
    document.getElementById('lwcOhlcLegend').innerHTML =
        'O ' + item.o.toFixed(2) + ' ' +
        'H ' + item.h.toFixed(2) + ' ' +
        'L ' + item.l.toFixed(2) + ' ' +
        'C ' + item.c.toFixed(2);
    document.getElementById('p1ChopVal').textContent = item.chop12.toFixed(2);
    document.getElementById('p1ChopPill').textContent = item.chop12.toFixed(2);
    document.getElementById('p1ChopStateTag').textContent = item.chop12 >= 61.8 ? '(Choppy)' : (item.chop12 <= 38.2 ? '(Trending)' : '(Transition)');
}}
if (priceChart && chopChart && mtsChart) {{
    priceChart.subscribeCrosshairMove((p) => syncCrosshairAcrossPanes(priceChart, p));
    chopChart.subscribeCrosshairMove((p) => syncCrosshairAcrossPanes(chopChart, p));
    mtsChart.subscribeCrosshairMove((p) => syncCrosshairAcrossPanes(mtsChart, p));
}}

function applyVisibleBarWindow() {{
    const n = liveBars.length;
    if (n === 0 || !priceChart || !chopChart || !mtsChart) return;
    const fromIdx = Math.max(0, n - barWindowCount);
    const range = {{ from: fromIdx, to: n + 3 }};
    isSyncingTime = true;
    priceChart.timeScale().setVisibleLogicalRange(range);
    chopChart.timeScale().setVisibleLogicalRange(range);
    mtsChart.timeScale().setVisibleLogicalRange(range);
    isSyncingTime = false;
}}

function setBarZoom(val) {{
    barWindowCount = parseInt(val, 10);
    document.getElementById('barZoomVal').textContent = barWindowCount;
    applyVisibleBarWindow();
}}
function resetYAxis(which) {{
    if (which === 'chop') {{
        chopYRange = null;
        document.getElementById('chopScaleMode').textContent = '[AUTO]';
        chopChart.priceScale('right').setVisibleRange({{ from: 20, to: 80 }});
    }} else {{
        mtsYRange = null;
        document.getElementById('mtsScaleMode').textContent = '[AUTO]';
    }}
}}
function resetAllScales() {{
    resetYAxis('chop');
    resetYAxis('mts');
    document.getElementById('barZoomSlider').value = 130;
    setBarZoom(130);
    if (priceChart && chopChart && mtsChart) {{
        priceChart.timeScale().fitContent();
        chopChart.timeScale().fitContent();
        mtsChart.timeScale().fitContent();
    }}
}}

function playProfitLockChime() {{
    try {{
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        const ctx = new AudioCtx();
        [0, 0.22, 0.44].forEach((offset, idx) => {{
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
        }});
    }} catch (e) {{}}
}}

function updateClocks() {{
    const now = new Date();
    document.getElementById('mytClock').textContent = now.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur' }});
    const mytStr = now.toLocaleString('en-US', {{ timeZone: 'Asia/Kuala_Lumpur' }});
    const mytNow = new Date(mytStr);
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
}}
try {{ updateClocks(); }} catch (e) {{}}
setInterval(() => {{ try {{ updateClocks(); }} catch (e) {{}} }}, 1000);

function updateIndicatorTableAndHeaders(vals) {{
    latestLiveMetrics = vals;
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
        '<span class="text-slate-200">MTS-ALL</span> ' +
        `<span style="color:#f43f5e">${{adx.toFixed(2)}}</span> ` +
        `<span style="color:${{slope >= 0 ? '#22c55e' : '#ef4444'}}">${{slope.toFixed(2)}}</span> ` +
        `<span style="color:#3b82f6">${{diP.toFixed(2)}}</span> ` +
        `<span style="color:#f59e0b">${{diM.toFixed(2)}}</span> ` +
        `<span style="color:#60a5fa">${{atr.toFixed(2)}}</span> ` +
        `<span style="color:#4ade80">${{ratio.toFixed(2)}}</span> ` +
        `<span style="color:#38bdf8">${{mult.toFixed(2)}}</span> ` +
        `<span style="color:#10b981">${{er.toFixed(2)}}</span> ` +
        `<span style="color:#eab308">${{c14.toFixed(2)}}</span>`;

    const elCross = document.getElementById('tblCross');
    elCross.textContent = diP >= diM ? 'Bullish Cross: DI+ ↑ above DI-' : 'Bearish Cross: DI- ↑ above DI+';
    elCross.style.color = '#ffffff';

    const elAdx = document.getElementById('tblAdx');
    elAdx.textContent = 'ADX ' + adx.toFixed(2) + ' | ' + (slope > 0 ? 'Rising' : 'Falling') + ' | ' + (adx > 25 ? 'Strong' : 'Weak');
    elAdx.style.color = '#06b6d4';

    const elDi = document.getElementById('tblDi');
    elDi.textContent = 'DI+ ' + diP.toFixed(1) + ' | DI- ' + diM.toFixed(1);
    elDi.style.color = '#ffffff';

    const elSlope = document.getElementById('tblSlope');
    elSlope.textContent = 'Slope ' + slope.toFixed(3) + ' ' + (slope >= 0 ? '↑' : '↓');
    elSlope.style.color = slope >= 0 ? '#4ade80' : '#f43f5e';

    const elVol = document.getElementById('tblVol');
    if (ratio >= 1.2) {{
        elVol.textContent = 'Vol: High';
        elVol.style.color = '#f59e0b';
    }} else if (ratio <= 0.8) {{
        elVol.textContent = 'Vol: Low';
        elVol.style.color = '#4ade80';
    }} else {{
        elVol.textContent = 'Vol: Normal';
        elVol.style.color = '#e2e8f0';
    }}
    const elAtr = document.getElementById('tblAtr');
    elAtr.textContent = 'ATR 14: ' + atr.toFixed(2);
    elAtr.style.color = '#3b82f6';
    const elRatio = document.getElementById('tblRatio');
    elRatio.textContent = 'Ratio: ' + ratio.toFixed(2) + 'x';
    elRatio.style.color = '#84cc16';
    const elMult = document.getElementById('tblMult');
    elMult.textContent = 'Mult: ' + mult.toFixed(2);
    elMult.style.color = '#06b6d4';

    const elVrState = document.getElementById('tblVrState');
    const elVrVal = document.getElementById('tblVrVal');
    elVrVal.textContent = 'VR ' + vr.toFixed(2);
    if (vr > 1.0) {{
        elVrState.textContent = 'VR: Trending';
        elVrState.style.color = '#4caf50';
        elVrVal.style.color = '#4caf50';
    }} else if (vr < 1.0) {{
        elVrState.textContent = 'VR: Mean-Rev';
        elVrState.style.color = '#f23645';
        elVrVal.style.color = '#f23645';
    }} else {{
        elVrState.textContent = 'VR: Random Walk';
        elVrState.style.color = '#9598a1';
        elVrVal.style.color = '#9598a1';
    }}
    const elEr = document.getElementById('tblEr');
    elEr.textContent = 'ER ' + er.toFixed(2) + ' (' + (er * 100).toFixed(1) + '%)';
    elEr.style.color = '#10b981';

    const elHurstState = document.getElementById('tblHurstState');
    const elHurstVal = document.getElementById('tblHurstVal');
    elHurstVal.textContent = 'H ' + hurst.toFixed(2);
    if (hurst > 0.65) {{
        elHurstState.textContent = 'Hurst: Strong Trend';
        elHurstState.style.color = '#4caf50';
        elHurstVal.style.color = '#4caf50';
    }} else if (hurst > 0.55) {{
        elHurstState.textContent = 'Hurst: Trending';
        elHurstState.style.color = '#4caf50';
        elHurstVal.style.color = '#4caf50';
    }} else if (hurst < 0.35) {{
        elHurstState.textContent = 'Hurst: Strong MR';
        elHurstState.style.color = '#f23645';
        elHurstVal.style.color = '#f23645';
    }} else if (hurst < 0.45) {{
        elHurstState.textContent = 'Hurst: Mean-Rev';
        elHurstState.style.color = '#f23645';
        elHurstVal.style.color = '#f23645';
    }} else {{
        elHurstState.textContent = 'Hurst: Random Walk';
        elHurstState.style.color = '#9598a1';
        elHurstVal.style.color = '#9598a1';
    }}

    const elChopState = document.getElementById('tblChopState');
    const elChopVal = document.getElementById('tblChopVal');
    elChopVal.textContent = 'CHOP ' + c14.toFixed(2);
    elChopVal.style.color = '#3b82f6';
    if (c14 >= 61.8) {{
        elChopState.textContent = 'CHOP: Choppy';
        elChopState.style.color = '#f23645';
    }} else if (c14 <= 38.2) {{
        elChopState.textContent = 'CHOP: Trending';
        elChopState.style.color = '#4caf50';
    }} else {{
        elChopState.textContent = 'CHOP: Transition';
        elChopState.style.color = '#ff9800';
    }}
}}

function normalizeTvRow(row) {{
    const rawChop12 = row.chop12 ?? row.chop_12 ?? row.chop;
    const rawChop14 = row.chop14 ?? row.chop_14 ?? rawChop12;
    const hist = Array.isArray(row.history_json) ? row.history_json : [];
    const lastHist = hist.length > 0 ? hist.at(-1) : null;
    const chop12Val = Number(rawChop12 ?? (lastHist && (lastHist.chop12 ?? lastHist.chop_12 ?? lastHist.chop)) ?? 50);
    const chop14Val = Number(rawChop14 ?? chop12Val);
    return {{
        ...row,
        chop12: chop12Val,
        chop14: chop14Val,
        history_json: hist.map(p => ({{
            t: p.t,
            chop12: Number(p.chop12 ?? p.chop_12 ?? p.chop ?? chop12Val),
            di_plus: Number(p.di_plus ?? row.di_plus ?? 0),
            di_minus: Number(p.di_minus ?? row.di_minus ?? 0),
            adx: Number(p.adx ?? row.adx ?? 0)
        }}))
    }};
}}

function rmaJS(arr, len) {{
    const out = [arr.at(0)];
    const a = 1.0 / len;
    for (let i = 1; i < arr.length; i++) out.push(a * arr.at(i) + (1 - a) * out.at(i - 1));
    return out;
}}
function smaJS(arr, len) {{
    const out = [];
    for (let i = 0; i < arr.length; i++) {{
        let s = 0, c = 0;
        for (let j = Math.max(0, i - len + 1); j <= i; j++) {{ s += arr.at(j); c++; }}
        out.push(s / c);
    }}
    return out;
}}
function sampleVar(vals) {{
    const m = vals.reduce((a, b) => a + b, 0) / vals.length;
    return vals.reduce((acc, v) => acc + Math.pow(v - m, 2), 0) / Math.max(1, vals.length - 1);
}}

function syncAllSeriesFromBars(bars, isInitialLoad) {{
    if (!bars || bars.length < 60) return;
    const n = bars.length;
    const high = bars.map(b => b.h);
    const low  = bars.map(b => b.l);
    const close = bars.map(b => b.c);
    const tr = [high.at(0) - low.at(0)];
    for (let i = 1; i < n; i++) tr.push(Math.max(high.at(i) - low.at(i), Math.abs(high.at(i) - close.at(i - 1)), Math.abs(low.at(i) - close.at(i - 1))));
    const plusDM = [0];
    const minusDM = [0];
    for (let i = 1; i < n; i++) {{
        const up = high.at(i) - high.at(i - 1);
        const dn = low.at(i - 1) - low.at(i);
        plusDM.push((up > dn && up > 0) ? up : 0);
        minusDM.push((dn > up && dn > 0) ? dn : 0);
    }}
    const trur = rmaJS(tr, 14);
    const rmaP = rmaJS(plusDM, 14);
    const rmaM = rmaJS(minusDM, 14);
    const diPlus = smaJS(rmaP.map((p, i) => trur.at(i) ? (100 * p / trur.at(i)) : 0), 5);
    const diMinus = smaJS(rmaM.map((m, i) => trur.at(i) ? (100 * m / trur.at(i)) : 0), 5);
    const dx = diPlus.map((p, i) => (p + diMinus.at(i)) ? (100 * Math.abs(p - diMinus.at(i)) / (p + diMinus.at(i))) : 0);
    const adx = rmaJS(dx, 14);
    const rawAtr = rmaJS(tr, 14);
    const atrAvg = smaJS(rawAtr, 50);
    const ratioMult = atrAvg.at(-1) ? rawAtr.at(-1) / atrAvg.at(-1) : 1.0;
    const multAtr = ratioMult * rawAtr.at(-1);
    const logR1 = [];
    for (let i = 1; i < n; i++) logR1.push(Math.log(close.at(i) / close.at(i - 1)));
    const logRq = [];
    for (let i = 5; i < n; i++) logRq.push(Math.log(close.at(i) / close.at(i - 5)));
    const var1 = sampleVar(logR1.slice(-50));
    const varq = sampleVar(logRq.slice(-50));
    const vr = var1 > 0 ? (varq / (var1 * 5.0)) : 1.0;
    const priceChg = Math.abs(close.at(-1) - close.at(-11));
    let volSum = 0;
    for (let i = n - 10; i < n; i++) volSum += Math.abs(close.at(i) - close.at(i - 1));
    const er = volSum > 0 ? (priceChg / volSum) : 0;
    const diffS = [];
    for (let i = 2; i < n; i++) diffS.push(close.at(i) - close.at(i - 2));
    const diffL = [];
    for (let i = 10; i < n; i++) diffL.push(close.at(i) - close.at(i - 10));
    const stdS = Math.sqrt(sampleVar(diffS.slice(-50)));
    const stdL = Math.sqrt(sampleVar(diffL.slice(-50)));
    const hurst = (stdS > 0 && stdL > 0) ? Math.max(0, Math.min(1, Math.log(stdL / stdS) / Math.log(5.0))) : 0.5;
    function calcChop(len) {{
        const out = new Array(n).fill(50);
        for (let i = len; i < n; i++) {{
            let hi = -Infinity, lo = Infinity, trSum = 0;
            for (let j = i - len + 1; j <= i; j++) {{
                if (high.at(j) > hi) hi = high.at(j);
                if (low.at(j) < lo) lo = low.at(j);
                trSum += tr.at(j);
            }}
            if (hi - lo > 0 && trSum > 0) out.splice(i, 1, 100 * Math.log10(trSum / (hi - lo)) / Math.log10(len));
        }}
        return out;
    }}
    const chop12 = calcChop(12);
    const chop14 = calcChop(14);

    if (tvSyncedActive && lastTvPayload) {{
        chop12.splice(n - 1, 1, Number(lastTvPayload.chop12));
        diPlus.splice(n - 1, 1, Number(lastTvPayload.di_plus));
        diMinus.splice(n - 1, 1, Number(lastTvPayload.di_minus));
        adx.splice(n - 1, 1, Number(lastTvPayload.adx));
        if (Array.isArray(lastTvPayload.history_json)) {{
            const tvMap = new Map();
            lastTvPayload.history_json.forEach(p => tvMap.set(p.t, p));
            for (let i = 0; i < n; i++) {{
                const hit = tvMap.get(bars.at(i).tLabel);
                if (hit) {{
                    chop12.splice(i, 1, Number(hit.chop12));
                    diPlus.splice(i, 1, Number(hit.di_plus));
                    diMinus.splice(i, 1, Number(hit.di_minus));
                    adx.splice(i, 1, Number(hit.adx));
                }}
            }}
        }}
    }}

    barLookupMap.clear();
    const candleData = [];
    const chopData = [];
    const diPData = [];
    const diMData = [];
    const adxData = [];
    for (let i = 0; i < n; i++) {{
        const b = bars.at(i);
        const c12v = +chop12.at(i).toFixed(2);
        const dpv  = +diPlus.at(i).toFixed(2);
        const dmv  = +diMinus.at(i).toFixed(2);
        const adxv = +adx.at(i).toFixed(2);
        barLookupMap.set(b.time, {{ o: b.o, h: b.h, l: b.l, c: b.c, chop12: c12v, di_plus: dpv, di_minus: dmv, adx: adxv }});
        candleData.push({{ time: b.time, open: b.o, high: b.h, low: b.l, close: b.c }});
        chopData.push({{ time: b.time, value: c12v }});
        diPData.push({{ time: b.time, value: dpv }});
        diMData.push({{ time: b.time, value: dmv }});
        adxData.push({{ time: b.time, value: adxv }});
    }}
    if (candleSeries && chopLineSeries && diPlusSeries && diMinusSeries && adxSeries) {{
        candleSeries.setData(candleData);
        chopLineSeries.setData(chopData);
        diPlusSeries.setData(diPData);
        diMinusSeries.setData(diMData);
        adxSeries.setData(adxData);
    }} else if (typeof window.__renderCanvasFallback === 'function') {{
        window.__renderCanvasFallback(bars, lastTvPayload);
    }}

    const lastB = bars.at(-1);
    document.getElementById('lwcOhlcLegend').innerHTML =
        'O ' + lastB.o.toFixed(2) + ' ' +
        'H ' + lastB.h.toFixed(2) + ' ' +
        'L ' + lastB.l.toFixed(2) + ' ' +
        'C ' + lastB.c.toFixed(2);

    if (isInitialLoad) {{
        applyVisibleBarWindow();
    }}

    if (tvSyncedActive && lastTvPayload) {{
        updateIndicatorTableAndHeaders(lastTvPayload);
    }} else {{
        updateIndicatorTableAndHeaders({{
            chop12: chop12.at(-1),
            chop14: chop14.at(-1),
            adx: adx.at(-1),
            adx_slope: adx.at(-1) - adx.at(-2),
            di_plus: diPlus.at(-1),
            di_minus: diMinus.at(-1),
            atr14: rawAtr.at(-1),
            atr_ratio: ratioMult,
            atr_mult: multAtr,
            vr: vr,
            er: er,
            hurst: hurst
        }});
    }}
}}

function renderFromTvWebhook(rawRow) {{
    lastTvPayload = normalizeTvRow(rawRow);
    updateIndicatorTableAndHeaders(lastTvPayload);
    if (liveBars.length >= 60) {{
        syncAllSeriesFromBars(liveBars, false);
    }}
}}

async function pollTradingViewWebhook() {{
    try {{
        const rowId = TF_ROW_MAP[currentTf] || 1;
        const url = SB_URL + '/rest/v1/tv_indicators?id=eq.' + rowId + '&select=*';
        const res = await fetch(url, {{
            headers: {{
                'apikey': SB_ANON,
                'Authorization': 'Bearer ' + SB_ANON
            }}
        }});
        const rows = await res.json();
        if (Array.isArray(rows) && rows.length > 0) {{
            const row = rows.at(0);
            const ageSec = (Date.now() - new Date(row.updated_at).getTime()) / 1000;
            if (ageSec < 4200 && Number(row.adx) > 0) {{
                tvSyncedActive = true;
                const badge = document.getElementById('wsStatusBadge');
                badge.textContent = '● TV 1:1 LIVE (' + currentTf.toUpperCase() + ')';
                badge.className = 'text-[9px] font-mono-tech text-emerald-400 font-bold';
                renderFromTvWebhook(row);
                return;
            }}
        }}
        tvSyncedActive = false;
    }} catch (e) {{
        tvSyncedActive = false;
    }}
}}
pollTradingViewWebhook();
setInterval(pollTradingViewWebhook, 8000);

async function connectLiveGoldStream(tf) {{
    currentTf = tf;
    document.getElementById('lwcTfTag').textContent = tf.toUpperCase();
    if (goldSocket) {{
        try {{ goldSocket.close(); }} catch (e) {{}}
        goldSocket = null;
    }}
    try {{
        const apiDomain = ['api', 'binance', 'com'].join('.');
        const streamDomain = ['stream', 'binance', 'com:9443'].join('.');
        const apiHost = 'https://' + apiDomain + '/api/v3/klines';
        const res = await fetch(apiHost + '?symbol=PAXGUSDT&interval=' + tf + '&limit=500');
        const klines = await res.json();
        liveBars = klines.map(k => {{
            const openMs = k.at(0);
            const d = new Date(openMs);
            const tLabel = d.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }});
            return {{
                time: Math.floor(openMs / 1000),
                tLabel: tLabel,
                o: parseFloat(k.at(1)),
                h: parseFloat(k.at(2)),
                l: parseFloat(k.at(3)),
                c: parseFloat(k.at(4))
            }};
        }});
        syncAllSeriesFromBars(liveBars, true);
        const wsHost = 'wss://' + streamDomain + '/ws/paxgusdt@kline_';
        goldSocket = new WebSocket(wsHost + tf);
        goldSocket.onopen = () => {{
            if (!tvSyncedActive) {{
                const badge = document.getElementById('wsStatusBadge');
                badge.textContent = '● FALLBACK WS (' + tf.toUpperCase() + ')';
                badge.className = 'text-[9px] font-mono-tech text-cyan-300 font-bold';
            }}
        }};
        goldSocket.onmessage = (event) => {{
            const msg = JSON.parse(event.data);
            if (!msg.k || liveBars.length < 60) return;
            const k = msg.k;
            const barSec = Math.floor(k.t / 1000);
            const d = new Date(k.t);
            const tLabel = d.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }});
            const barObj = {{
                time: barSec,
                tLabel: tLabel,
                o: parseFloat(k.o),
                h: parseFloat(k.h),
                l: parseFloat(k.l),
                c: parseFloat(k.c)
            }};
            if (liveBars.at(-1).time === barSec) liveBars.splice(liveBars.length - 1, 1, barObj);
            else {{
                liveBars.push(barObj);
                if (liveBars.length > 500) liveBars.shift();
            }}
            syncAllSeriesFromBars(liveBars, false);
            if (!mt5LiveTickActive) {{
                document.getElementById('mt5Bid').textContent = barObj.c.toFixed(2);
                document.getElementById('mt5Ask').textContent = (barObj.c + 0.30).toFixed(2);
            }}
        }};
    }} catch (err) {{
        // Fallback seeded XAUUSD session bars so the 3-pane aligned chart is never blank if network is blocked
        if (!liveBars || liveBars.length < 60) {{
            const nowSec = Math.floor(Date.now() / 1000);
            const stepSec = tf === '5m' ? 300 : tf === '15m' ? 900 : tf === '30m' ? 1800 : tf === '1h' ? 3600 : tf === '4h' ? 14400 : tf === '1d' ? 86400 : 60;
            const bars = [];
            let px = 3548.0;
            for (let i = 0; i < 240; i++) {{
                const ts = nowSec - (239 - i) * stepSec;
                const d = new Date(ts * 1000);
                const tLabel = d.toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }});
                // Consolidate around 12:30 index so CHOP 12 rises > 61.8 before the breakout
                const chopWave = (i >= 110 && i <= 145) ? Math.sin(i * 1.4) * 1.6 : Math.sin(i * 0.22) * 3.8 + (i > 145 ? (i - 145) * 0.14 : 0);
                const o = px;
                const c = +(3549.0 + chopWave + Math.cos(i * 0.7) * 1.2).toFixed(2);
                const h = +(Math.max(o, c) + 1.4 + (i % 3) * 0.5).toFixed(2);
                const l = +(Math.min(o, c) - 1.4 - (i % 2) * 0.5).toFixed(2);
                bars.push({{ time: ts, tLabel, o, h, l, c }});
                px = c;
            }}
            liveBars = bars;
            syncAllSeriesFromBars(liveBars, true);
            const badge = document.getElementById('wsStatusBadge');
            if (badge && !tvSyncedActive) {{
                badge.textContent = '● OFFLINE SEED (' + tf.toUpperCase() + ')';
                badge.className = 'text-[9px] font-mono-tech text-amber-400 font-bold';
            }}
        }}
    }}
}}

function changeTimeframe(streamTf, tvTf) {{
    ['1m', '5m', '15m', '30m', '1h', '4h', '1d'].forEach(id => {{
        const btn = document.getElementById('tfBtn' + id);
        if (!btn) return;
        if (id === streamTf) {{
            btn.className = 'px-1.5 py-0.5 rounded bg-cyan-500/25 border border-cyan-400 text-cyan-300 font-bold';
        }} else {{
            btn.className = 'px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300 hover:border-cyan-400';
        }}
    }});
    lastTvPayload = null;
    connectLiveGoldStream(streamTf);
    pollTradingViewWebhook();
}}
connectLiveGoldStream('1m');

const mt5Canvas = document.getElementById('mt5ExecChart');
const mt5Ctx = mt5Canvas ? mt5Canvas.getContext('2d') : null;
const mt5ExecChart = new Chart(mt5Ctx, {{
    type: 'line',
    data: {{
        labels: ['Start'],
        datasets: [{{
            label: 'Elev8-Demo2 Equity',
            data: [100000.00],
            borderColor: '#00f0ff',
            backgroundColor: 'rgba(0, 240, 255, 0.12)',
            borderWidth: 2,
            tension: 0.25,
            fill: true,
            pointRadius: 3
        }}]
    }},
    options: {{
        responsive: true, maintainAspectRatio: false, plugins: {{ legend: {{ display: false }} }},
        scales: {{
            x: {{ grid: {{ color: 'rgba(255,255,255,0.04)' }}, ticks: {{ color: '#64748b', font: {{ family: 'JetBrains Mono', size: 10 }} }} }},
            y: {{ grid: {{ color: 'rgba(255,255,255,0.04)' }}, ticks: {{ color: '#64748b', font: {{ family: 'JetBrains Mono', size: 10 }} }} }}
        }}
    }}
}});

const PIP_VALUE = 100.0;
let state = {{
    commPerLot: 0.00,
    baseline: 100000.00,
    milestoneBase: 100000.00,
    balance: 100000.00,
    peakEquity: 100000.00,
    dailyPnl: 0.00,
    riskModePct: 0.50,
    winStreak: 0,
    lossStreak: 0,
    dailyTrades: 0,
    bulletsLeft: 3,
    profitLocked: false,
    halted: false,
    jamReason: '',
    stopPts: 3,
    openPositions: [],
    ledger: []
}};

function fmt(n) {{
    const sign = n < 0 ? '-' : '';
    return sign + '$' + Math.abs(n).toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
}}
function calcLots(riskDollar, distPts) {{
    if (riskDollar <= 0 || distPts <= 0) return 0;
    const raw = riskDollar / ((distPts * PIP_VALUE) + state.commPerLot);
    return Math.floor(raw * 100) / 100;
}}
async function syncStop(val) {{
    state.stopPts = parseInt(val, 10);
    document.getElementById('defStopSelect').value = val;
    recalculateAll();
    try {{
        await fetch(SB_URL + '/rest/v1/account_state?account_id=eq.' + ACCOUNT_ID, {{
            method: 'PATCH',
            headers: {{
                'apikey': SB_ANON,
                'Authorization': 'Bearer ' + SB_ANON,
                'Content-Type': 'application/json'
            }},
            body: JSON.stringify({{ stop_pts: state.stopPts, updated_at: new Date().toISOString() }})
        }});
    }} catch (e) {{}}
}}

function recalculateAll() {{
    const tierStep = 5000;
    const activeTierBase = Math.floor(state.balance / tierStep) * tierStep;
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
    const nextRiskDollarStandard = state.riskModePct === 0.25 ? bracketCap50 * 0.5 : bracketCap50;
    const bankedProfit = state.balance - state.baseline;
    const realizedDailyPnl = state.balance - state.milestoneBase;
    const realizedProfitLocked = state.profitLocked && realizedDailyPnl > 0;
    const peakIntradayProfit = Math.max(0, state.peakEquity - state.milestoneBase);
    const floor50 = realizedProfitLocked && peakIntradayProfit > 0 ? peakIntradayProfit * 0.50 : 0;
    const profitAllowance = realizedProfitLocked && realizedDailyPnl > floor50 ? realizedDailyPnl - floor50 : 0;
    const lowBufferTrigger = profitAllowance * 0.25;
    const b1Cash = profitAllowance * 0.25;
    const b2Cash = profitAllowance * 0.25;
    const b3Cash = profitAllowance * 0.50;
    const b1Lot = calcLots(b1Cash, state.stopPts);
    const b2Lot = calcLots(b2Cash, state.stopPts);
    const b3Lot = calcLots(b3Cash, state.stopPts);
    const activeRiskDollar = realizedProfitLocked
        ? (state.bulletsLeft === 1 ? b3Cash : b1Cash)
        : nextRiskDollarStandard;
    const activeRiskPctActual = (activeRiskDollar / state.balance) * 100;
    const activeLot = calcLots(activeRiskDollar, state.stopPts);

    document.getElementById('topEquity').textContent = fmt(state.balance);
    document.getElementById('topDailyPnl').textContent = (realizedDailyPnl >= 0 ? '+' : '') + fmt(realizedDailyPnl);
    document.getElementById('topDailyPnl').className = 'font-mono-tech text-xs md:text-sm font-bold ' + (realizedDailyPnl >= 0 ? 'text-emerald-400' : 'text-rose-400');
    document.getElementById('topNextRisk').textContent = realizedProfitLocked
        ? fmt(activeRiskDollar) + ' (Bullet ' + Math.max(1, 4 - state.bulletsLeft) + ')'
        : fmt(activeRiskDollar) + ' (' + activeRiskPctActual.toFixed(2) + '%)';

    document.getElementById('p2Base').textContent = fmt(state.baseline);
    document.getElementById('p2CurEq').textContent = fmt(state.balance);
    document.getElementById('p2PeakEq').textContent = fmt(state.peakEquity);
    document.getElementById('p2Banked').textContent = fmt(bankedProfit);
    document.getElementById('p2Floor').textContent = fmt(floor50);
    document.getElementById('p2Allowance').textContent = fmt(profitAllowance);
    document.getElementById('p2BracketCap').textContent = fmt(bracketCap50);
    document.getElementById('p2LowTrigger').textContent = fmt(lowBufferTrigger);

    document.getElementById('p4Bal').textContent = 'BAL: ' + fmt(state.balance);
    const distances = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    const r025 = state.balance * 0.0025;
    const r050 = state.balance * 0.0050;
    const r100 = state.balance * 0.0100;
    document.getElementById('list025').innerHTML = distances.map(d =>
        `<div class="flex justify-between"><span>${{d}} pt</span><span class="text-slate-100">${{calcLots(r025, d).toFixed(2)}}</span></div>`
    ).join('');
    document.getElementById('list050').innerHTML = distances.map(d =>
        `<div class="flex justify-between"><span>${{d}} pt</span><span class="text-cyan-200">${{calcLots(r050, d).toFixed(2)}}</span></div>`
    ).join('');
    document.getElementById('list100').innerHTML = distances.map(d =>
        `<div class="flex justify-between"><span>${{d}} pt</span><span class="text-purple-200">${{calcLots(r100, d).toFixed(2)}}</span></div>`
    ).join('');

    document.getElementById('p4DdLimit').textContent = fmt(state.milestoneBase * 0.02);
    document.getElementById('p4Target1').textContent = fmt(state.milestoneBase * 0.01);
    document.getElementById('p4RiskDollar').textContent = fmt(activeRiskDollar);
    document.getElementById('p4NextRiskPct').textContent = activeRiskPctActual.toFixed(2) + '%';
    document.getElementById('p4DailyPnl').textContent = fmt(realizedDailyPnl);
    document.getElementById('p4Streak').textContent = state.winStreak + 'W / ' + state.lossStreak + 'L';
    document.getElementById('p4TradeCounter').textContent = state.dailyTrades + ' TAKEN (UNLIMITED)';
    document.getElementById('p5CountBadge').textContent = state.dailyTrades + ' TRADES • NO CAP';

    document.getElementById('defHeader').textContent = state.stopPts + ' POINT STOP // BULLETS LEFT: ' + state.bulletsLeft;
    document.getElementById('defDistLabel').textContent = 'DIST: ' + state.stopPts + ' pts';
    document.getElementById('b1Dollar').textContent = fmt(b1Cash);
    document.getElementById('b1Lots').textContent = b1Lot.toFixed(2) + ' lots';
    document.getElementById('b2Dollar').textContent = fmt(b2Cash);
    document.getElementById('b2Lots').textContent = b2Lot.toFixed(2) + ' lots';
    document.getElementById('b3Dollar').textContent = fmt(b3Cash);
    document.getElementById('b3Lots').textContent = b3Lot.toFixed(2) + ' lots';
    document.getElementById('defGrossGain').textContent = fmt(peakIntradayProfit);
    document.getElementById('defRetFloor').textContent = fmt(floor50);
    document.getElementById('defAvailBuf').textContent = fmt(profitAllowance);

    document.getElementById('mt5AutoLots').textContent = activeLot.toFixed(2);
    document.getElementById('mt5OrderFeedback').textContent = 'SL: ' + state.stopPts + '.0 pts • Risk: ' + fmt(activeRiskDollar);

    document.getElementById('miniStopGrid').innerHTML = distances.map(d => {{
        const active = d === state.stopPts
            ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold'
            : 'border-slate-800 bg-slate-950/70 text-slate-400 hover:border-slate-600';
        const refCash = realizedProfitLocked ? b1Cash : nextRiskDollarStandard;
        return `<button onclick="syncStop(${{d}})" class="rounded border px-1.5 py-1 text-center transition ${{active}}">${{d}}pt<br><span class="text-white">${{calcLots(refCash, d).toFixed(2)}}</span></button>`;
    }}).join('');

    const posEl = document.getElementById('openPositionsList');
    const posCountEl = document.getElementById('openPosCount');
    if (Array.isArray(state.openPositions) && state.openPositions.length > 0) {{
        posCountEl.textContent = state.openPositions.length + ' ACTIVE';
        posEl.innerHTML = state.openPositions.map(p => {{
            const pCol = Number(p.profit) >= 0 ? 'text-emerald-400' : 'text-rose-400';
            return `<div class="flex justify-between"><span>#${{p.ticket}} ${{p.type}} ${{Number(p.lots).toFixed(2)}} @ ${{Number(p.open_price).toFixed(2)}}</span><span class="${{pCol}} font-bold">${{fmt(Number(p.profit))}}</span></div>`;
        }}).join('');
    }} else {{
        posCountEl.textContent = '0 ACTIVE';
        posEl.innerHTML = 'No open positions on Elev8-Demo2';
    }}

    document.getElementById('pnlLedgerBody').innerHTML = state.ledger.slice(0, 10).map(row => {{
        const netCls = Number(row.net) >= 0 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold';
        const dailyCls = Number(row.daily) >= 0 ? 'text-emerald-300' : 'text-rose-300';
        return `<tr>
            <td class="py-1.5 px-2 text-slate-400">#${{row.id}}</td>
            <td class="py-1.5 px-2 text-slate-300">${{row.date}}</td>
            <td class="py-1.5 px-2 text-slate-200">${{fmt(Number(row.gross))}}</td>
            <td class="py-1.5 px-2 text-emerald-300">$0.00</td>
            <td class="py-1.5 px-2 ${{netCls}}">${{fmt(Number(row.net))}}</td>
            <td class="py-1.5 px-2 text-cyan-300">${{fmt(Number(row.bal))}}</td>
            <td class="py-1.5 px-2 text-slate-300">${{fmt(Number(row.peak))}}</td>
            <td class="py-1.5 px-2 ${{dailyCls}}">${{fmt(Number(row.daily))}}</td>
            <td class="py-1.5 px-2 text-purple-300">${{fmt(Number(row.riskDollar))}}</td>
            <td class="py-1.5 px-2 text-slate-300">${{row.alert}}</td>
        </tr>`;
    }}).join('');

    const chrono = [...state.ledger].reverse();
    if (mt5ExecChart) {{
        mt5ExecChart.data.labels = ['Base', ...chrono.map(r => '#' + r.id)];
        mt5ExecChart.data.datasets.at(0).data = [state.baseline, ...chrono.map(r => Number(r.bal))];
        mt5ExecChart.update('none');
    }}

    const p4Lock = document.getElementById('p4MatrixLockOverlay');
    const p4Grid = document.getElementById('p4MatrixGrid');
    const p6Card = document.getElementById('panel6Card');
    if (realizedProfitLocked) {{
        p4Lock.classList.remove('hidden');
        p4Grid.classList.add('opacity-20', 'pointer-events-none');
        if (!prevProfitLocked) {{
            p6Card.classList.remove('defense-glow-3x');
            void p6Card.offsetWidth;
            p6Card.classList.add('defense-glow-3x');
            playProfitLockChime();
        }} else {{
            p6Card.classList.add('defense-glow-3x');
        }}
    }} else {{
        p4Lock.classList.add('hidden');
        p4Grid.classList.remove('opacity-20', 'pointer-events-none');
        p6Card.classList.remove('defense-glow-3x');
    }}
    prevProfitLocked = realizedProfitLocked;

    const jamOverlay = document.getElementById('mt5JamOverlay');
    const defJamOverlay = document.getElementById('defenseJamOverlay');
    const topBadge = document.getElementById('globalModeBadge');
    const p2Badge = document.getElementById('p2PassBadge');
    const btnBuy = document.getElementById('btnMt5Buy');
    const btnSell = document.getElementById('btnMt5Sell');

    if (state.halted) {{
        jamOverlay.classList.remove('hidden');
        defJamOverlay.classList.remove('hidden');
        document.getElementById('jamReasonText').textContent = state.jamReason;
        topBadge.textContent = 'SYSTEM JAMMED // LOCKED UNTIL MARKET OPEN';
        topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-rose-600/30 border border-rose-500 text-rose-300 font-bold animate-pulse';
        p2Badge.textContent = 'LOCKED';
        p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-rose-500/20 border border-rose-500 text-rose-300 font-bold';
        document.getElementById('mt5GateStatus').textContent = 'JAMMED (HARD LOCK)';
        document.getElementById('mt5GateStatus').className = 'text-rose-400 font-bold';
        document.getElementById('p4SysHeadline').textContent = 'CIRCUIT BREAKER LOCKED';
        document.getElementById('p4SysSub').textContent = state.jamReason;
        btnBuy.disabled = true;
        btnSell.disabled = true;
        btnBuy.classList.add('opacity-30', 'pointer-events-none');
        btnSell.classList.add('opacity-30', 'pointer-events-none');
    }} else {{
        jamOverlay.classList.add('hidden');
        defJamOverlay.classList.add('hidden');
        btnBuy.disabled = false;
        btnSell.disabled = false;
        btnBuy.classList.remove('opacity-30', 'pointer-events-none');
        btnSell.classList.remove('opacity-30', 'pointer-events-none');
        document.getElementById('mt5GateStatus').textContent = 'ARMED (OPEN)';
        document.getElementById('mt5GateStatus').className = 'text-emerald-400 font-bold';
        p2Badge.textContent = 'PASS';
        p2Badge.className = 'font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
        if (realizedProfitLocked) {{
            topBadge.textContent = 'PROFIT LOCK: 50% FLOOR @ ' + fmt(floor50);
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = 'DEFENSE TELEMETRY ACTIVE';
            document.getElementById('p4SysSub').textContent = 'Realized +1% Hit • Floor @ ' + fmt(floor50);
        }} else {{
            topBadge.textContent = 'STANDARD (' + state.riskModePct.toFixed(2) + '% RISK)';
            topBadge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-bold';
            document.getElementById('p4SysHeadline').textContent = 'STANDARD OPERATIONS';
            document.getElementById('p4SysSub').textContent = 'Sizing at ' + state.riskModePct.toFixed(2) + '% bracket cap.';
        }}
    }}
}}

async function queueMt5Order(side) {{
    if (state.halted) return;
    const lots = parseFloat(document.getElementById('mt5AutoLots').textContent);
    if (lots <= 0) return;
    const fb = document.getElementById('mt5OrderFeedback');
    fb.textContent = 'Sending ' + side + ' ' + lots.toFixed(2) + ' lots to Elev8...';
    fb.className = 'text-[8.5px] text-amber-300 truncate';
    try {{
        const res = await fetch(SB_URL + '/rest/v1/mt5_commands', {{
            method: 'POST',
            headers: {{
                'apikey': SB_ANON,
                'Authorization': 'Bearer ' + SB_ANON,
                'Content-Type': 'application/json'
            }},
            body: JSON.stringify({{
                account_id: ACCOUNT_ID,
                symbol: 'XAUUSD',
                side: side,
                lots: lots,
                stop_pts: state.stopPts,
                status: 'PENDING'
            }})
        }});
        if (res.ok) {{
            fb.textContent = 'QUEUED: ' + side + ' ' + lots.toFixed(2) + ' lots (SL ' + state.stopPts + 'pt)';
            fb.className = 'text-[8.5px] text-emerald-400 truncate';
        }} else {{
            fb.textContent = 'Queue error — check Supabase';
            fb.className = 'text-[8.5px] text-rose-400 truncate';
        }}
    }} catch (e) {{
        fb.textContent = 'Network error queuing order';
    }}
}}

function applyDbRowToState(row) {{
    if (!row) return;
    state.commPerLot = Number(row.comm_per_lot) || 0.00;
    state.baseline = Number(row.baseline);
    state.milestoneBase = Number(row.milestone_base);
    state.balance = Number(row.balance);
    state.peakEquity = Number(row.peak_equity);
    state.dailyPnl = Number(row.daily_pnl);
    state.riskModePct = Number(row.risk_mode_pct);
    state.winStreak = Number(row.win_streak);
    state.lossStreak = Number(row.loss_streak);
    state.dailyTrades = Number(row.daily_trades);
    state.bulletsLeft = Number(row.bullets_left);
    state.profitLocked = Boolean(row.profit_locked);
    state.halted = Boolean(row.halted);
    state.jamReason = String(row.jam_reason || '');
    state.stopPts = Number(row.stop_pts) || 3;
    state.openPositions = Array.isArray(row.open_positions_json) ? row.open_positions_json : [];
    state.ledger = Array.isArray(row.ledger_json) ? row.ledger_json : [];
    document.getElementById('defStopSelect').value = String(state.stopPts);
    const ageSec = (Date.now() - new Date(row.updated_at).getTime()) / 1000;
    const bridgeBadge = document.getElementById('mt5BridgeStatus');
    if (ageSec < 30) {{
        mt5LiveTickActive = true;
        bridgeBadge.textContent = '● ELEV8-DEMO2 MT5 LIVE';
        bridgeBadge.className = 'font-mono-tech text-[9px] text-emerald-400 font-bold';
    }} else {{
        mt5LiveTickActive = false;
        bridgeBadge.textContent = '● DB SYNCED (START LOCAL MT5 BRIDGE)';
        bridgeBadge.className = 'font-mono-tech text-[9px] text-cyan-300 font-bold';
    }}
    recalculateAll();
}}

async function pollAccountState() {{
    try {{
        const res = await fetch(SB_URL + '/rest/v1/account_state?account_id=eq.' + ACCOUNT_ID + '&select=*', {{
            headers: {{
                'apikey': SB_ANON,
                'Authorization': 'Bearer ' + SB_ANON
            }}
        }});
        const rows = await res.json();
        if (Array.isArray(rows) && rows.length > 0) {{
            applyDbRowToState(rows.at(0));
        }}
    }} catch (e) {{}}
}}
pollAccountState();
setInterval(pollAccountState, 5000);

if (window.supabase && window.supabase.createClient) {{
    const sbClient = window.supabase.createClient(SB_URL, SB_ANON);
    sbClient
        .channel('quantum-realtime-all')
        .on(
            'postgres_changes',
            {{ event: '*', schema: 'public', table: 'tv_indicators' }},
            (payload) => {{
                const row = payload.new;
                if (!row) return;
                const expectedId = TF_ROW_MAP[currentTf] || 1;
                if (Number(row.id) === expectedId && Number(row.adx) > 0) {{
                    tvSyncedActive = true;
                    const badge = document.getElementById('wsStatusBadge');
                    badge.textContent = '● TV 1:1 REALTIME (' + currentTf.toUpperCase() + ')';
                    badge.className = 'text-[9px] font-mono-tech text-emerald-400 font-bold';
                    renderFromTvWebhook(row);
                }}
            }}
        )
        .on(
            'postgres_changes',
            {{ event: '*', schema: 'public', table: 'account_state' }},
            (payload) => {{
                const row = payload.new;
                if (row && row.account_id === ACCOUNT_ID) {{
                    applyDbRowToState(row);
                }}
            }}
        )
        .subscribe();
}}
recalculateAll();
</script>
</body>
</html>
"""

components.html(page_code, height=1480, scrolling=True)
