<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Bangkok Noi Substation 3D Digital Twin (EGAT)</title>
  <style>
    :root {
      --bg-dark: #070d19;
      --panel-bg: rgba(11, 19, 34, 0.90);
      --panel-border: rgba(56, 189, 248, 0.25);
      --cyan: #38bdf8;
      --emerald: #10b981;
      --amber: #f59e0b;
      --red: #ef4444;
      --text-main: #f1f5f9;
      --text-muted: #94a3b8;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body, html {
      width: 100%;
      height: 100%;
      overflow: hidden;
      background: var(--bg-dark);
      color: var(--text-main);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Thai", sans-serif;
      user-select: none;
    }

    #viewport {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      display: block;
      cursor: grab;
      touch-action: none;
    }

    #viewport:active { cursor: grabbing; }

    /* Top SCADA HUD */
    .hud-top {
      position: fixed;
      top: 10px;
      left: 10px;
      right: 10px;
      z-index: 20;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      background: var(--panel-bg);
      border: 1px solid var(--panel-border);
      border-radius: 12px;
      padding: 8px 14px;
      backdrop-filter: blur(12px);
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.55);
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      background: linear-gradient(135deg, #0284c7, #10b981);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      font-size: 16px;
      color: #fff;
      box-shadow: 0 0 14px rgba(56, 189, 248, 0.45);
    }

    .brand h1 { font-size: 13.5px; font-weight: 700; letter-spacing: 0.2px; }
    .brand p { font-size: 11px; color: var(--text-muted); }

    .kpi-strip {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .kpi-card {
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid rgba(148, 163, 184, 0.16);
      border-radius: 8px;
      padding: 4px 10px;
      min-width: 82px;
    }

    .kpi-label { font-size: 9.5px; color: var(--text-muted); text-transform: uppercase; }
    .kpi-val { font-size: 12.5px; font-weight: 700; font-family: monospace; color: var(--cyan); }
    .kpi-val.green { color: var(--emerald); }
    .kpi-val.amber { color: var(--amber); }

    /* Left Panel: Substation Equipment Builder */
    .panel-left {
      position: fixed;
      top: 66px;
      left: 10px;
      bottom: 54px;
      width: 266px;
      z-index: 18;
      background: var(--panel-bg);
      border: 1px solid var(--panel-border);
      border-radius: 12px;
      padding: 10px;
      backdrop-filter: blur(12px);
      display: flex;
      flex-direction: column;
      gap: 7px;
      overflow-y: auto;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.5);
    }

    .panel-left::-webkit-scrollbar, .panel-right::-webkit-scrollbar { width: 4px; }
    .panel-left::-webkit-scrollbar-thumb, .panel-right::-webkit-scrollbar-thumb {
      background: rgba(148, 163, 184, 0.3);
      border-radius: 4px;
    }

    .section-title {
      font-size: 10.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: var(--cyan);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .badge-pill {
      background: rgba(56, 189, 248, 0.16);
      color: #bae6fd;
      border: 1px solid rgba(56, 189, 248, 0.35);
      border-radius: 99px;
      padding: 1px 7px;
      font-size: 10px;
      font-family: monospace;
    }

    .equip-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 5px;
    }

    .equip-btn {
      background: rgba(30, 41, 59, 0.72);
      border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 8px;
      padding: 6px 7px;
      color: var(--text-main);
      text-align: left;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .equip-btn:hover {
      border-color: var(--cyan);
      background: rgba(14, 116, 144, 0.35);
    }

    .equip-btn.active {
      border-color: #38bdf8;
      background: rgba(2, 132, 199, 0.45);
      box-shadow: 0 0 12px rgba(56, 189, 248, 0.35);
    }

    .equip-code { font-size: 11px; font-weight: 800; color: #38bdf8; display: block; }
    .equip-name { font-size: 9.5px; color: var(--text-muted); display: block; margin-top: 1px; }

    .control-box {
      background: rgba(15, 23, 42, 0.72);
      border: 1px solid rgba(148, 163, 184, 0.16);
      border-radius: 8px;
      padding: 7px 8px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .row-between {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-size: 11px;
    }

    select, input[type="text"], input[type="number"] {
      background: #0f172a;
      color: #f8fafc;
      border: 1px solid rgba(148, 163, 184, 0.35);
      border-radius: 6px;
      padding: 4px 7px;
      font-size: 11px;
      outline: none;
    }

    select:focus, input:focus { border-color: var(--cyan); }

    .action-btn {
      width: 100%;
      padding: 6px 8px;
      border-radius: 8px;
      border: 1px solid rgba(56, 189, 248, 0.38);
      background: rgba(2, 132, 199, 0.24);
      color: #e0f2fe;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
      text-align: center;
    }

    .action-btn:hover:not(:disabled) { background: rgba(2, 132, 199, 0.45); }
    .action-btn:disabled { cursor: not-allowed; }
    .action-btn.primary { background: linear-gradient(135deg, #0284c7, #0d9488); color: #fff; border: none; }
    .action-btn.warn { background: rgba(245, 158, 11, 0.22); border-color: rgba(245, 158, 11, 0.5); color: #fde68a; }
    .action-btn.warn.active { background: #d97706; color: #fff; box-shadow: 0 0 12px rgba(245, 158, 11, 0.45); }
    .action-btn.danger { background: rgba(239, 68, 68, 0.18); border-color: rgba(239, 68, 68, 0.45); color: #fecaca; }
    .action-btn.danger.active { background: #dc2626; color: #fff; box-shadow: 0 0 12px rgba(239, 68, 68, 0.45); }

    /* Right Panel: Inspector & Layers */
    .panel-right {
      position: fixed;
      top: 66px;
      right: 10px;
      bottom: 54px;
      width: 266px;
      z-index: 18;
      background: var(--panel-bg);
      border: 1px solid var(--panel-border);
      border-radius: 12px;
      padding: 10px;
      backdrop-filter: blur(12px);
      display: flex;
      flex-direction: column;
      gap: 7px;
      overflow-y: auto;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.5);
    }

    .compass-wrap {
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: rgba(15, 23, 42, 0.8);
      border: 1px solid rgba(56, 189, 248, 0.25);
      border-radius: 8px;
      padding: 6px 9px;
    }

    .compass-dial {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      border: 2px solid rgba(56, 189, 248, 0.45);
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      background: radial-gradient(circle, #0f172a 40%, #1e293b 100%);
    }

    .compass-needle {
      width: 4px;
      height: 22px;
      background: linear-gradient(to bottom, #ef4444 50%, #cbd5e1 50%);
      border-radius: 2px;
      transform-origin: center center;
    }

    .switch-bar {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }

    .sw-btn {
      padding: 6px;
      border-radius: 7px;
      border: 1px solid rgba(148, 163, 184, 0.3);
      background: rgba(30, 41, 59, 0.8);
      color: #cbd5e1;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    .sw-btn.closed.active { background: #dc2626; border-color: #f87171; color: #fff; }
    .sw-btn.open.active { background: #059669; border-color: #34d399; color: #fff; }

    .layer-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11px;
      padding: 3px 0;
      cursor: pointer;
    }

    /* Bottom Camera Dock */
    .dock-bottom {
      position: fixed;
      bottom: 10px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 20;
      display: flex;
      align-items: center;
      gap: 6px;
      background: var(--panel-bg);
      border: 1px solid var(--panel-border);
      border-radius: 99px;
      padding: 5px 10px;
      backdrop-filter: blur(12px);
      box-shadow: 0 8px 25px rgba(0, 0, 0, 0.55);
      max-width: 96vw;
      overflow-x: auto;
    }

    .cam-btn {
      background: rgba(30, 41, 59, 0.78);
      border: 1px solid rgba(148, 163, 184, 0.24);
      color: #e2e8f0;
      border-radius: 99px;
      padding: 5px 11px;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s;
    }

    .cam-btn:hover, .cam-btn.active {
      background: #0284c7;
      border-color: #38bdf8;
      color: #fff;
    }

    /* Floating Banner & Toast */
    .place-banner {
      position: fixed;
      top: 66px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 25;
      background: rgba(2, 132, 199, 0.94);
      color: #fff;
      padding: 7px 14px;
      border-radius: 99px;
      font-size: 11.5px;
      font-weight: 600;
      display: none;
      align-items: center;
      gap: 10px;
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.5);
    }

    .toast {
      position: fixed;
      bottom: 56px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 30;
      background: rgba(15, 23, 42, 0.95);
      border: 1px solid var(--cyan);
      color: #f8fafc;
      padding: 6px 14px;
      border-radius: 99px;
      font-size: 11.5px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.25s;
    }

    .toast.show { opacity: 1; }
    .hidden { display: none !important; }

    /* Panel Collapse Transitions & Floating Restore Pills */
    .panel-left, .panel-right {
      transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.2s ease;
    }

    .panel-left.collapsed {
      transform: translateX(calc(-100% - 20px));
      opacity: 0;
      pointer-events: none;
    }

    .panel-right.collapsed {
      transform: translateX(calc(100% + 20px));
      opacity: 0;
      pointer-events: none;
    }

    .panel-toggle-btn {
      background: rgba(30, 41, 59, 0.85);
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: #bae6fd;
      border-radius: 6px;
      padding: 2px 7px;
      font-size: 10px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s;
    }

    .panel-toggle-btn:hover {
      background: #0284c7;
      color: #fff;
    }

    .floating-expand-btn {
      position: fixed;
      top: 66px;
      z-index: 19;
      background: var(--panel-bg);
      border: 1px solid var(--panel-border);
      color: #e0f2fe;
      border-radius: 99px;
      padding: 6px 12px;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
      backdrop-filter: blur(12px);
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.5);
      display: none;
      align-items: center;
      gap: 5px;
      transition: all 0.15s;
    }

    .floating-expand-btn:hover {
      background: #0284c7;
      border-color: #38bdf8;
    }

    .floating-expand-btn.show {
      display: flex;
    }

    #btnExpandLeft { left: 10px; }
    #btnExpandRight { right: 10px; }

    @media (max-width: 860px) {
      .panel-left, .panel-right {
        width: 215px;
        font-size: 10px;
      }
      .kpi-strip { display: none; }
    }
  </style>
</head>
<body>

  <canvas id="viewport"></canvas>

  <!-- Floating Buttons to Expand Collapsed Panels -->
  <button id="btnExpandLeft" class="floating-expand-btn" title="ขยายแถบเครื่องมือด้านซ้าย">☰ เครื่องมือ (Builder)</button>
  <button id="btnExpandRight" class="floating-expand-btn" title="ขยายแถบข้อมูลด้านขวา">☰ ข้อมูล &amp; สวิตช์</button>

  <!-- Top Telemetry Bar -->
  <header class="hud-top">
    <div class="brand">
      <div class="brand-icon">⚡</div>
      <div>
        <h1>สถานีไฟฟ้าแรงสูงบางกอกน้อย — 3D Digital Twin</h1>
        <p>Bangkok Noi Substation (EGAT) • ระบบ 500 / 230 / 115 / 69 / 24 kV</p>
      </div>
    </div>
    <div class="kpi-strip">
      <div class="kpi-card">
        <div class="kpi-label">Active Load</div>
        <div id="hudLoad" class="kpi-val">348.5 MW</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">C-Bank Reactive</div>
        <div id="hudMvar" class="kpi-val green">+48.0 MVAR</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Grid Frequency</div>
        <div id="hudFreq" class="kpi-val">50.01 Hz</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">3-Phase Color (A/B/C)</div>
        <div class="kpi-val" style="display:flex; align-items:center; gap:5px; font-size:11px;">
          <span style="color:#ef4444;">● A</span>
          <span style="color:#facc15;">● B</span>
          <span style="color:#3b82f6;">● C</span>
        </div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Assets / Wires</div>
        <div id="hudAssetCount" class="kpi-val amber">0 / 0</div>
      </div>
      <button id="btnToggleAllPanels" class="panel-toggle-btn" style="padding:6px 10px; font-size:11px; border-radius:8px;" title="ยุบ/ขยายแถบเครื่องมือทั้งหมด (ปุ่ม H)">◫ ยุบแถบเครื่องมือ</button>
    </div>
  </header>

  <!-- Active Mode Banner -->
  <div id="placeBanner" class="place-banner">
    <span id="placeBannerText">คลิกบนลานสถานีเพื่อวางอุปกรณ์ (กด R เพื่อหมุน)</span>
    <button id="btnCancelPlace" style="background:#0f172a;color:#fff;border:none;border-radius:99px;padding:3px 9px;cursor:pointer;font-size:11px;">ยกเลิก (ESC)</button>
  </div>

  <!-- Left Panel: Equipment & Wiring Builder -->
  <aside id="panelLeft" class="panel-left">
    <div class="section-title">
      <span>เพิ่มอุปกรณ์ระบบส่งไฟฟ้า</span>
      <div style="display:flex; align-items:center; gap:4px;">
        <span class="badge-pill">BUILDER</span>
        <button id="btnCollapseLeft" class="panel-toggle-btn" title="ยุบแถบเครื่องมือด้านซ้าย">◀ ยุบ</button>
      </div>
    </div>

    <div class="equip-grid" id="equipCatalogGrid">
      <button class="equip-btn" data-type="BKR">
        <span class="equip-code">BKR</span>
        <span class="equip-name">SF6 Circuit Breaker</span>
      </button>
      <button class="equip-btn" data-type="DS">
        <span class="equip-code">DS</span>
        <span class="equip-name">Disconnecting Switch</span>
      </button>
      <button class="equip-btn" data-type="GS">
        <span class="equip-code">GS</span>
        <span class="equip-name">Earthing Switch</span>
      </button>
      <button class="equip-btn" data-type="TRANSFORMER">
        <span class="equip-code">TR / TX</span>
        <span class="equip-name">Power Transformer</span>
      </button>
      <button class="equip-btn" data-type="CBANK">
        <span class="equip-code">C-BANK</span>
        <span class="equip-name">Capacitor Bank</span>
      </button>
      <button class="equip-btn" data-type="CT_CVT">
        <span class="equip-code">CT / CVT</span>
        <span class="equip-name">Instrument Transf.</span>
      </button>
      <button class="equip-btn" data-type="LA">
        <span class="equip-code">LA</span>
        <span class="equip-name">Lightning Arrester</span>
      </button>
      <button class="equip-btn" data-type="GANTRY">
        <span class="equip-code">GANTRY</span>
        <span class="equip-name">เสาโครงเหล็ก &amp; Bus</span>
      </button>
      <button class="equip-btn" data-type="GIS_BUSHING">
        <span class="equip-code" style="color:#34d399;">GIS OUT</span>
        <span class="equip-name">จุดเชื่อมสายออกจาก GIS</span>
      </button>
      <button class="equip-btn" data-type="WALL_BUSHING">
        <span class="equip-code" style="color:#38bdf8;">WALL OUT</span>
        <span class="equip-name">หัวสายออกผนังอาคาร</span>
      </button>
      <button class="equip-btn" data-type="ROOF_BUSHING">
        <span class="equip-code" style="color:#a78bfa;">ROOF OUT</span>
        <span class="equip-name">หัวสายออกหลังคาอาคาร</span>
      </button>
      <button class="equip-btn" data-type="TOWER" style="border-color: rgba(251,191,36,0.45);">
        <span class="equip-code" style="color:#fbbf24;">TOWER</span>
        <span class="equip-name">เสาส่งไฟฟ้าแรงสูง</span>
      </button>
      <button class="equip-btn" data-type="BUILDING" style="grid-column: span 2; border-color: rgba(16,185,129,0.45);">
        <span class="equip-code" style="color:#34d399;">BUILDING (อาคาร)</span>
        <span class="equip-name">อาคารควบคุม / อาคารสถานี (ปรับขนาด &amp; สีหลังคาได้)</span>
      </button>
    </div>

    <div class="control-box">
      <div class="row-between">
        <span>แรงดันเริ่มต้น:</span>
        <select id="defaultKv">
          <option value="500 kV">500 kV</option>
          <option value="230 kV" selected>230 kV</option>
          <option value="115 kV">115 kV</option>
          <option value="69 kV">69 kV</option>
          <option value="24 kV">24 kV</option>
        </select>
      </div>
      <div class="row-between">
        <span>ยี่ห้อเริ่มต้น:</span>
        <select id="defaultBrand" style="max-width:132px;">
          <option value="Hitachi Energy">Hitachi Energy</option>
          <option value="ABB">ABB</option>
          <option value="Siemens">Siemens</option>
          <option value="Mitsubishi">Mitsubishi</option>
          <option value="Toshiba">Toshiba</option>
          <option value="GE Vernova">GE Vernova</option>
          <option value="Schneider Electric">Schneider Electric</option>
          <option value="Ekarat">Ekarat</option>
        </select>
      </div>
    </div>

    <div class="section-title">
      <span>สายส่ง &amp; การลบวัตถุ</span>
      <span class="badge-pill">3-PHASE</span>
    </div>

    <button id="btnWireMode" class="action-btn warn">⚡ ลากสายส่งเชื่อมอุปกรณ์ (Wire)</button>
    <button id="btnDeleteMode" class="action-btn danger">🗑️ โหมดคลิกลบอุปกรณ์/เสา/สายส่ง</button>

    <div style="display:grid; grid-template-columns:1fr 1fr; gap:5px;">
      <button id="btnClearWires" class="action-btn" style="font-size:10px;">ลบสายใหม่ทั้งหมด</button>
      <button id="btnClearOldWires" class="action-btn" style="font-size:10px;">ลบสายเดิมทั้งหมด</button>
    </div>

    <div class="section-title">
      <span>วางชุดอุปกรณ์มาตรฐาน</span>
      <span class="badge-pill">MACRO</span>
    </div>

    <button id="btnAddBay" class="action-btn primary">+ วางชุด Bay (DS-BKR-DS-CT)</button>
    <button id="btnAddCBankBay" class="action-btn primary" style="border-color:rgba(56,189,248,0.55); color:#bae6fd;">+ วางชุด C-Bank Bay (DS-BKR-CBANK)</button>
    <button id="btnAddTowerFeeder" class="action-btn primary" style="border-color:rgba(251,191,36,0.55); color:#fde68a;">+ วางชุดเสาส่ง + Gantry รับสายส่ง</button>

    <!-- History (Undo / Redo) & Manual Save Checkpoint -->
    <div class="control-box" style="padding:6px 8px;">
      <div class="row-between">
        <span style="font-size:10px; font-weight:700; color:var(--cyan);">ประวัติแก้ไข &amp; จุดบันทึก (History / Save)</span>
        <span id="historyBadge" class="badge-pill">0 ขั้น</span>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:4px;">
        <button id="btnUndo" class="action-btn" disabled style="opacity:0.45;" title="ย้อนกลับ (Ctrl+Z)">↩ ย้อนกลับ</button>
        <button id="btnRedo" class="action-btn" disabled style="opacity:0.45;" title="ทำซ้ำ (Ctrl+Y)">↪ ทำซ้ำ</button>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:4px;">
        <button id="btnSaveSlot" class="action-btn primary" style="border-color:rgba(16,185,129,0.55); color:#a7f3d0;">💾 เซฟผัง (Save)</button>
        <button id="btnLoadSlot" class="action-btn" style="border-color:rgba(56,189,248,0.45); color:#bae6fd;">📂 โหลดที่เซฟ</button>
      </div>
      <div id="saveTimeLbl" style="font-size:9.5px; color:var(--text-muted); text-align:right;">ยังไม่มีจุดบันทึกด้วยตนเอง</div>
    </div>

    <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:4px;">
      <button id="btnExport" class="action-btn" style="padding:5px 4px; font-size:10px;">Export</button>
      <button id="btnImport" class="action-btn" style="padding:5px 4px; font-size:10px;">Import</button>
      <button id="btnResetFactory" class="action-btn danger" style="padding:5px 4px; font-size:10px;">รีเซ็ตเดิม</button>
    </div>
    <input id="inpImportFile" type="file" accept=".json,application/json" class="hidden">
  </aside>

  <!-- Right Panel: Compass, Inspector & Layers -->
  <aside id="panelRight" class="panel-right">
    <div class="section-title">
      <span>ควบคุม &amp; ข้อมูลอุปกรณ์</span>
      <button id="btnCollapseRight" class="panel-toggle-btn" title="ยุบแถบข้อมูลด้านขวา">ยุบ ▶</button>
    </div>
    <div class="compass-wrap">
      <div>
        <div style="font-size:10px; color:var(--text-muted);">มุมหมุนกล้อง 360°</div>
        <div id="headingText" style="font-size:12px; font-weight:700; font-family:monospace; color:var(--cyan);">0° N</div>
      </div>
      <div style="display:flex; align-items:center; gap:6px;">
        <button id="btnAutoOrbit" class="cam-btn" style="padding:4px 8px; font-size:10px;">⟳ หมุน 360°</button>
        <div id="compassDial" class="compass-dial" title="คลิกเพื่อหันทิศเหนือ">
          <div id="compassNeedle" class="compass-needle"></div>
        </div>
      </div>
    </div>

    <!-- Zone Inspector (Shown when no specific asset is selected) -->
    <div id="zoneInspector" class="control-box">
      <div class="section-title">
        <span id="zoneTitle">ลานไกหลัก 230kV (Main AIS)</span>
        <span class="badge-pill" style="color:#34d399; border-color:#34d399;">ONLINE</span>
      </div>
      <p id="zoneDesc" style="font-size:10.5px; color:var(--text-muted); line-height:1.45;">
        คลิกเลือกอุปกรณ์ในลานสถานี (BKR, DS, เสาโครงเหล็ก, เสา Tower, หม้อแปลง, C-Bank) หรือเส้นสายส่งเพื่อแก้ไขข้อมูลและสั่งการสวิตช์
      </p>
      <div class="row-between"><span>แรงดันบัส:</span><strong id="zoneKv" style="font-family:monospace;">231.4 kV</strong></div>
      <div class="row-between"><span>โหลดรวมโซน:</span><strong id="zoneMw" style="font-family:monospace; color:#38bdf8;">214.2 MW</strong></div>
      <div class="row-between"><span>อุณหภูมิเฉลี่ย:</span><strong id="zoneTemp" style="font-family:monospace; color:#fbbf24;">41.5 °C</strong></div>
    </div>

    <!-- Equipment Inspector (Shown when an asset is selected) -->
    <div id="eqInspector" class="control-box hidden">
      <div class="section-title">
        <span id="eqTypeLabel">SF6 CIRCUIT BREAKER</span>
        <span id="eqStatusBadge" class="badge-pill">CLOSED</span>
      </div>

      <div class="row-between">
        <span>รหัส (Tag ID):</span>
        <input id="inpTag" type="text" style="width:130px;">
      </div>

      <div class="row-between">
        <span>พิกัดแรงดัน:</span>
        <select id="inpKv" style="width:130px;">
          <option value="500 kV">500 kV</option>
          <option value="230 kV">230 kV</option>
          <option value="115 kV">115 kV</option>
          <option value="69 kV">69 kV</option>
          <option value="24 kV">24 kV</option>
        </select>
      </div>

      <div class="row-between">
        <span>ยี่ห้ออุปกรณ์:</span>
        <input id="inpBrand" type="text" list="brandSuggestions" style="width:130px;" placeholder="ระบุยี่ห้อ...">
        <datalist id="brandSuggestions">
          <option value="Hitachi Energy">
          <option value="ABB">
          <option value="Siemens">
          <option value="Mitsubishi">
          <option value="Toshiba">
          <option value="GE Vernova">
          <option value="Schneider Electric">
          <option value="Ekarat">
        </datalist>
      </div>

      <div id="mvarRow" class="row-between hidden">
        <span>ขนาดชดเชย (MVAR):</span>
        <input id="inpMvar" type="number" step="1" min="1" max="200" style="width:95px;">
      </div>

      <div id="buildingControls" class="hidden" style="display:flex; flex-direction:column; gap:5px; border-top:1px solid rgba(148,163,184,0.18); padding-top:5px;">
        <div class="row-between">
          <span>ขนาด (กว้าง×ยาว m):</span>
          <div style="display:flex; gap:4px;">
            <input id="inpBldW" type="number" step="1" min="4" max="60" style="width:58px;" title="ความกว้าง (W)">
            <input id="inpBldD" type="number" step="1" min="4" max="80" style="width:58px;" title="ความยาว (D)">
          </div>
        </div>
        <div class="row-between">
          <span>ความสูง (m) / หลังคา:</span>
          <div style="display:flex; gap:4px;">
            <input id="inpBldH" type="number" step="0.5" min="3" max="30" style="width:52px;" title="ความสูง (H)">
            <select id="inpBldRoof" style="width:74px;">
              <option value="#10b981">เขียว</option>
              <option value="#64748b">เทา</option>
              <option value="#0284c7">ฟ้า</option>
              <option value="#d97706">ส้มอิฐ</option>
              <option value="#e2e8f0">ขาว</option>
            </select>
          </div>
        </div>
      </div>

      <div id="switchControls">
        <div style="font-size:10px; color:var(--text-muted); margin-bottom:4px;">สั่งการสวิตช์ (SCADA Switching):</div>
        <div class="switch-bar">
          <button id="btnSwClose" class="sw-btn closed">CLOSE (สับเข้า)</button>
          <button id="btnSwOpen" class="sw-btn open">OPEN (ปลดออก)</button>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:5px; margin-top:3px;">
        <button id="btnEqWire" class="action-btn warn" style="padding:5px;">⚡ เชื่อมสาย</button>
        <button id="btnEqMove" class="action-btn" style="padding:5px;">✥ ย้ายตำแหน่ง</button>
        <button id="btnEqRot" class="action-btn" style="padding:5px;">↻ หมุน 45°</button>
        <button id="btnEqDel" class="action-btn danger" style="padding:5px;">🗑️ ลบออก</button>
      </div>
    </div>

    <!-- Display Layers -->
    <div class="control-box">
      <div class="section-title"><span>เลเยอร์แสดงผล 3D</span></div>
      <label class="layer-item">
        <span>⚡ อนุภาคกระแสไฟฟ้าไหล</span>
        <input id="chkFlow" type="checkbox" checked>
      </label>
      <label class="layer-item">
        <span>🏷️ ป้ายรหัส &amp; ยี่ห้ออุปกรณ์ 3D</span>
        <input id="chkLabels" type="checkbox" checked>
      </label>
      <label class="layer-item">
        <span>🌡️ โหมดความร้อน (Thermal)</span>
        <input id="chkThermal" type="checkbox">
      </label>
      <label class="layer-item">
        <span>🌙 โหมดกลางคืน (Night)</span>
        <input id="chkNight" type="checkbox">
      </label>
    </div>
  </aside>

  <!-- Bottom Camera Presets -->
  <nav class="dock-bottom">
    <button class="cam-btn active" data-cam="overview">ภาพรวม 3D</button>
    <button class="cam-btn" data-cam="top">แผนที่มุมสูง (Top)</button>
    <button class="cam-btn" data-cam="main_ais">ลานไก 230kV</button>
    <button class="cam-btn" data-cam="transformers">กลุ่มหม้อแปลง</button>
    <button class="cam-btn" data-cam="cbank">โซน C-Bank</button>
    <button class="cam-btn" data-cam="gis">อาคาร GIS หลังคาเขียว</button>
  </nav>

  <div id="toast" class="toast"></div>

<script>
(() => {
  const canvas = document.getElementById("viewport");
  const ctx = canvas.getContext("2d");

  // Responsive Canvas Setup
  let width = 0, height = 0, dpr = 1;
  function resizeCanvas() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = Math.floor(width * dpr);
    canvas.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  window.addEventListener("resize", resizeCanvas);
  resizeCanvas();

  // Camera State (Right-Handed Y-Up Coordinate System: X=East, Y=Up, Z=South)
  const cam = {
    targetX: 0,
    targetY: 0,
    targetZ: 0,
    yaw: 0.42,       // Horizontal rotation around Y axis (full 360 free orbit)
    pitch: 0.62,     // Elevation angle from ground (0.08 to 1.54 rad)
    dist: 175,
    fov: 760,
    autoOrbit: false
  };

  const camPresets = {
    overview:     { tx: 0,   tz: 2,   yaw: 0.42,  pitch: 0.62, dist: 175 },
    top:          { tx: 0,   tz: 0,   yaw: 0.0,   pitch: 1.53, dist: 195 },
    main_ais:     { tx: -12, tz: 4,   yaw: 0.35,  pitch: 0.55, dist: 105 },
    transformers: { tx: -34, tz: -4,  yaw: 0.72,  pitch: 0.48, dist: 88  },
    cbank:        { tx: 22,  tz: 20,  yaw: -0.45, pitch: 0.46, dist: 82  },
    gis:          { tx: 54,  tz: -4,  yaw: -0.68, pitch: 0.52, dist: 105 }
  };

  // Voltage Color Map
  const kvColors = {
    "500 kV": "#ef4444",
    "230 kV": "#38bdf8",
    "115 kV": "#10b981",
    "69 kV":  "#facc15",
    "24 kV":  "#c084fc"
  };

  // Equipment Catalog Metadata
  const equipCatalog = {
    BKR:          { code: "BKR",      name: "SF6 Circuit Breaker",      switchable: true  },
    DS:           { code: "DS",       name: "Disconnecting Switch",     switchable: true  },
    GS:           { code: "GS",       name: "Earthing Switch",          switchable: true  },
    TRANSFORMER:  { code: "TX",       name: "Power Transformer",        switchable: false },
    CBANK:        { code: "C-BANK",   name: "Capacitor Bank",           switchable: true  },
    CT_CVT:       { code: "CT",       name: "CT / CVT Sensor",          switchable: false },
    LA:           { code: "LA",       name: "Lightning Arrester",       switchable: false },
    GANTRY:       { code: "GNT",      name: "Gantry & Busbar",          switchable: false },
    GIS_BUSHING:  { code: "GIS-OUT",  name: "GIS Wall Bushing",         switchable: true  },
    WALL_BUSHING: { code: "WALL-OUT", name: "Building Wall Bushing",    switchable: true  },
    ROOF_BUSHING: { code: "ROOF-OUT", name: "Building Roof Bushing",    switchable: true  },
    TOWER:        { code: "TWR",      name: "Transmission Tower",       switchable: false },
    BUILDING:     { code: "BLD",      name: "Control / Station Building", switchable: false }
  };

  // Application State
  let customEquipments = [];
  let customWires = [];
  let legacyConductors = [];
  let selectedEqId = null;

  // Undo / Redo History Stack
  const historyStack = {
    undo: [],
    redo: [],
    max: 40
  };

  function captureSnapshot() {
    return JSON.stringify({
      equipments: customEquipments,
      wires: customWires,
      legacyConductors: legacyConductors
    });
  }

  function pushUndoState() {
    const snap = captureSnapshot();
    if (historyStack.undo.length > 0 && historyStack.undo[historyStack.undo.length - 1] === snap) {
      return;
    }
    historyStack.undo.push(snap);
    if (historyStack.undo.length > historyStack.max) {
      historyStack.undo.shift();
    }
    historyStack.redo = [];
    updateHistoryButtons();
  }

  function applySnapshot(snapStr) {
    try {
      const data = JSON.parse(snapStr);
      customEquipments = Array.isArray(data.equipments) ? data.equipments : [];
      customWires = Array.isArray(data.wires) ? data.wires : [];
      legacyConductors = Array.isArray(data.legacyConductors) ? data.legacyConductors : [];

      if (selectedEqId) {
        const stillExists = customEquipments.find(e => e.id === selectedEqId);
        if (stillExists) selectEquipment(stillExists);
        else selectZone("main_ais");
      }
      updateAssetCounters();
      saveStorage();
      updateHistoryButtons();
    } catch (e) {}
  }

  function performUndo() {
    if (historyStack.undo.length === 0) {
      showToast("ไม่มีรายการให้ย้อนกลับแล้ว");
      return;
    }
    historyStack.redo.push(captureSnapshot());
    const prevSnap = historyStack.undo.pop();
    applySnapshot(prevSnap);
    showToast("↩ ย้อนกลับการแก้ไขเรียบร้อย");
  }

  function performRedo() {
    if (historyStack.redo.length === 0) {
      showToast("ไม่มีรายการให้ทำซ้ำแล้ว");
      return;
    }
    historyStack.undo.push(captureSnapshot());
    const nextSnap = historyStack.redo.pop();
    applySnapshot(nextSnap);
    showToast("↪ ทำซ้ำการแก้ไขเรียบร้อย");
  }

  function updateHistoryButtons() {
    const btnUndo = document.getElementById("btnUndo");
    const btnRedo = document.getElementById("btnRedo");
    const badge = document.getElementById("historyBadge");
    if (!btnUndo || !btnRedo || !badge) return;

    btnUndo.disabled = historyStack.undo.length === 0;
    btnUndo.style.opacity = btnUndo.disabled ? "0.45" : "1";
    btnRedo.disabled = historyStack.redo.length === 0;
    btnRedo.style.opacity = btnRedo.disabled ? "0.45" : "1";
    badge.textContent = `${historyStack.undo.length} ขั้น`;
  }

  function saveManualCheckpoint() {
    try {
      const nowStr = new Date().toLocaleTimeString("th-TH", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
      const payload = {
        savedAt: nowStr,
        equipments: customEquipments,
        wires: customWires,
        legacyConductors: legacyConductors
      };
      localStorage.setItem("bangkoknoi_dt_manual_save_v1", JSON.stringify(payload));
      document.getElementById("saveTimeLbl").textContent = `เซฟล่าสุดเมื่อ: ${nowStr} น.`;
      showToast(`💾 บันทึกผังสถานีเรียบร้อย (${nowStr} น.)`);
    } catch (e) {
      showToast("ไม่สามารถบันทึกข้อมูลในเบราว์เซอร์ได้");
    }
  }

  function loadManualCheckpoint() {
    try {
      const raw = localStorage.getItem("bangkoknoi_dt_manual_save_v1");
      if (!raw) {
        showToast("ยังไม่มีจุดที่กดเซฟไว้ กรุณากด '💾 เซฟผัง (Save)' ก่อน");
        return;
      }
      const data = JSON.parse(raw);
      pushUndoState();
      customEquipments = Array.isArray(data.equipments) ? data.equipments : [];
      customWires = Array.isArray(data.wires) ? data.wires : [];
      legacyConductors = Array.isArray(data.legacyConductors) ? data.legacyConductors : [];
      selectZone("main_ais");
      updateAssetCounters();
      saveStorage();
      showToast(`📂 โหลดผังที่เซฟไว้ (${data.savedAt || "ล่าสุด"}) สำเร็จ`);
    } catch (e) {
      showToast("เกิดข้อผิดพลาดในการโหลดจุดบันทึก");
    }
  }

  function refreshSavedTimestampLabel() {
    try {
      const raw = localStorage.getItem("bangkoknoi_dt_manual_save_v1");
      if (raw) {
        const data = JSON.parse(raw);
        if (data.savedAt) {
          document.getElementById("saveTimeLbl").textContent = `เซฟล่าสุดเมื่อ: ${data.savedAt} น.`;
        }
      }
    } catch (e) {}
  }

  const placement = {
    active: false,
    type: null,
    rot: 0,
    x: 0,
    z: 0,
    movingEqId: null
  };

  const wireTool = {
    active: false,
    fromId: null
  };

  const deleteTool = {
    active: false,
    hoverEqId: null,
    hoverCustomWireIdx: -1,
    hoverLegacyWireIdx: -1
  };

  // Seed Default Bangkok Noi Substation Layout (Aerial Reference Match)
  function seedLegacyAssetsAndConductors() {
    customEquipments = [
      // Transmission Towers along the West Road
      { id: "twr_w1", type: "TOWER", tag: "TOWER 230-1", kv: "230 kV", brand: "EGAT Standard", isClosed: true, x: -74, z: -30, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "twr_w2", type: "TOWER", tag: "TOWER 230-2", kv: "230 kV", brand: "EGAT Standard", isClosed: true, x: -74, z: 24,  rot: 0, animProgress: 1, mvarRating: 0 },

      // West Take-off Gantries
      { id: "gnt_w1", type: "GANTRY", tag: "GNT-W1", kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: -58, z: -24, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gnt_w2", type: "GANTRY", tag: "GNT-W2", kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: -58, z: 24,  rot: 0, animProgress: 1, mvarRating: 0 },

      // Power Transformers T1 - T4
      { id: "tx_t1", type: "TRANSFORMER", tag: "T1 (230/115kV)", kv: "230 kV", brand: "Mitsubishi", isClosed: true, x: -34, z: -28, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "tx_t2", type: "TRANSFORMER", tag: "T2 (230/115kV)", kv: "230 kV", brand: "Mitsubishi", isClosed: true, x: -34, z: -10, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "tx_t3", type: "TRANSFORMER", tag: "T3 (230/69kV)",  kv: "230 kV", brand: "Toshiba",    isClosed: true, x: -34, z: 8,   rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "tx_t4", type: "TRANSFORMER", tag: "T4 (230/69kV)",  kv: "230 kV", brand: "Toshiba",    isClosed: true, x: -34, z: 26,  rot: 0, animProgress: 1, mvarRating: 0 },

      // Main 230kV AIS Gantry Columns
      { id: "gnt_m1", type: "GANTRY", tag: "BUS-A1", kv: "230 kV", brand: "ABB", isClosed: true, x: -16, z: -26, rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },
      { id: "gnt_m2", type: "GANTRY", tag: "BUS-A2", kv: "230 kV", brand: "ABB", isClosed: true, x: -16, z: 0,   rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },
      { id: "gnt_m3", type: "GANTRY", tag: "BUS-A3", kv: "230 kV", brand: "ABB", isClosed: true, x: -16, z: 26,  rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },

      { id: "gnt_m4", type: "GANTRY", tag: "BUS-B1", kv: "230 kV", brand: "Siemens", isClosed: true, x: 4, z: -26, rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },
      { id: "gnt_m5", type: "GANTRY", tag: "BUS-B2", kv: "230 kV", brand: "Siemens", isClosed: true, x: 4, z: 0,   rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },
      { id: "gnt_m6", type: "GANTRY", tag: "BUS-B3", kv: "230 kV", brand: "Siemens", isClosed: true, x: 4, z: 26,  rot: Math.PI / 2, animProgress: 1, mvarRating: 0 },

      // Main AIS Circuit Breakers & Disconnectors
      { id: "bkr_201", type: "BKR", tag: "BKR 2012", kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: -6, z: -20, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "ds_201",  type: "DS",  tag: "DS 2014",  kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: -6, z: -12, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "bkr_202", type: "BKR", tag: "BKR 2022", kv: "230 kV", brand: "ABB",            isClosed: true, x: -6, z: 6,   rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "ds_202",  type: "DS",  tag: "DS 2024",  kv: "230 kV", brand: "ABB",            isClosed: true, x: -6, z: 14,  rot: 0, animProgress: 1, mvarRating: 0 },

      // East Switchyard & Capacitor Banks (69 kV)
      { id: "bkr_691", type: "BKR",   tag: "BKR 6912", kv: "69 kV", brand: "Schneider Electric", isClosed: true, x: 22, z: -12, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "ds_691",  type: "DS",    tag: "DS 6915",  kv: "69 kV", brand: "Schneider Electric", isClosed: true, x: 22, z: -4,  rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "cbank_1", type: "CBANK", tag: "C-BANK 1", kv: "69 kV", brand: "Hitachi Energy",     isClosed: true, x: 22, z: 12,  rot: 0, animProgress: 1, mvarRating: 24.0 },
      { id: "cbank_2", type: "CBANK", tag: "C-BANK 2", kv: "69 kV", brand: "Hitachi Energy",     isClosed: true, x: 22, z: 26,  rot: 0, animProgress: 1, mvarRating: 24.0 },

      // GIS Building Wall Bushings (6 Output Bays along West Wall of GIS Building x = 48.5)
      { id: "gis_out_1", type: "GIS_BUSHING", tag: "GIS-BAY 01", kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: 48.5, z: -24, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gis_out_2", type: "GIS_BUSHING", tag: "GIS-BAY 02", kv: "230 kV", brand: "Hitachi Energy", isClosed: true, x: 48.5, z: -15, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gis_out_3", type: "GIS_BUSHING", tag: "GIS-BAY 03", kv: "115 kV", brand: "Siemens",        isClosed: true, x: 48.5, z: -6,  rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gis_out_4", type: "GIS_BUSHING", tag: "GIS-BAY 04", kv: "115 kV", brand: "Siemens",        isClosed: true, x: 48.5, z: 3,   rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gis_out_5", type: "GIS_BUSHING", tag: "GIS-BAY 05", kv: "69 kV",  brand: "Mitsubishi",     isClosed: true, x: 48.5, z: 12,  rot: 0, animProgress: 1, mvarRating: 0 },
      { id: "gis_out_6", type: "GIS_BUSHING", tag: "GIS-BAY 06", kv: "69 kV",  brand: "Mitsubishi",     isClosed: true, x: 48.5, z: 21,  rot: 0, animProgress: 1, mvarRating: 0 }
    ];

    customWires = [
      { id: "w_init_1", fromId: "twr_w1", toId: "gnt_w1",  kv: "230 kV" },
      { id: "w_init_2", fromId: "twr_w2", toId: "gnt_w2",  kv: "230 kV" },
      { id: "w_init_3", fromId: "gnt_w1", toId: "tx_t1",   kv: "230 kV" },
      { id: "w_init_4", fromId: "gnt_w2", toId: "tx_t4",   kv: "230 kV" },
      { id: "w_init_5", fromId: "tx_t1",  toId: "gnt_m1",  kv: "230 kV" },
      { id: "w_init_6", fromId: "tx_t2",  toId: "gnt_m2",  kv: "230 kV" },
      { id: "w_init_7", fromId: "bkr_691",toId: "ds_691",  kv: "69 kV"  },
      { id: "w_init_8", fromId: "ds_691", toId: "cbank_1", kv: "69 kV"  },
      { id: "w_init_9", fromId: "gis_out_5", toId: "bkr_691", kv: "69 kV" }
    ];

    customWires = [
      { id: "w_init_1", fromId: "twr_w1", toId: "gnt_w1",  kv: "230 kV" },
      { id: "w_init_2", fromId: "twr_w2", toId: "gnt_w2",  kv: "230 kV" },
      { id: "w_init_3", fromId: "gnt_w1", toId: "tx_t1",   kv: "230 kV" },
      { id: "w_init_4", fromId: "gnt_w2", toId: "tx_t4",   kv: "230 kV" },
      { id: "w_init_5", fromId: "tx_t1",  toId: "gnt_m1",  kv: "230 kV" },
      { id: "w_init_6", fromId: "tx_t2",  toId: "gnt_m2",  kv: "230 kV" },
      { id: "w_init_7", fromId: "bkr_691",toId: "ds_691",  kv: "69 kV"  },
      { id: "w_init_8", fromId: "ds_691", toId: "cbank_1", kv: "69 kV"  }
    ];

    // Legacy Overhead Main Busbars
    legacyConductors = [
      { x1: -16, z1: -32, x2: -16, z2: 32, y: 12.2, kv: "230 kV" },
      { x1: -14, z1: -32, x2: -14, z2: 32, y: 12.2, kv: "230 kV" },
      { x1: 4,   z1: -32, x2: 4,   z2: 32, y: 12.2, kv: "230 kV" },
      { x1: 6,   z1: -32, x2: 6,   z2: 32, y: 12.2, kv: "230 kV" },
      { x1: -16, z1: -18, x2: 40,  z2: -18, y: 11.4, kv: "230 kV" },
      { x1: -16, z1: 4,   x2: 40,  z2: 4,   y: 11.4, kv: "230 kV" },
      { x1: -16, z1: 22,  x2: 40,  z2: 22,  y: 11.4, kv: "69 kV"  }
    ];
  }

  function saveStorage() {
    try {
      localStorage.setItem("bangkoknoi_dt_autosave_v2", JSON.stringify({
        equipments: customEquipments,
        wires: customWires,
        legacyConductors: legacyConductors
      }));
    } catch (e) {}
  }

  function loadStorage() {
    try {
      const raw = localStorage.getItem("bangkoknoi_dt_autosave_v2");
      if (raw) {
        const parsed = JSON.parse(raw);
        if (Array.isArray(parsed.equipments) && parsed.equipments.length > 0) {
          customEquipments = parsed.equipments;
          customWires = Array.isArray(parsed.wires) ? parsed.wires : [];
          legacyConductors = Array.isArray(parsed.legacyConductors) ? parsed.legacyConductors : [];
          updateAssetCounters();
          return;
        }
      }
    } catch (e) {}
    seedLegacyAssetsAndConductors();
    updateAssetCounters();
  }

  function updateAssetCounters() {
    const totalWires = customWires.length + legacyConductors.length;
    document.getElementById("hudAssetCount").textContent = `${customEquipments.length} / ${totalWires}`;

    // Compute active C-Bank MVAR
    let totalMvar = 0;
    customEquipments.forEach(eq => {
      if (eq.type === "CBANK" && eq.isClosed) {
        totalMvar += Number(eq.mvarRating || 24);
      }
    });
    document.getElementById("hudMvar").textContent = `+${totalMvar.toFixed(1)} MVAR`;
  }

  // Toast Notification
  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2600);
  }

  // 3D Camera Basis & Projection (Strict Right-Handed Y-Up: Up = +Y on screen)
  function getCameraBasis() {
    const cosP = Math.cos(cam.pitch);
    const sinP = Math.sin(cam.pitch);
    const sinY = Math.sin(cam.yaw);
    const cosY = Math.cos(cam.yaw);

    // Camera position relative to target
    const eyeX = cam.targetX + cam.dist * cosP * sinY;
    const eyeY = cam.targetY + cam.dist * sinP;
    const eyeZ = cam.targetZ + cam.dist * cosP * cosY;

    // Forward vector (from eye to target)
    let fx = cam.targetX - eyeX;
    let fy = cam.targetY - eyeY;
    let fz = cam.targetZ - eyeZ;
    const fLen = Math.hypot(fx, fy, fz) || 1;
    fx /= fLen; fy /= fLen; fz /= fLen;

    // Right vector = Forward x WorldUp(0, 1, 0) = (-fz, 0, fx)
    let rx = -fz;
    let ry = 0;
    let rz = fx;
    const rLen = Math.hypot(rx, rz) || 1;
    rx /= rLen; rz /= rLen;

    // Camera Up vector = Right x Forward
    const ux = ry * fz - rz * fy;
    const uy = rz * fx - rx * fz;
    const uz = rx * fy - ry * fx;

    return { eyeX, eyeY, eyeZ, fx, fy, fz, rx, ry, rz, ux, uy, uz };
  }

  function project3D(x, y, z, basis) {
    const dx = x - basis.eyeX;
    const dy = y - basis.eyeY;
    const dz = z - basis.eyeZ;

    const camX = dx * basis.rx + dy * basis.ry + dz * basis.rz;
    const camY = dx * basis.ux + dy * basis.uy + dz * basis.uz;
    const camZ = dx * basis.fx + dy * basis.fy + dz * basis.fz;

    if (camZ <= 1.0) return null;
    const scale = cam.fov / camZ;
    return {
      x: width * 0.5 + camX * scale,
      y: height * 0.5 - camY * scale,
      depth: camZ,
      scale: scale
    };
  }

  // Raycast Screen (sx, sy) to Ground Plane Y = 0
  function screenToGround(sx, sy) {
    const basis = getCameraBasis();
    const ndcX = (sx - width * 0.5) / cam.fov;
    const ndcY = (height * 0.5 - sy) / cam.fov;

    const dirX = basis.fx + ndcX * basis.rx + ndcY * basis.ux;
    const dirY = basis.fy + ndcX * basis.ry + ndcY * basis.uy;
    const dirZ = basis.fz + ndcX * basis.rz + ndcY * basis.uz;

    if (Math.abs(dirY) < 0.001) return { x: 0, z: 0 };
    const t = -basis.eyeY / dirY;
    if (t < 0) return { x: 0, z: 0 };
    return {
      x: Math.max(-95, Math.min(95, basis.eyeX + dirX * t)),
      z: Math.max(-68, Math.min(68, basis.eyeZ + dirZ * t))
    };
  }

  // 3D Box & Line Primitives
  function drawQuad3D(pts, fill, stroke, basis) {
    const proj = pts.map(p => project3D(p[0], p[1], p[2], basis));
    if (proj.some(p => !p)) return;
    ctx.beginPath();
    ctx.moveTo(proj[0].x, proj[0].y);
    for (let i = 1; i < proj.length; i++) ctx.lineTo(proj[i].x, proj[i].y);
    ctx.closePath();
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 0.8; ctx.stroke(); }
  }

  function drawLine3D(p1, p2, stroke, lineWidth, basis) {
    const a = project3D(p1[0], p1[1], p1[2], basis);
    const b = project3D(p2[0], p2[1], p2[2], basis);
    if (!a || !b) return;
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    ctx.lineTo(b.x, b.y);
    ctx.strokeStyle = stroke;
    ctx.lineWidth = lineWidth;
    ctx.stroke();
  }

  function drawBox3D(cx, cy, cz, w, h, d, rot, colors, basis) {
    const hw = w * 0.5, hh = h * 0.5, hd = d * 0.5;
    const c = Math.cos(rot), s = Math.sin(rot);
    const rotPt = (lx, ly, lz) => [
      cx + lx * c - lz * s,
      cy + ly,
      cz + lx * s + lz * c
    ];

    const v000 = rotPt(-hw, -hh, -hd);
    const v100 = rotPt( hw, -hh, -hd);
    const v101 = rotPt( hw, -hh,  hd);
    const v001 = rotPt(-hw, -hh,  hd);
    const v010 = rotPt(-hw,  hh, -hd);
    const v110 = rotPt( hw,  hh, -hd);
    const v111 = rotPt( hw,  hh,  hd);
    const v011 = rotPt(-hw,  hh,  hd);

    const stroke = colors.stroke || "rgba(15,23,42,0.45)";
    // Top
    drawQuad3D([v010, v110, v111, v011], colors.top, stroke, basis);
    // Sides
    drawQuad3D([v001, v101, v111, v011], colors.front || colors.side, stroke, basis);
    drawQuad3D([v100, v101, v111, v110], colors.side, stroke, basis);
    drawQuad3D([v000, v001, v011, v010], colors.side, stroke, basis);
    drawQuad3D([v000, v100, v110, v010], colors.front || colors.side, stroke, basis);
  }

  // Equipment Height & Terminal Attachment Helpers
  function getTowerScale(kv) {
    if (kv === "500 kV") return 1.32;
    if (kv === "230 kV") return 1.05;
    if (kv === "115 kV") return 0.88;
    return 0.78;
  }

  function getTerminalHeight(eq) {
    if (eq.type === "TOWER") return 16.5 * getTowerScale(eq.kv);
    if (eq.type === "GANTRY") return 12.2;
    if (eq.type === "GIS_BUSHING") return 7.2;
    if (eq.type === "WALL_BUSHING") return 6.8;
    if (eq.type === "ROOF_BUSHING") return 11.4;
    if (eq.type === "TRANSFORMER") return 8.3;
    if (eq.type === "CBANK") return 6.2;
    if (eq.type === "BUILDING") return Number(eq.bldH || 7.5) + 0.5;
    return 5.4;
  }

  // Draw Individual 3D Equipment Models
  function drawSingleEquipment(eq, basis, isNight, isThermal, isSelected, isHoverDelete) {
    const { x, z, rot, type, kv, isClosed } = eq;
    const c = Math.cos(rot), s = Math.sin(rot);
    const toWorld = (lx, ly, lz) => [x + lx * c - lz * s, ly, z + lx * s + lz * c];

    // Smooth switch animation
    const targetAnim = isClosed ? 1 : 0;
    eq.animProgress = (eq.animProgress ?? targetAnim) + (targetAnim - (eq.animProgress ?? targetAnim)) * 0.18;

    // Selection or Delete Highlight Ring
    if (isSelected || isHoverDelete) {
      const ringColor = isHoverDelete ? "#ef4444" : "#38bdf8";
      const r = type === "BUILDING"
        ? Math.max(Number(eq.bldW || 12), Number(eq.bldD || 16)) * 0.72
        : ((type === "TRANSFORMER" || type === "TOWER") ? 7.2 : 4.5);
      const segs = 20;
      for (let i = 0; i < segs; i++) {
        const a1 = (i / segs) * Math.PI * 2;
        const a2 = ((i + 1) / segs) * Math.PI * 2;
        drawLine3D(
          [x + Math.cos(a1) * r, 0.15, z + Math.sin(a1) * r],
          [x + Math.cos(a2) * r, 0.15, z + Math.sin(a2) * r],
          ringColor, 2.2, basis
        );
      }
    }

    const steelCol = isThermal
      ? { top: "#fb923c", side: "#ea580c", front: "#f97316" }
      : { top: "#cbd5e1", side: "#64748b", front: "#94a3b8" };
    const porcelCol = { top: "#f8fafc", side: "#94a3b8", front: "#cbd5e1" };
    const statusCol = isClosed ? "#ef4444" : "#10b981";

    if (type === "BKR") {
      // SF6 Circuit Breaker (3-Phase Columns + Control Cabinet)
      drawBox3D(x, 1.3, z, 3.6, 2.6, 1.4, rot, steelCol, basis);
      [-1.15, 0, 1.15].forEach(px => {
        const pBase = toWorld(px, 2.6, 0);
        drawBox3D(pBase[0], 3.9, pBase[2], 0.42, 2.6, 0.42, rot, porcelCol, basis);
        const pHead = toWorld(px, 5.4, 0);
        drawBox3D(pHead[0], 5.4, pHead[2], 0.55, 0.65, 2.1, rot, { top: "#f1f5f9", side: "#94a3b8", front: "#cbd5e1" }, basis);
      });
      // Status Indicator Beacon
      const lamp = toWorld(0, 2.1, 0.85);
      const lp = project3D(lamp[0], lamp[1], lamp[2], basis);
      if (lp) {
        ctx.beginPath();
        ctx.arc(lp.x, lp.y, Math.max(2.5, 0.045 * lp.scale), 0, Math.PI * 2);
        ctx.fillStyle = statusCol;
        ctx.fill();
      }
    } else if (type === "DS") {
      // Disconnecting Switch with Animated Copper Blades
      drawBox3D(x, 1.35, z, 3.6, 2.7, 1.2, rot, steelCol, basis);
      [-1.15, 0, 1.15].forEach(px => {
        const p1 = toWorld(px, 3.8, -0.75);
        const p2 = toWorld(px, 3.8,  0.75);
        drawBox3D(p1[0], 3.8, p1[2], 0.34, 2.2, 0.34, rot, porcelCol, basis);
        drawBox3D(p2[0], 3.8, p2[2], 0.34, 2.2, 0.34, rot, porcelCol, basis);

        // Animated Blade
        const bladeAngle = (1 - eq.animProgress) * 1.15;
        const hinge = toWorld(px, 4.95, -0.75);
        const tipLocalZ = -0.75 + Math.cos(bladeAngle) * 1.5;
        const tipLocalY = 4.95 + Math.sin(bladeAngle) * 1.5;
        const tip = toWorld(px, tipLocalY, tipLocalZ);
        drawLine3D(hinge, tip, isClosed ? "#f59e0b" : "#34d399", 2.4, basis);
      });
    } else if (type === "GS") {
      // Earthing Switch
      drawBox3D(x, 1.2, z, 3.2, 2.4, 1.1, rot, steelCol, basis);
      [-1.05, 0, 1.05].forEach(px => {
        const post = toWorld(px, 3.5, 0);
        drawBox3D(post[0], 3.5, post[2], 0.32, 2.1, 0.32, rot, porcelCol, basis);
        const gBase = toWorld(px, 2.4, 0.65);
        const gTip = isClosed ? toWorld(px, 4.5, 0.1) : toWorld(px, 2.7, 1.45);
        drawLine3D(gBase, gTip, "#facc15", 2.1, basis);
      });
    } else if (type === "TRANSFORMER") {
      // Detailed Power Transformer: Oil Bund Pit, Stiffened Main Tank, Radiator Banks + Cooling Fans, Conservator Tank + Buchholz Pipe, HV/LV Turrets & Shed Bushings, Control Cabinet
      const bundCol = { top: "#475569", side: "#1e293b", front: "#334155" };
      const oilGravelCol = { top: "#0f172a", side: "#0f172a", front: "#0f172a" };
      // Concrete Oil Retention Bund Wall & Grating Pit
      drawBox3D(x, 0.22, z, 9.6, 0.44, 7.6, rot, bundCol, basis);
      drawBox3D(x, 0.46, z, 8.8, 0.08, 6.8, rot, oilGravelCol, basis);
      // Transformer Skid Base Beams
      [-1.5, 1.5].forEach(sz => {
        const skid = toWorld(0, 0.65, sz);
        drawBox3D(skid[0], 0.65, skid[2], 6.0, 0.35, 0.4, rot, steelCol, basis);
      });

      // Main Tank Body with Stiffener Ribs
      const tankCol = isThermal
        ? { top: "#f97316", side: "#b91c1c", front: "#dc2626" }
        : { top: "#475569", side: "#1e293b", front: "#334155" };
      drawBox3D(x, 3.45, z, 5.6, 5.2, 3.6, rot, tankCol, basis);
      // Tank Top Rim Flange
      drawBox3D(x, 6.1, z, 5.85, 0.22, 3.85, rot, steelCol, basis);
      // Vertical Stiffener Ribs on Tank Sides
      [-2.0, -0.7, 0.7, 2.0].forEach(rx => {
        const ribF = toWorld(rx, 3.45, 1.86);
        const ribB = toWorld(rx, 3.45, -1.86);
        drawBox3D(ribF[0], 3.45, ribF[2], 0.22, 4.9, 0.16, rot, tankCol, basis);
        drawBox3D(ribB[0], 3.45, ribB[2], 0.22, 4.9, 0.16, rot, tankCol, basis);
      });

      // Multi-Fin Cooling Radiator Banks + Circular Cooling Fans on Both Sides
      const radCol = isThermal
        ? { top: "#fb923c", side: "#ea580c", front: "#f97316" }
        : { top: "#94a3b8", side: "#475569", front: "#64748b" };
      [-1.35, 1.35].forEach(bx => {
        // Front & Back Radiator Sub-banks
        [2.35, -2.35].forEach(bz => {
          const rad = toWorld(bx, 3.4, bz);
          drawBox3D(rad[0], 3.4, rad[2], 2.2, 4.1, 0.72, rot, radCol, basis);
          // Upper & Lower Oil Header Pipes connecting Radiator to Tank
          const pTop = toWorld(bx, 5.1, bz * 0.82);
          const pBot = toWorld(bx, 1.7, bz * 0.82);
          drawBox3D(pTop[0], 5.1, pTop[2], 0.35, 0.28, 0.6, rot, steelCol, basis);
          drawBox3D(pBot[0], 1.7, pBot[2], 0.35, 0.28, 0.6, rot, steelCol, basis);

          // Cooling Fan Shroud Ring
          const fanPos = toWorld(bx, 3.1, bz + (bz > 0 ? 0.42 : -0.42));
          const fp = project3D(fanPos[0], fanPos[1], fanPos[2], basis);
          if (fp) {
            const fr = Math.max(3.2, 0.068 * fp.scale);
            ctx.beginPath();
            ctx.arc(fp.x, fp.y, fr, 0, Math.PI * 2);
            ctx.fillStyle = "#0f172a";
            ctx.fill();
            ctx.strokeStyle = "#cbd5e1";
            ctx.lineWidth = 1.2;
            ctx.stroke();
          }
        });
      });

      // Local Control & Marshalling Cabinet (Front End)
      const cab = toWorld(-3.1, 2.7, 0);
      drawBox3D(cab[0], 2.7, cab[2], 0.65, 2.6, 1.6, rot, { top: "#cbd5e1", side: "#64748b", front: "#94a3b8" }, basis);

      // Cylindrical Conservator Expansion Drum + Support Brackets + Buchholz Pipe + Oil Gauge
      const cons = toWorld(-1.85, 7.35, 0);
      drawBox3D(cons[0], 7.35, cons[2], 1.25, 1.25, 3.8, rot, { top: "#cbd5e1", side: "#64748b", front: "#94a3b8" }, basis);
      // Conservator End Caps & Oil Level Gauge
      const capF = toWorld(-1.85, 7.35, 1.95);
      drawBox3D(capF[0], 7.35, capF[2], 1.32, 1.32, 0.14, rot, steelCol, basis);
      const gauge = toWorld(-1.85, 7.45, 2.06);
      const gp = project3D(gauge[0], gauge[1], gauge[2], basis);
      if (gp) {
        ctx.beginPath();
        ctx.arc(gp.x, gp.y, Math.max(2.2, 0.04 * gp.scale), 0, Math.PI * 2);
        ctx.fillStyle = "#f8fafc";
        ctx.fill();
        ctx.strokeStyle = "#0284c7";
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }
      // Support Struts & Buchholz Relay Pipe to Main Tank
      [-1.2, 1.2].forEach(cz => {
        const leg = toWorld(-1.85, 6.45, cz);
        drawBox3D(leg[0], 6.45, leg[2], 0.22, 0.75, 0.22, rot, steelCol, basis);
      });
      drawLine3D(toWorld(-1.4, 6.8, 0), toWorld(-0.6, 6.15, 0), "#94a3b8", 2.4, basis);

      // 3-Phase High-Voltage (HV) Turrets & Ribbed Porcelain Bushings (Slightly Angled Outward)
      [-1.3, 0, 1.3].forEach(pz => {
        const turret = toWorld(0.85, 6.45, pz);
        drawBox3D(turret[0], 6.45, turret[2], 0.68, 0.65, 0.68, rot, tankCol, basis);
        const bBot = toWorld(0.95, 6.75, pz);
        const bTop = toWorld(1.55, 8.55, pz * 1.08);
        drawLine3D(bBot, bTop, "#94a3b8", 4.6, basis);
        drawLine3D(bBot, bTop, "#f8fafc", 2.2, basis);
        // Porcelain Shed Rings
        [0.25, 0.5, 0.75, 0.95].forEach(t => {
          const sx = bBot[0] + (bTop[0] - bBot[0]) * t;
          const sy = bBot[1] + (bTop[1] - bBot[1]) * t;
          const sz = bBot[2] + (bTop[2] - bBot[2]) * t;
          const sp = project3D(sx, sy, sz, basis);
          if (sp) {
            ctx.beginPath();
            ctx.arc(sp.x, sp.y, Math.max(2.0, 0.042 * sp.scale), 0, Math.PI * 2);
            ctx.fillStyle = t === 0.95 ? (kvColors[kv] || "#38bdf8") : "#e2e8f0";
            ctx.fill();
          }
        });
      });

      // 3-Phase Medium/Low-Voltage (LV) Bushings on Rear Top
      [-1.1, 0, 1.1].forEach(pz => {
        const lvTurret = toWorld(2.25, 6.35, pz);
        drawBox3D(lvTurret[0], 6.35, lvTurret[2], 0.48, 0.45, 0.48, rot, tankCol, basis);
        const lBot = toWorld(2.25, 6.55, pz);
        const lTop = toWorld(2.45, 7.65, pz);
        drawLine3D(lBot, lTop, "#cbd5e1", 3.0, basis);
        drawLine3D(lBot, lTop, "#f8fafc", 1.4, basis);
      });
    } else if (type === "CBANK") {
      // Capacitor Bank Rack + Capacitor Cans + Series Damping Reactors
      drawBox3D(x, 1.4, z, 4.6, 2.8, 3.4, rot, steelCol, basis);
      [-1.4, 0, 1.4].forEach(px => {
        const unit1 = toWorld(px, 3.8, -0.75);
        const unit2 = toWorld(px, 3.8,  0.75);
        drawBox3D(unit1[0], 3.8, unit1[2], 0.95, 1.6, 1.1, rot, { top: "#38bdf8", side: "#0284c7", front: "#0369a1" }, basis);
        drawBox3D(unit2[0], 3.8, unit2[2], 0.95, 1.6, 1.1, rot, { top: "#38bdf8", side: "#0284c7", front: "#0369a1" }, basis);
        const coil = toWorld(px, 5.4, 0);
        drawBox3D(coil[0], 5.4, coil[2], 0.72, 1.1, 0.72, rot, { top: "#f59e0b", side: "#b45309", front: "#d97706" }, basis);
      });
    } else if (type === "CT_CVT") {
      drawBox3D(x, 1.3, z, 3.2, 2.6, 1.1, rot, steelCol, basis);
      [-1.05, 0, 1.05].forEach(px => {
        const p = toWorld(px, 4.1, 0);
        drawBox3D(p[0], 4.1, p[2], 0.45, 3.0, 0.45, rot, porcelCol, basis);
      });
    } else if (type === "LA") {
      drawBox3D(x, 1.2, z, 3.0, 2.4, 1.0, rot, steelCol, basis);
      [-1.0, 0, 1.0].forEach(px => {
        const p = toWorld(px, 3.9, 0);
        drawBox3D(p[0], 3.9, p[2], 0.34, 3.0, 0.34, rot, { top: "#cbd5e1", side: "#64748b", front: "#94a3b8" }, basis);
      });
    } else if (type === "GANTRY") {
      // Steel Lattice Gantry Portal
      const legL = toWorld(-3.8, 6.2, 0);
      const legR = toWorld( 3.8, 6.2, 0);
      drawBox3D(legL[0], 6.2, legL[2], 0.75, 12.4, 0.75, rot, steelCol, basis);
      drawBox3D(legR[0], 6.2, legR[2], 0.75, 12.4, 0.75, rot, steelCol, basis);
      drawBox3D(x, 12.2, z, 8.6, 0.85, 0.9, rot, steelCol, basis);
    } else if (type === "GIS_BUSHING") {
      // GIS Building Wall-Mounted SF6 Duct + Angled 3-Phase Porcelain Bushings
      const duct = toWorld(1.2, 6.2, 0);
      drawBox3D(duct[0], 6.2, duct[2], 2.4, 1.5, 3.6, rot, { top: "#94a3b8", side: "#475569", front: "#64748b" }, basis);
      // Support Steel Frame
      drawBox3D(x, 3.0, z, 0.5, 6.0, 3.4, rot, steelCol, basis);
      // 3-Phase Inclined SF6 Wall Bushings protruding outward
      [-1.15, 0, 1.15].forEach(pz => {
        const bStart = toWorld(0.4, 6.3, pz);
        const bEnd = toWorld(-2.4, 7.3, pz);
        drawLine3D(bStart, bEnd, "#cbd5e1", 4.2, basis);
        drawLine3D(bStart, bEnd, "#f8fafc", 1.8, basis);
        // Terminal Clamp Ring
        const tip = project3D(bEnd[0], bEnd[1], bEnd[2], basis);
        if (tip) {
          ctx.beginPath();
          ctx.arc(tip.x, tip.y, Math.max(2.6, 0.048 * tip.scale), 0, Math.PI * 2);
          ctx.fillStyle = isClosed ? (kvColors[kv] || "#38bdf8") : "#64748b";
          ctx.fill();
        }
      });
      // Status LED on GIS Duct
      const led = toWorld(-0.1, 5.6, 0);
      const lp = project3D(led[0], led[1], led[2], basis);
      if (lp) {
        ctx.beginPath();
        ctx.arc(lp.x, lp.y, Math.max(2.3, 0.04 * lp.scale), 0, Math.PI * 2);
        ctx.fillStyle = statusCol;
        ctx.fill();
      }
    } else if (type === "WALL_BUSHING") {
      // Building Wall-Mounted 3-Phase Feed-Through Bushing (ติดผนังอาคารใดก็ได้ กด R เพื่อหมุนทิศออก)
      const plate = toWorld(0, 5.8, 0);
      drawBox3D(plate[0], 5.8, plate[2], 0.55, 2.2, 3.8, rot, { top: "#94a3b8", side: "#475569", front: "#64748b" }, basis);
      drawBox3D(x, 2.5, z, 0.35, 5.0, 3.4, rot, steelCol, basis);

      const phaseColors = ["#ef4444", "#facc15", "#3b82f6"];
      [-1.15, 0, 1.15].forEach((pz, idx) => {
        const bStart = toWorld(0.2, 5.8, pz);
        const bEnd = toWorld(-2.8, 6.8, pz);
        drawLine3D(bStart, bEnd, "#cbd5e1", 4.4, basis);
        drawLine3D(bStart, bEnd, "#f8fafc", 2.0, basis);

        [0.3, 0.6, 0.9].forEach(t => {
          const sx = bStart[0] + (bEnd[0] - bStart[0]) * t;
          const sy = bStart[1] + (bEnd[1] - bStart[1]) * t;
          const sz = bStart[2] + (bEnd[2] - bStart[2]) * t;
          const sp = project3D(sx, sy, sz, basis);
          if (sp) {
            ctx.beginPath();
            ctx.arc(sp.x, sp.y, Math.max(2.2, 0.042 * sp.scale), 0, Math.PI * 2);
            ctx.fillStyle = t === 0.9 ? (isClosed ? phaseColors[idx] : "#64748b") : "#e2e8f0";
            ctx.fill();
          }
        });
      });

      const led = toWorld(-0.32, 4.9, 0);
      const lp = project3D(led[0], led[1], led[2], basis);
      if (lp) {
        ctx.beginPath();
        ctx.arc(lp.x, lp.y, Math.max(2.3, 0.04 * lp.scale), 0, Math.PI * 2);
        ctx.fillStyle = statusCol;
        ctx.fill();
      }
    } else if (type === "ROOF_BUSHING") {
      // Building Roof-Mounted 3-Phase Vertical/Angled Feed-Through Bushings (ทะลุหลังคาอาคาร)
      drawBox3D(x, 8.6, z, 1.8, 0.6, 4.2, rot, { top: "#94a3b8", side: "#475569", front: "#64748b" }, basis);
      const phaseColors = ["#ef4444", "#facc15", "#3b82f6"];
      [-1.3, 0, 1.3].forEach((pz, idx) => {
        const turret = toWorld(0, 9.0, pz);
        drawBox3D(turret[0], 9.0, turret[2], 0.65, 0.6, 0.65, rot, steelCol, basis);
        const rBot = toWorld(0, 9.3, pz);
        const rTop = toWorld(-0.45, 11.4, pz);
        drawLine3D(rBot, rTop, "#cbd5e1", 4.6, basis);
        drawLine3D(rBot, rTop, "#f8fafc", 2.0, basis);
        [0.3, 0.65, 0.95].forEach(t => {
          const sx = rBot[0] + (rTop[0] - rBot[0]) * t;
          const sy = rBot[1] + (rTop[1] - rBot[1]) * t;
          const sz = rBot[2] + (rTop[2] - rBot[2]) * t;
          const sp = project3D(sx, sy, sz, basis);
          if (sp) {
            ctx.beginPath();
            ctx.arc(sp.x, sp.y, Math.max(2.2, 0.044 * sp.scale), 0, Math.PI * 2);
            ctx.fillStyle = t === 0.95 ? (isClosed ? phaseColors[idx] : "#64748b") : "#e2e8f0";
            ctx.fill();
          }
        });
      });
    } else if (type === "TOWER") {
      // 4-Legged Lattice Transmission Tower + 3 Cross-Arms + Shield Wire Peak
      const sc = getTowerScale(kv);
      const hTotal = 19.5 * sc;
      const bW = 2.6 * sc;
      const tW = 0.75 * sc;

      // 4 Concrete Footings
      [[-bW, -bW], [bW, -bW], [bW, bW], [-bW, bW]].forEach(([fx, fz]) => {
        const fp = toWorld(fx, 0.35, fz);
        drawBox3D(fp[0], 0.35, fp[2], 0.9, 0.7, 0.9, rot, { top: "#94a3b8", side: "#475569", front: "#64748b" }, basis);
      });

      // 4 Tapered Corner Legs & X-Bracing Tiers
      const tiers = 5;
      for (let t = 0; t < tiers; t++) {
        const r0 = t / tiers;
        const r1 = (t + 1) / tiers;
        const y0 = r0 * (16.8 * sc);
        const y1 = r1 * (16.8 * sc);
        const w0 = bW * (1 - r0) + tW * r0;
        const w1 = bW * (1 - r1) + tW * r1;

        const c0 = [toWorld(-w0, y0, -w0), toWorld(w0, y0, -w0), toWorld(w0, y0, w0), toWorld(-w0, y0, w0)];
        const c1 = [toWorld(-w1, y1, -w1), toWorld(w1, y1, -w1), toWorld(w1, y1, w1), toWorld(-w1, y1, w1)];

        for (let k = 0; k < 4; k++) {
          const nk = (k + 1) % 4;
          drawLine3D(c0[k], c1[k], "#cbd5e1", 1.6, basis);
          drawLine3D(c1[k], c1[nk], "#94a3b8", 1.1, basis);
          drawLine3D(c0[k], c1[nk], "rgba(148,163,184,0.7)", 0.9, basis);
          drawLine3D(c0[nk], c1[k], "rgba(148,163,184,0.7)", 0.9, basis);
        }
      }

      // 3 Cross-Arms & Suspension Insulator Strings
      [11.5 * sc, 14.0 * sc, 16.5 * sc].forEach((ay, idx) => {
        const armSpan = (4.6 - idx * 0.45) * sc;
        drawBox3D(x, ay, z, armSpan * 2, 0.42, 0.55, rot, steelCol, basis);
        [-armSpan + 0.4, armSpan - 0.4].forEach(ix => {
          const topIns = toWorld(ix, ay - 0.2, 0);
          const botIns = toWorld(ix, ay - 1.5, 0);
          drawLine3D(topIns, botIns, "#38bdf8", 2.0, basis);
        });
      });

      // Shield Wire Peak (OHGW)
      const peakTop = toWorld(0, hTotal, 0);
      [[-tW, -tW], [tW, -tW], [tW, tW], [-tW, tW]].forEach(([px, pz]) => {
        drawLine3D(toWorld(px, 16.8 * sc, pz), peakTop, "#cbd5e1", 1.4, basis);
      });
    } else if (type === "BUILDING") {
      // Custom Substation / Control Building with Parapet Roof, Rooftop HVAC & Windows
      const bw = Number(eq.bldW || 12);
      const bd = Number(eq.bldD || 16);
      const bh = Number(eq.bldH || 7.5);
      const roofHex = eq.roofColor || "#10b981";

      // Concrete Foundation Plinth
      drawBox3D(x, 0.25, z, bw + 0.8, 0.5, bd + 0.8, rot, { top: "#64748b", side: "#334155", front: "#475569" }, basis);

      // Main Building Walls
      const wallColors = isNight
        ? { top: roofHex, side: "#334155", front: "#475569" }
        : { top: roofHex, side: "#cbd5e1", front: "#e2e8f0" };
      drawBox3D(x, 0.5 + bh * 0.5, z, bw, bh, bd, rot, wallColors, basis);

      // Parapet Edge Trim
      drawBox3D(x, 0.5 + bh + 0.22, z, bw + 0.35, 0.44, bd + 0.35, rot, { top: roofHex, side: "#94a3b8", front: "#cbd5e1" }, basis);

      // Rooftop Chiller / HVAC Unit
      const hvac = toWorld(0, 0.5 + bh + 0.85, 0);
      drawBox3D(hvac[0], 0.5 + bh + 0.85, hvac[2], Math.min(3.2, bw * 0.32), 0.9, Math.min(4.2, bd * 0.32), rot, steelCol, basis);
    }
  }

  // Draw 3-Phase Catenary Conductors + Current Flow Particles (Phase-Separated Colors: A=Red, B=Yellow, C=Blue)
  function draw3PhaseWire(x1, y1, z1, x2, y2, z2, kv, isEnergized, showFlow, isHoverDel, timeSec, basis) {
    const phaseConfigs = [
      { offset: -0.95, color: "#ef4444", pulseColor: "#fca5a5" }, // Phase A: Red (เฟส A สีแดง)
      { offset:  0.00, color: "#facc15", pulseColor: "#fef08a" }, // Phase B: Yellow (เฟส B สีเหลือง)
      { offset:  0.95, color: "#3b82f6", pulseColor: "#93c5fd" }  // Phase C: Blue (เฟส C สีน้ำเงิน)
    ];
    const lw = isHoverDel ? 2.6 : 1.35;

    phaseConfigs.forEach((ph, idx) => {
      const offset = ph.offset;
      const strokeCol = isHoverDel
        ? "#ff2a2a"
        : (isEnergized ? ph.color : "rgba(148,163,184,0.35)");

      const dx = x2 - x1;
      const dz = z2 - z1;
      const len = Math.hypot(dx, dz) || 1;
      const nx = -dz / len;
      const nz = dx / len;

      const sx = x1 + nx * offset;
      const sz = z1 + nz * offset;
      const ex = x2 + nx * offset;
      const ez = z2 + nz * offset;

      const sag = Math.min(2.2, len * 0.032);
      const segs = 8;
      let prevPt = null;

      for (let i = 0; i <= segs; i++) {
        const t = i / segs;
        const px = sx + (ex - sx) * t;
        const pz = sz + (ez - sz) * t;
        const py = y1 + (y2 - y1) * t - Math.sin(t * Math.PI) * sag;
        const proj = project3D(px, py, pz, basis);
        if (proj && prevPt) {
          ctx.beginPath();
          ctx.moveTo(prevPt.x, prevPt.y);
          ctx.lineTo(proj.x, proj.y);
          ctx.strokeStyle = strokeCol;
          ctx.lineWidth = lw;
          ctx.stroke();
        }
        prevPt = proj;
      }

      // Animated Current Flow Pulse per Phase
      if (isEnergized && showFlow) {
        const pulseT = (timeSec * 0.48 + idx * 0.12) % 1;
        const px = sx + (ex - sx) * pulseT;
        const pz = sz + (ez - sz) * pulseT;
        const py = y1 + (y2 - y1) * pulseT - Math.sin(pulseT * Math.PI) * sag;
        const pp = project3D(px, py, pz, basis);
        if (pp) {
          ctx.beginPath();
          ctx.arc(pp.x, pp.y, Math.max(2.0, 0.034 * pp.scale), 0, Math.PI * 2);
          ctx.fillStyle = ph.pulseColor;
          ctx.fill();
        }
      }
    });
  }

  // Draw Substation Grounds, Roads, Buildings & Environment
  function drawEnvironment(basis, isNight) {
    // Base Earth Ground
    drawQuad3D(
      [[-115, -0.05, -80], [115, -0.05, -80], [115, -0.05, 80], [-115, -0.05, 80]],
      isNight ? "#060b14" : "#162032",
      null,
      basis
    );

    // West Arterial Road (Charan Sanitwong / Bangkok Noi Road on Left)
    drawQuad3D(
      [[-95, 0.01, -75], [-78, 0.01, -75], [-78, 0.01, 75], [-95, 0.01, 75]],
      isNight ? "#0f172a" : "#1e293b",
      "#334155",
      basis
    );
    // Road Center Divider
    drawLine3D([-86.5, 0.03, -72], [-86.5, 0.03, 72], "#facc15", 1.3, basis);

    // North Green Foliage Zone (Top)
    drawQuad3D(
      [[-74, 0.02, -74], [36, 0.02, -74], [36, 0.02, -44], [-74, 0.02, -44]],
      isNight ? "#062c1e" : "#14532d",
      "#166534",
      basis
    );

    // Main AIS Gravel Switchyard Pad (Center-Left)
    drawQuad3D(
      [[-70, 0.02, -38], [12, 0.02, -38], [12, 0.02, 36], [-70, 0.02, 36]],
      isNight ? "#1e293b" : "#334155",
      "#64748b",
      basis
    );

    // East Concrete Apron & GIS Substation Pad (Right)
    drawQuad3D(
      [[14, 0.02, -68], [76, 0.02, -68], [76, 0.02, 38], [14, 0.02, 38]],
      isNight ? "#263345" : "#475569",
      "#94a3b8",
      basis
    );

    // Green-Roofed GIS & Control Building (Right Side, Matching Aerial Photo)
    drawBox3D(
      58, 5.2, -6, 16, 10.4, 52, 0,
      {
        top: isNight ? "#059669" : "#10b981",
        side: isNight ? "#334155" : "#cbd5e1",
        front: isNight ? "#475569" : "#e2e8f0"
      },
      basis
    );
  }

  // Hit-Testing Utilities
  function findNearestEquipment(sx, sy) {
    const basis = getCameraBasis();
    let best = null;
    let bestDist = 30;
    customEquipments.forEach(eq => {
      const hMid = getTerminalHeight(eq) * 0.45;
      const pBase = project3D(eq.x, 0.5, eq.z, basis);
      const pTop = project3D(eq.x, hMid, eq.z, basis);
      if (pBase) {
        const d1 = Math.hypot(pBase.x - sx, pBase.y - sy);
        if (d1 < bestDist) { bestDist = d1; best = eq; }
      }
      if (pTop) {
        const d2 = Math.hypot(pTop.x - sx, pTop.y - sy);
        if (d2 < bestDist) { bestDist = d2; best = eq; }
      }
    });
    return best;
  }

  function distToSegment(px, py, x1, y1, x2, y2) {
    const l2 = (x2 - x1) ** 2 + (y2 - y1) ** 2;
    if (l2 === 0) return Math.hypot(px - x1, py - y1);
    let t = ((px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)) / l2;
    t = Math.max(0, Math.min(1, t));
    return Math.hypot(px - (x1 + t * (x2 - x1)), py - (y1 + t * (y2 - y1)));
  }

  function findNearestWire(sx, sy) {
    const basis = getCameraBasis();
    let bestCustomIdx = -1;
    let bestLegacyIdx = -1;
    let bestDist = 14;

    customWires.forEach((w, idx) => {
      const a = customEquipments.find(e => e.id === w.fromId);
      const b = customEquipments.find(e => e.id === w.toId);
      if (!a || !b) return;
      const p1 = project3D(a.x, getTerminalHeight(a), a.z, basis);
      const p2 = project3D(b.x, getTerminalHeight(b), b.z, basis);
      if (!p1 || !p2) return;
      const d = distToSegment(sx, sy, p1.x, p1.y, p2.x, p2.y);
      if (d < bestDist) { bestDist = d; bestCustomIdx = idx; bestLegacyIdx = -1; }
    });

    legacyConductors.forEach((lc, idx) => {
      const p1 = project3D(lc.x1, lc.y, lc.z1, basis);
      const p2 = project3D(lc.x2, lc.y, lc.z2, basis);
      if (!p1 || !p2) return;
      const d = distToSegment(sx, sy, p1.x, p1.y, p2.x, p2.y);
      if (d < bestDist) { bestDist = d; bestLegacyIdx = idx; bestCustomIdx = -1; }
    });

    return { customIdx: bestCustomIdx, legacyIdx: bestLegacyIdx };
  }

  // Inspector Selection Functions
  function selectZone(zoneKey) {
    selectedEqId = null;
    document.getElementById("zoneInspector").classList.remove("hidden");
    document.getElementById("eqInspector").classList.add("hidden");

    const info = {
      overview:     { title: "ภาพรวมสถานีบางกอกน้อย", kv: "230 / 115 / 69 kV", mw: "348.5 MW", temp: "39.8 °C" },
      top:          { title: "ผังมุมสูงตามแผนที่",     kv: "230 / 115 / 69 kV", mw: "348.5 MW", temp: "39.8 °C" },
      main_ais:     { title: "ลานไกหลัก 230kV (Main AIS)", kv: "231.4 kV", mw: "214.2 MW", temp: "41.5 °C" },
      transformers: { title: "กลุ่มหม้อแปลงไฟฟ้ากำลัง T1–T4", kv: "230 / 115 / 69 kV", mw: "198.0 MW", temp: "54.2 °C" },
      cbank:        { title: "โซนชดเชยรีแอกทีฟ (C-Bank)", kv: "69.1 kV", mw: "+48.0 MVAR", temp: "36.4 °C" },
      gis:          { title: "อาคารควบคุมและสวิตช์เกียร์ GIS", kv: "115 / 69 kV", mw: "134.3 MW", temp: "25.4 °C" }
    }[zoneKey] || { title: "ลานไกหลัก 230kV (Main AIS)", kv: "231.4 kV", mw: "214.2 MW", temp: "41.5 °C" };

    document.getElementById("zoneTitle").textContent = info.title;
    document.getElementById("zoneKv").textContent = info.kv;
    document.getElementById("zoneMw").textContent = info.mw;
    document.getElementById("zoneTemp").textContent = info.temp;
  }

  function selectEquipment(eq) {
    selectedEqId = eq.id;
    document.getElementById("zoneInspector").classList.add("hidden");
    document.getElementById("eqInspector").classList.remove("hidden");

    const meta = equipCatalog[eq.type] || { name: eq.type, switchable: false };
    document.getElementById("eqTypeLabel").textContent = meta.name.toUpperCase();
    document.getElementById("inpTag").value = eq.tag || "";
    document.getElementById("inpKv").value = eq.kv || "230 kV";
    document.getElementById("inpBrand").value = eq.brand || "";

    const badge = document.getElementById("eqStatusBadge");
    badge.textContent = eq.isClosed ? "CLOSED" : "OPEN";
    badge.style.color = eq.isClosed ? "#fca5a5" : "#6ee7b7";
    badge.style.borderColor = eq.isClosed ? "#ef4444" : "#10b981";

    const mvarRow = document.getElementById("mvarRow");
    if (eq.type === "CBANK") {
      mvarRow.classList.remove("hidden");
      document.getElementById("inpMvar").value = eq.mvarRating || 24;
    } else {
      mvarRow.classList.add("hidden");
    }

    const bldCtrl = document.getElementById("buildingControls");
    if (eq.type === "BUILDING") {
      bldCtrl.classList.remove("hidden");
      document.getElementById("inpBldW").value = eq.bldW || 12;
      document.getElementById("inpBldD").value = eq.bldD || 16;
      document.getElementById("inpBldH").value = eq.bldH || 7.5;
      document.getElementById("inpBldRoof").value = eq.roofColor || "#10b981";
    } else {
      bldCtrl.classList.add("hidden");
    }

    const swCtrl = document.getElementById("switchControls");
    if (meta.switchable) {
      swCtrl.classList.remove("hidden");
      document.getElementById("btnSwClose").classList.toggle("active", !!eq.isClosed);
      document.getElementById("btnSwOpen").classList.toggle("active", !eq.isClosed);
    } else {
      swCtrl.classList.add("hidden");
    }
  }

  // Mode Reset Helper
  function exitAllModes() {
    placement.active = false;
    placement.type = null;
    placement.movingEqId = null;
    wireTool.active = false;
    wireTool.fromId = null;
    deleteTool.active = false;
    deleteTool.hoverEqId = null;
    deleteTool.hoverCustomWireIdx = -1;
    deleteTool.hoverLegacyWireIdx = -1;

    document.querySelectorAll(".equip-btn").forEach(b => b.classList.remove("active"));
    document.getElementById("btnWireMode").classList.remove("active");
    document.getElementById("btnDeleteMode").classList.remove("active");
    document.getElementById("placeBanner").style.display = "none";
  }

  // Main 3D Render Loop
  let lastFrameTime = performance.now();
  function renderFrame(now) {
    const dt = Math.min(0.05, (now - lastFrameTime) / 1000);
    lastFrameTime = now;
    const timeSec = now / 1000;

    if (cam.autoOrbit) {
      cam.yaw = (cam.yaw + dt * 0.25) % (Math.PI * 2);
    }

    // Update Compass UI
    const deg = ((Math.round((cam.yaw * 180) / Math.PI) % 360) + 360) % 360;
    const dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
    const dirLabel = dirs[Math.round(deg / 45) % 8];
    document.getElementById("headingText").textContent = `${deg}° ${dirLabel}`;
    document.getElementById("compassNeedle").style.transform = `rotate(${-deg}deg)`;

    const isNight = document.getElementById("chkNight").checked;
    const isThermal = document.getElementById("chkThermal").checked;
    const showFlow = document.getElementById("chkFlow").checked;
    const showLabels = document.getElementById("chkLabels").checked;

    // Sky Backdrop
    ctx.fillStyle = isNight ? "#040812" : "#0b1426";
    ctx.fillRect(0, 0, width, height);

    const basis = getCameraBasis();

    // 1. Draw Terrain, Roads & Buildings
    drawEnvironment(basis, isNight);

    // 2. Painter's Algorithm Depth Sort for 3D Assets
    const sortedAssets = customEquipments
      .map(eq => {
        const p = project3D(eq.x, 1, eq.z, basis);
        return { eq, depth: p ? p.depth : 9999 };
      })
      .sort((a, b) => b.depth - a.depth);

    sortedAssets.forEach(({ eq }) => {
      drawSingleEquipment(
        eq,
        basis,
        isNight,
        isThermal,
        eq.id === selectedEqId,
        deleteTool.active && deleteTool.hoverEqId === eq.id
      );
    });

    // 3. Draw Placement Ghost Preview
    if (placement.active) {
      const ghostType = placement.movingEqId
        ? (customEquipments.find(e => e.id === placement.movingEqId)?.type || "BKR")
        : placement.type;
      drawSingleEquipment(
        {
          x: placement.x,
          z: placement.z,
          rot: placement.rot,
          type: ghostType,
          kv: document.getElementById("defaultKv").value,
          isClosed: true,
          animProgress: 1
        },
        basis,
        isNight,
        false,
        true,
        false
      );
    }

    // 4. Draw Legacy Busbars & Custom 3-Phase Wires
    legacyConductors.forEach((lc, idx) => {
      draw3PhaseWire(
        lc.x1, lc.y, lc.z1,
        lc.x2, lc.y, lc.z2,
        lc.kv,
        true,
        showFlow,
        deleteTool.active && deleteTool.hoverLegacyWireIdx === idx,
        timeSec,
        basis
      );
    });

    customWires.forEach((w, idx) => {
      const a = customEquipments.find(e => e.id === w.fromId);
      const b = customEquipments.find(e => e.id === w.toId);
      if (!a || !b) return;
      const energized = a.isClosed && b.isClosed;
      draw3PhaseWire(
        a.x, getTerminalHeight(a), a.z,
        b.x, getTerminalHeight(b), b.z,
        w.kv || a.kv,
        energized,
        showFlow,
        deleteTool.active && deleteTool.hoverCustomWireIdx === idx,
        timeSec,
        basis
      );
    });

    // 5. Draw 3D Floating Tag & Brand Badges
    if (showLabels) {
      ctx.font = "600 10px sans-serif";
      ctx.textAlign = "center";
      sortedAssets.forEach(({ eq }) => {
        const topY = getTerminalHeight(eq) + 1.4;
        const p = project3D(eq.x, topY, eq.z, basis);
        if (!p || p.depth > 210) return;

        const label = eq.brand ? `${eq.tag} • ${eq.brand}` : eq.tag;
        const tw = ctx.measureText(label).width + 10;
        const bx = p.x - tw * 0.5;
        const by = p.y - 14;

        ctx.fillStyle = eq.id === selectedEqId ? "rgba(2, 132, 199, 0.92)" : "rgba(15, 23, 42, 0.82)";
        ctx.strokeStyle = kvColors[eq.kv] || "rgba(56, 189, 248, 0.5)";
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.roundRect(bx, by, tw, 16, 5);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = "#f8fafc";
        ctx.fillText(label, p.x, by + 11.5);
      });
    }

    requestAnimationFrame(renderFrame);
  }

  // Pointer & Orbit Controls
  let isDragging = false;
  let dragButton = 0;
  let downX = 0, downY = 0;
  let lastX = 0, lastY = 0;
  let movedDist = 0;

  canvas.addEventListener("contextmenu", e => e.preventDefault());

  canvas.addEventListener("pointerdown", e => {
    canvas.setPointerCapture(e.pointerId);
    isDragging = true;
    dragButton = e.button;
    downX = lastX = e.clientX;
    downY = lastY = e.clientY;
    movedDist = 0;
  });

  canvas.addEventListener("pointermove", e => {
    const dx = e.clientX - lastX;
    const dy = e.clientY - lastY;
    lastX = e.clientX;
    lastY = e.clientY;
    movedDist += Math.hypot(dx, dy);

    if (placement.active) {
      const g = screenToGround(e.clientX, e.clientY);
      placement.x = Math.round(g.x * 2) / 2;
      placement.z = Math.round(g.z * 2) / 2;
    }

    if (deleteTool.active) {
      const nearEq = findNearestEquipment(e.clientX, e.clientY);
      deleteTool.hoverEqId = nearEq ? nearEq.id : null;
      if (!nearEq) {
        const wHit = findNearestWire(e.clientX, e.clientY);
        deleteTool.hoverCustomWireIdx = wHit.customIdx;
        deleteTool.hoverLegacyWireIdx = wHit.legacyIdx;
      } else {
        deleteTool.hoverCustomWireIdx = -1;
        deleteTool.hoverLegacyWireIdx = -1;
      }
    }

    if (!isDragging) return;

    if (dragButton === 2 || e.shiftKey) {
      // Pan camera target
      const basis = getCameraBasis();
      const panSpeed = cam.dist * 0.0014;
      cam.targetX = Math.max(-90, Math.min(90, cam.targetX - dx * panSpeed * basis.rx + dy * panSpeed * basis.rz));
      cam.targetZ = Math.max(-70, Math.min(70, cam.targetZ - dx * panSpeed * basis.rz - dy * panSpeed * basis.rx));
    } else {
      // Full 360 Free Orbit
      cam.autoOrbit = false;
      document.getElementById("btnAutoOrbit").classList.remove("active");
      cam.yaw = (cam.yaw - dx * 0.0065) % (Math.PI * 2);
      cam.pitch = Math.max(0.08, Math.min(1.54, cam.pitch + dy * 0.006));
    }
  });

  canvas.addEventListener("pointerup", e => {
    isDragging = false;
    try { canvas.releasePointerCapture(e.pointerId); } catch (err) {}

    if (movedDist > 6) return; // Ignore drags

    // 1. Place or Move Equipment Mode
    if (placement.active) {
      const g = screenToGround(e.clientX, e.clientY);
      const gx = Math.round(g.x * 2) / 2;
      const gz = Math.round(g.z * 2) / 2;

      if (placement.movingEqId) {
        const targetEq = customEquipments.find(item => item.id === placement.movingEqId);
        if (targetEq) {
          pushUndoState();
          targetEq.x = gx;
          targetEq.z = gz;
          targetEq.rot = placement.rot;
          selectEquipment(targetEq);
          saveStorage();
          showToast(`ย้ายตำแหน่ง ${targetEq.tag} เรียบร้อย`);
        }
        exitAllModes();
        return;
      }

      pushUndoState();
      const kv = document.getElementById("defaultKv").value;
      const brand = document.getElementById("defaultBrand").value;
      const count = customEquipments.filter(item => item.type === placement.type).length + 1;
      const code = (equipCatalog[placement.type]?.code || placement.type).replace(/\s+/g, "");
      const newEq = {
        id: "eq_" + Date.now() + "_" + Math.floor(Math.random() * 999),
        type: placement.type,
        tag: `${code}-${count}`,
        kv: kv,
        brand: brand,
        isClosed: true,
        x: gx,
        z: gz,
        rot: placement.rot,
        animProgress: 1,
        mvarRating: placement.type === "CBANK" ? 24.0 : 0,
        bldW: placement.type === "BUILDING" ? 12 : undefined,
        bldD: placement.type === "BUILDING" ? 16 : undefined,
        bldH: placement.type === "BUILDING" ? 7.5 : undefined,
        roofColor: placement.type === "BUILDING" ? "#10b981" : undefined
      };
      customEquipments.push(newEq);
      updateAssetCounters();
      saveStorage();
      selectEquipment(newEq);
      showToast(`วางอุปกรณ์ ${newEq.tag} (${kv}) สำเร็จ`);
      return;
    }

    // 2. Interactive 3-Phase Wiring Mode
    if (wireTool.active) {
      const nearEq = findNearestEquipment(e.clientX, e.clientY);
      if (!nearEq) {
        showToast("กรุณาคลิกที่ตัวอุปกรณ์ต้นทางหรือปลายทาง");
        return;
      }
      if (!wireTool.fromId) {
        wireTool.fromId = nearEq.id;
        selectEquipment(nearEq);
        document.getElementById("placeBannerText").textContent =
          `ต้นทาง: ${nearEq.tag} → คลิกอุปกรณ์ปลายทางเพื่อเชื่อมสาย 3 เฟส (กด ESC เพื่อจบ)`;
      } else if (wireTool.fromId !== nearEq.id) {
        pushUndoState();
        customWires.push({
          id: "wire_" + Date.now(),
          fromId: wireTool.fromId,
          toId: nearEq.id,
          kv: nearEq.kv
        });
        updateAssetCounters();
        saveStorage();
        showToast(`เชื่อมต่อสายส่ง 3 เฟสถึง ${nearEq.tag} แล้ว`);
        wireTool.fromId = nearEq.id;
        document.getElementById("placeBannerText").textContent =
          `ต้นทางถัดไป: ${nearEq.tag} → คลิกอุปกรณ์ถัดไป หรือกด ESC เพื่อหยุดลากสาย`;
      }
      return;
    }

    // 3. Delete Mode (Assets & Conductors)
    if (deleteTool.active) {
      const nearEq = findNearestEquipment(e.clientX, e.clientY);
      if (nearEq) {
        pushUndoState();
        customEquipments = customEquipments.filter(item => item.id !== nearEq.id);
        customWires = customWires.filter(w => w.fromId !== nearEq.id && w.toId !== nearEq.id);
        if (selectedEqId === nearEq.id) selectZone("main_ais");
        updateAssetCounters();
        saveStorage();
        showToast(`ลบอุปกรณ์ ${nearEq.tag} แล้ว`);
        return;
      }
      const wHit = findNearestWire(e.clientX, e.clientY);
      if (wHit.customIdx >= 0) {
        pushUndoState();
        customWires.splice(wHit.customIdx, 1);
        updateAssetCounters();
        saveStorage();
        showToast("ลบเส้นสายส่ง 3 เฟสแล้ว");
        return;
      }
      if (wHit.legacyIdx >= 0) {
        pushUndoState();
        legacyConductors.splice(wHit.legacyIdx, 1);
        updateAssetCounters();
        saveStorage();
        showToast("ลบเส้นสายส่งเดิมแล้ว");
        return;
      }
      return;
    }

    // 4. Normal Selection Mode
    const clickedEq = findNearestEquipment(e.clientX, e.clientY);
    if (clickedEq) {
      selectEquipment(clickedEq);
    } else {
      selectZone("main_ais");
    }
  });

  canvas.addEventListener("wheel", e => {
    e.preventDefault();
    const zoomFactor = e.deltaY > 0 ? 1.08 : 0.92;
    cam.dist = Math.max(25, Math.min(340, cam.dist * zoomFactor));
  }, { passive: false });

  // Keyboard Shortcuts (Undo, Redo, Save, Rotate, Escape, Delete, Hide Panels)
  window.addEventListener("keydown", e => {
    if (e.target.tagName === "INPUT" || e.target.tagName === "SELECT") return;
    if (e.key === "h" || e.key === "H") {
      toggleAllPanels();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") {
      e.preventDefault();
      if (e.shiftKey) performRedo();
      else performUndo();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "y") {
      e.preventDefault();
      performRedo();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
      e.preventDefault();
      saveManualCheckpoint();
      return;
    }
    if (e.key === "r" || e.key === "R") {
      if (placement.active) {
        placement.rot = (placement.rot + Math.PI / 4) % (Math.PI * 2);
      } else if (selectedEqId) {
        const eq = customEquipments.find(item => item.id === selectedEqId);
        if (eq) {
          pushUndoState();
          eq.rot = (eq.rot + Math.PI / 4) % (Math.PI * 2);
          saveStorage();
        }
      }
    } else if (e.key === "Escape") {
      exitAllModes();
    } else if ((e.key === "Delete" || e.key === "Backspace") && selectedEqId) {
      const eq = customEquipments.find(item => item.id === selectedEqId);
      if (eq) {
        pushUndoState();
        customEquipments = customEquipments.filter(item => item.id !== eq.id);
        customWires = customWires.filter(w => w.fromId !== eq.id && w.toId !== eq.id);
        selectZone("main_ais");
        updateAssetCounters();
        saveStorage();
        showToast(`ลบอุปกรณ์ ${eq.tag} แล้ว`);
      }
    }
  });

  // Panel Collapse / Expand Controls
  const panelLeftEl = document.getElementById("panelLeft");
  const panelRightEl = document.getElementById("panelRight");
  const btnExpandLeft = document.getElementById("btnExpandLeft");
  const btnExpandRight = document.getElementById("btnExpandRight");
  const btnToggleAllPanels = document.getElementById("btnToggleAllPanels");

  function syncPanelToggleUI() {
    const leftCollapsed = panelLeftEl.classList.contains("collapsed");
    const rightCollapsed = panelRightEl.classList.contains("collapsed");
    btnExpandLeft.classList.toggle("show", leftCollapsed);
    btnExpandRight.classList.toggle("show", rightCollapsed);
    if (btnToggleAllPanels) {
      btnToggleAllPanels.textContent = (leftCollapsed && rightCollapsed) ? "◫ ขยายแถบเครื่องมือ" : "◫ ยุบแถบเครื่องมือ";
    }
  }

  function setLeftPanelCollapsed(collapsed) {
    panelLeftEl.classList.toggle("collapsed", collapsed);
    syncPanelToggleUI();
  }

  function setRightPanelCollapsed(collapsed) {
    panelRightEl.classList.toggle("collapsed", collapsed);
    syncPanelToggleUI();
  }

  function toggleAllPanels() {
    const bothCollapsed = panelLeftEl.classList.contains("collapsed") && panelRightEl.classList.contains("collapsed");
    setLeftPanelCollapsed(!bothCollapsed);
    setRightPanelCollapsed(!bothCollapsed);
  }

  document.getElementById("btnCollapseLeft").addEventListener("click", () => setLeftPanelCollapsed(true));
  btnExpandLeft.addEventListener("click", () => setLeftPanelCollapsed(false));
  document.getElementById("btnCollapseRight").addEventListener("click", () => setRightPanelCollapsed(true));
  btnExpandRight.addEventListener("click", () => setRightPanelCollapsed(false));
  btnToggleAllPanels.addEventListener("click", toggleAllPanels);

  // UI Button Bindings
  document.querySelectorAll(".equip-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const type = btn.dataset.type;
      const wasActive = placement.active && placement.type === type && !placement.movingEqId;
      exitAllModes();
      if (!wasActive) {
        placement.active = true;
        placement.type = type;
        btn.classList.add("active");
        document.getElementById("placeBannerText").textContent =
          `โหมดวาง ${equipCatalog[type]?.name || type} — คลิกบนลานสถานี (กด R หมุน, ESC ยกเลิก)`;
        document.getElementById("placeBanner").style.display = "flex";
      }
    });
  });

  document.getElementById("btnWireMode").addEventListener("click", () => {
    const wasActive = wireTool.active;
    exitAllModes();
    if (!wasActive) {
      wireTool.active = true;
      document.getElementById("btnWireMode").classList.add("active");
      document.getElementById("placeBannerText").textContent =
        "โหมดลากสายส่ง 3 เฟส — คลิกเลือกอุปกรณ์ต้นทาง";
      document.getElementById("placeBanner").style.display = "flex";
    }
  });

  document.getElementById("btnDeleteMode").addEventListener("click", () => {
    const wasActive = deleteTool.active;
    exitAllModes();
    if (!wasActive) {
      deleteTool.active = true;
      document.getElementById("btnDeleteMode").classList.add("active");
      document.getElementById("placeBannerText").textContent =
        "โหมดคลิกลบ — ชี้และคลิกที่อุปกรณ์ เสา หรือเส้นสายส่งเพื่อลบทิ้ง";
      document.getElementById("placeBanner").style.display = "flex";
    }
  });

  document.getElementById("btnCancelPlace").addEventListener("click", exitAllModes);

  document.getElementById("btnUndo").addEventListener("click", performUndo);
  document.getElementById("btnRedo").addEventListener("click", performRedo);
  document.getElementById("btnSaveSlot").addEventListener("click", saveManualCheckpoint);
  document.getElementById("btnLoadSlot").addEventListener("click", loadManualCheckpoint);

  document.getElementById("btnClearWires").addEventListener("click", () => {
    if (customWires.length === 0) return;
    pushUndoState();
    customWires = [];
    updateAssetCounters();
    saveStorage();
    showToast("ลบสายส่งที่ลากใหม่ทั้งหมดแล้ว");
  });

  document.getElementById("btnClearOldWires").addEventListener("click", () => {
    if (legacyConductors.length === 0) return;
    pushUndoState();
    legacyConductors = [];
    updateAssetCounters();
    saveStorage();
    showToast("ลบสายส่งเดิมทั้งหมดแล้ว");
  });

  // Quick Macro 1: Standard Bay (DS - BKR - DS - CT)
  document.getElementById("btnAddBay").addEventListener("click", () => {
    exitAllModes();
    pushUndoState();
    const kv = document.getElementById("defaultKv").value;
    const brand = document.getElementById("defaultBrand").value;
    const baseZ = -24 + Math.random() * 44;
    const bx = 34;
    const uid = Date.now();
    const items = [
      { id: `bay_${uid}_1`, type: "DS",     tag: `DS-${uid % 1000}A`,  kv, brand, isClosed: true, x: bx, z: baseZ,      rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `bay_${uid}_2`, type: "BKR",    tag: `BKR-${uid % 1000}`,  kv, brand, isClosed: true, x: bx, z: baseZ + 6,  rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `bay_${uid}_3`, type: "DS",     tag: `DS-${uid % 1000}B`,  kv, brand, isClosed: true, x: bx, z: baseZ + 12, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `bay_${uid}_4`, type: "CT_CVT", tag: `CT-${uid % 1000}`,   kv, brand, isClosed: true, x: bx, z: baseZ + 18, rot: 0, animProgress: 1, mvarRating: 0 }
    ];
    customEquipments.push(...items);
    customWires.push(
      { id: `w_${uid}_1`, fromId: items[0].id, toId: items[1].id, kv },
      { id: `w_${uid}_2`, fromId: items[1].id, toId: items[2].id, kv },
      { id: `w_${uid}_3`, fromId: items[2].id, toId: items[3].id, kv }
    );
    updateAssetCounters();
    saveStorage();
    selectEquipment(items[1]);
    showToast(`วางชุด Bay มาตรฐาน (${kv}) สำเร็จ`);
  });

  // Quick Macro 2: C-Bank Bay (DS - BKR - CBANK)
  document.getElementById("btnAddCBankBay").addEventListener("click", () => {
    exitAllModes();
    pushUndoState();
    const kv = document.getElementById("defaultKv").value;
    const brand = document.getElementById("defaultBrand").value;
    const bx = 36 + Math.random() * 8;
    const bz = -10 + Math.random() * 24;
    const uid = Date.now();
    const items = [
      { id: `cb_${uid}_1`, type: "DS",    tag: `DS-CB${uid % 100}`,  kv, brand, isClosed: true, x: bx, z: bz,      rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `cb_${uid}_2`, type: "BKR",   tag: `BKR-CB${uid % 100}`, kv, brand, isClosed: true, x: bx, z: bz + 6,  rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `cb_${uid}_3`, type: "CBANK", tag: `CAX-${uid % 100}`,   kv, brand, isClosed: true, x: bx, z: bz + 13, rot: 0, animProgress: 1, mvarRating: 36.0 }
    ];
    customEquipments.push(...items);
    customWires.push(
      { id: `wc_${uid}_1`, fromId: items[0].id, toId: items[1].id, kv },
      { id: `wc_${uid}_2`, fromId: items[1].id, toId: items[2].id, kv }
    );
    updateAssetCounters();
    saveStorage();
    selectEquipment(items[2]);
    showToast(`วางชุด C-Bank Bay (36 MVAR) สำเร็จ`);
  });

  // Quick Macro 3: Transmission Tower + Take-off Gantry + LA
  document.getElementById("btnAddTowerFeeder").addEventListener("click", () => {
    exitAllModes();
    pushUndoState();
    const kv = document.getElementById("defaultKv").value;
    const brand = document.getElementById("defaultBrand").value;
    const bz = -18 + Math.random() * 36;
    const uid = Date.now();
    const items = [
      { id: `tf_${uid}_1`, type: "TOWER",  tag: `TWR-${uid % 100}`, kv, brand: "EGAT Standard", isClosed: true, x: -74, z: bz, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `tf_${uid}_2`, type: "GANTRY", tag: `GNT-${uid % 100}`, kv, brand, isClosed: true, x: -58, z: bz, rot: 0, animProgress: 1, mvarRating: 0 },
      { id: `tf_${uid}_3`, type: "LA",     tag: `LA-${uid % 100}`,  kv, brand, isClosed: true, x: -50, z: bz, rot: Math.PI / 2, animProgress: 1, mvarRating: 0 }
    ];
    customEquipments.push(...items);
    customWires.push(
      { id: `wtf_${uid}_1`, fromId: items[0].id, toId: items[1].id, kv },
      { id: `wtf_${uid}_2`, fromId: items[1].id, toId: items[2].id, kv }
    );
    updateAssetCounters();
    saveStorage();
    selectEquipment(items[0]);
    showToast(`วางชุดเสาส่ง + Gantry รับสายส่ง (${kv}) สำเร็จ`);
  });

  // Inspector Input Listeners
  document.getElementById("inpTag").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq) {
      pushUndoState();
      eq.tag = e.target.value.trim() || eq.tag;
      saveStorage();
    }
  });

  document.getElementById("inpKv").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq) {
      pushUndoState();
      eq.kv = e.target.value;
      selectEquipment(eq);
      saveStorage();
    }
  });

  document.getElementById("inpBrand").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq) {
      pushUndoState();
      eq.brand = e.target.value.trim();
      saveStorage();
    }
  });

  document.getElementById("inpMvar").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.type === "CBANK") {
      pushUndoState();
      eq.mvarRating = Math.max(1, Number(e.target.value) || 24);
      updateAssetCounters();
      saveStorage();
    }
  });

  document.getElementById("inpBldW").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.type === "BUILDING") {
      pushUndoState();
      eq.bldW = Math.max(4, Math.min(60, Number(e.target.value) || 12));
      saveStorage();
    }
  });

  document.getElementById("inpBldD").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.type === "BUILDING") {
      pushUndoState();
      eq.bldD = Math.max(4, Math.min(80, Number(e.target.value) || 16));
      saveStorage();
    }
  });

  document.getElementById("inpBldH").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.type === "BUILDING") {
      pushUndoState();
      eq.bldH = Math.max(3, Math.min(30, Number(e.target.value) || 7.5));
      saveStorage();
    }
  });

  document.getElementById("inpBldRoof").addEventListener("change", e => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.type === "BUILDING") {
      pushUndoState();
      eq.roofColor = e.target.value;
      saveStorage();
    }
  });

  document.getElementById("btnSwClose").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && !eq.isClosed) {
      pushUndoState();
      eq.isClosed = true;
      selectEquipment(eq);
      updateAssetCounters();
      saveStorage();
      showToast(`สั่ง CLOSE (สับเข้า) ${eq.tag}`);
    }
  });

  document.getElementById("btnSwOpen").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq && eq.isClosed) {
      pushUndoState();
      eq.isClosed = false;
      selectEquipment(eq);
      updateAssetCounters();
      saveStorage();
      showToast(`สั่ง OPEN (ปลดออก) ${eq.tag}`);
    }
  });

  document.getElementById("btnEqWire").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (!eq) return;
    exitAllModes();
    wireTool.active = true;
    wireTool.fromId = eq.id;
    document.getElementById("btnWireMode").classList.add("active");
    document.getElementById("placeBannerText").textContent =
      `ต้นทาง: ${eq.tag} → คลิกอุปกรณ์ปลายทางเพื่อเชื่อมสาย 3 เฟส`;
    document.getElementById("placeBanner").style.display = "flex";
  });

  document.getElementById("btnEqMove").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (!eq) return;
    exitAllModes();
    placement.active = true;
    placement.movingEqId = eq.id;
    placement.rot = eq.rot;
    placement.x = eq.x;
    placement.z = eq.z;
    document.getElementById("placeBannerText").textContent =
      `กำลังย้าย ${eq.tag} — คลิกตำแหน่งใหม่บนลานสถานี (กด R เพื่อหมุน)`;
    document.getElementById("placeBanner").style.display = "flex";
  });

  document.getElementById("btnEqRot").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq) {
      pushUndoState();
      eq.rot = (eq.rot + Math.PI / 4) % (Math.PI * 2);
      saveStorage();
    }
  });

  document.getElementById("btnEqDel").addEventListener("click", () => {
    const eq = customEquipments.find(item => item.id === selectedEqId);
    if (eq) {
      pushUndoState();
      customEquipments = customEquipments.filter(item => item.id !== eq.id);
      customWires = customWires.filter(w => w.fromId !== eq.id && w.toId !== eq.id);
      selectZone("main_ais");
      updateAssetCounters();
      saveStorage();
      showToast(`ลบอุปกรณ์ ${eq.tag} แล้ว`);
    }
  });

  // Compass & Camera Presets
  document.getElementById("compassDial").addEventListener("click", () => {
    cam.yaw = 0;
    cam.autoOrbit = false;
    document.getElementById("btnAutoOrbit").classList.remove("active");
    showToast("หันมุมกล้องสู่ทิศเหนือ (0° N)");
  });

  document.getElementById("btnAutoOrbit").addEventListener("click", e => {
    cam.autoOrbit = !cam.autoOrbit;
    e.currentTarget.classList.toggle("active", cam.autoOrbit);
  });

  document.querySelectorAll(".cam-btn[data-cam]").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".cam-btn[data-cam]").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      const key = btn.dataset.cam;
      const p = camPresets[key];
      if (p) {
        cam.autoOrbit = false;
        document.getElementById("btnAutoOrbit").classList.remove("active");
        cam.targetX = p.tx;
        cam.targetZ = p.tz;
        cam.yaw = p.yaw;
        cam.pitch = p.pitch;
        cam.dist = p.dist;
      }
      if (!selectedEqId) selectZone(key);
    });
  });

  // Export, Import & Reset Factory
  document.getElementById("btnExport").addEventListener("click", () => {
    const payload = {
      substation: "Bangkok Noi Substation (EGAT)",
      exportedAt: new Date().toISOString(),
      equipments: customEquipments,
      wires: customWires,
      legacyConductors: legacyConductors
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "bangkoknoi_substation_3d_twin.json";
    a.click();
    URL.revokeObjectURL(url);
    showToast("ดาวน์โหลดไฟล์ผังสถานี JSON เรียบร้อย");
  });

  document.getElementById("btnImport").addEventListener("click", () => {
    document.getElementById("inpImportFile").click();
  });

  document.getElementById("inpImportFile").addEventListener("change", e => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = ev => {
      try {
        const parsed = JSON.parse(ev.target.result);
        if (!Array.isArray(parsed.equipments)) throw new Error("Invalid format");
        pushUndoState();
        customEquipments = parsed.equipments;
        customWires = Array.isArray(parsed.wires) ? parsed.wires : [];
        if (Array.isArray(parsed.legacyConductors)) {
          legacyConductors = parsed.legacyConductors;
        }
        selectZone("main_ais");
        updateAssetCounters();
        saveStorage();
        showToast(`นำเข้าผังสถานีจากไฟล์ ${file.name} สำเร็จ`);
      } catch (err) {
        showToast("ไฟล์ JSON ไม่ถูกต้อง ไม่สามารถนำเข้าได้");
      }
      e.target.value = "";
    };
    reader.readAsText(file);
  });

  document.getElementById("btnResetFactory").addEventListener("click", () => {
    exitAllModes();
    pushUndoState();
    seedLegacyAssetsAndConductors();
    updateAssetCounters();
    saveStorage();
    selectZone("main_ais");
    showToast("รีเซ็ตผังสถานีไฟฟ้าแรงสูงบางกอกน้อยกลับสู่ค่าเริ่มต้นแล้ว");
  });

  // Live Telemetry Ticker
  setInterval(() => {
    const load = (346 + Math.random() * 5.2).toFixed(1);
    const freq = (49.99 + Math.random() * 0.04).toFixed(2);
    document.getElementById("hudLoad").textContent = `${load} MW`;
    document.getElementById("hudFreq").textContent = `${freq} Hz`;
  }, 2400);

  // Initialize & Start 3D Loop
  loadStorage();
  refreshSavedTimestampLabel();
  updateHistoryButtons();
  selectZone("main_ais");
  requestAnimationFrame(renderFrame);
})();
</script>
</body>
</html>
