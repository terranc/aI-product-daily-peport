import json
import sys
import os
from datetime import datetime, timedelta, timezone

# Setup paths
BASE_DIR = '/home/pin/aI-product-daily-peport'
DATA_DIR = os.path.join(BASE_DIR, 'data')
REPORTS_DIR = os.path.join(BASE_DIR, 'reports', 'daily')
SCRIPTS_DIR = os.path.join(BASE_DIR, 'scripts')

# Selected Products (Top 5)
# We'll use the IDs from raw candidates to ensure consistency
SELECTED_PRODUCTS = [
    {
        "id": "producthunt.com/r/p/1170951",
        "name": "Memoriq",
        "slug": "memoriq",
        "description": "一款私密的 AI 记忆保险库，支持保存和管理来自 ChatGPT、Claude 等平台的对话历史。",
        "url": "https://memoriq.me/",
        "homepage": "https://memoriq.me/",
        "type": "website",
        "tags": ["AI 记忆", "知识管理", "隐私保护", "效率工具"],
        "sourceChannels": ["producthunt"],
        "sourceUrl": "https://www.producthunt.com/r/p/1170951?app_id=339",
        "analysis": {
            "targetAudience": "使用 AI 助手进行深度工作或学习的用户。",
            "useCases": ["保存 AI 生成的长文本分析", "管理跨平台的 AI 对话历史", "构建个人 AI 知识库"],
            "designIntent": "解决 AI 对话无法持久化存储、难以跨平台同步和检索的痛点。",
            "problemSolved": "AI 的“遗忘”问题，用户无法方便地找回过去与 AI 共同产出的有价值内容。",
            "tags": ["AI 记忆", "知识管理", "隐私保护", "效率工具"],
            "score": 8.5,
            "scoreReason": "填补了 AI 对话管理的一个重要空白，端到端加密增加了信任感，且支持多主流平台。",
            "competitors": ["Mem", "Notion AI", "ChatGPT History"]
        }
    },
    {
        "id": "producthunt.com/r/p/1171217",
        "name": "Slashy",
        "slug": "slashy",
        "description": "一个 AI 原生的邮件助手，能以你的语气起草回复、分类邮件并追踪待办。",
        "url": "https://slashy.ai/",
        "homepage": "https://slashy.ai/",
        "type": "website",
        "tags": ["AI 邮件", "办公自动化", "沟通协作", "效率提升"],
        "sourceChannels": ["producthunt"],
        "sourceUrl": "https://www.producthunt.com/r/p/1171217?app_id=339",
        "analysis": {
            "targetAudience": "需要处理大量邮件、追求高效沟通的职场人士。",
            "useCases": ["自动起草邮件回复", "邮件优先级分类与摘要", "追踪邮件中的待办事项"],
            "designIntent": "打造一个 AI 原生的邮件客户端，让 AI 深度参与邮件处理的全流程。",
            "problemSolved": "传统邮件客户端效率低下，AI 介入往往只是辅助，Slashy 提供了更一体化的体验。",
            "tags": ["AI 邮件", "办公自动化", "沟通协作", "效率提升"],
            "score": 8.0,
            "scoreReason": "邮件是职场核心场景，AI 原生的体验相比插件形式更有潜力改变用户习惯。",
            "competitors": ["Superhuman", "Spark Mail", "Gmail Copilot"]
        }
    },
    {
        "id": "producthunt.com/r/p/1139531",
        "name": "Allergo",
        "slug": "allergo",
        "description": "利用 AI 生成多语言过敏原翻译卡片，帮助旅行者在海外安全饮食。",
        "url": "https://allergo.app/",
        "homepage": "https://allergo.app/",
        "type": "website",
        "tags": ["旅行工具", "健康安全", "AI 翻译", "生活服务"],
        "sourceChannels": ["producthunt"],
        "sourceUrl": "https://www.producthunt.com/r/p/1139531?app_id=339",
        "analysis": {
            "targetAudience": "有食物过敏或饮食限制的旅行者。",
            "useCases": ["生成多语言过敏原翻译卡片", "在海外餐厅出示过敏信息", "紧急情况下的医疗提示"],
            "designIntent": "利用 AI 快速生成精准的过敏原翻译，解决跨语言环境下的健康安全隐患。",
            "problemSolved": "旅行中无法准确表达过敏原，导致饮食风险。",
            "tags": ["旅行工具", "健康安全", "AI 翻译", "生活服务"],
            "score": 7.5,
            "scoreReason": "场景极度垂直且刚需，支持 Apple Wallet 离线显示非常实用。",
            "competitors": ["Allergy Amulet", "Google Translate"]
        }
    },
    {
        "id": "producthunt.com/r/p/1169603",
        "name": "LocIn AI",
        "slug": "locin-ai",
        "description": "AI 驱动的应用本地化工具，能够根据品牌语调自动翻译并优化应用内容。",
        "url": "https://locin.ai/",
        "homepage": "https://locin.ai/",
        "type": "website",
        "tags": ["AI 本地化", "开发者工具", "翻译", "品牌语调"],
        "sourceChannels": ["producthunt"],
        "sourceUrl": "https://www.producthunt.com/r/p/1169603?app_id=339",
        "analysis": {
            "targetAudience": "需要进行 App 或网站国际化的开发者和产品经理。",
            "useCases": ["根据品牌语调自动翻译应用文案", "管理多语言翻译项目", "优化本地化内容"],
            "designIntent": "用 AI 理解语调（Tone-aware）来提升本地化的质量，而非死板的机器翻译。",
            "problemSolved": "传统翻译工具难以把握品牌语调，导致本地化内容生硬。",
            "tags": ["AI 本地化", "开发者工具", "翻译", "品牌语调"],
            "score": 7.0,
            "scoreReason": "解决了本地化中的一个高级痛点（语调一致性），对出海团队有吸引力。",
            "competitors": ["Lokalise", "Crowdin", "DeepL"]
        }
    },
    {
        "id": "producthunt.com/r/p/1170971",
        "name": "Taste Lab",
        "slug": "taste-lab",
        "description": "通过 AI 提取任何网站的设计 DNA，包括配色、字体和布局风格。",
        "url": "https://taste.lab/",
        "homepage": "https://taste.lab/",
        "type": "website",
        "tags": ["UI 设计", "设计分析", "竞品研究", "AI 辅助设计"],
        "sourceChannels": ["producthunt"],
        "sourceUrl": "https://www.producthunt.com/r/p/1170971?app_id=339",
        "analysis": {
            "targetAudience": "UI/UX 设计师、前端开发、产品经理。",
            "useCases": ["分析竞争对手网站的设计风格", "提取配色方案和字体", "获取设计灵感"],
            "designIntent": "让 AI 自动“拆解”网站的设计 DNA，辅助设计决策。",
            "problemSolved": "手动分析网站设计元素耗时且容易遗漏。",
            "tags": ["UI 设计", "设计分析", "竞品研究", "AI 辅助设计"],
            "score": 6.5,
            "scoreReason": "对设计师有不错的辅助价值，但可能面临竞品分析工具的挑战。",
            "competitors": ["Dribbble", "Behance", "Landingfolio"]
        }
    }
]

def _cleanup_old_screenshots(keep_days=60):
    """删除 assets/screenshots/ 中于 keep_days 天前（从今天倒数）的所有截图文件"""
    base_dir = BASE_DIR
    cutoff = datetime.now(timezone.utc) - timedelta(days=keep_days)
    dir_path = os.path.join(base_dir, 'assets', 'screenshots')
    if not os.path.isdir(dir_path):
        return
    for f in os.listdir(dir_path):
        filepath = os.path.join(dir_path, f)
        if os.path.isfile(filepath):
            mtime = os.path.getmtime(filepath)
            if mtime < cutoff.timestamp():
                try:
                    os.remove(filepath)
                except OSError:
                    pass


def main():
    today_str = datetime.now().strftime('%Y-%m-%d')
    now_iso = datetime.now(timezone.utc).isoformat()
    
    # 1. Prepare Report
    report_products = []
    for prod in SELECTED_PRODUCTS:
        report_prod = prod.copy()
        report_prod['firstSeen'] = now_iso
        report_prod['appStoreName'] = None
        report_prod['appStoreUrl'] = None
        report_prod['screenshotUrl'] = None # Screenshots skipped for now due to timeout
        report_prod['appStoreScreenshots'] = []
        report_products.append(report_prod)
        
    report = {
        "date": today_str,
        "generatedAt": now_iso,
        "productCount": len(report_products),
        "products": report_products
    }
    
    report_path = os.path.join(REPORTS_DIR, f"{today_str}.json")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Report saved to {report_path}")
    
    _cleanup_old_screenshots()
    
    # 2. Update Database
    db_path = os.path.join(DATA_DIR, 'products.json')
    with open(db_path, 'r', encoding='utf-8') as f:
        db = json.load(f)
        
    cooldown_expire = (datetime.now(timezone.utc) + timedelta(days=14)).isoformat()
    
    for prod in SELECTED_PRODUCTS:
        db_prod = prod.copy()
        db_prod['cooldownExpiresAt'] = cooldown_expire
        db_prod['metrics'] = {
            "weeklyViews": 0,
            "growthRate": 0,
            "featuredInDaily": True,
            "featuredInWeekly": False
        }
        db_prod['firstSeen'] = now_iso
        db_prod['lastSeen'] = now_iso
        
        exists = False
        for i, existing in enumerate(db['products']):
            if existing.get('id') == prod['id']:
                db['products'][i].update(db_prod)
                exists = True
                break
        if not exists:
            db['products'].append(db_prod)
            
    with open(db_path, 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
    print("Database updated.")

if __name__ == "__main__":
    main()
