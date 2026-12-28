import json
import math
import numpy as np
import requests
import streamlit as st
import streamlit.components.v1 as components
import yfinance as yf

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


def _get_secret(key: str, default: str = "") -> str:
  try:
    return str(st.secrets.get(key, default) or default)
  except Exception:
    return default


# =========================================================
# 1. REAL XAUUSD OHLC + EXACT PINE SCRIPT INDICATOR ENGINE
# =========================================================
@st.cache_data(ttl=30)
def compute_live_indicators(interval="1h", period="1mo"):
  try:
    df = yf.download("GC=F", interval=interval, period=period, progress=False)
    if df is None or len(df) < 60:
      return None
    if hasattr(df.columns, "levels"):
      df.columns = [c[0] for c in df.columns]

    high = df["High"].astype(float).values
    low = df["Low"].astype(float).values
    close = df["Close"].astype(float).values
    times = [t.strftime("%H:%M") for t in df.index]
    n = len(close)

    tr = np.zeros(n)
    tr[0] = high[0] - low[0]
    for i in range(1, n):
      tr[i] = max(
          high[i] - low[i], abs(high[i] - close[i - 1]), abs(low[i] - close[i - 1])
      )

    def rma(arr, length):
      out = np.zeros_like(arr, dtype=float)
      out[0] = arr[0]
      alpha = 1.0 / length
      for i in range(1, len(arr)):
        out[i] = alpha * arr[i] + (1.0 - alpha) * out[i - 1]
      return out

    def sma(arr, length):
      out = np.zeros_like(arr, dtype=float)
      for i in range(len(arr)):
        start = max(0, i - length + 1)
        out[i] = np.mean(arr[start : i + 1])
      return out

    plus_dm = np.zeros(n)
    minus_dm = np.zeros(n)
    for i in range(1, n):
      up = high[i] - high[i - 1]
      dn = low[i - 1] - low[i]
      plus_dm[i] = up if (up > dn and up > 0) else 0.0
      minus_dm[i] = dn if (dn > up and dn > 0) else 0.0

    trur = rma(tr, 14)
    di_plus = sma(100.0 * rma(plus_dm, 14) / np.where(trur == 0, 1, trur), 5)
    di_minus = sma(100.0 * rma(minus_dm, 14) / np.where(trur == 0, 1, trur), 5)
    denom_dx = di_plus + di_minus
    dx = 100.0 * np.abs(di_plus - di_minus) / np.where(denom_dx == 0, 1, denom_dx)
    adx = rma(dx, 14)
    adx_slope = adx[-1] - adx[-2]

    raw_atr = rma(tr, 14)
    atr_avg = sma(raw_atr, 50)
    ratio_mult = raw_atr[-1] / atr_avg[-1] if atr_avg[-1] != 0 else 1.0
    mult_atr = ratio_mult * raw_atr[-1]

    log_ret1 = np.diff(np.log(np.where(close <= 0, 1, close)))
    var1 = np.var(log_ret1[-50:], ddof=1)
    rq = np.log(close[5:] / close[:-5])
    varq = np.var(rq[-50:], ddof=1)
    vr = float(varq / (var1 * 5)) if var1 > 0 else 1.0

    price_chg = abs(close[-1] - close[-11])
    vol_sum = np.sum(np.abs(np.diff(close[-11:])))
    er = float(price_chg / vol_sum) if vol_sum > 0 else 0.0

    diff_s = close[2:] - close[:-2]
    diff_l = close[10:] - close[:-10]
    std_s = np.std(diff_s[-50:], ddof=1)
    std_l = np.std(diff_l[-50:], ddof=1)
    hurst_raw = (
        math.log(std_l / std_s) / math.log(10.0 / 2.0)
        if (std_s > 0 and std_l > 0)
        else 0.5
    )
    hurst = max(0.0, min(1.0, hurst_raw))

    def calc_chop_series(length):
      ci_arr = np.full(n, 50.0)
      for i in range(length, n):
        hi = np.max(high[i - length + 1 : i + 1])
        lo = np.min(low[i - length + 1 : i + 1])
        rng = hi - lo
        tr_sum = np.sum(tr[i - length + 1 : i + 1])
        if rng > 0 and tr_sum > 0:
          ci_arr[i] = 100.0 * math.log10(tr_sum / rng) / math.log10(length)
      return ci_arr

    chop12 = calc_chop_series(12)
    chop14 = calc_chop_series(14)

    def rescale(arr, fmin, fmax, tmin, tmax):
      return [
          round(tmin + ((v - fmin) / (fmax - fmin)) * (tmax - tmin), 2)
          for v in arr
      ]

    tail = 24
    return {
        "labels": times[-tail:],
        "price": round(float(close[-1]), 2),
        "chop12_series": [round(float(x), 2) for x in chop12[-tail:]],
        "chop12_now": round(float(chop12[-1]), 2),
        "chop14_now": round(float(chop14[-1]), 2),
        "di_plus_lane": rescale(di_plus[-tail:], 0, 100, 80, 100),
        "di_minus_lane": rescale(di_minus[-tail:], 0, 100, 80, 100),
        "adx_lane": rescale(adx[-tail:], 0, 100, 80, 100),
        "adx": round(float(adx[-1]), 2),
        "adx_slope": round(float(adx_slope), 3),
        "di_plus": round(float(di_plus[-1]), 1),
        "di_minus": round(float(di_minus[-1]), 1),
        "atr14": round(float(raw_atr[-1]), 2),
        "atr_ratio": round(float(ratio_mult), 2),
        "mult_atr": round(float(mult_atr), 2),
        "vr": round(float(vr), 2),
        "er": round(float(er), 2),
        "hurst": round(float(hurst), 2),
    }
  except Exception:
    return None


ind_data = compute_live_indicators("1h", "1mo")
ind_json = json.dumps(ind_data) if ind_data else "null"

# =========================================================
# 2. FETCH LIVE MT5 STATE FROM SUPABASE
# =========================================================
SUPABASE_URL = _get_secret("SUPABASE_URL").rstrip("/")
SUPABASE_KEY = _get_secret("SUPABASE_KEY")

live_state_json = "null"
is_live_connected = "false"

if SUPABASE_URL and SUPABASE_KEY:
  headers = {
      "apikey": SUPABASE_KEY,
      "Authorization": f"Bearer {SUPABASE_KEY}",
  }
  try:
    s_res = requests.get(
        f"{SUPABASE_URL}/rest/v1/mt5_state?id=eq.1", headers=headers, timeout=4
    )
    d_res = requests.get(
        f"{SUPABASE_URL}/rest/v1/mt5_deals?order=ticket.desc&limit=10",
        headers=headers,
        timeout=4,
    )
    if s_res.status_code == 200 and len(s_res.json()) > 0:
      s_row = s_res.json()[0]
      d_rows = d_res.json() if d_res.status_code == 200 else []
      mapped_ledger = [
          {
              "id": r["ticket"],
              "date": r["deal_time"],
              "gross": float(r["gross_pnl"]),
              "fees": float(r["fees"]),
              "net": float(r["net_pnl"]),
              "bal": float(r["balance_after"]),
              "daily": float(r["daily_pnl_after"]),
              "riskDollar": float(r["risk_dollar"]),
              "riskPct": float(r["risk_pct"]),
              "alert": r["system_alert"],
          }
          for r in d_rows
      ]
      live_state_json = json.dumps({
          "baseline": float(s_row["baseline"]),
          "milestoneBase": float(s_row["milestone_base"]),
          "balance": float(s_row["balance"]),
          "peakEquity": float(s_row["peak_equity"]),
          "dailyPnl": float(s_row["daily_pnl"]),
          "riskModePct": float(s_row["risk_mode_pct"]),
          "winStreak": int(s_row["win_streak"]),
          "lossStreak": int(s_row["loss_streak"]),
          "dailyTrades": int(s_row["daily_trades"]),
          "bulletsLeft": int(s_row["bullets_left"]),
          "profitLocked": bool(s_row["profit_locked"]),
          "halted": bool(s_row["halted"]),
          "jamReason": s_row["jam_reason"] or "",
          "stopPts": 3,
          "ledger": mapped_ledger,
      })
      is_live_connected = "true"
  except Exception:
    pass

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
        height: 6px;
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
    .drag-divider:hover { background: rgba(0, 240, 255, 0.25); }
    .drag-divider::after {
        content: '';
        width: 36px;
        height: 2px;
        border-radius: 2px;
        background: rgba(0, 240, 255, 0.5);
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
                        <span id="globalModeBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">💡 PROFIT LOCK: TARGET HIT</span>
                        <span id="supabaseLinkBadge" class="text-[9px] font-mono-tech px-2 py-0.5 rounded bg-cyan-500/15 border border-cyan-400/40 text-cyan-300">● SUPABASE SYNC</span>
                    </div>
                    <p class="text-[10px] text-slate-400 font-mono-tech">PANEL 1: LIVE XAUUSD OHLC PINE ENGINE • PANELS 2–6: MT5 LIVE FORMULAS • UTC <span id="utcClock" class="text-cyan-300">--:--:--</span></p>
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

    <!-- ROW 1: PANEL 1 (RESIZABLE) + PANEL 2 -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
        <section class="glass-panel md:col-span-7 p-3.5 flex flex-col gap-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                    <span class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">PANEL 1 // INDICATOR ANALYSIS CHART</span>
                    <span class="text-[9.5px] font-mono-tech text-emerald-400 ml-2">● LIVE XAUUSD PINE FEED</span>
                </div>
                <div class="flex items-center gap-1 font-mono-tech text-[9px]">
                    <button onclick="setPanePreset('candles')" class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 hover:border-cyan-400 text-slate-300">MAX CANDLES</button>
                    <button onclick="setPanePreset('balanced')" class="px-2 py-0.5 rounded bg-slate-900 border border-cyan-400/50 text-cyan-300">BALANCED</button>
                    <button onclick="setPanePreset('indicators')" class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 hover:border-purple-400 text-slate-300">EXPAND INDS</button>
                </div>
            </div>

            <div class="flex flex-col rounded-lg border border-slate-800 overflow-hidden bg-[#0d1117]">
                <div id="tvPaneBox" style="height: 280px;" class="w-full">
                    <div id="tv_clean_chart" style="width:100%; height:100%;"></div>
                </div>
                <div onmousedown="startDrag(event, 'tvPaneBox', 'chopPaneBox')" ontouchstart="startDrag(event, 'tvPaneBox', 'chopPaneBox')" class="drag-divider"></div>
                <div id="chopPaneBox" style="height: 82px;" class="w-full bg-black p-1">
                    <div class="flex justify-between text-[8px] font-mono-tech text-slate-400 px-1">
                        <span>CHOP (12, 0) <strong id="p1ChopVal" class="text-white">48.27</strong></span><span>61.8 • 50.0 • 38.2</span>
                    </div>
                    <div class="h-14"><canvas id="chop12Canvas"></canvas></div>
                </div>
                <div onmousedown="startDrag(event, 'chopPaneBox', 'mtsPaneBox')" ontouchstart="startDrag(event, 'chopPaneBox', 'mtsPaneBox')" class="drag-divider"></div>
                <div id="mtsPaneBox" style="height: 86px;" class="w-full bg-black p-1">
                    <div class="flex justify-between text-[8px] font-mono-tech text-slate-400 px-1">
                        <span id="mtsStatusLine">MTS-ALL 30.69 35.8 25.6 7.26 0.72 48.27</span><span>DI+ • DI- • ADX</span>
                    </div>
                    <div class="h-14"><canvas id="mtsAllCanvas"></canvas></div>
                </div>
            </div>

            <div class="grid grid-cols-2 sm:grid-cols-5 gap-1.5 font-mono-tech text-[9px] bg-slate-950/75 border border-slate-800 rounded p-2">
                <div id="regCross">Bullish Cross: <strong class="text-emerald-400">DI+ ↑</strong></div>
                <div id="regAdx">ADX 14: <strong class="text-cyan-300">30.69 | Strong</strong></div>
                <div id="regAtr">ATR 14: <strong class="text-white">7.26 (1.0x)</strong></div>
                <div id="regVrHurst">VR / H: <strong class="text-rose-400">0.72</strong> • <strong class="text-purple-300">0.51</strong></div>
                <div id="regChop">CHOP: <strong class="text-amber-300">Transition (48.27)</strong></div>
            </div>
        </section>

        <section class="glass-panel md:col-span-5 p-3.5 flex flex-col justify-between gap-2">
            <div>
                <div class="flex items-center justify-between mb-2">
                    <span class="font-orbitron text-xs font-bold tracking-wider text-purple-300">PANEL 2 // ACCOUNT MATH</span>
                    <span id="p2PassBadge" class="font-mono-tech text-[10px] px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 font-bold">PASS</span>
                </div>
                <table class="w-full text-left font-mono-tech text-[10.5px] border-collapse">
                    <thead>
                        <tr class="border-b border-slate-800 text-slate-500 text-[9px]">
                            <th class="py-1.5">VARIABLE</th>
                            <th class="py-1.5 text-right">VALUE</th>
                            <th class="py-1.5 text-right">RULE</th>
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
                <div><span class="text-slate-500 text-[9px] block">EQUITY TIER</span><strong id="p2TierRange" class="text-cyan-300">$100k – $105k</strong></div>
                <div><span class="text-slate-500 text-[9px] block">NEXT TIER UP</span><strong id="p2NextTier" class="text-purple-300">$105,000 ($525)</strong></div>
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
if (typeof TradingView !== 'undefined' && TradingView.widget) {
    new TradingView.widget({
        autosize: true,
        symbol: 'PEPPERSTONE:XAUUSD',
        interval: '60',
        timezone: 'Asia/Kuala_Lumpur',
        theme: 'dark',
        style: '1',
        locale: 'en',
        backgroundColor: '#0d1117',
        gridColor: 'rgba(255, 255, 255, 0.04)',
        hide_top_toolbar: false,
        hide_side_toolbar: false,
        hide_legend: false,
        allow_symbol_change: true,
        save_image: true,
        withdateranges: true,
        container_id: 'tv_clean_chart'
    });
}

function setPanePreset(mode) {
    const tv = document.getElementById('tvPaneBox');
    const chop = document.getElementById('chopPaneBox');
    const mts = document.getElementById('mtsPaneBox');
    if (mode === 'candles') {
        tv.style.height = '520px'; chop.style.height = '44px'; mts.style.height = '44px';
    } else if (mode === 'indicators') {
        tv.style.height = '290px'; chop.style.height = '145px'; mts.style.height = '155px';
    } else {
        tv.style.height = '280px'; chop.style.height = '82px'; mts.style.height = '86px';
    }
}

function startDrag(e, topId, botId) {
    e.preventDefault();
    const topEl = document.getElementById(topId);
    const botEl = document.getElementById(botId);
    const startY = e.touches ? e.touches[0].clientY : e.clientY;
    const startTopH = topEl.offsetHeight;
    const startBotH = botEl.offsetHeight;
    function onMove(ev) {
        const curY = ev.touches ? ev.touches[0].clientY : ev.clientY;
        const dy = curY - startY;
        const newTop = Math.max(40, startTopH + dy);
        const newBot = Math.max(40, startBotH - dy);
        if (startTopH + startBotH >= 80) {
            topEl.style.height = newTop + 'px';
            botEl.style.height = newBot + 'px';
        }
    }
    function onEnd() {
        window.removeEventListener('mousemove', onMove);
        window.removeEventListener('mouseup', onEnd);
        window.removeEventListener('touchmove', onMove);
        window.removeEventListener('touchend', onEnd);
    }
    window.addEventListener('mousemove', onMove);
    window.addEventListener('mouseup', onEnd);
    window.addEventListener('touchmove', onMove, { passive: false });
    window.addEventListener('touchend', onEnd);
}

function updateUtcClock() {
    const el = document.getElementById('utcClock');
    if (el) el.textContent = new Date().toISOString().substring(11, 19);
}
updateUtcClock();
setInterval(updateUtcClock, 1000);

const liveInd = IND_JSON;
const labelsArr = liveInd ? liveInd.labels : ['13:30','14:00','14:30','15:00','15:30','16:00','16:30','17:00'];
const chopArr   = liveInd ? liveInd.chop12_series : [52, 49, 46, 51, 55, 53, 49, 48.27];
const diPlusArr = liveInd ? liveInd.di_plus_lane  : [84, 85, 86, 85, 84, 85, 86, 87.1];
const diMinusArr= liveInd ? liveInd.di_minus_lane : [85, 84, 83, 84, 85, 84, 83, 85.1];
const adxArr    = liveInd ? liveInd.adx_lane      : [84, 85, 86, 86, 85, 86, 86, 86.1];

if (liveInd) {
    document.getElementById('p1ChopVal').textContent = liveInd.chop12_now.toFixed(2);
    document.getElementById('mtsStatusLine').textContent =
        `MTS-ALL ${liveInd.adx} ${liveInd.di_plus} ${liveInd.di_minus} ${liveInd.atr14} ${liveInd.vr} ${liveInd.chop14_now}`;
    const isBull = liveInd.di_plus >= liveInd.di_minus;
    document.getElementById('regCross').innerHTML = isBull
        ? 'Bullish Cross: <strong class="text-emerald-400">DI+ ↑</strong>'
        : 'Bearish Cross: <strong class="text-rose-400">DI- ↑</strong>';
    const adxStr = liveInd.adx > 25 ? 'Strong' : 'Weak';
    document.getElementById('regAdx').innerHTML = `ADX 14: <strong class="text-cyan-300">${liveInd.adx} | ${adxStr}</strong>`;
    document.getElementById('regAtr').innerHTML = `ATR 14: <strong class="text-white">${liveInd.atr14} (${liveInd.atr_ratio}x)</strong>`;
    document.getElementById('regVrHurst').innerHTML = `VR / H: <strong class="text-rose-400">${liveInd.vr}</strong> • <strong class="text-purple-300">${liveInd.hurst}</strong>`;
    const chopState = liveInd.chop12_now >= 61.8 ? 'Choppy' : (liveInd.chop12_now <= 38.2 ? 'Trending' : 'Transition');
    const chopColor = liveInd.chop12_now >= 61.8 ? 'text-rose-400' : (liveInd.chop12_now <= 38.2 ? 'text-emerald-400' : 'text-amber-300');
    document.getElementById('regChop').innerHTML = `CHOP: <strong class="${chopColor}">${chopState} (${liveInd.chop12_now})</strong>`;
}

const chopChart = new Chart(document.getElementById('chop12Canvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: labelsArr,
        datasets: [
            { data: chopArr, borderColor: '#d1d4dc', borderWidth: 1.5, tension: 0.25, pointRadius: 0 },
            { data: Array(labelsArr.length).fill(61.8), borderColor: '#787b86', borderWidth: 1, borderDash: [3,3], pointRadius: 0 },
            { data: Array(labelsArr.length).fill(38.2), borderColor: '#787b86', borderWidth: 1, borderDash: [3,3], fill: '-1', backgroundColor: 'rgba(33, 150, 243, 0.14)', pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } },
        scales: {
            x: { display: false },
            y: { position: 'right', min: 20, max: 75, grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, stepSize: 20 } }
        }
    }
});

const mtsChart = new Chart(document.getElementById('mtsAllCanvas').getContext('2d'), {
    type: 'line',
    data: {
        labels: labelsArr,
        datasets: [
            { data: diPlusArr, borderColor: '#2962ff', borderWidth: 1.5, tension: 0.35, pointRadius: 0 },
            { data: diMinusArr, borderColor: '#ff9800', borderWidth: 1.5, tension: 0.35, pointRadius: 0 },
            { data: adxArr, borderColor: '#f23645', borderWidth: 1.7, tension: 0.35, pointRadius: 0 }
        ]
    },
    options: {
        responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, maxRotation: 0, autoSkip: true, maxTicksLimit: 8 } },
            y: { position: 'right', min: 80, max: 96, grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#787b86', font: { family: 'JetBrains Mono', size: 7.5 }, stepSize: 4 } }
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
        responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } },
            y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 8 } } }
        }
    }
});

const COMM_PER_LOT = 8.88;
const PIP_VALUE = 100.0;
const injectedLiveState = LIVE_STATE_JSON;
const isSupabaseLive = IS_LIVE_CONNECTED;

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

let state = injectedLiveState ? injectedLiveState : INITIAL_STATE();

if (!isSupabaseLive) {
    const badge = document.getElementById('supabaseLinkBadge');
    badge.textContent = '○ SIMULATOR MODE (AWAITING MT5 EA)';
    badge.className = 'text-[9px] font-mono-tech px-2 py-0.5 rounded bg-amber-500/15 border border-amber-400/40 text-amber-300';
}

setInterval(() => {
    if (state.halted) return;
    const lastChop = chopChart.data.datasets[0].data;
    const nextVal = +Math.max(22, Math.min(72, lastChop[lastChop.length - 1] + (Math.random() - 0.5) * 0.65)).toFixed(2);
    lastChop[lastChop.length - 1] = nextVal;
    chopChart.update('none');
    document.getElementById('p1ChopVal').textContent = nextVal.toFixed(2);

    const d0 = mtsChart.data.datasets[0].data;
    const d1 = mtsChart.data.datasets[1].data;
    const d2 = mtsChart.data.datasets[2].data;
    d0[d0.length - 1] = +(d0[d0.length - 1] + (Math.random() - 0.5) * 0.25).toFixed(2);
    d1[d1.length - 1] = +(d1[d1.length - 1] + (Math.random() - 0.5) * 0.25).toFixed(2);
    d2[d2.length - 1] = +(d2[d2.length - 1] + (Math.random() - 0.5) * 0.20).toFixed(2);
    mtsChart.update('none');

    const baseP = liveInd ? liveInd.price : 3591.34;
    const delta = (Math.random() - 0.5) * 0.35;
    const bid = +(baseP + delta).toFixed(2);
    document.getElementById('mt5Bid').textContent = bid.toFixed(2);
    document.getElementById('mt5Ask').textContent = (bid + 0.30).toFixed(2);
}, 1500);

function fmt(n) {
    const sign = n < 0 ? '-' : '';
    return sign + '$' + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function calcLots(riskDollar, distPts) {
    if (riskDollar <= 0) return 0;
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
    document.getElementById('p2TierRange').textContent = `$${Math.floor(activeTierBase / 1000)}k – $${Math.floor((activeTierBase + tierStep) / 1000)}k`;
    document.getElementById('p2NextTier').textContent = `$${(activeTierBase + tierStep).toLocaleString()} ($${((activeTierBase + tierStep) * 0.005).toFixed(0)})`;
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

    if (state.ledger.length === 0) {
        document.getElementById('pnlLedgerBody').innerHTML = '<tr><td colspan="10" class="py-6 text-center text-slate-500">Waiting for first closed deal from MT5...</td></tr>';
    } else {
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
                    <td class="py-1 pr-2">${fmt(row.peak || row.bal)}</td>
                    <td class="py-1 pr-2">${fmt(row.daily)}</td>
                    <td class="py-1 pr-2">${fmt(row.riskDollar)}</td>
                    <td class="py-1 text-slate-300">${row.alert}</td>
                </tr>
            `;
        }).join('');
    }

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
        btnBuy.disabled = true; btnSell.disabled = true; btnSim.disabled = true;
        btnSim.classList.add('opacity-40', 'pointer-events-none');
    } else {
        jamOverlay.classList.add('hidden');
        defJamOverlay.classList.add('hidden');
        btnBuy.disabled = false; btnSell.disabled = false; btnSim.disabled = false;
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
    const bracketCap50 = Math.max(500, activeTierBase * 0.005);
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
        state.winStreak += 1; state.lossStreak = 0;
        if (state.riskModePct === 0.25 && state.winStreak >= 2) {
            state.riskModePct = 0.50;
            alertText = 'RULE 1.3: 2 Wins -> Restored 0.50% Risk';
        }
    } else if (net < 0) {
        state.lossStreak += 1; state.winStreak = 0;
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

    const nextId = state.ledger.length > 0 ? state.ledger[0].id + 1 : 1;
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

if (isSupabaseLive) {
    setInterval(() => {
        window.parent.location.reload();
    }, 30000);
}
</script>
</body>
</html>
"""

final_html = (
    dashboard_html.replace("LIVE_STATE_JSON", live_state_json)
    .replace("IS_LIVE_CONNECTED", is_live_connected)
    .replace("IND_JSON", ind_json)
)
components.html(final_html, height=1440, scrolling=True)
