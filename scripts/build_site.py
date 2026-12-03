#!/usr/bin/env python3
"""
AI 产品雷达 — 静态网站生成器
浅色系设计，博客风格首页，表格归档
"""

import json
import os
import shutil
import urllib.parse
from datetime import datetime
from pathlib import Path

from _paths import BASE_DIR, DATA_DIR, REPORTS_DIR

SITE_DIR = BASE_DIR / "docs"
BASE_PATH = "/aI-product-daily-peport"


def rel(path, depth=0):
    """生成相对路径。depth=0 表示根目录页面，1 表示 products/ 子目录"""
    prefix = '../' * depth
    clean = path.lstrip('/')
    return f"{prefix}{clean}"


def home_href(depth=0):
    """生成首页目录链接，避免在导航里暴露 index.html。"""
    return '../' * depth if depth else './'


def load_products():
    products_file = DATA_DIR / "products.json"
    if products_file.exists():
        with open(products_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"products": []}


def load_daily_reports():
    daily_dir = REPORTS_DIR / "daily"
    reports = []
    if daily_dir.exists():
        for json_file in sorted(daily_dir.glob("*.json"), reverse=True):
            with open(json_file, 'r', encoding='utf-8') as f:
                reports.append(json.load(f))
    return reports


def load_weekly_reports():
    weekly_dir = REPORTS_DIR / "weekly"
    reports = []
    if weekly_dir.exists():
        for json_file in sorted(weekly_dir.glob("*.json"), reverse=True):
            with open(json_file, 'r', encoding='utf-8') as f:
                reports.append(json.load(f))
    return reports


def copy_assets():
    assets_dir = BASE_DIR / "assets"
    site_assets = SITE_DIR / "assets"
    if assets_dir.exists():
        if site_assets.exists():
            shutil.rmtree(site_assets)
        shutil.copytree(assets_dir, site_assets)


# ─── SVG Icons ────────────────────────────────────────────────────────

def icon(name):
    icons = {
        'radar': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a10 10 0 0 1 0 20"/><path d="M12 2a6 6 0 0 1 0 12"/><circle cx="12" cy="8" r="1" fill="currentColor"/></svg>',
        'arrow': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="M12 19l-7-7 7-7"/></svg>',
        'external': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>',
        'phone': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2" ry="2"/><line x1="12" y1="18" x2="12.01" y2="18"/></svg>',
        'target': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
        'bulb': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"/></svg>',
        'palette': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"/></svg>',
        'zap': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
        'chart': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
        'swords': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="14.5 17.5 3 6 3 3 6 3 17.5 14.5"/><line x1="13" y1="19" x2="19" y2="13"/><line x1="16" y1="16" x2="20" y2="20"/><line x1="19" y1="21" x2="21" y2="19"/><polyline points="14.5 6.5 18 3 21 3 21 6 17.5 9.5"/><line x1="5" y1="14" x2="9" y2="18"/><line x1="7" y1="17" x2="4" y2="20"/><line x1="3" y1="19" x2="5" y2="21"/></svg>',
        'inbox': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11L2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/></svg>',
        'github': '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>',
        'star': '<svg class="star-ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    }
    return icons.get(name, '')


# ─── 标星功能：共享 JS（详情页 + 首页 Modal 共用，基于 localStorage）────
STAR_JS = r"""
const STAR_KEY = 'ai_radar_starred';
function getStarredSlugs() {
  try { return JSON.parse(localStorage.getItem(STAR_KEY) || '[]'); } catch(e) { return []; }
}
function saveStarredSlugs(arr) {
  try { localStorage.setItem(STAR_KEY, JSON.stringify(arr)); } catch(e) {}
}
function isStarred(slug) {
  if (!slug) return false;
  return getStarredSlugs().indexOf(String(slug).toLowerCase()) !== -1;
}
function toggleStar(btn) {
  const slug = (btn.getAttribute('data-slug') || '').toLowerCase();
  if (!slug) return;
  let arr = getStarredSlugs();
  const idx = arr.indexOf(slug);
  const nowStarred = idx === -1;
  if (nowStarred) { arr.push(slug); } else { arr.splice(idx, 1); }
  saveStarredSlugs(arr);
  refreshStarButton(btn);
  updateStarBadges();
  window.dispatchEvent(new CustomEvent('star-changed', { detail: { slug: slug, starred: nowStarred } }));
}
function refreshStarButton(btn) {
  if (!btn || !btn.classList || !btn.classList.contains('btn-star')) return;
  const slug = (btn.getAttribute('data-slug') || '').toLowerCase();
  const starred = isStarred(slug);
  if (starred) {
    btn.classList.add('is-starred');
    btn.setAttribute('aria-pressed', 'true');
  } else {
    btn.classList.remove('is-starred');
    btn.setAttribute('aria-pressed', 'false');
  }
  const lbl = btn.querySelector('.star-label');
  if (lbl) lbl.textContent = starred ? '已标星' : '标星';
}
function updateStarBadges() {
  const count = getStarredSlugs().length;
  document.querySelectorAll('.star-count-badge').forEach(el => {
    el.textContent = count > 0 ? String(count) : '';
    el.style.display = count > 0 ? '' : 'none';
  });
}
function initStarButtons(root) {
  (root || document).querySelectorAll('.btn-star[data-slug]').forEach(btn => {
    refreshStarButton(btn);
  });
}
document.addEventListener('DOMContentLoaded', function() {
  updateStarBadges();
  initStarButtons(document);
});
"""


# ─── Modal 核心（产品详情弹窗，供星标页等列表页复用）─────────────────
MODAL_CORE_JS = r"""
// Modal 状态与核心函数（变量名与首页一致，保证 Modal HTML 的 onclick 可用）
let modal, modalBody, modalTitle, isModalOpen = false, lastListUrl = null;

function _ensureModalRefs() {
  if (!modal) {
    modal = document.getElementById('product-modal');
    modalBody = document.getElementById('modal-body');
    modalTitle = document.getElementById('modal-title');
  }
}

function rebaseModalUrls(root, baseUrl) {
  let adjustedBase = baseUrl;
  try {
    const urlObj = new URL(baseUrl);
    if (urlObj.pathname.startsWith('/products/') || urlObj.pathname.startsWith('/weekly/')) {
      adjustedBase = urlObj.origin + '/';
    }
  } catch (e) {}
  root.querySelectorAll('[src]').forEach(el => {
    const value = el.getAttribute('src');
    if (value && !value.startsWith('http') && !value.startsWith('data:')) {
      el.setAttribute('src', new URL(value, adjustedBase).href);
    }
  });
  root.querySelectorAll('[href]').forEach(el => {
    const value = el.getAttribute('href');
    if (value && !value.startsWith('http') && !value.startsWith('#') && !value.startsWith('mailto:')) {
      el.setAttribute('href', new URL(value, adjustedBase).href);
    }
  });
}

async function openProductModal(detailUrl, name, updateHistory = true) {
  _ensureModalRefs();
  const absoluteUrl = new URL(detailUrl, window.location.origin + '/').href;
  detailUrl = absoluteUrl;
  modalTitle.textContent = name;
  modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>';
  modal.classList.add('active');
  document.body.style.overflow = 'hidden';
  isModalOpen = true;
  if (updateHistory) {
    lastListUrl = window.location.href;
    history.pushState({ productModal: true, url: detailUrl }, '', detailUrl);
  }
  try {
    const resp = await fetch(detailUrl);
    if (!resp.ok) throw new Error('HTTP ' + resp.status);
    const html = await resp.text();
    const parser = new DOMParser();
    const doc = parser.parseFromString(html, 'text/html');
    const detailContent = doc.querySelector('#product-detail-content');
    if (detailContent) {
      rebaseModalUrls(detailContent, new URL(detailUrl, window.location.href).href);
      modalBody.replaceChildren(detailContent);
      if (typeof initStarButtons === 'function') initStarButtons(modalBody);
      if (typeof Fancybox !== 'undefined') {
        Fancybox.bind(modalBody, '[data-fancybox]', { Thumbs: false, parentEl: document.body });
      }
    } else {
      throw new Error('详情主体不存在');
    }
  } catch (err) {
    modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载失败，请<a href="' + detailUrl + '" style="color:var(--c-accent);font-weight:600">打开详情页</a></div>';
  }
  modal.scrollTop = 0;
}

function closeProductModal(updateHistory = true) {
  if (!isModalOpen) return;
  _ensureModalRefs();
  modal.classList.remove('active');
  document.body.style.overflow = '';
  isModalOpen = false;
  if (typeof Fancybox !== 'undefined') {
    try { Fancybox.close(); } catch(e) {}
  }
  if (updateHistory && lastListUrl) {
    history.pushState({}, '', lastListUrl);
    lastListUrl = null;
  }
}

function _isFancyboxOpen() {
  return document.querySelector('.fancybox__container') !== null;
}

// 遮罩点击关闭
document.addEventListener('click', function(e) {
  _ensureModalRefs();
  if (e.target === modal) closeProductModal();
});

// ESC 关闭
document.addEventListener('keydown', function(e) {
  _ensureModalRefs();
  if (e.key === 'Escape' && modal.classList.contains('active')) {
    if (_isFancyboxOpen()) return;
    closeProductModal();
  }
});

// 浏览器前进/后退
window.addEventListener('popstate', function(e) {
  _ensureModalRefs();
  if (e.state && e.state.productModal) {
    const detailUrl = e.state.url;
    const name = detailUrl.split('/').pop().replace('.html', '');
    openProductModal(detailUrl, decodeURIComponent(name), false);
  } else if (isModalOpen) {
    closeProductModal(false);
  }
});

// 页面加载时检查 URL 是否为产品详情页（深度链接）
(function() {
  _ensureModalRefs();
  const path = window.location.pathname;
  const match = path.match(/\/products\/([a-z0-9-]+)\.html$/i);
  if (match && window.matchMedia('(min-width: 769px)').matches) {
    const slug = match[1];
    openProductModal(window.location.href, slug, false);
  }
})();
"""


# ─── Modal 样式与 HTML（共享）─────────────────────────────────────────
MODAL_CSS = """
    .product-modal-overlay { display:none; position:fixed; inset:0; z-index:9000; background:rgba(0,0,0,.5); backdrop-filter:blur(4px); overflow-y:auto; -webkit-overflow-scrolling:touch; }
    .product-modal-overlay.active { display:block; }
    .product-modal-container { position:relative; max-width:1120px; width:90%; margin:40px auto; min-height:auto; background:var(--c-bg); border-radius:var(--radius-lg); box-shadow:0 8px 32px rgba(0,0,0,.2); overflow:hidden; }
    .product-modal-close { position:sticky; top:0; z-index:10; display:flex; align-items:center; justify-content:space-between; padding:12px 16px; background:var(--c-surface); border-bottom:1px solid var(--c-border); }
    .product-modal-close button { background:none; border:none; cursor:pointer; font-size:1rem; color:var(--c-text-2); padding:4px 8px; }
    .product-modal-close .title { font-weight:600; font-size:.9rem; color:var(--c-text); }
    .product-modal-body { padding:0; }
    .fancybox__container { z-index:10000; }
"""

MODAL_HTML = """  <div class="product-modal-overlay" id="product-modal">
    <div class="product-modal-container">
      <div class="product-modal-close">
        <span class="title" id="modal-title"></span>
        <button onclick="closeProductModal()" aria-label="关闭">✕ 关闭</button>
      </div>
      <div class="product-modal-body" id="modal-body">
        <div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>
      </div>
    </div>
  </div>"""


# ─── CSS ──────────────────────────────────────────────────────────────

def generate_css():
    css = r"""@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap');

:root {
  --c-bg:       #f8f9fb;
  --c-surface:  #ffffff;
  --c-border:   #e5e7eb;
  --c-border-l: #f0f1f3;
  --c-text:     #111827;
  --c-text-2:   #4b5563;
  --c-text-3:   #9ca3af;
  --c-accent:   #4f46e5;
  --c-accent-l: #eef2ff;
  --c-accent-d: #3730a3;
  --c-tag-bg:   #f3f4f6;
  --c-green:    #059669;
  --c-amber:    #d97706;
  --shadow-sm:  0 1px 2px rgba(0,0,0,.04);
  --shadow-md:  0 2px 8px rgba(0,0,0,.06);
  --shadow-lg:  0 8px 24px rgba(0,0,0,.08);
  --radius:     8px;
  --radius-lg:  12px;
  --ease:       cubic-bezier(.16,1,.3,1);
}

*, *::before, *::after { margin:0; padding:0; box-sizing:border-box; }

html { scroll-behavior:smooth; -webkit-font-smoothing:antialiased; }

body {
  font-family: 'Noto Sans SC', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  background: var(--c-bg);
  color: var(--c-text);
  line-height: 1.7;
  font-size: 15px;
}

a { color: inherit; text-decoration: none; }
img { display:block; max-width:100%; }

/* ─── Layout ─── */
.container { max-width:1120px; margin:0 auto; padding:0 24px; }
.container-wide { max-width:1120px; margin:0 auto; padding:0 24px; }

/* ─── Header ─── */
.site-header {
  position:sticky; top:0; z-index:50;
  background:rgba(255,255,255,.85);
  backdrop-filter:blur(12px);
  border-bottom:1px solid var(--c-border);
}
.site-header .container-wide {
  display:flex; align-items:center; justify-content:space-between;
  height:56px;
}
.site-logo {
  display:flex; align-items:center; gap:8px;
  font-weight:700; font-size:1rem; color:var(--c-text);
}
.site-logo svg { color:var(--c-accent); }
.site-nav { display:flex; gap:4px; }
.site-nav a {
  padding:6px 14px; border-radius:6px; font-size:.875rem;
  font-weight:500; color:var(--c-text-2);
  transition:all .15s var(--ease);
}
.site-nav a:hover { color:var(--c-text); background:var(--c-accent-l); }
.site-nav a.active { color:var(--c-accent); background:var(--c-accent-l); }
/* 星标导航项 */
.nav-starred { display:inline-flex; align-items:center; gap:5px; position:relative; }
.nav-starred .nav-label { font-size:.875rem; }
.nav-starred .star-ic { width:15px; height:15px; }
.nav-starred.active { color:var(--c-accent); background:var(--c-accent-l); box-shadow: inset 0 0 0 1px var(--c-accent); }
.nav-starred.active .star-ic { fill:var(--c-accent); }
.star-count-badge { display:none; min-width:18px; height:18px; padding:0 5px; border-radius:9px; background:var(--c-amber); color:#fff; font-size:.65rem; font-weight:700; line-height:18px; text-align:center; }

/* ─── Hero ─── */
.hero {
  padding:48px 0 40px;
  border-bottom:1px solid var(--c-border);
  margin-bottom:40px;
}
.hero h1 {
  font-size:clamp(1.75rem,4vw,2.25rem);
  font-weight:700; letter-spacing:-.02em;
  line-height:1.25; margin-bottom:8px;
}
.hero p { color:var(--c-text-2); font-size:1rem; margin-bottom:20px; }
.hero-stats {
  display:flex; gap:24px;
}
.hero-stat { display:flex; align-items:baseline; gap:6px; }
.hero-stat strong { font-size:1.25rem; font-weight:700; color:var(--c-accent); }
.hero-stat span { font-size:.8rem; color:var(--c-text-3); }

/* ─── Blog Feed ─── */
.blog-feed { padding-bottom:60px; }

.blog-post {
  margin-bottom:48px;
  padding-bottom:40px;
  border-bottom:1px solid var(--c-border-l);
}
.blog-post:last-child { border-bottom:none; margin-bottom:0; }

/* ─── 加载更多 ─── */
.feed-more-wrap {
  display:flex; flex-direction:column; align-items:center; gap:10px;
  padding:8px 0 60px;
}
.feed-more-wrap[hidden] { display:none; }
.feed-more-btn {
  font:inherit; font-size:.9rem; font-weight:600;
  color:var(--c-text); background:var(--c-surface);
  border:1px solid var(--c-border); border-radius:8px;
  padding:11px 34px; cursor:pointer;
  transition:all .15s var(--ease);
}
.feed-more-btn:hover:not(:disabled) {
  color:var(--c-accent); border-color:var(--c-accent); background:var(--c-accent-l);
}
.feed-more-btn:disabled { opacity:.6; cursor:default; }
.feed-more-status { font-size:.8rem; color:var(--c-text-3); min-height:1em; }
.feed-more-status.error { color:var(--c-accent); }

.blog-post-header {
  margin-bottom:24px;
  display:flex; align-items:center; gap:14px;
}
.blog-post-header::after {
  content:''; flex:1; height:1px; background:var(--c-border-l);
}
.blog-post-date {
  font-size:.75rem; font-weight:600; color:var(--c-text-3);
  text-transform:uppercase; letter-spacing:.06em;
}
.blog-post-title {
  font-size:1.25rem; font-weight:700; color:var(--c-text);
}
.blog-post-title .count {
  font-weight:400; color:var(--c-text-3); font-size:.9rem;
}
.day-post-title {
  display:flex; align-items:center; gap:10px;
  font-size:1.75rem;
  line-height:1.2;
}
.day-post-title .count {
  padding:3px 9px;
  border:1px solid var(--c-border);
  border-radius:6px;
  background:var(--c-surface);
  font-weight:600; color:var(--c-text-3); font-size:.8rem;
}

/* ─── Product Entry (blog item) ─── */
.product-entry {
  display:flex; gap:16px; padding:16px;
  background:var(--c-surface);
  border:1px solid var(--c-border);
  border-radius:var(--radius);
  margin-bottom:12px;
  transition:all .2s var(--ease);
  cursor:pointer;
}
.product-entry:hover {
  border-color:var(--c-accent);
  box-shadow:var(--shadow-md);
  transform:translateY(-1px);
}
.product-entry:last-child { margin-bottom:0; }

.entry-thumb {
  width:72px; height:72px; flex-shrink:0;
  border-radius:6px; overflow:hidden;
  background:var(--c-tag-bg);
  display:flex; align-items:center; justify-content:center;
}
.entry-thumb img { width:100%; height:100%; object-fit:cover; }
.entry-thumb .ph {
  width:32px; height:32px; border-radius:6px;
  background:linear-gradient(135deg,var(--c-accent),#818cf8);
  opacity:.3;
}

.entry-body { flex:1; min-width:0; }
.entry-name {
  font-size:.95rem; font-weight:600; margin-bottom:4px;
  color:var(--c-text); line-height:1.4;
}
.entry-desc {
  font-size:.8rem; color:var(--c-text-2); line-height:1.6;
  margin-bottom:8px;
  display:-webkit-box; -webkit-line-clamp:2;
  -webkit-box-orient:vertical; overflow:hidden;
}
.entry-meta { display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
.entry-score {
  font-size:1.1rem; font-weight:800; color:var(--c-accent);
  min-width:28px; text-align:center;
}
.entry-tags { display:flex; gap:4px; }
.tag {
  font-size:.65rem; padding:2px 7px; border-radius:4px;
  background:var(--c-tag-bg); color:var(--c-text-3);
  font-weight:500;
}

/* ─── Product Detail ─── */
.back-link {
  display:inline-flex; align-items:center; gap:6px;
  font-size:.85rem; font-weight:500; color:var(--c-text-3);
  padding:8px 0; margin-bottom:20px;
  transition:color .15s;
}
.back-link:hover { color:var(--c-accent); }

.detail-card {
  background:var(--c-surface);
  border:1px solid var(--c-border);
  border-radius:var(--radius-lg);
  overflow:hidden;
}
.detail-hero {
  padding:32px;
  border-bottom:1px solid var(--c-border);
}
.detail-hero .entry-meta { margin-bottom:16px; }
.detail-title {
  font-size:1.75rem; font-weight:700;
  letter-spacing:-.02em; line-height:1.3; margin-bottom:8px;
}
.detail-subtitle {
  color:var(--c-text-2); font-size:.95rem;
  line-height:1.7; margin-bottom:20px;
}
.detail-actions { display:flex; gap:12px; align-items:center; flex-wrap:wrap; }
.detail-score-badge {
  font-size:2rem; font-weight:800; color:var(--c-accent);
  line-height:1;
}
.btn {
  display:inline-flex; align-items:center; gap:6px;
  padding:8px 16px; border-radius:6px;
  font-weight:600; font-size:.85rem;
  transition:all .15s var(--ease);
  cursor:pointer; border:none;
}
.btn-primary { background:var(--c-accent-l); color:var(--c-accent); }
.btn-primary:hover { background:var(--c-accent); color:#fff; }
.btn-ghost { background:transparent; color:var(--c-text-2); border:1px solid var(--c-border); }
.btn-ghost:hover { border-color:var(--c-accent); color:var(--c-accent); }
/* 标星按钮 */
.btn-star { gap:6px; }
.btn-star .star-ic { transition: fill .15s var(--ease), transform .15s var(--ease); }
.btn-star:hover .star-ic { transform: scale(1.15); }
.btn-star.is-starred { color:var(--c-amber); border-color:var(--c-amber); background:#fffbeb; }
.btn-star.is-starred .star-ic { fill:var(--c-amber); }
.btn-star.is-starred:hover { background:#fef3c7; }

.detail-body {
  display:grid; grid-template-columns:1fr 300px;
}
.detail-main { padding:32px; }
.detail-aside {
  padding:32px 24px;
  background:var(--c-bg);
  border-left:1px solid var(--c-border);
}

.section { margin-bottom:32px; }
.section:last-child { margin-bottom:0; }
.section-title {
  display:flex; align-items:center; gap:8px;
  font-size:.95rem; font-weight:600; margin-bottom:12px;
  color:var(--c-text);
}
.section-title .ic {
  width:28px; height:28px; border-radius:6px;
  display:flex; align-items:center; justify-content:center;
  background:var(--c-accent-l); color:var(--c-accent);
  flex-shrink:0;
}
.section p { color:var(--c-text-2); line-height:1.8; font-size:.9rem; }

.use-case-list { list-style:none; }
.use-case-list li {
  padding:8px 0; border-bottom:1px solid var(--c-border-l);
  color:var(--c-text-2); font-size:.9rem;
  display:flex; align-items:flex-start; gap:8px;
}
.use-case-list li:last-child { border-bottom:none; }
.use-case-list li::before {
  content:''; width:5px; height:5px; border-radius:50%;
  background:var(--c-accent); flex-shrink:0; margin-top:8px;
}

.competitor-card {
  padding:14px; background:var(--c-surface);
  border:1px solid var(--c-border); border-radius:var(--radius);
  margin-bottom:10px;
}
.competitor-card:last-child { margin-bottom:0; }
.competitor-name { font-weight:600; font-size:.9rem; margin-bottom:2px; }
.competitor-name a { color:var(--c-accent); }
.competitor-name a:hover { text-decoration:underline; }
.competitor-desc { color:var(--c-text-3); font-size:.8rem; }

.aside-block { margin-bottom:24px; }
.aside-block:last-child { margin-bottom:0; }
.aside-label {
  font-size:.7rem; font-weight:600; text-transform:uppercase;
  letter-spacing:.06em; color:var(--c-text-3); margin-bottom:10px;
}
.screenshot-img {
  border-radius:var(--radius); overflow:hidden;
  border:1px solid var(--c-border); margin-bottom:8px;
  cursor:pointer; transition: box-shadow .2s;
}
.screenshot-img:hover { box-shadow: var(--shadow-md); }
a[data-fancybox] { display:block; text-decoration:none; }
.aside-tags { display:flex; flex-wrap:wrap; gap:6px; }
.meta-row {
  display:flex; justify-content:space-between;
  padding:8px 0; border-bottom:1px solid var(--c-border-l);
  font-size:.85rem;
}
.meta-row:last-child { border-bottom:none; }
.meta-row .label { color:var(--c-text-3); }
.meta-row .value { color:var(--c-text-2); font-weight:500; }

.source-links { display:flex; flex-direction:column; gap:6px; }
.source-link {
  display:inline-flex; align-items:center; gap:6px;
  font-size:.85rem; color:var(--c-accent); font-weight:500;
  padding:4px 0; transition:color .15s;
}
.source-link:hover { color:var(--c-accent-d); }

/* ─── Weekly Deep Dive ─── */
.weekly-reference {
  display:flex; align-items:center; justify-content:space-between; gap:12px;
  padding:14px 16px; margin-bottom:20px;
  background:var(--c-accent-l);
  border:1px solid var(--c-border);
  border-radius:var(--radius);
  color:var(--c-text-2); font-size:.88rem;
}
.weekly-reference a {
  display:inline-flex; align-items:center; gap:6px;
  color:var(--c-accent); font-weight:600;
}
.weekly-reference a:hover { color:var(--c-accent-d); }
.weekly-metric-grid {
  display:grid; grid-template-columns:repeat(3,1fr); gap:10px;
  margin-bottom:24px;
}
.weekly-metric {
  padding:12px; background:var(--c-bg);
  border:1px solid var(--c-border-l);
  border-radius:var(--radius);
}
.weekly-metric strong {
  display:block; font-size:1.25rem; color:var(--c-accent);
  line-height:1.2; margin-bottom:2px;
}
.weekly-metric span { font-size:.75rem; color:var(--c-text-3); }

/* ─── Archive Table ─── */
.archive-wrap {
  background:var(--c-surface);
  border:1px solid var(--c-border);
  border-radius:var(--radius-lg);
  overflow:hidden;
}
.archive-table { width:100%; border-collapse:collapse; }
.archive-table th {
  text-align:left; font-size:.7rem; font-weight:600;
  text-transform:uppercase; letter-spacing:.06em;
  color:var(--c-text-3); padding:12px 20px;
  background:var(--c-bg); border-bottom:1px solid var(--c-border);
}
.archive-table td {
  padding:14px 20px; border-bottom:1px solid var(--c-border-l);
  font-size:.9rem; vertical-align:top;
}
.archive-table tr:last-child td { border-bottom:none; }
.archive-table tr:hover td { background:var(--c-accent-l); }
.archive-date {
  white-space:nowrap; font-weight:600;
  color:var(--c-accent); width:110px;
}
.archive-products { color:var(--c-text-2); line-height:1.8; }
.archive-products a {
  color:var(--c-text); font-weight:500;
  transition:color .15s;
}
.archive-products a:hover { color:var(--c-accent); }
.archive-count {
  width:50px; text-align:center;
  color:var(--c-text-3); font-weight:600;
}

/* ─── Empty State ─── */
.empty {
  text-align:center; padding:80px 24px;
  color:var(--c-text-3);
}
.empty-icon {
  width:56px; height:56px; margin:0 auto 16px;
  border-radius:50%; background:var(--c-tag-bg);
  display:flex; align-items:center; justify-content:center;
  color:var(--c-text-3);
}
.empty h2 { font-size:1.1rem; color:var(--c-text-2); margin-bottom:4px; }
.empty p { font-size:.9rem; }

/* ─── Footer ─── */
.site-footer {
  border-top:1px solid var(--c-border);
  padding:24px 0; text-align:center;
  color:var(--c-text-3); font-size:.8rem;
}
.footer-links {
  display:flex; justify-content:center; gap:20px;
  margin-bottom:8px;
}
.footer-links a {
  color:var(--c-text-2); font-size:.85rem;
  transition:color .15s;
}
.footer-links a:hover { color:var(--c-accent); }

/* ─── Responsive: iPhone 16 (393px) + Desktop (1280px) ─── */
/* 默认样式 = iPhone 16 */
.detail-body { grid-template-columns:1fr; }
.detail-aside { border-top:1px solid var(--c-border); }
.hero { padding:32px 0 28px; margin-bottom:28px; }
.hero-stats { gap:16px; }
.product-entry { gap:12px; padding:12px; }
.entry-thumb { width:56px; height:56px; }
.blog-post { margin-bottom:32px; padding-bottom:28px; }
.detail-hero { padding:24px; }
.detail-main { padding:24px; }
.detail-aside { padding:24px; }
.detail-title { font-size:1.4rem; }
.archive-table th, .archive-table td { padding:10px 14px; }
.archive-date { width:90px; font-size:.8rem; }
.container { padding:0 16px; }
.container-wide { padding:0 16px; }
.site-header .container-wide { height:48px; }
.site-nav a { padding:5px 10px; font-size:.8rem; }

/* 桌面 ≥768px（适配 1280px） */
@media (min-width:768px) {
  .container { padding:0 24px; }
  .container-wide { padding:0 24px; }
  .site-header .container-wide { height:56px; }
  .site-nav a { padding:6px 14px; font-size:.875rem; }
  .hero { padding:48px 0 40px; margin-bottom:40px; }
  .hero-stats { gap:24px; }
  .product-entry { gap:16px; padding:16px; }
  .entry-thumb { width:72px; height:72px; }
  .blog-post { margin-bottom:48px; padding-bottom:40px; }
  .detail-hero { padding:32px; }
  .detail-main { padding:32px; }
  .detail-aside { padding:32px 24px; border-top:none; border-left:1px solid var(--c-border); }
  .detail-body { grid-template-columns:1fr 340px; }
  .detail-title { font-size:1.75rem; }
  .archive-table th, .archive-table td { padding:14px 20px; }
  .archive-date { width:110px; font-size:.9rem; }
}
@media (max-width:767px) {
  .weekly-reference { display:block; }
  .weekly-reference a { margin-top:8px; }
  .weekly-metric-grid { grid-template-columns:1fr; }
}
"""
    css_file = SITE_DIR / "styles.css"
    css_file.parent.mkdir(parents=True, exist_ok=True)
    with open(css_file, 'w', encoding='utf-8') as f:
        f.write(css)


# ─── Header / Footer fragments ────────────────────────────────────────

def header_html(active='', depth=0):
    nav_items = [
        (home_href(depth), '每日简报', 'daily'),
        ('weekly.html', '每周深度', 'weekly'),
        ('archive.html', '归档', 'archive'),
        ('starred.html', '星标', 'starred'),
    ]
    nav = ''
    for href, label, key in nav_items:
        href_attr = href if href.startswith('.') else rel(href, depth)
        if key == 'starred':
            cls = ' class="nav-starred active"' if active == 'starred' else ' class="nav-starred"'
            nav += f'<a href="{href_attr}"{cls}>{icon("star")}<span class="nav-label">{label}</span><span class="star-count-badge"></span></a>'
        else:
            cls = ' class="active"' if active == key else ''
            nav += f'<a href="{href_attr}"{cls}>{label}</a>'
    nav += f'<a href="https://github.com/terranc/aI-product-daily-peport" target="_blank">{icon("github")}</a>'

    return f"""<header class="site-header">
  <div class="container-wide">
    <a href="{home_href(depth)}" class="site-logo">{icon("radar")} AI 产品雷达</a>
    <nav class="site-nav">{nav}</nav>
  </div>
</header>"""


def footer_html(depth=0):
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-links">
      <a href="{rel("archive.html", depth)}">历史归档</a>
      <a href="https://github.com/terranc/aI-product-daily-peport" target="_blank">GitHub</a>
    </div>
    <p>AI 产品雷达 · 自动化 AI 产品发现与分析</p>
  </div>
</footer>"""


def render_product_detail_content(prd, depth=0):
    a = prd.get('analysis', {})
    score = a.get('score', 0)
    tags = prd.get('tags', [])
    tags_h = ''.join(f'<a href="{rel(f"tags.html?tag={t}", depth)}" class="tag">{t}</a>' for t in tags)

    use_cases = a.get('useCases', [])
    uc_h = ''.join(f'<li>{c}</li>' for c in use_cases)

    competitors = a.get('competitors', [])
    comp_h = ''
    for c in competitors:
        comp_h += f"""<div class="competitor-card">
              <div class="competitor-name"><a href="{c.get('url','#')}" target="_blank">{c.get('name','')}</a></div>
              <div class="competitor-desc">{c.get('comparison','')}</div>
            </div>"""

    screenshot = prd.get('screenshotUrl', '')
    app_ss = prd.get('appStoreScreenshots', [])
    ss_h = ''
    img_src = rel(screenshot, depth) if screenshot else ''
    if screenshot and os.path.exists(img_src):
        # 本地网站截图，用相对路径
        ss_h += f'<a href="{img_src}" data-fancybox="gallery" data-caption="{prd["name"]}"><div class="screenshot-img"><img src="{img_src}" alt="{prd["name"]}" loading="lazy"></div></a>'
    for s in app_ss:
        # App Store 截图是远程 URL，直接引用
        ss_h += f'<a href="{s}" data-fancybox="gallery" data-caption="App Store 截图"><div class="screenshot-img"><img src="{s}" alt="App Store 截图" loading="lazy"></div></a>'

    # 数据来源链接
    raw = prd.get('rawData', {})
    source_links = []
    channel_labels = {'hackernews': 'Hacker News', 'reddit': 'Reddit', 'twitter': 'Twitter', 'github': 'GitHub'}

    # 优先使用报告中的 sourceUrl 字段
    source_url = prd.get('sourceUrl', '')
    if source_url:
        channels = prd.get('sourceChannels', [])
        ch = channels[0] if channels else 'website'
        label = channel_labels.get(ch, ch)
        source_links.append(f'<a href="{source_url}" target="_blank" class="source-link">{icon("external")} {label}</a>')
    else:
        # 回退到 rawData 中的链接
        for ch in prd.get('sourceChannels', []):
            label = channel_labels.get(ch, ch)
            if ch == 'hackernews':
                url = raw.get('hn_url') or raw.get('source_url', '')
            elif ch == 'reddit':
                url = raw.get('redditUrl') or raw.get('source_url', '')
            elif ch == 'twitter':
                url = raw.get('twitterUrl') or raw.get('source_url', '')
            else:
                url = raw.get('source_url') or raw.get('url', '')
            if url:
                source_links.append(f'<a href="{url}" target="_blank" class="source-link">{icon("external")} {label}</a>')
    source_h = ''.join(source_links) if source_links else '<span style="color:var(--c-text-3);font-size:.85rem">暂无</span>'

    url = prd.get('url') or prd.get('homepage', '')
    btn_web = f'<a href="{url}" target="_blank" class="btn btn-primary">{icon("external")} 访问官网</a>' if url else ''
    btn_app = f'<a href="{prd["appStoreUrl"]}" target="_blank" class="btn btn-ghost">{icon("phone")} App Store</a>' if prd.get('appStoreUrl') else ''

    # ChatGPT 呼出按钮
    product_name = prd.get('name', '')
    product_url = url
    product_slug = prd.get('slug', '').lower()

    chatgpt_prompt = f"""你正在协助分析以下产品：

产品：{product_name}
网址：{product_url}
产品分析简报：https://ai-daily.asdasd.vip/products/{product_slug}.html

对于这个产品，我还想进一步沟通。
请关注其真实需求、核心价值、实现逻辑、竞争优势、商业模式以及可复制或可改进的机会，并避免停留在表面的功能描述。
------


"""

    encoded_prompt = urllib.parse.quote(chatgpt_prompt)
    btn_chatgpt = f'<a href="https://chatgpt.com/?q={encoded_prompt}" target="_blank" class="btn btn-ghost" style="background:linear-gradient(135deg,#10a37f 0%,#1a7f64 100%);color:#fff;border:none;">💬 ChatGPT 分析</a>'

    # 标星按钮（基于 localStorage，初始未标星状态由 JS 刷新）
    btn_star = f'<button type="button" class="btn btn-ghost btn-star" data-slug="{product_slug}" onclick="toggleStar(this)" aria-pressed="false">{icon("star")}<span class="star-label">标星</span></button>'

    return f"""<div id="product-detail-content">
      <article class="detail-card">
        <div class="detail-hero">
          <div class="entry-meta">
            <span class="blog-post-date">{prd.get('date','')}</span>
            <div class="entry-tags">{tags_h}</div>
          </div>
          <h1 class="detail-title">{prd['name']}</h1>
          <p class="detail-subtitle">{prd.get('description','')}</p>
          <div class="detail-actions">
            <span class="detail-score-badge">{score}</span>
            {btn_web}{btn_app}{btn_chatgpt}{btn_star}
          </div>
        </div>
        <div class="detail-body">
          <div class="detail-main">
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("target")}</span> 目标受众</h2>
              <p>{a.get('targetAudience','待分析')}</p>
            </div>
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("bulb")}</span> 使用场景</h2>
              <ul class="use-case-list">{uc_h if uc_h else '<li>待补充</li>'}</ul>
            </div>
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("palette")}</span> 设计初衷</h2>
              <p>{a.get('designIntent','待分析')}</p>
            </div>
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("zap")}</span> 解决什么问题</h2>
              <p>{a.get('problemSolved','待分析')}</p>
            </div>
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("chart")}</span> 评分理由</h2>
              <p>{a.get('scoreReason','待分析')}</p>
            </div>
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon("swords")}</span> 对标竞品</h2>
              {comp_h if comp_h else '<p style="color:var(--c-text-3)">暂无竞品分析</p>'}
            </div>
          </div>
          <aside class="detail-aside">
            <div class="aside-block">
              <div class="aside-label">产品截图</div>
              {ss_h if ss_h else '<p style="color:var(--c-text-3);font-size:.85rem">暂无截图</p>'}
            </div>
            <div class="aside-block">
              <div class="aside-label">标签</div>
              <div class="aside-tags">{tags_h}</div>
            </div>
            <div class="aside-block">
              <div class="aside-label">数据来源</div>
              <div class="source-links">{source_h}</div>
            </div>
            <div class="aside-block">
              <div class="aside-label">元数据</div>
              <div class="meta-row"><span class="label">首次发现</span><span class="value">{prd.get('firstSeen','')[:10]}</span></div>
              <div class="meta-row"><span class="label">来源渠道</span><span class="value">{', '.join(prd.get('sourceChannels',[]))}</span></div>
              <div class="meta-row"><span class="label">产品类型</span><span class="value">{prd.get('type','')}</span></div>
            </div>
          </aside>
        </div>
      </article>
    </div>"""


# ─── Page: Index (blog style) ─────────────────────────────────────────

def render_day_article(report):
    """把单日报告渲染成首页的一篇文章块（服务端首屏与客户端「加载更多」共用同一结构）。"""
    date = report.get('date', '')
    products = report.get('products', [])

    try:
        dt = datetime.strptime(date, '%Y-%m-%d')
        weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        title_date = f"{dt.month}月{dt.day}日"
        weekday_label = weekdays[dt.weekday()]
    except Exception:
        title_date = date
        weekday_label = ''

    entries = ''
    for prd in products:
        a = prd.get('analysis', {})
        score = a.get('score', 0)
        tags = prd.get('tags', [])[:3]
        tags_h = ''.join(f'<span class="tag">{t}</span>' for t in tags)

        img_url = prd.get('screenshotUrl') or (prd.get('appStoreScreenshots', [''])[0] if prd.get('appStoreScreenshots') else '')
        thumb = f'<img src="{rel(img_url, 0)}" alt="{prd["name"]}" loading="lazy">' if img_url else '<div class="ph"></div>'

        link = rel("products/" + prd['slug'].lower() + ".html", 0)
        entries += f"""
      <a href="{link}" class="product-entry" data-slug="{prd['slug'].lower()}">
        <div class="entry-thumb">{thumb}</div>
        <div class="entry-body">
          <div class="entry-name">{prd['name']}</div>
          <p class="entry-desc">{prd.get('description', '')[:150]}</p>
          <div class="entry-meta">
            <span class="entry-score">{score}</span>
            <div class="entry-tags">{tags_h}</div>
          </div>
        </div>
      </a>"""

    return f"""
    <article class="blog-post">
      <div class="blog-post-header">
        <h2 class="blog-post-title day-post-title">{title_date}{f' <span class="count">{weekday_label}</span>' if weekday_label else ''}</h2>
      </div>
      {entries}
    </article>"""


def generate_daily_feed_json(reports):
    """生成每日简报的分页数据源，供首页「加载更多」按天分批拉取。

    结构: {"days": [{date, titleDate, weekdayLabel, products:[...]}, ...]}，按日期倒序。
    只保留首页渲染需要的字段，避免整站体积膨胀。
    """
    days = []
    for report in reports:
        date = report.get('date', '')
        try:
            dt = datetime.strptime(date, '%Y-%m-%d')
            weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
            title_date = f"{dt.month}月{dt.day}日"
            weekday_label = weekdays[dt.weekday()]
        except Exception:
            title_date = date
            weekday_label = ''

        products = []
        for prd in report.get('products', []):
            img_url = prd.get('screenshotUrl') or (prd.get('appStoreScreenshots', [''])[0] if prd.get('appStoreScreenshots') else '')
            products.append({
                'name': prd.get('name', ''),
                'slug': prd.get('slug', '').lower(),
                'description': prd.get('description', '')[:150],
                'score': prd.get('analysis', {}).get('score', 0),
                'tags': prd.get('tags', [])[:3],
                'thumb': img_url,
            })

        days.append({
            'date': date,
            'titleDate': title_date,
            'weekdayLabel': weekday_label,
            'products': products,
        })

    out_file = SITE_DIR / "daily-feed.json"
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump({'days': days}, f, ensure_ascii=False)

    print(f"  📰 首页分页数据: {len(days)} 天 → daily-feed.json")


def generate_index(reports):
    # 首屏只渲染最近 10 天，其余由前端「加载更多」按 10 天/批拉取（数据源 daily-feed.json）
    page_size = 10
    recent = reports[:page_size]
    remaining = len(reports) - len(recent)

    posts_html = ''.join(render_day_article(r) for r in recent)

    total = sum(len(r.get('products', [])) for r in reports)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI 产品雷达 · 每日 AI 应用发现</title>
  <link rel="stylesheet" href="{rel("styles.css", 0)}">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.css">
  <script src="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.umd.js" defer></script>
  <style>
    /* ── Product Detail Modal ── */
    .product-modal-overlay {{
      display:none; position:fixed; inset:0; z-index:9000;
      background:rgba(0,0,0,.5); backdrop-filter:blur(4px);
      overflow-y:auto; -webkit-overflow-scrolling:touch;
    }}
    .product-modal-overlay.active {{ display:block; }}
    .product-modal-container {{
      position:relative; max-width:1120px; width:90%; margin:40px auto;
      min-height:auto; background:var(--c-bg);
      border-radius:var(--radius-lg); box-shadow:0 8px 32px rgba(0,0,0,.2);
      overflow:hidden;
    }}
    .product-modal-close {{
      position:sticky; top:0; z-index:10;
      display:flex; align-items:center; justify-content:space-between;
      padding:12px 16px; background:var(--c-surface);
      border-bottom:1px solid var(--c-border);
    }}
    .product-modal-close button {{
      background:none; border:none; cursor:pointer;
      font-size:1rem; color:var(--c-text-2); padding:4px 8px;
    }}
    .product-modal-close .title {{ font-weight:600; font-size:.9rem; color:var(--c-text); }}
    .product-modal-body {{
      padding:0;
    }}
    .fancybox__container {{ z-index:10000; }}
  </style>
</head>
<body>
  {header_html('daily', 0)}
  <main>
    <div class="container">
      <div class="hero">
        <h1>每日 AI 应用发现</h1>
        <p>追踪最值得关注的 AI 创新产品，每日精选 5 个产品，每周深度回顾 1 个持续增长的产品</p>
        <div class="hero-stats">
          <div class="hero-stat"><strong>{total}</strong><span>已收录</span></div>
          <div class="hero-stat"><strong>{len(reports)}</strong><span>期</span></div>
        </div>
      </div>
      <div class="blog-feed" id="daily-feed">
        {posts_html if posts_html else '<div class="empty"><div class="empty-icon">' + icon("inbox") + '</div><h2>暂无数据</h2><p>运行每日抓取后将在此显示</p></div>'}
      </div>
      <div class="feed-more-wrap" id="feed-more-wrap"{'' if remaining > 0 else ' hidden'}>
        <button type="button" class="feed-more-btn" id="feed-more-btn">加载更多</button>
        <p class="feed-more-status" id="feed-more-status"></p>
      </div>
    </div>
  </main>

  <!-- 产品详情 Modal -->
  <div class="product-modal-overlay" id="product-modal">
    <div class="product-modal-container">
      <div class="product-modal-close">
        <span class="title" id="modal-title"></span>
        <button onclick="closeProductModal()" aria-label="关闭">✕ 关闭</button>
      </div>
      <div class="product-modal-body" id="modal-body">
        <div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>
      </div>
    </div>
  </div>

  {footer_html(0)}

    <script>
    // 标星功能（共享）
{STAR_JS}

    // ── 首页「加载更多」：按 10 天/批从 daily-feed.json 拉取 ──
    (function() {{
      const PAGE_SIZE = 10;
      const FEED_ALREADY_RENDERED = {len(recent)};
      const feedEl = document.getElementById('daily-feed');
      const wrapEl = document.getElementById('feed-more-wrap');
      const btnEl = document.getElementById('feed-more-btn');
      const statusEl = document.getElementById('feed-more-status');
      if (!feedEl || !btnEl || !wrapEl) return;

      let allDays = null;   // 懒加载，成功后缓存
      let cursor = FEED_ALREADY_RENDERED;
      let loading = false;

      function esc(s) {{
        return String(s == null ? '' : s)
          .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
      }}

      function dayArticle(day) {{
        const entries = (day.products || []).map(function(p) {{
          const slug = (p.slug || '').toLowerCase();
          const href = 'products/' + slug + '.html';
          const tags = (p.tags || []).map(function(t) {{
            return '<span class="tag">' + esc(t) + '</span>';
          }}).join('');
          const thumb = p.thumb
            ? '<img src="' + esc(p.thumb) + '" alt="' + esc(p.name) + '" loading="lazy">'
            : '<div class="ph"></div>';
          return '<a href="' + esc(href) + '" class="product-entry" data-slug="' + esc(slug) + '">'
            + '<div class="entry-thumb">' + thumb + '</div>'
            + '<div class="entry-body">'
            + '<div class="entry-name">' + esc(p.name) + '</div>'
            + '<p class="entry-desc">' + esc(p.description) + '</p>'
            + '<div class="entry-meta"><span class="entry-score">' + esc(p.score) + '</span>'
            + '<div class="entry-tags">' + tags + '</div></div>'
            + '</div></a>';
        }}).join('');

        const wd = day.weekdayLabel
          ? ' <span class="count">' + esc(day.weekdayLabel) + '</span>'
          : '';
        return '<article class="blog-post">'
          + '<div class="blog-post-header">'
          + '<h2 class="blog-post-title day-post-title">' + esc(day.titleDate) + wd + '</h2>'
          + '</div>' + entries + '</article>';
      }}

      async function loadFeed() {{
        const resp = await fetch(new URL('daily-feed.json', window.location.origin + '/').href);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        allDays = data.days || [];
      }}

      function bindModal(cards) {{
        if (!window.matchMedia('(min-width: 769px)').matches) return;
        cards.forEach(function(card) {{
          if (card.dataset.modalBound === '1') return;
          card.dataset.modalBound = '1';
          card.addEventListener('click', function(e) {{
            if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
            e.preventDefault();
            const name = this.querySelector('.entry-name') ? this.querySelector('.entry-name').textContent : '';
            openProductModal(this.getAttribute('href'), name);
          }});
        }});
      }}

      async function loadMore() {{
        if (loading) return;
        loading = true;
        btnEl.disabled = true;
        statusEl.classList.remove('error');
        statusEl.textContent = '加载中...';

        try {{
          if (!allDays) await loadFeed();

          const slice = allDays.slice(cursor, cursor + PAGE_SIZE);
          if (!slice.length) {{
            wrapEl.hidden = true;
            statusEl.textContent = '';
            return;
          }}

          const frag = document.createElement('div');
          frag.innerHTML = slice.map(dayArticle).join('');
          const cards = Array.prototype.slice.call(frag.querySelectorAll('.product-entry'));
          while (frag.firstChild) feedEl.appendChild(frag.firstChild);

          bindModal(cards);
          cursor += slice.length;

          if (cursor >= allDays.length) {{
            wrapEl.hidden = true;
            statusEl.textContent = '';
          }} else {{
            statusEl.textContent = '已显示最近 ' + cursor + ' 天，共 ' + allDays.length + ' 天';
          }}
        }} catch (err) {{
          statusEl.classList.add('error');
          statusEl.textContent = '加载失败，请稍后重试';
        }} finally {{
          loading = false;
          btnEl.disabled = false;
        }}
      }}

      btnEl.addEventListener('click', loadMore);
    }})();

    // Modal 逻辑（所有设备）
    const modal = document.getElementById('product-modal');
    const modalBody = document.getElementById('modal-body');
    const modalTitle = document.getElementById('modal-title');
    let isModalOpen = false;
    let lastListUrl = null;  // 记住列表页 URL

    // 大屏设备用 Modal，手机端和无 JS 环境保持普通链接跳转
    const isDesktop = window.matchMedia('(min-width: 769px)').matches;
    if (isDesktop) {{
      document.querySelectorAll('.product-entry[href]').forEach(card => {{
        card.addEventListener('click', function(e) {{
          if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
          e.preventDefault();
          const name = this.querySelector('.entry-name')?.textContent || '';
          openProductModal(this.getAttribute('href'), name);
        }});
      }});
    }}

    function rebaseModalUrls(root, baseUrl) {{
      // 修复：如果 baseUrl 是产品详情页，使用根页面作为基准，避免相对路径计算错误
      // 例如：从 /products/xxx.html 页面加载时，如果 baseUrl 是 /products/xxx.html
      // 那么 products/yyy.html 会被错误解析为 /products/products/yyy.html
      let adjustedBase = baseUrl;
      try {{
        const urlObj = new URL(baseUrl);
        if (urlObj.pathname.startsWith('/products/')) {{
          // 使用根页面作为基准
          adjustedBase = urlObj.origin + '/';
        }}
      }} catch (e) {{}}

      root.querySelectorAll('[src]').forEach(el => {{
        const value = el.getAttribute('src');
        if (value && !value.startsWith('http') && !value.startsWith('data:')) {{
          el.setAttribute('src', new URL(value, adjustedBase).href);
        }}
      }});
      root.querySelectorAll('[href]').forEach(el => {{
        const value = el.getAttribute('href');
        if (value && !value.startsWith('http') && !value.startsWith('#') && !value.startsWith('mailto:')) {{
          el.setAttribute('href', new URL(value, adjustedBase).href);
        }}
      }});
    }}

    async function openProductModal(detailUrl, name, updateHistory = true) {{
      // 将相对路径转为绝对路径（基于网站根目录），避免在产品详情页点击时路径解析错误
      // 例如：在 /products/xxx.html 页面点击时，products/yyy.html 会被错误解析为 /products/products/yyy.html
      const absoluteUrl = new URL(detailUrl, window.location.origin + '/').href;
      detailUrl = absoluteUrl;

      modalTitle.textContent = name;
      modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>';
      modal.classList.add('active');
      document.body.style.overflow = 'hidden';
      isModalOpen = true;

      // 更新 URL（只在用户点击时更新，popstate 触发时不更新）
      if (updateHistory) {{
        lastListUrl = window.location.href;
        history.pushState({{ productModal: true, url: detailUrl }}, '', detailUrl);
      }}

      try {{
        const resp = await fetch(detailUrl);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const html = await resp.text();
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');

        const detailContent = doc.querySelector('#product-detail-content');
        if (detailContent) {{
          rebaseModalUrls(detailContent, new URL(detailUrl, window.location.href).href);

          modalBody.replaceChildren(detailContent);
          initStarButtons(modalBody);
          if (typeof Fancybox !== 'undefined') {{
            Fancybox.bind(modalBody, '[data-fancybox]', {{
              Thumbs: false,
              parentEl: document.body
            }});
          }}
        }} else {{
          throw new Error('详情主体不存在');
        }}
      }} catch (err) {{
        modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载失败，请<a href="' + detailUrl + '" style="color:var(--c-accent);font-weight:600">打开详情页</a></div>';
      }}

      modal.scrollTop = 0;
    }}

    function closeProductModal(updateHistory = true) {{
      if (!isModalOpen) return;
      modal.classList.remove('active');
      document.body.style.overflow = '';
      isModalOpen = false;
      // 解绑 Fancybox
      if (typeof Fancybox !== 'undefined') {{
        try {{ Fancybox.close(); }} catch(e) {{}}
      }}
      // 还原 URL（只在用户操作时更新，popstate 触发时不更新）
      if (updateHistory && lastListUrl) {{
        history.pushState({{}}, '', lastListUrl);
        lastListUrl = null;
      }}
    }}

    // 点击遮罩关闭
    modal.addEventListener('click', function(e) {{
      if (e.target === modal) closeProductModal();
    }});

    function isFancyboxOpen() {{
      return document.querySelector('.fancybox__container') !== null;
    }}

    // ESC 关闭
    document.addEventListener('keydown', function(e) {{
      if (e.key === 'Escape' && modal.classList.contains('active')) {{
        if (isFancyboxOpen()) return;
        closeProductModal();
      }}
    }});

    // 监听浏览器前进/后退
    window.addEventListener('popstate', function(e) {{
      if (e.state && e.state.productModal) {{
        // 用户后退到产品详情页，重新打开 modal
        const detailUrl = e.state.url;
        const name = detailUrl.split('/').pop().replace('.html', '');
        openProductModal(detailUrl, decodeURIComponent(name), false);
      }} else if (isModalOpen) {{
        // 用户后退离开产品详情页，关闭 modal
        closeProductModal(false);
      }}
    }});

    // 页面加载时检查 URL 是否为产品详情页
    (function() {{
      const path = window.location.pathname;
      const match = path.match(/\\/products\\/([a-z0-9-]+)\\.html$/i);
      if (match && isDesktop) {{
        const slug = match[1];
        const detailUrl = window.location.href;
        openProductModal(detailUrl, slug, false);
      }}
    }})();
  </script>
</body>
</html>"""

    (SITE_DIR / "index.html").write_text(html, encoding='utf-8')


# ─── Page: Product Detail ─────────────────────────────────────────────

def generate_product_pages(all_products):
    out_dir = SITE_DIR / "products"
    out_dir.mkdir(parents=True, exist_ok=True)

    for prd in all_products:
        detail_content = render_product_detail_content(prd, depth=1)

        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{prd['name']} · AI 产品雷达</title>
  <link rel="stylesheet" href="{rel("styles.css", 1)}">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.css">
  <script src="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.umd.js"></script>
  <script>
    document.addEventListener('DOMContentLoaded', function() {{
      if (typeof Fancybox !== 'undefined') {{
        Fancybox.bind('[data-fancybox]', {{Thumbs: false}});
      }}
    }});
  </script>
</head>
<body>
  {header_html('', 1)}
  <main>
    <div class="container-wide">
      <a href="{home_href(1)}" class="back-link">{icon("arrow")} 返回首页</a>
      {detail_content}
    </div>
  </main>
  {footer_html(1)}
  <script>
{STAR_JS}
  </script>
</body>
</html>"""

        (out_dir / f"{prd['slug'].lower()}.html").write_text(html, encoding='utf-8')


# ─── Page: Archive ────────────────────────────────────────────────────

def generate_archive(reports):
    rows = ''
    for rpt in reports:
        date = rpt['date']
        products = rpt.get('products', [])
        links = []
        for prd in products:
            href = rel("products/" + prd['slug'].lower() + ".html", 0)
            links.append(f'<a href="{href}">{prd["name"]}</a>')
        joined = '、'.join(links) if links else '<span style="color:var(--c-text-3)">暂无</span>'
        rows += f"""
        <tr>
          <td class="archive-date">{date}</td>
          <td class="archive-products">{joined}</td>
          <td class="archive-count">{len(products)}</td>
        </tr>"""

    table = f"""<table class="archive-table">
        <thead><tr><th>日期</th><th>精选产品</th><th>数量</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>""" if rows else '<div class="empty"><h2>暂无历史数据</h2></div>'

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>历史归档 · AI 产品雷达</title>
  <link rel="stylesheet" href="{rel("styles.css", 0)}">
</head>
<body>
  {header_html('archive', 0)}
  <main>
    <div class="container-wide">
      <div class="hero" style="padding-bottom:24px;margin-bottom:28px;">
        <h1 style="font-size:1.75rem;">历史归档</h1>
        <p>按日期浏览所有精选产品，共 {len(reports)} 期</p>
      </div>
      <div class="archive-wrap">{table}</div>
    </div>
  </main>
  {footer_html(0)}
</body>
</html>"""

    (SITE_DIR / "archive.html").write_text(html, encoding='utf-8')


def weekly_detail_href(date, slug, depth=0):
    return rel(f"weekly/{date}-{slug.lower()}.html", depth)


def render_weekly_value(value):
    import re

    def camel_to_label(key):
        """将 camelCase/snake_case key 转换为可读的中文标签"""
        # 特殊映射
        label_map = {
            'betaStatus': 'Beta 状态',
            'betaCustomers': '测试客户',
            'userSatisfaction': '用户满意度',
            'hnTraction': 'HN 热度',
            'linkedinFollowers': 'LinkedIn 粉丝',
            'productHunt': 'Product Hunt',
            'claimedMetrics': '官方指标',
            'overview': '全景概述',
            'positioning': '市场定位',
            'threats': '主要威胁',
            'opportunity': '市场机会',
            'vsGenericAI': 'vs 通用 AI',
            'vsTraditionalConsulting': 'vs 传统咨询',
            'vsOtherAIStartups': 'vs 其他 AI 创业公司',
        }
        if key in label_map:
            return label_map[key]

        # 默认：camelCase -> 空格分隔，首字母大写
        result = re.sub(r'([A-Z])', r' \1', key).strip()
        result = result.replace('_', ' ')
        # 合并连续空格
        result = re.sub(r'\s+', ' ', result)
        return result.title()

    if isinstance(value, list):
        if not value:
            return '<p style="color:var(--c-text-3)">待补充</p>'
        items = ''.join(f'<li>{item}</li>' for item in value)
        return f'<ul class="use-case-list">{items}</ul>'
    if isinstance(value, dict):
        if not value:
            return '<p style="color:var(--c-text-3)">待补充</p>'
        rows = ''
        for k, v in value.items():
            label = camel_to_label(k)
            rows += f'<div class="kv-row"><span class="kv-label">{label}</span><span class="kv-value">{v}</span></div>'
        return f'<div class="kv-grid">{rows}</div>'
    if isinstance(value, str):
        # 兼容遗留字符串：识别 1./2./3. 分段，渲染为 <ol>
        # 先剥离序号标记，避免正文里的「$610.00」这类金额被误判成列表序号而截断整段
        ordered_items = re.findall(r'(?:^|\n)\s*\d+[\.\、\)](.*?)(?=(?:^|\n)\s*\d+[\.\、\)]|$)', value, re.DOTALL)
        if len(ordered_items) >= 2:
            items = ''.join(f'<li>{item.strip().rstrip("；").strip()}</li>' for item in ordered_items if item.strip())
            if items:
                return f'<ol class="use-case-list">{items}</ol>'
        return f'<p>{value or "待补充"}</p>'


def render_weekly_detail_content(report, prd, depth=0):
    a = prd.get('analysis', {})
    deep = prd.get('weeklyDeepDive') or prd.get('deepDive') or {}
    metrics = prd.get('growthMetrics', {})
    source_daily = prd.get('sourceDailyReport', {})
    first_seen = prd.get('firstSeen', '')
    
    # 计算距首次发现天数
    days_since_first_seen = 0
    if first_seen:
        try:
            first_dt = datetime.fromisoformat(first_seen.replace('Z', '+00:00'))
            report_dt = datetime.fromisoformat(report.get('date', '') + 'T00:00:00+08:00')
            days_since_first_seen = max(0, (report_dt.date() - first_dt.date()).days)
        except:
            pass
    
    # 指标回退逻辑：优先使用 growthMetrics，否则用 firstSeen 计算
    days_metric = metrics.get('daysSinceDailyFeature') or days_since_first_seen
    mentions_metric = metrics.get('recentMentions', 0)
    growth_metric = metrics.get('growthScore', 0)
    
    # 引用日报链接（仅当存在 sourceDailyReport 时显示）
    has_source_daily = bool(source_daily.get('date'))
    source_href = source_daily.get('detailHref') or f"products/{prd.get('slug', '').lower()}.html"
    source_date = source_daily.get('date', '')
    source_link = rel(source_href, depth) if has_source_daily else '#'
    source_ref = f'{source_date} 每日产品详情' if source_date else '每日产品详情'

    score = a.get('score', 0)
    tags = prd.get('tags', [])
    tags_h = ''.join(f'<a href="{rel(f"tags.html?tag={t}", depth)}" class="tag">{t}</a>' for t in tags)

    sections = [
        ('增长证据', 'chart', deep.get('growthEvidence') or deep.get('growthData')),
        ('社区反馈', 'bulb', deep.get('communityFeedback') or deep.get('communityActivity')),
        ('近期更新', 'zap', deep.get('recentUpdates') or deep.get('updateFrequency')),
        ('市场定位', 'target', deep.get('marketPosition') or deep.get('competitivePositioning')),
        ('差异化', 'palette', deep.get('differentiation') or (deep.get('competitivePositioning', {}).get('keyDifferentiator') if isinstance(deep.get('competitivePositioning'), dict) else None)),
        ('风险挑战', 'swords', deep.get('risksAndChallenges')),
        ('后续观察', 'chart', deep.get('outlook')),
    ]

    sections_h = ''
    for title, icon_name, value in sections:
        sections_h += f"""
            <div class="section">
              <h2 class="section-title"><span class="ic">{icon(icon_name)}</span> {title}</h2>
              {render_weekly_value(value)}
            </div>"""

    # 正文末尾：引用日报 section（仅当存在 sourceDailyReport 时显示）
    if has_source_daily:
        sections_h += f"""
            <div class="section">
              <h2 class="section-title">引用日报</h2>
              <p><a href="{source_link}" class="source-link">{source_ref}</a></p>
            </div>"""

    channels = metrics.get('channels', [])
    channel_text = ', '.join(channels) if channels else ', '.join(prd.get('sourceChannels', []))
    url = prd.get('url') or prd.get('homepage', '')
    btn_web = f'<a href="{url}" target="_blank" class="btn btn-primary">{icon("external")} 访问官网</a>' if url else ''
    
    # 首次发现日期显示（取 date 部分）
    first_seen_date = first_seen[:10] if first_seen else ''
    
    return f"""<div id="weekly-detail-content">
      <article class="detail-card">
        <div class="detail-hero">
          <div class="entry-meta">
            <span class="blog-post-date">{report.get('date','')}</span>
            <div class="entry-tags">{tags_h}</div>
          </div>
          <h1 class="detail-title">{prd['name']} · 每周深度分析</h1>
          <p class="detail-subtitle">{prd.get('description','')}</p>
          <div class="detail-actions">
            <span class="detail-score-badge">{score}</span>
            {btn_web}
          </div>
        </div>
        <div class="detail-body">
          <div class="detail-main">
            <div class="weekly-metric-grid">
              <div class="weekly-metric"><strong>{days_metric}</strong><span>距首次发现天数</span></div>
              <div class="weekly-metric"><strong>{mentions_metric}</strong><span>近 7 天提及</span></div>
              <div class="weekly-metric"><strong>{growth_metric}</strong><span>增长分数</span></div>
            </div>
            {sections_h}
          </div>
          <aside class="detail-aside">
            <div class="aside-block">
              <div class="aside-label">标签</div>
              <div class="aside-tags">{tags_h}</div>
            </div>
            <div class="aside-block">
              <div class="aside-label">跟踪渠道</div>
              <p style="color:var(--c-text-2);font-size:.85rem">{channel_text or '暂无'}</p>
            </div>
            <div class="aside-block">
              <div class="aside-label">元数据</div>
              <div class="meta-row"><span class="label">周报日期</span><span class="value">{report.get('date','')}</span></div>
              <div class="meta-row"><span class="label">首次发现</span><span class="value">{first_seen_date}</span></div>
              <div class="meta-row"><span class="label">产品类型</span><span class="value">{prd.get('type','')}</span></div>
            </div>
          </aside>
        </div>
      </article>
    </div>"""
def generate_weekly_detail_pages(reports):
    out_dir = SITE_DIR / "weekly"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Modal HTML 模板（复用首页的产品详情 modal）
    modal_html = """
  <!-- 产品详情 Modal -->
  <div class="product-modal-overlay" id="product-modal">
    <div class="product-modal-container">
      <div class="product-modal-close">
        <span class="title" id="modal-title"></span>
        <button onclick="closeProductModal()" aria-label="关闭">✕ 关闭</button>
      </div>
      <div class="product-modal-body" id="modal-body">
        <div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>
      </div>
    </div>
  </div>"""

    modal_css = """
    <style>
    /* ── Product Detail Modal ── */
    .product-modal-overlay {
      display:none; position:fixed; inset:0; z-index:9000;
      background:rgba(0,0,0,.5); backdrop-filter:blur(4px);
      overflow-y:auto; -webkit-overflow-scrolling:touch;
    }
    .product-modal-overlay.active { display:block; }
    .product-modal-container {
      position:relative; max-width:1120px; width:90%; margin:40px auto;
      min-height:auto; background:var(--c-bg);
      border-radius:var(--radius-lg); box-shadow:0 8px 32px rgba(0,0,0,.2);
      overflow:hidden;
    }
    .product-modal-close {
      position:sticky; top:0; z-index:10;
      display:flex; align-items:center; justify-content:space-between;
      padding:12px 16px; background:var(--c-surface);
      border-bottom:1px solid var(--c-border);
    }
    .product-modal-close button {
      background:none; border:none; cursor:pointer;
      font-size:1rem; color:var(--c-text-2); padding:4px 8px;
    }
    .product-modal-close .title { font-weight:600; font-size:.9rem; color:var(--c-text); }
    .product-modal-body {
      padding:0;
    }
    </style>"""

    modal_js = """
    <script>
    // 标星功能（共享）
""" + STAR_JS + """
    // Modal 逻辑（所有设备）
    const modal = document.getElementById('product-modal');
    const modalBody = document.getElementById('modal-body');
    const modalTitle = document.getElementById('modal-title');

    // 大屏设备用 Modal，手机端和无 JS 环境保持普通链接跳转
    const isDesktop = window.matchMedia('(min-width: 769px)').matches;
    if (isDesktop) {
      document.querySelectorAll('.source-link[href]').forEach(card => {
        card.addEventListener('click', function(e) {
          if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
          e.preventDefault();
          const name = this.textContent?.trim() || '产品详情';
          openProductModal(this.getAttribute('href'), name);
        });
      });
    }

    function rebaseModalUrls(root, baseUrl) {
      // 修复：如果 baseUrl 是产品详情页，使用根页面作为基准，避免相对路径计算错误
      let adjustedBase = baseUrl;
      try {
        const urlObj = new URL(baseUrl);
        if (urlObj.pathname.startsWith('/products/') || urlObj.pathname.startsWith('/weekly/')) {
          // 使用根页面作为基准
          adjustedBase = urlObj.origin + '/';
        }
      } catch (e) {}

      root.querySelectorAll('[src]').forEach(el => {
        const value = el.getAttribute('src');
        if (value && !value.startsWith('http') && !value.startsWith('data:')) {
          el.setAttribute('src', new URL(value, adjustedBase).href);
        }
      });
      root.querySelectorAll('[href]').forEach(el => {
        const value = el.getAttribute('href');
        if (value && !value.startsWith('http') && !value.startsWith('#') && !value.startsWith('mailto:')) {
          el.setAttribute('href', new URL(value, adjustedBase).href);
        }
      });
    }

    async function openProductModal(detailUrl, name) {
      modalTitle.textContent = name;
      modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载中...</div>';
      modal.classList.add('active');
      document.body.style.overflow = 'hidden';

      try {
        const resp = await fetch(detailUrl);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const html = await resp.text();
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');

        const detailContent = doc.querySelector('#product-detail-content');
        if (detailContent) {
          rebaseModalUrls(detailContent, new URL(detailUrl, window.location.href).href);
          modalBody.replaceChildren(detailContent);
          initStarButtons(modalBody);
        } else {
          throw new Error('详情主体不存在');
        }
      } catch (err) {
        modalBody.innerHTML = '<div style="text-align:center;padding:40px;color:var(--c-text-3)">加载失败，请<a href="' + detailUrl + '" style="color:var(--c-accent);font-weight:600">打开详情页</a></div>';
      }

      modal.scrollTop = 0;
    }

    function closeProductModal() {
      modal.classList.remove('active');
      document.body.style.overflow = '';
    }

    modal.addEventListener('click', function(e) {
      if (e.target === modal) closeProductModal();
    });

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' && modal.classList.contains('active')) {
        closeProductModal();
      }
    });
    </script>"""

    for report in reports:
        date = report.get('date', '')
        for prd in report.get('products', []):
            slug = prd.get('slug', '').lower()
            if not date or not slug:
                continue

            detail_content = render_weekly_detail_content(report, prd, depth=1)
            html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{prd['name']} 每周深度分析 · AI 产品雷达</title>
  <link rel="stylesheet" href="{rel("styles.css", 1)}">
  {modal_css}
</head>
<body>
  {header_html('weekly', 1)}
  <main>
    <div class="container-wide">
      <a href="{rel("weekly.html", 1)}" class="back-link">{icon("arrow")} 返回每周深度</a>
      {detail_content}
    </div>
  </main>
  {modal_html}
  {footer_html(1)}
  {modal_js}
</body>
</html>"""

            (out_dir / f"{date}-{slug}.html").write_text(html, encoding='utf-8')


def render_weekly_article(report):
    """把单期周报渲染成周报页的一篇文章块（服务端首屏与客户端「加载更多」共用同一结构）。"""
    date = report.get('date', '')
    products = report.get('products', [])
    count = len(products)

    try:
        dt = datetime.strptime(date, '%Y-%m-%d')
        weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        date_label = f"{date} {weekdays[dt.weekday()]}"
    except Exception:
        date_label = date

    entries = ''
    for prd in products:
        a = prd.get('analysis', {})
        score = a.get('score', 0)
        tags = prd.get('tags', [])[:3]
        tags_h = ''.join(f'<span class="tag">{t}</span>' for t in tags)

        img_url = prd.get('screenshotUrl') or (prd.get('appStoreScreenshots', [''])[0] if prd.get('appStoreScreenshots') else '')
        thumb = f'<img src="{rel(img_url, 0)}" alt="{prd["name"]}" loading="lazy">' if img_url else '<div class="ph"></div>'

        link = weekly_detail_href(date, prd['slug'], 0)
        entries += f"""
      <a href="{link}" class="product-entry" data-slug="{prd['slug'].lower()}">
        <div class="entry-thumb">{thumb}</div>
        <div class="entry-body">
          <div class="entry-name">{prd['name']}</div>
          <p class="entry-desc">{prd.get('description', '')[:150]}</p>
          <div class="entry-meta">
            <span class="entry-score">{score}</span>
            <div class="entry-tags">{tags_h}</div>
          </div>
        </div>
      </a>"""

    return f"""
    <article class="blog-post">
      <div class="blog-post-header">
        <div class="blog-post-date">{date_label}</div>
        <h2 class="blog-post-title">本周深度分析 <span class="count">· {count} 个产品</span></h2>
      </div>
      {entries}
    </article>"""


def generate_weekly_feed_json(reports):
    """生成周报页的分页数据源，供 weekly.html「加载更多」按周分批拉取。

    结构: {"days": [{date, dateLabel, products:[...]}, ...]}，按日期倒序。
    字段名沿用 days 以复用同一套前端分页逻辑；详情页链接由客户端用 date+slug 拼出。
    """
    days = []
    for report in reports:
        if not (report.get('date') and report.get('products')):
            continue
        date = report.get('date', '')
        try:
            dt = datetime.strptime(date, '%Y-%m-%d')
            weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
            date_label = f"{date} {weekdays[dt.weekday()]}"
        except Exception:
            date_label = date

        products = []
        for prd in report.get('products', []):
            img_url = prd.get('screenshotUrl') or (prd.get('appStoreScreenshots', [''])[0] if prd.get('appStoreScreenshots') else '')
            products.append({
                'name': prd.get('name', ''),
                'slug': prd.get('slug', '').lower(),
                'description': prd.get('description', '')[:150],
                'score': prd.get('analysis', {}).get('score', 0),
                'tags': prd.get('tags', [])[:3],
                'thumb': img_url,
            })

        days.append({
            'date': date,
            'dateLabel': date_label,
            'products': products,
        })

    out_file = SITE_DIR / "weekly-feed.json"
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump({'days': days}, f, ensure_ascii=False)

    print(f"  📚 周报分页数据: {len(days)} 期 → weekly-feed.json")


def generate_weekly(reports):
    """生成每周深度分析页面"""
    # 过滤掉无效报告（缺少 date 或 products 字段）
    valid_reports = [r for r in reports if r.get('date') and r.get('products')]
    # 首屏只渲染最近 10 期，其余由前端「加载更多」按 10 期/批拉取（数据源 weekly-feed.json）
    page_size = 10
    recent = valid_reports[:page_size]
    remaining = len(valid_reports) - len(recent)

    posts_html = ''.join(render_weekly_article(r) for r in recent)

    total = sum(len(r.get('products', [])) for r in reports)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>每周深度分析 · AI 产品雷达</title>
  <link rel="stylesheet" href="{rel("styles.css", 0)}">
</head>
<body>
  {header_html('weekly', 0)}
  <main>
    <div class="container">
      <div class="hero">
        <h1>每周深度分析</h1>
        <p>每周精选 1 个 AI 产品进行深度调研分析，挖掘产品价值、竞品对比、市场定位</p>
        <div class="hero-stats">
          <div class="hero-stat"><strong>{total}</strong><span>已分析</span></div>
          <div class="hero-stat"><strong>{len(reports)}</strong><span>期</span></div>
        </div>
      </div>
      <div class="blog-feed" id="weekly-feed">
        {posts_html if posts_html else '<div class="empty"><div class="empty-icon">' + icon("inbox") + '</div><h2>暂无数据</h2><p>运行每周深度分析后将在此显示</p></div>'}
      </div>
      <div class="feed-more-wrap" id="feed-more-wrap"{'' if remaining > 0 else ' hidden'}>
        <button type="button" class="feed-more-btn" id="feed-more-btn">加载更多</button>
        <p class="feed-more-status" id="feed-more-status"></p>
      </div>
    </div>
  </main>
  {footer_html(0)}
  <script>
    // ── 周报「加载更多」：按 10 期/批从 weekly-feed.json 拉取 ──
    (function() {{
      const PAGE_SIZE = 10;
      const FEED_ALREADY_RENDERED = {len(recent)};
      const feedEl = document.getElementById('weekly-feed');
      const wrapEl = document.getElementById('feed-more-wrap');
      const btnEl = document.getElementById('feed-more-btn');
      const statusEl = document.getElementById('feed-more-status');
      if (!feedEl || !btnEl || !wrapEl) return;

      let allDays = null;
      let cursor = FEED_ALREADY_RENDERED;
      let loading = false;

      function esc(s) {{
        return String(s == null ? '' : s)
          .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
      }}

      function dayArticle(day) {{
        const entries = (day.products || []).map(function(p) {{
          const slug = (p.slug || '').toLowerCase();
          const href = 'weekly/' + (day.date || '') + '-' + slug + '.html';
          const tags = (p.tags || []).map(function(t) {{
            return '<span class="tag">' + esc(t) + '</span>';
          }}).join('');
          const thumb = p.thumb
            ? '<img src="' + esc(p.thumb) + '" alt="' + esc(p.name) + '" loading="lazy">'
            : '<div class="ph"></div>';
          return '<a href="' + esc(href) + '" class="product-entry" data-slug="' + esc(slug) + '">'
            + '<div class="entry-thumb">' + thumb + '</div>'
            + '<div class="entry-body">'
            + '<div class="entry-name">' + esc(p.name) + '</div>'
            + '<p class="entry-desc">' + esc(p.description) + '</p>'
            + '<div class="entry-meta"><span class="entry-score">' + esc(p.score) + '</span>'
            + '<div class="entry-tags">' + tags + '</div></div>'
            + '</div></a>';
        }}).join('');

        return '<article class="blog-post">'
          + '<div class="blog-post-header">'
          + '<div class="blog-post-date">' + esc(day.dateLabel) + '</div>'
          + '<h2 class="blog-post-title">本周深度分析 <span class="count">· '
          + (day.products || []).length + ' 个产品</span></h2>'
          + '</div>' + entries + '</article>';
      }}

      async function loadFeed() {{
        const resp = await fetch(new URL('weekly-feed.json', window.location.origin + '/').href);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        allDays = data.days || [];
      }}

      async function loadMore() {{
        if (loading) return;
        loading = true;
        btnEl.disabled = true;
        statusEl.classList.remove('error');
        statusEl.textContent = '加载中...';

        try {{
          if (!allDays) await loadFeed();

          const slice = allDays.slice(cursor, cursor + PAGE_SIZE);
          if (!slice.length) {{
            wrapEl.hidden = true;
            statusEl.textContent = '';
            return;
          }}

          const frag = document.createElement('div');
          frag.innerHTML = slice.map(dayArticle).join('');
          while (frag.firstChild) feedEl.appendChild(frag.firstChild);

          cursor += slice.length;

          if (cursor >= allDays.length) {{
            wrapEl.hidden = true;
            statusEl.textContent = '';
          }} else {{
            statusEl.textContent = '已显示最近 ' + cursor + ' 期，共 ' + allDays.length + ' 期';
          }}
        }} catch (err) {{
          statusEl.classList.add('error');
          statusEl.textContent = '加载失败，请稍后重试';
        }} finally {{
          loading = false;
          btnEl.disabled = false;
        }}
      }}

      btnEl.addEventListener('click', loadMore);
    }})();
  </script>
</body>
</html>"""

    (SITE_DIR / "weekly.html").write_text(html, encoding='utf-8')


# ─── Data: All Products JSON ─────────────────────────────────────────

def generate_all_products_json(all_products):
    """生成所有产品的汇总 JSON，供 tags.html 客户端 JS 使用"""
    products_data = []
    for prd in all_products:
        products_data.append({
            'name': prd.get('name', ''),
            'slug': prd.get('slug', ''),
            'description': prd.get('description', ''),
            'url': prd.get('url', ''),
            'tags': prd.get('tags', []),
            'score': prd.get('analysis', {}).get('score', 0),
            'date': prd.get('date', ''),
            'type': prd.get('type', ''),
            'screenshotUrl': prd.get('screenshotUrl', ''),
            'appStoreScreenshots': prd.get('appStoreScreenshots', []),
        })

    # 按日期倒序
    products_data.sort(key=lambda x: x['date'], reverse=True)

    out_file = SITE_DIR / "all-products.json"
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(products_data, f, ensure_ascii=False)

    print(f"  📊 汇总数据: {len(products_data)} 个产品 → all-products.json")


# ─── Page: Tags ───────────────────────────────────────────────────────

def generate_tags_page():
    """生成标签筛选页面，客户端 JS 拉取 all-products.json 实现筛选+分页"""

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>标签筛选 · AI 产品雷达</title>
  <link rel="stylesheet" href="styles.css">
  <style>
    .tag-hero {{ text-align:center; padding:40px 0 24px; }}
    .tag-hero h1 {{ font-size:1.75rem; font-weight:700; margin-bottom:8px; }}
    .tag-hero .tag-name {{ color:var(--c-accent); }}
    .tag-hero p {{ color:var(--c-text-2); }}
    .tag-count {{ font-size:.85rem; color:var(--c-text-3); margin-top:8px; }}
    .product-list {{ max-width:800px; margin:0 auto; padding-bottom:40px; }}
    .product-item {{
      display:flex; gap:16px; padding:16px;
      background:var(--c-surface); border:1px solid var(--c-border);
      border-radius:var(--radius); margin-bottom:12px;
      text-decoration:none; color:inherit; cursor:pointer;
      transition:all .2s var(--ease);
    }}
    .product-item:hover {{ border-color:var(--c-accent); box-shadow:var(--shadow-md); transform:translateY(-1px); }}
    .product-thumb {{
      width:64px; height:64px; flex-shrink:0; border-radius:6px;
      overflow:hidden; background:var(--c-tag-bg);
      display:flex; align-items:center; justify-content:center;
    }}
    .product-thumb img {{ width:100%; height:100%; object-fit:cover; }}
    .product-thumb .ph {{ width:28px; height:28px; border-radius:6px; background:linear-gradient(135deg,var(--c-accent),#818cf8); opacity:.3; }}
    .product-info {{ flex:1; min-width:0; }}
    .product-name {{ font-size:.95rem; font-weight:600; margin-bottom:4px; }}
    .product-desc {{ font-size:.8rem; color:var(--c-text-2); line-height:1.6; margin-bottom:8px; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; }}
    .product-meta {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; }}
    .product-score {{ font-size:1.1rem; font-weight:800; color:var(--c-accent); min-width:28px; text-align:center; }}
    .product-date {{ font-size:.7rem; color:var(--c-text-3); }}
    .product-tags {{ display:flex; gap:4px; }}
    .product-tags .mini-tag {{ font-size:.6rem; padding:1px 6px; border-radius:3px; background:var(--c-tag-bg); color:var(--c-text-3); }}
    .load-more-btn {{
      display:block; margin:24px auto; padding:12px 32px;
      background:var(--c-accent-l); color:var(--c-accent);
      border:1px solid var(--c-accent); border-radius:var(--radius);
      font-weight:600; font-size:.9rem; cursor:pointer;
      transition:all .15s var(--ease);
    }}
    .load-more-btn:hover {{ background:var(--c-accent); color:#fff; }}
    .load-more-btn:disabled {{ opacity:.4; cursor:default; }}
    .loading {{ text-align:center; padding:40px; color:var(--c-text-3); }}
    .no-results {{ text-align:center; padding:60px; color:var(--c-text-3); }}
  </style>
</head>
<body>
  {header_html('tags', 0)}
  <main>
    <div class="container">
      <div class="tag-hero">
        <h1>标签：<span class="tag-name" id="tag-name">加载中...</span></h1>
        <p id="tag-desc"></p>
        <div class="tag-count" id="tag-count"></div>
      </div>
      <div class="product-list" id="product-list">
        <div class="loading">正在加载产品数据...</div>
      </div>
    </div>
  </main>
  {footer_html(0)}

  <script>
    const PAGE_SIZE = 5;
    let allFiltered = [];
    let shown = 0;

    function getTag() {{
      const params = new URLSearchParams(window.location.search);
      return params.get('tag') || '';
    }}

    function renderProduct(p) {{
      const slug = p.slug.toLowerCase();
      const thumb = p.screenshotUrl
        ? `<img src="${{p.screenshotUrl}}" alt="${{p.name}}" loading="lazy">`
        : (p.appStoreScreenshots && p.appStoreScreenshots.length
          ? `<img src="${{p.appStoreScreenshots[0]}}" alt="${{p.name}}" loading="lazy">`
          : '<div class="ph"></div>');
      const tags = (p.tags || []).slice(0, 3).map(t => `<span class="mini-tag">${{t}}</span>`).join('');
      return `
        <a href="products/${{slug}}.html" class="product-item">
          <div class="product-thumb">${{thumb}}</div>
          <div class="product-info">
            <div class="product-name">${{p.name}}</div>
            <p class="product-desc">${{p.description || ''}}</p>
            <div class="product-meta">
              <span class="product-score">${{p.score || '-'}}</span>
              <span class="product-date">${{p.date}}</span>
              <div class="product-tags">${{tags}}</div>
            </div>
          </div>
        </a>`;
    }}

    function renderBatch() {{
      const list = document.getElementById('product-list');
      const end = Math.min(shown + PAGE_SIZE, allFiltered.length);
      for (let i = shown; i < end; i++) {{
        list.insertAdjacentHTML('beforeend', renderProduct(allFiltered[i]));
      }}
      shown = end;

      // 更新"查看更多"按钮
      const existingBtn = document.getElementById('load-more');
      if (existingBtn) existingBtn.remove();
      if (shown < allFiltered.length) {{
        const btn = document.createElement('button');
        btn.id = 'load-more';
        btn.className = 'load-more-btn';
        btn.textContent = `查看更多（剩余 ${{allFiltered.length - shown}} 个）`;
        btn.onclick = renderBatch;
        list.appendChild(btn);
      }}
    }}

    async function init() {{
      const tag = getTag();
      if (!tag) {{
        document.getElementById('tag-name').textContent = '未指定标签';
        document.getElementById('product-list').innerHTML = '<div class="no-results">请在 URL 中添加 ?tag=标签名 参数</div>';
        return;
      }}

      document.getElementById('tag-name').textContent = tag;
      document.title = `${{tag}} · AI 产品雷达`;

      try {{
        const resp = await fetch('all-products.json');
        const products = await resp.json();

        // 按标签筛选
        allFiltered = products.filter(p => (p.tags || []).includes(tag));

        document.getElementById('tag-count').textContent = `共 ${{allFiltered.length}} 个产品`;

        if (allFiltered.length === 0) {{
          document.getElementById('product-list').innerHTML = '<div class="no-results">暂无标签为「' + tag + '」的产品</div>';
          return;
        }}

        document.getElementById('product-list').innerHTML = '';
        renderBatch();

      }} catch (e) {{
        document.getElementById('product-list').innerHTML = '<div class="no-results">数据加载失败：' + e.message + '</div>';
      }}
    }}

    init();
  </script>
</body>
</html>"""

    (SITE_DIR / "tags.html").write_text(html, encoding='utf-8')


# ─── Page: Starred ───────────────────────────────────────────────────

def generate_starred_page():
    """生成星标项目列表页，客户端 JS 读取 localStorage + all-products.json 渲染已标星产品"""
    css = """
    .star-hero { text-align:center; padding:40px 0 24px; }
    .star-hero h1 { font-size:1.75rem; font-weight:700; margin-bottom:8px; display:flex; align-items:center; justify-content:center; gap:8px; }
    .star-hero h1 .star-ic { width:24px; height:24px; fill:var(--c-amber); stroke:var(--c-amber); }
    .star-hero p { color:var(--c-text-2); }
    .star-count { font-size:.85rem; color:var(--c-text-3); margin-top:8px; }
    .product-list { max-width:800px; margin:0 auto; padding-bottom:40px; }
    .product-item {
      display:flex; gap:16px; padding:16px;
      background:var(--c-surface); border:1px solid var(--c-border);
      border-radius:var(--radius); margin-bottom:12px;
      position:relative; transition:all .2s var(--ease);
    }
    .product-item:hover { border-color:var(--c-accent); box-shadow:var(--shadow-md); transform:translateY(-1px); }
    .product-link { display:flex; gap:16px; flex:1; min-width:0; text-decoration:none; color:inherit; }
    .product-thumb {
      width:64px; height:64px; flex-shrink:0; border-radius:6px;
      overflow:hidden; background:var(--c-tag-bg);
      display:flex; align-items:center; justify-content:center;
    }
    .product-thumb img { width:100%; height:100%; object-fit:cover; }
    .product-thumb .ph { width:28px; height:28px; border-radius:6px; background:linear-gradient(135deg,var(--c-accent),#818cf8); opacity:.3; }
    .product-info { flex:1; min-width:0; }
    .product-name { font-size:.95rem; font-weight:600; margin-bottom:4px; }
    .product-desc { font-size:.8rem; color:var(--c-text-2); line-height:1.6; margin-bottom:8px; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; }
    .product-meta { display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
    .product-score { font-size:1.1rem; font-weight:800; color:var(--c-accent); min-width:28px; text-align:center; }
    .product-date { font-size:.7rem; color:var(--c-text-3); }
    .product-tags { display:flex; gap:4px; }
    .product-tags .mini-tag { font-size:.6rem; padding:1px 6px; border-radius:3px; background:var(--c-tag-bg); color:var(--c-text-3); }
    .unstar-btn {
      position:absolute; top:10px; right:10px; z-index:2;
      width:26px; height:26px; border-radius:50%;
      border:none; background:var(--c-tag-bg); color:var(--c-text-3);
      font-size:.75rem; cursor:pointer; display:flex; align-items:center; justify-content:center;
      transition:all .15s var(--ease); flex-shrink:0;
    }
    .unstar-btn:hover { background:#fee2e2; color:#dc2626; transform:scale(1.1); }
    .load-more-btn {
      display:inline-block; margin:24px auto; padding:12px 32px;
      background:var(--c-accent-l); color:var(--c-accent);
      border:1px solid var(--c-accent); border-radius:var(--radius);
      font-weight:600; font-size:.9rem; cursor:pointer;
      transition:all .15s var(--ease); text-decoration:none;
    }
    .load-more-btn:hover { background:var(--c-accent); color:#fff; }
    .loading { text-align:center; padding:40px; color:var(--c-text-3); }
    .no-results { text-align:center; padding:60px 20px; color:var(--c-text-3); }
    .no-results .empty-ic { font-size:2.5rem; margin-bottom:12px; }
"""

    js = """
    const PAGE_SIZE = 5;
    let starredProducts = [];
    let allProducts = [];
    let shown = 0;

    function renderProduct(p) {
      const slug = (p.slug || '').toLowerCase();
      const thumb = p.screenshotUrl
        ? `<img src="${p.screenshotUrl}" alt="${p.name}" loading="lazy">`
        : (p.appStoreScreenshots && p.appStoreScreenshots.length
          ? `<img src="${p.appStoreScreenshots[0]}" alt="${p.name}" loading="lazy">`
          : '<div class="ph"></div>');
      const tags = (p.tags || []).slice(0, 3).map(t => `<span class="mini-tag">${t}</span>`).join('');
      return `
        <div class="product-item" data-slug="${slug}">
          <a href="products/${slug}.html" class="product-link">
            <div class="product-thumb">${thumb}</div>
            <div class="product-info">
              <div class="product-name">${p.name}</div>
              <p class="product-desc">${p.description || ''}</p>
              <div class="product-meta">
                <span class="product-score">${p.score || '-'}</span>
                <span class="product-date">${p.date}</span>
                <div class="product-tags">${tags}</div>
              </div>
            </div>
          </a>
          <button class="unstar-btn" data-slug="${slug}" onclick="unstarProduct(this)" title="取消标星" aria-label="取消标星">✕</button>
        </div>`;
    }

    function renderBatch() {
      const list = document.getElementById('product-list');
      const end = Math.min(shown + PAGE_SIZE, starredProducts.length);
      for (let i = shown; i < end; i++) {
        list.insertAdjacentHTML('beforeend', renderProduct(starredProducts[i]));
      }
      shown = end;
      const existingBtn = document.getElementById('load-more');
      if (existingBtn) existingBtn.remove();
      if (shown < starredProducts.length) {
        const btn = document.createElement('button');
        btn.id = 'load-more';
        btn.className = 'load-more-btn';
        btn.textContent = `查看更多（剩余 ${starredProducts.length - shown} 个）`;
        btn.onclick = renderBatch;
        list.appendChild(btn);
      }
    }

    function unstarProduct(btn) {
      const slug = (btn.getAttribute('data-slug') || '').toLowerCase();
      if (!slug) return;
      let arr = getStarredSlugs();
      const idx = arr.indexOf(slug);
      if (idx !== -1) {
        arr.splice(idx, 1);
        saveStarredSlugs(arr);
      }
      const item = btn.closest('.product-item');
      if (item) {
        item.style.transition = 'opacity .2s, transform .2s';
        item.style.opacity = '0';
        item.style.transform = 'translateX(20px)';
        setTimeout(() => {
          item.remove();
          starredProducts = starredProducts.filter(p => (p.slug || '').toLowerCase() !== slug);
          updateCount();
          if (starredProducts.length === 0) showEmpty();
        }, 200);
      }
      updateStarBadges();
      window.dispatchEvent(new CustomEvent('star-changed', { detail: { slug: slug, starred: false } }));
    }

    function updateCount() {
      const el = document.getElementById('star-count');
      if (el) el.textContent = `共 ${starredProducts.length} 个标星产品`;
    }

    function showEmpty() {
      document.getElementById('product-list').innerHTML =
        '<div class="no-results">' +
        '<div class="empty-ic">⭐</div>' +
        '<p>还没有标星的产品</p>' +
        '<p style="font-size:.85rem;margin-top:8px">在产品详情页点击「标星」按钮，即可在此处查看</p>' +
        '<a href="./" class="load-more-btn" style="display:inline-block;margin-top:20px">去发现产品</a>' +
        '</div>';
    }

    function renderList() {
      const list = document.getElementById('product-list');
      list.innerHTML = '';
      shown = 0;
      if (starredProducts.length === 0) {
        showEmpty();
        return;
      }
      updateCount();
      renderBatch();
    }

    function refreshFromStorage() {
      const slugs = getStarredSlugs();
      const slugSet = new Set(slugs.map(s => String(s).toLowerCase()));
      starredProducts = allProducts.filter(p => slugSet.has((p.slug || '').toLowerCase()));
      starredProducts.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
      renderList();
    }

    async function init() {
      try {
        const resp = await fetch('all-products.json');
        allProducts = await resp.json();
      } catch (e) {
        document.getElementById('product-list').innerHTML = '<div class="no-results">数据加载失败，请刷新重试</div>';
        return;
      }
      refreshFromStorage();
    }

    init();

    // 监听标星变化实时同步（Modal 内取消标星 / 其他标签页）
    window.addEventListener('star-changed', function() { refreshFromStorage(); });
    window.addEventListener('storage', function(e) {
      if (e.key === STAR_KEY) refreshFromStorage();
    });

    // 星标页：产品点击用 Modal 打开详情（桌面端，事件委托适配动态渲染）
    (function() {
      if (!window.matchMedia('(min-width: 769px)').matches) return;
      document.addEventListener('click', function(e) {
        const link = e.target.closest('.product-item a[href]');
        if (!link) return;
        if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        const item = link.closest('.product-item');
        const name = (item && item.querySelector('.product-name')) ? item.querySelector('.product-name').textContent.trim() : '';
        openProductModal(link.getAttribute('href'), name);
      });
    })();
"""

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>星标项目 · AI 产品雷达</title>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.css">
  <script src="https://cdn.jsdelivr.net/npm/@fancyapps/ui@5.0/dist/fancybox/fancybox.umd.js" defer></script>
  <style>
{css}
{MODAL_CSS}
  </style>
</head>
<body>
  {header_html('starred', 0)}
  <main>
    <div class="container">
      <div class="star-hero">
        <h1>{icon("star")} 星标项目</h1>
        <p>你标记为值得关注的产品</p>
        <div class="star-count" id="star-count"></div>
      </div>
      <div class="product-list" id="product-list">
        <div class="loading">正在加载标星数据...</div>
      </div>
    </div>
  </main>
  {MODAL_HTML}
  {footer_html(0)}

  <script>
{STAR_JS}
{MODAL_CORE_JS}
{js}
  </script>
</body>
</html>"""

    (SITE_DIR / "starred.html").write_text(html, encoding='utf-8')
    print(f"  ⭐ 星标列表页: starred.html")


# ─── Main ─────────────────────────────────────────────────────────────

def main():
    print("🔨 构建静态网站（浅色版）...")
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
    SITE_DIR.mkdir(parents=True)

    copy_assets()
    daily_reports = load_daily_reports()
    weekly_reports = load_weekly_reports()
    generate_css()

    all_products = []
    for rpt in daily_reports:
        for prd in rpt.get('products', []):
            prd['date'] = rpt['date']
            all_products.append(prd)

    # 周报产品也加入产品页生成（如果尚未存在）
    existing_slugs = {p.get('slug', '').lower() for p in all_products}
    for rpt in weekly_reports:
        for prd in rpt.get('products', []):
            prd['date'] = rpt['date']
            if prd.get('slug', '').lower() not in existing_slugs:
                all_products.append(prd)
                existing_slugs.add(prd.get('slug', '').lower())

    generate_index(daily_reports)
    generate_daily_feed_json(daily_reports)
    generate_weekly(weekly_reports)
    generate_weekly_feed_json(weekly_reports)
    generate_weekly_detail_pages(weekly_reports)
    generate_product_pages(all_products)
    generate_archive(daily_reports)
    generate_all_products_json(all_products)
    generate_tags_page()
    generate_starred_page()

    # 自定义域名 CNAME 文件
    (SITE_DIR / "CNAME").write_text("ai-daily.asdasd.vip", encoding="utf-8")

    # 跳过 Jekyll 处理（GitHub Pages 直接发布静态文件，2026-08-08 实测修复构建失败）
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(f"✅ 完成：{SITE_DIR}  ({len(all_products)} 个产品页, {len(weekly_reports)} 期周报)")


if __name__ == '__main__':
    main()
