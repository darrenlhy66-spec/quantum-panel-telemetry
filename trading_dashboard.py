import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Quantum Panel Telemetry",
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
TV_URL = "https://cdn.jsdelivr.net/npm/lightweight-charts@4.2.0/dist/lightweight-charts.standalone.production.js"
GF_URL = "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap"

page_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<script src="{TW_URL}"></script>
<script src="{CJ_URL}"></script>
<script src="{SB_JS_URL}"></script>
<script src="{TV_URL}"></script>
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
    .text-\[8\.5px\] {{ font-size: 10.5px !important; line-height: 1.3 !important; }}
    .text-\[9px\]   {{ font-size: 11px !important;   line-height: 1.35 !important; }}
    .text-\[9\.5px\] {{ font-size: 11.5px !important; line-height: 1.35 !important; }}
    .text-\[10px\]  {{ font-size: 12px !important;   line-height: 1.4 !important; }}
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
                    <h1 class="font-orbitron text-sm md:text-base font-bold tracking-wider text-white cyan-glow">Quantum Panel Telemetry</h1>
                    <span id="marketBadge" class="font-mono-tech text-[10px] font-bold px-2 py-0.5 rounded border"></span>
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
                    <button id="btnMeasure" onclick="toggleMeasure()" class="rounded border border-slate-700 px-2 py-0.5 text-cyan-300">MEASURE</button>
                    <button onclick="resetAllScales()" class="px-1.5 py-0.5 rounded bg-slate-900 border border-slate-700 text-cyan-300 hover:border-cyan-400">AUTO</button>
                </div>
            </div>

            <div id="tvPaneBox" style="height: 370px;" class="relative w-full rounded-lg overflow-hidden border border-slate-800 bg-slate-950">
                <div id="tv_clean_chart" class="w-full h-full"></div>
                <div id="measureBox" style="display:none; position:absolute; z-index:4; pointer-events:none;"></div>
                <div id="measureTag" style="display:none; position:absolute; z-index:6; pointer-events:none; white-space:pre; text-align:center; font-size:12px; line-height:16px; padding:4px 8px; border-radius:4px; color:#fff;"></div>
                <div id="barCountdown" style="display:none; position:absolute; right:0; z-index:5; pointer-events:none; text-align:center; font-size:14px; line-height:17px; font-weight:600; padding:2px 0; border-radius:2px; white-space:pre; color:#fff;"></div>
            </div>

            <div class="relative">
                <div class="flex items-center justify-between font-mono-tech text-[9px] text-slate-400 mb-1">
                    <span>CHOP 12 0 <span id="p1ChopVal" class="text-white font-bold">--.--</span> <span id="p1ChopStateTag" class="text-cyan-300">(Transition)</span></span>
                    <span>61.8 • 50.0 • 38.2 <button onclick="resetYAxis('chop')" id="chopScaleMode" class="text-cyan-400 hover:underline">[AUTO]</button> <span id="p1ChopPill" class="px-1.5 py-0.5 rounded bg-white text-slate-950 font-bold">--.--</span></span>
                </div>
                <div id="chopPaneBox" style="height: 110px;" class="relative w-full rounded border border-slate-800 bg-slate-950/80">
                </div>
            </div>

            <div class="relative">
                <div class="flex flex-wrap items-center justify-between gap-2 font-mono-tech text-[9px] text-slate-400 mb-1">
                    <span id="mtsStatusLine">MTS-ALL --.--</span>
                    <span>DI+ • DI- • ADX • 25 <button onclick="resetYAxis('mts')" id="mtsScaleMode" class="text-cyan-400 hover:underline">[AUTO]</button></span>
                </div>
                <div id="mtsPaneBox" style="height: 135px;" class="relative w-full rounded border border-slate-800 bg-slate-950/80">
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

        <div class="md:col-span-4 flex flex-col gap-3 min-w-0">
        <!-- PANEL 2: ELEV8 MT5 TERMINAL & BREAKER -->
        <section class="glass-panel p-3.5 flex flex-col justify-start gap-3 relative overflow-hidden">
            <div id="mt5JamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-sm font-bold text-rose-300 mb-1">TERMINAL JAMMED // HARD LOCKOUT</div>
                <p id="jamReasonText" class="font-mono-tech text-[10px] text-rose-100 mb-2">50% Intraday Realized Profit Floor or -2.0% Daily Drawdown Breached. Execution Disabled Until Next Session Open.</p>
                <div class="font-mono-tech text-[9px] text-amber-300">AUTO-UNLOCK AT MARKET OPEN (06:00 MYT) • <span id="jamCountdown">--:--:--</span></div>
            </div>
            <div class="flex items-center justify-between">
                <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 2 // ELEV8 MT5 TERMINAL &amp; BREAKER</h2>
                <span id="mt5BridgeStatus" class="font-mono-tech text-[9px] text-amber-300 font-bold">● WAITING FOR LOCAL MT5 BRIDGE</span>
            </div>
            <div class="relative z-30 flex gap-2 my-1">
                <input id="qPin" type="password" placeholder="Passcode" class="flex-1 rounded bg-slate-950 border border-slate-700 px-2 py-1 text-xs text-white">
                <button onclick="queueMt5Order('CLOSE')" class="rounded border border-amber-500 px-3 py-1 text-xs font-bold text-amber-300">CLOSE ALL</button>
            </div>
            <div class="flex gap-2 my-1">
                <button id="tier25" onclick="pickTier(0.25)" class="flex-1 rounded border border-cyan-700 py-1 text-xs font-bold text-cyan-200">0.25%</button>
                <button id="tier50" onclick="pickTier(0.5)" class="flex-1 rounded border border-cyan-700 py-1 text-xs font-bold text-cyan-200">0.50%</button>
                <button id="tier100" onclick="pickTier(1)" class="flex-1 rounded border border-cyan-700 py-1 text-xs font-bold text-cyan-200">1.00%</button>
            </div>
            <div class="grid grid-cols-3 gap-2 items-center font-mono-tech">
                <button id="btnMt5Sell" onclick="queueMt5Order('SELL')" class="p-2.5 rounded-lg bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/50 text-center transition">
                    <div class="text-[9px] text-rose-300">MT5 SELL (MARKET)</div>
                    <div id="mt5Bid" class="text-sm font-bold text-white">3567.16</div>
                </button>
                <div class="p-2.5 rounded-lg bg-slate-950/90 border border-cyan-500/40 text-center">
                    <div class="text-[9px] text-cyan-300">RISK-LOCKED LOTS</div>
                    <div id="mt5AutoLots" class="text-base font-bold text-cyan-400">1.66</div>
                    <div id="mt5OrderFeedback" class="text-[8.5px] text-slate-400">SL: 3.0 pts • TP: Open</div>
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
        </section>
        <!-- PANEL 3: PROFIT DEFENSE TELEMETRY -->
        <section id="panel6Card" class="glass-panel p-3.5 flex-1 flex flex-col justify-start gap-2 relative overflow-hidden">
            <div id="defenseJamOverlay" class="hidden jammed-overlay absolute inset-0 z-20 flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-xs font-bold text-rose-300 mb-1">DEFENSE MATRIX LOCKED — SESSION HALTED</div>
                <p class="font-mono-tech text-[9px] text-rose-100">Back off and wait for next market open (06:00 MYT).</p>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                    <h2 class="font-orbitron text-xs font-bold text-emerald-300">PANEL 3 // PROFIT DEFENSE TELEMETRY</h2>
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
                <div class="flex-1 flex flex-wrap content-center items-center justify-between gap-2 rounded-lg border border-cyan-500/30 bg-cyan-500/10 px-3 py-2 font-mono-tech text-[10px]">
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
        </section>
        </div>
    </div>

    <!-- ROW 2: PANEL 4 + PANEL 5 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <!-- PANEL 4: RISK TELEMETRY -->
        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col justify-between gap-3 relative overflow-hidden">
            <div id="p4MatrixLockOverlay" class="hidden absolute inset-0 z-20 bg-slate-950/85 backdrop-blur-sm flex flex-col items-center justify-center p-4 text-center">
                <div class="font-orbitron text-xs font-bold text-cyan-300 mb-1">STANDARD LOT SIZES LOCKED (+1% REALIZED)</div>
                <p class="font-mono-tech text-[10px] text-slate-300">Use Panel 3 Profit Defense Bullets Only</p>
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
            </div>
        </section>

        <!-- PANEL 5: EQUITY CURVE -->
        <section class="glass-panel p-3.5 md:col-span-5 flex flex-col gap-3">
            <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 5 // EQUITY CURVE</h2>
            <div class="relative flex-1 min-h-[190px] w-full rounded border border-slate-800 bg-slate-950/70">
                <div class="absolute inset-1.5">
                <canvas id="mt5ExecChart"></canvas></div>
            </div>
            <div class="flex items-center justify-between font-mono-tech text-[9px] text-slate-400">
                <span>SYMBOL: XAUUSD</span>
                <span>FEES: $0.00/lot</span>
                <span>GATEKEEPER: <span id="mt5GateStatus" class="text-emerald-400 font-bold">ARMED (OPEN)</span></span>
            </div>
        </section>
    </div>

    <!-- ROW 3: PANEL 6 + PANEL 7 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <!-- PANEL 6: AUTOLOGGED PNL LEDGER -->
        <section class="glass-panel p-3.5 md:col-span-7 flex flex-col justify-between gap-2.5">
            <div class="flex items-center justify-between">
                <div>
                    <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 6 // AUTOLOGGED PNL LEDGER</h2>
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

        <!-- PANEL 7: ACCOUNT MATH -->
        <section class="glass-panel p-3.5 md:col-span-5 flex flex-col justify-between gap-3">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <h2 class="font-orbitron text-xs font-bold text-cyan-300">PANEL 7 // ACCOUNT MATH</h2>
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

<script>
const SB_URL = "{SB_URL}";
const SB_ANON = "{SB_ANON}";
const ACCOUNT_ID = "account_a";
const TF_ROW_MAP = {{ '1m': 1, '5m': 5, '15m': 15, '30m': 30, '1h': 60, '4h': 240, '1d': 1440 }};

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

setInterval(() => {{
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
}}, 1000);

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

let needFit = true, syncing = false, hoverTime = null, rows = [];

function mkChart(id, showTime) {{
    return LightweightCharts.createChart(document.getElementById(id), {{
        autoSize: true,
        layout: {{ background: {{ color: '#0d1117' }}, textColor: '#9598a1', fontSize: 10 }},
        grid: {{ vertLines: {{ color: '#161b26' }}, horzLines: {{ color: '#161b26' }} }},
        rightPriceScale: {{ minimumWidth: 68 }},
        timeScale: {{ visible: showTime, timeVisible: true, secondsVisible: false }},
        crosshair: {{ mode: 0 }}
    }});
}}
const priceChart = mkChart('tv_clean_chart', true);
const chopChart = mkChart('chopPaneBox', false);
const mtsChart = mkChart('mtsPaneBox', true);
const quiet = {{ priceLineVisible: false, lastValueVisible: false }};
const line = (chart, color, extra) => chart.addLineSeries(Object.assign({{ color, lineWidth: 1 }}, quiet, extra));

const candles = priceChart.addCandlestickSeries({{ upColor: '#26a69a', downColor: '#ef5350', wickUpColor: '#26a69a', wickDownColor: '#ef5350', borderVisible: false, lastValueVisible: false }});
const chopLine = line(chopChart, '#ffffff', {{ lastValueVisible: true, autoscaleInfoProvider: () => ({{ priceRange: {{ minValue: 20, maxValue: 80 }} }}) }});
[[61.8, '#eab308'], [50, '#787b86'], [38.2, '#e2e8f0']].forEach(([price, color]) => chopLine.createPriceLine({{ price, color, lineWidth: 1, lineStyle: 0, axisLabelVisible: false }}));
const diPLine = line(mtsChart, '#2962ff');
const diMLine = line(mtsChart, '#ff9800');
const adxLine = line(mtsChart, '#e11d48', {{ lineWidth: 2 }});
adxLine.createPriceLine({{ price: 25, color: '#787b86', lineWidth: 1, lineStyle: 0, axisLabelVisible: false }});
// Measure tool: press MEASURE (or Shift+click), click the start, then click the end
let measureOn = false, mA = null, mB = null, mFixed = false;
function toggleMeasure() {{
    measureOn = !measureOn;
    mA = mB = null;
    document.getElementById('btnMeasure').style.background = measureOn ? '#0e7490' : 'transparent';
}}
function measurePoint(p) {{
    if (!p.point || !rows.length) return null;
    const logical = priceChart.timeScale().coordinateToLogical(p.point.x);
    const i = Math.max(0, Math.min(rows.length - 1, Math.round(logical)));
    return {{ time: rows[i].time, price: candles.coordinateToPrice(p.point.y) }};
}}
priceChart.subscribeClick(p => {{
    if (!measureOn && p.sourceEvent && p.sourceEvent.shiftKey) toggleMeasure();
    const pt = measureOn && measurePoint(p);
    if (!pt) return;
    if (!mA) {{ mA = mB = pt; mFixed = false; }}
    else if (!mFixed) {{ mB = pt; mFixed = true; }}
    else toggleMeasure();  // third click clears
}});
priceChart.subscribeCrosshairMove(p => {{
    const pt = measureOn && mA && !mFixed && p.sourceEvent && measurePoint(p);
    if (pt) mB = pt;
}});
function drawMeasure() {{
    requestAnimationFrame(drawMeasure);
    const box = document.getElementById('measureBox'), tag = document.getElementById('measureTag');
    const a = mA && rows.findIndex(r => r.time === mA.time), b = mA && rows.findIndex(r => r.time === mB.time);
    if (!mA || a < 0 || b < 0) {{ box.style.display = tag.style.display = 'none'; return; }}
    const ts = priceChart.timeScale();
    const x1 = ts.logicalToCoordinate(a), x2 = ts.logicalToCoordinate(b);
    const y1 = candles.priceToCoordinate(mA.price), y2 = candles.priceToCoordinate(mB.price);
    if ([x1, x2, y1, y2].includes(null)) return;
    const diff = mB.price - mA.price, mins = Math.round(Math.abs(mB.time - mA.time) / 60), sign = b < a ? '-' : '';
    const color = diff < 0 ? '#ef5350' : '#2962ff';
    Object.assign(box.style, {{ display: 'block', left: Math.min(x1, x2) + 'px', top: Math.min(y1, y2) + 'px',
        width: Math.abs(x2 - x1) + 'px', height: Math.abs(y2 - y1) + 'px', background: color + '33' }});
    const text = diff.toFixed(2) + ' (' + (diff / mA.price * 100).toFixed(2) + '%)\\n'
        + (b - a) + ' bars, ' + sign + (mins >= 60 ? Math.floor(mins / 60) + 'h ' : '') + (mins % 60) + 'm';
    if (tag.textContent !== text) tag.textContent = text;
    const pane = document.getElementById('tvPaneBox');
    const top = diff < 0 ? Math.max(y1, y2) + 6 : Math.min(y1, y2) - tag.offsetHeight - 6;
    Object.assign(tag.style, {{ display: 'block', background: color,
        left: Math.max(0, Math.min(pane.clientWidth - tag.offsetWidth, (x1 + x2) / 2 - tag.offsetWidth / 2)) + 'px',
        top: Math.max(0, Math.min(pane.clientHeight - tag.offsetHeight, top)) + 'px' }});
}}
requestAnimationFrame(drawMeasure);


// One scroll/zoom position and one crosshair shared by all three panes
const panes = [[priceChart, candles, 'c'], [chopChart, chopLine, 'chop12'], [mtsChart, adxLine, 'adx']];
panes.forEach(([src]) => {{
    src.timeScale().subscribeVisibleLogicalRangeChange(range => {{
        if (syncing || !range) return;
        syncing = true;
        panes.forEach(([dst]) => {{ if (dst !== src) dst.timeScale().setVisibleLogicalRange(range); }});
        syncing = false;
    }});
    src.subscribeCrosshairMove(p => {{
        if (!p.sourceEvent && p.point) return;
        hoverTime = p.time || null;
        const r = hoverTime && rows.find(x => x.time === hoverTime);
        panes.forEach(([dst, series, key]) => {{
            if (dst === src) return;
            if (r) dst.setCrosshairPosition(r[key], r.time, series);
            else dst.clearCrosshairPosition();
        }});
        showChopHeader(r || rows.at(-1));
    }});
}});

function showChopHeader(r) {{
    if (!r) return;
    const v = r.chop12;
    document.getElementById('p1ChopVal').textContent = v.toFixed(2);
    document.getElementById('p1ChopPill').textContent = v.toFixed(2);
    document.getElementById('p1ChopStateTag').textContent = v >= 61.8 ? '(Choppy)' : (v <= 38.2 ? '(Trending)' : '(Transition)');
}}

function redrawCharts() {{
    if (!liveBars.length || lastComputedHistory.length !== liveBars.length) return;
    // +8h so the axis reads in Malaysia time
    rows = liveBars.map((b, i) => Object.assign({{}}, lastComputedHistory[i], {{
        time: Math.floor(b.openTime / 1000) + 28800, o: b.o, h: b.h, l: b.l, c: b.c
    }}));
    // Overlay TradingView webhook values, matching HH:MM from newest to oldest
    const hist = !tvCandles && lastTvPayload && Array.isArray(lastTvPayload.history_json) ? lastTvPayload.history_json : [];
    let i = rows.length - 1;
    for (let j = hist.length - 1; j >= 0 && i >= 0; j--) {{
        let k = i;
        while (k >= 0 && rows[k].t !== hist[j].t) k--;
        if (k < 0) continue;
        ['chop12', 'di_plus', 'di_minus', 'adx'].forEach(key => {{
            if (hist[j][key] != null) rows[k][key] = Number(hist[j][key]);
        }});
        i = k - 1;
    }}
    const pick = key => rows.map(r => ({{ time: r.time, value: r[key] }}));
    syncing = true;
    candles.setData(rows.map(r => ({{ time: r.time, open: r.o, high: r.h, low: r.l, close: r.c }})));
    chopLine.setData(pick('chop12'));
    diPLine.setData(pick('di_plus'));
    diMLine.setData(pick('di_minus'));
    adxLine.setData(pick('adx'));
    syncing = false;
    if (needFit) {{ needFit = false; showLastBars(); }}
    else {{
        const range = priceChart.timeScale().getVisibleLogicalRange();
        if (range) [chopChart, mtsChart].forEach(c => c.timeScale().setVisibleLogicalRange(range));
    }}
    const badge = document.getElementById('wsStatusBadge');
    badge.textContent = tvCandles ? '● PEPPERSTONE ' + currentTf.toUpperCase() + ' • last ' + rows.at(-1).t : '● WAITING FOR PEPPERSTONE';
    showChopHeader((hoverTime && rows.find(x => x.time === hoverTime)) || rows.at(-1));
}}

function showLastBars() {{
    if (rows.length) priceChart.timeScale().setVisibleLogicalRange({{ from: rows.length - barWindowCount, to: rows.length + 2 }});
}}
function setBarZoom(val) {{
    barWindowCount = parseInt(val, 10);
    document.getElementById('barZoomVal').textContent = barWindowCount;
    showLastBars();
}}
function resetYAxis(which) {{
    (which === 'chop' ? chopChart : mtsChart).priceScale('right').applyOptions({{ autoScale: true }});
}}
function resetAllScales() {{
    document.getElementById('tvPaneBox').style.height = '370px';
    document.getElementById('chopPaneBox').style.height = '110px';
    document.getElementById('mtsPaneBox').style.height = '135px';
    priceChart.priceScale('right').applyOptions({{ autoScale: true }});
    resetYAxis('chop');
    resetYAxis('mts');
    document.getElementById('barZoomSlider').value = 130;
    setBarZoom(130);
}}

function updateIndicatorTableAndHeaders(vals) {{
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

function renderFromTvWebhook(row) {{
    lastTvPayload = row;
    updateIndicatorTableAndHeaders(row);
    redrawCharts();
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
function runPineMathOnBars(bars) {{
    if (!bars || bars.length < 60) return;
    const n = bars.length;
    const high = bars.map(b => b.h);
    const low  = bars.map(b => b.l);
    const close = bars.map(b => b.c);
    const times = bars.map(b => b.t);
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
    lastComputedHistory = times.map((t, idx) => ({{
        t,
        chop12: +chop12.at(idx).toFixed(2),
        di_plus: +diPlus.at(idx).toFixed(2),
        di_minus: +diMinus.at(idx).toFixed(2),
        adx: +adx.at(idx).toFixed(2)
    }}));
    if (tvSyncedActive) {{
        if (lastTvPayload) renderFromTvWebhook(lastTvPayload);
        return;
    }}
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
    redrawCharts();
}}

// Gold hours in New York time: Sun 18:00 to Fri 17:00, with a daily 17:00-18:00 break
function goldHoursOpen(now) {{
    const ny = new Date(now.toLocaleString('en-US', {{ timeZone: 'America/New_York' }}));
    const d = new Date(ny.getTime() + 6 * 3600000);  // the trading day starts 18:00 New York
    const holiday = (d.getMonth() === 0 && d.getDate() === 1) || (d.getMonth() === 11 && d.getDate() === 25);
    return ny.getHours() !== 17 && d.getDay() !== 0 && d.getDay() !== 6 && !holiday;
}}
setInterval(() => {{
    const el = document.getElementById('marketBadge');
    const last = liveBars.at(-1);
    const fresh = last && Date.now() - last.openTime <= Math.max(180000, TF_ROW_MAP[currentTf] * 180000);
    const [text, color] = !goldHoursOpen(new Date()) ? ['● MARKET CLOSED', '#fb7185']
        : fresh ? ['● MARKET OPEN', '#34d399'] : ['● NO LIVE PRICES', '#fbbf24'];
    el.textContent = text;
    el.style.color = color;
    el.style.borderColor = color;
}}, 1000);

let tvCandles = false;
let candleStore = new Map(), olderLoaded = false, loading = false, lastSig = '';

async function fetchCandles(tf, offset) {{
    const res = await fetch(SB_URL + '/rest/v1/tv_candles?tf=eq.' + TF_ROW_MAP[tf] + '&order=t.desc&limit=1000&offset=' + offset,
        {{ headers: {{ apikey: SB_ANON, Authorization: 'Bearer ' + SB_ANON }} }});
    const data = await res.json();
    return Array.isArray(data) ? data : [];
}}

async function pollTvCandles() {{
    if (loading) return;
    loading = true;
    const tf = currentTf;
    try {{
        const data = await fetchCandles(tf, 0);
        // first load only: page back through older candles (up to 10,000)
        if (!olderLoaded && data.length === 1000) {{
            for (let off = 1000; off < 10000 && tf === currentTf; off += 1000) {{
                const page = await fetchCandles(tf, off);
                data.push(...page);
                if (page.length < 1000) break;
            }}
        }}
        if (tf === currentTf) {{
            olderLoaded = true;
            data.forEach(r => candleStore.set(r.t, r));
            const sorted = [...candleStore.values()].sort((x, y) => x.t - y.t);
            const sig = JSON.stringify([sorted.length, sorted.at(-1)]);
            if (sorted.length >= 60 && sig !== lastSig) {{
                lastSig = sig;
                if (!tvCandles) needFit = true;
                tvCandles = true;
                liveBars = sorted.map(r => ({{
                    openTime: r.t * 1000,
                    t: new Date(r.t * 1000).toLocaleTimeString('en-GB', {{ timeZone: 'Asia/Kuala_Lumpur', hour: '2-digit', minute: '2-digit' }}),
                    o: r.o, h: r.h, l: r.l, c: r.c
                }}));
                runPineMathOnBars(liveBars);
                if (!mt5LiveTickActive) {{
                    document.getElementById('mt5Bid').textContent = liveBars.at(-1).c.toFixed(2);
                    document.getElementById('mt5Ask').textContent = (liveBars.at(-1).c + 0.30).toFixed(2);
                }}
            }}
        }}
    }} catch (e) {{}}
    loading = false;
}}
setInterval(pollTvCandles, 5000);

// Countdown to the close of the forming candle, shown under the last price
setInterval(() => {{
    const el = document.getElementById('barCountdown');
    const last = liveBars.at(-1);
    const span = TF_ROW_MAP[currentTf] * 60000;
    const y = last ? candles.priceToCoordinate(last.c) : null;
    if (y === null) {{ el.style.display = 'none'; return; }}
    let text = last.c.toFixed(2);
    // no countdown when the feed is stale or the market is closed
    if (Date.now() - last.openTime <= span * 3) {{
        const sec = Math.ceil((span - ((Date.now() - last.openTime) % span)) / 1000);
        const h = Math.floor(sec / 3600);
        text += '\\n' + (h ? h + ':' : '') + String(Math.floor(sec % 3600 / 60)).padStart(2, '0') + ':' + String(sec % 60).padStart(2, '0');
    }}
    el.textContent = text;
    el.style.background = last.c >= last.o ? '#26a69a' : '#ef5350';
    el.style.width = priceChart.priceScale('right').width() + 'px';
    el.style.top = (y - 11) + 'px';
    el.style.display = 'block';
}}, 250);

function connectLiveGoldStream(tf) {{
    currentTf = tf;
    tvCandles = false;
    liveBars = [];
    rows = [];
    candleStore = new Map();
    olderLoaded = false;
    loading = false;
    lastSig = '';
    [candles, chopLine, diPLine, diMLine, adxLine].forEach(x => x.setData([]));
    const badge = document.getElementById('wsStatusBadge');
    badge.textContent = '● WAITING FOR PEPPERSTONE ' + tf.toUpperCase();
    pollTvCandles();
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
    needFit = true;
    liveBars = [];
    connectLiveGoldStream(streamTf);
    pollTradingViewWebhook();
}}
connectLiveGoldStream('1m');

const mt5Ctx = document.getElementById('mt5ExecChart').getContext('2d');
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

let selTier = null;
function pickTier(t) {{
    selTier = t;
    recalculateAll();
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
    // Rule-locked tiers: 1% needs normal risk mode and two wins in a row
    const tierCap = (state.riskModePct >= 0.5 && state.winStreak >= 2) ? 1.0 : state.riskModePct;
    if (selTier > tierCap) selTier = null;
    const tier = selTier || state.riskModePct;
    [0.25, 0.5, 1].forEach(t => {{
        const btn = document.getElementById('tier' + t * 100);
        btn.disabled = realizedProfitLocked || t > tierCap;
        btn.style.opacity = btn.disabled ? 0.25 : 1;
        btn.style.background = !btn.disabled && t === tier ? '#0e7490' : 'transparent';
    }});
    const activeRiskDollar = realizedProfitLocked
        ? (state.bulletsLeft === 1 ? b3Cash : b1Cash)
        : bracketCap50 * (tier / 0.5);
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
    document.getElementById('mt5OrderFeedback').textContent = 'SL: ' + state.stopPts + '.0 pts • TP: ' + (state.stopPts * 2) + '.0 pts • Risk: ' + fmt(activeRiskDollar);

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
    mt5ExecChart.data.labels = ['Base', ...chrono.map(r => '#' + r.id)];
    mt5ExecChart.data.datasets.at(0).data = [state.baseline, ...chrono.map(r => Number(r.bal))];
    mt5ExecChart.update('none');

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
    if (state.halted && side !== 'CLOSE') return;
    const lots = side === 'CLOSE' ? 0 : parseFloat(document.getElementById('mt5AutoLots').textContent);
    if (lots <= 0 && side !== 'CLOSE') return;
    const fb = document.getElementById('mt5OrderFeedback');
    fb.textContent = 'Sending ' + side + ' ' + lots.toFixed(2) + ' lots to Elev8...';
    fb.className = 'text-[8.5px] text-amber-300 truncate';
    try {{
        const res = await fetch(SB_URL + '/rest/v1/rpc/queue_order', {{
            method: 'POST',
            headers: {{
                'apikey': SB_ANON,
                'Authorization': 'Bearer ' + SB_ANON,
                'Content-Type': 'application/json'
            }},
            body: JSON.stringify({{ p_pin: document.getElementById('qPin').value, p_side: side, p_lots: lots, p_stop: state.stopPts }})
        }});
        if (res.ok) {{
            fb.textContent = 'QUEUED: ' + side + ' ' + lots.toFixed(2) + ' lots (SL ' + state.stopPts + 'pt)';
            fb.className = 'text-[8.5px] text-emerald-400 truncate';
        }} else {{
            fb.textContent = (await res.json()).message || 'Queue error';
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
