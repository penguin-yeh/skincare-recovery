#!/usr/bin/env python3
"""由 content 產生 index.html。改內容改這支，再執行 python3 scripts/build.py。"""
import pathlib

A = "照醫師指示"

# 時間軸：groups 只用 保養 / 吃 / 作息 / 注意
S = []

S.append(dict(
    id="pre14", title="術前兩週", dates="11/28 – 12/8",
    note="把皮膚養穩，不要有新變化。",
    groups=[
        ("保養", [
            "早上：洗臉 → 維他命 C → 防曬",
            "維他命 C 刺痛就改隔天擦",
            "晚上：照「晚上怎麼擦」選一種",
            "保濕面膜一週 2–3 次",
            "不去角質，不做其他醫美",
            "不自己加擦 A 酸或 A 醇",
            "不換新保養品",
        ]),
        ("吃", [
            f"口服 A 酸：停與恢復都<b>{A}</b>",
            "看診時告訴醫師你在吃",
            f"停魚油（術前 1–2 週）；恢復<b>{A}</b>",
            "高劑量維他命 E、銀杏、薑黃一起停",
            "其他補充品照上方「補充品」吃",
        ]),
        ("作息", [
            "睡滿 7–8 小時，時間固定",
        ]),
        ("注意", [
            "避免曬傷",
            "12/12 後 5–7 天沒重要活動",
            "準備護唇膏",
            "要化妝就照「防曬怎麼選」",
        ]),
    ],
))

S.append(dict(
    id="pre3", title="術前 2–3 天", dates="12/9 – 12/11",
    note="停刺激、備好東西、確認皮膚狀況。",
    groups=[
        ("保養", [
            "停擦維他命 C 精華和酸類",
            "早上：洗臉 → Hydrance UV",
            "晚上：洗臉 → CeraVe 乳液",
        ]),
        ("吃", [
            f"魚油等維持停用；恢復<b>{A}</b>",
            "其他補充品照吃",
            f"口服 A 酸：<b>{A}</b>，再提醒醫師",
        ]),
        ("作息", [
            "睡滿 7–8 小時，時間固定",
            "12/11 晚上不要熬夜",
        ]),
        ("注意", [
            "檢查有沒有皰疹或發炎大痘",
            "洗枕頭套、毛巾、化妝刷",
            "備妥活泉水、B5、Cicaplast、面膜、SPF30、護唇膏",
            "可照常化妝，不用酸和維他命 C",
        ]),
    ],
))

S.append(dict(
    id="d0", title="療程當天", dates="12/12（六）",
    note="早點到，讓麻藥有時間作用。",
    groups=[
        ("保養", [
            "素顏、洗好臉再去",
            "提早到，讓麻藥有時間作用",
        ]),
        ("吃", [
            f"告訴醫師你在吃口服 A 酸（恢復<b>{A}</b>）",
            f"何時恢復、魚油何時恢復，<b>{A}</b>",
        ]),
        ("作息", [
            "前一晚睡滿 7–8 小時",
        ]),
        ("注意", [
            "口罩、帽子帶著",
            "問醫師要不要加 TCA CROSS",
            "當天不化妝",
        ]),
    ],
))

S.append(dict(
    id="tca", title="如果加做 TCA CROSS", dates="醫師決定要不要加",
    tone="tca",
    note="只點在深凹洞，是一顆一顆的小痂，不是整臉厚痂。",
    groups=[
        ("會怎麼恢復", [
            "當天先變白，再變紅褐色薄痂",
            "小痂約 3–7 天自己掉",
            "掉了會留下粉紅色",
            "第 3–5 天最明顯",
        ]),
        ("要做到", [
            "<b>不摳、不撕、不搓</b>，痂讓它自己掉",
            f"遮瑕等醫師說可以再上（<b>{A}</b>）",
            "上妝輕輕拍，不推不搓",
            "卸妝要很輕，不要搓掉痂",
            "<b>嚴格防曬</b>，出門加帽子",
            f"能不能加做 TCA，<b>{A}</b>",
        ]),
    ],
))

S.append(dict(
    id="d01", title="術後當天～第 1 天", dates="12/12 – 12/13",
    note="泛紅、發熱、緊繃都屬正常。",
    groups=[
        ("保養", [
            "剛做完：先什麼都不擦",
            "3–4 小時後開始保養，睡前再一次",
            "清水輕洗，毛巾輕拍乾",
            "噴活泉水，不擦乾",
            "輕拍 CeraVe B5 精華",
            "薄擦 Cicaplast B5",
            "12/13 可用溫和潔面乳、開始防曬",
            "早上：洗臉 → 活泉水 → B5 → 雅漾 SPF30",
            "早上不擦 Cicaplast",
            "保濕面膜第 1–4 天可加量",
        ]),
        ("吃", [
            "不喝酒",
            "蛋白質吃夠：魚、蛋、豆腐、雞肉",
            "水果照常，多喝水",
            "沒過敏，海鮮不用忌口",
            "補充品照吃",
            "不要自己吃布洛芬或口服類固醇",
            f"口服 A 酸何時恢復：<b>{A}</b>",
        ]),
        ("作息", [
            "當天早點睡，睡滿 7–8 小時",
            "乾淨枕頭套，頭墊高",
        ]),
        ("注意", [
            "當天不淋浴、不流汗、不運動",
            "24 小時內不泡澡、不去三溫暖",
            "出門擦 SPF30、戴帽子",
            "不抓、不摳、不撕皮",
            "當天不化妝",
            f"不刺痛、不滲液才可淡妝（<b>{A}</b>）",
        ]),
    ],
))

S.append(dict(
    id="d24", title="第 2–4 天", dates="12/14 – 12/16",
    note="乾燥、緊繃，可能脫屑或冒小白頭。",
    groups=[
        ("保養", [
            "晚上緊繃：洗臉 → B5 → 乳液",
            "局部脫皮：乳液後，乾處點 Cicaplast",
            "整臉很乾：B5 → 乳液 → Cicaplast",
            "早上：洗臉 → 活泉水 → B5 → 防曬",
            "Cicaplast 只在晚上用",
            "保濕面膜可加量，刺痛就拿掉",
            "發熱時隨時噴活泉水",
            "維他命 C、酸類、A 醇還不要擦",
        ]),
        ("吃", [
            "蛋白質和水分繼續顧",
            "不喝酒",
            "補充品照吃",
            "不要自己吃消炎藥消腫",
        ]),
        ("作息", [
            "睡滿 7–8 小時，時間固定",
            "枕頭套保持乾淨，頭墊高",
        ]),
        ("注意", [
            "脫屑、小白頭不要撕、不要擠",
            "不做激烈運動、不大量流汗",
            "不泡湯、不三溫暖、不游泳",
            "皮膚不刺痛才可上妝，輕拍輕卸",
            "晚上一定卸乾淨",
        ]),
    ],
))

S.append(dict(
    id="d57", title="第 5–7 天", dates="12/17 – 12/19",
    note="大致恢復。不刺痛、不脫皮再慢慢加回活性成分。",
    groups=[
        ("保養", [
            "晚上改回 CeraVe 乳液當主力",
            "不刺痛不脫皮，再加回維他命 C",
            "一次只加回一樣，刺痛就停",
            "局部乾處繼續點 Cicaplast",
            "不刺痛不泛紅後，戶外用 Anessa",
            "面膜回到一週 2–3 次",
            "酸類、A 醇停滿 5–7 天",
            f"不自己加擦 A 酸或 A 醇（<b>{A}</b>）",
        ]),
        ("吃", [
            "補充品繼續吃",
            "膠原蛋白粉連續 8–12 週",
            f"魚油、口服 A 酸何時恢復：<b>{A}</b>",
        ]),
        ("作息", [
            "睡滿 7–8 小時，時間固定",
        ]),
        ("注意", [
            "可開始輕度運動",
            "一週內不游泳（12/20 起）",
            "不撕皮、不摳臉、不去角質",
            "TCA 小痂沒掉不要摳",
            "可照常化妝，晚上卸乾淨",
        ]),
    ],
))

S.append(dict(
    id="w2", title="第 2 週", dates="12/20 – 12/26",
    note="12/26 是第一個檢查點。",
    groups=[
        ("保養", [
            "回到日常流程",
            "防曬每天照擦，室內也擦",
            "活性成分一次加回一樣",
            "第 14 天後才考慮換膚類療程",
            f"其他醫美間隔 2–4 週，<b>{A}</b>",
        ]),
        ("吃", [
            "補充品照吃",
            f"口服 A 酸、魚油恢復時間：<b>{A}</b>",
        ]),
        ("作息", [
            "維持 7–8 小時固定睡眠",
        ]),
        ("注意", [
            "運動可恢復正常",
            "可游泳（皮膚沒破口、不刺痛）",
            "持續避免曬傷",
            "兩週後還粗糙刺痛，回診",
            "掉痂後的紅可輕拍遮瑕",
        ]),
    ],
))

FOUR = [
    ("口服 A 酸", f"停藥與恢復都<b>{A}</b>；看診一定要告訴醫師。"),
    ("每天擦防曬", "室內也建議擦，這是防反黑最重要的一步。"),
    ("不自己加 A 酸或 A 醇", "已經在吃口服 A 酸，想加先<b>照醫師指示</b>。"),
    ("睡滿 7–8 小時", "23:00 前後上床，時間固定。"),
    ("冬天保濕要更積極", "冬天皮膚會更乾，保濕要比上次積極。"),
]

ADV = [
    ("吃什麼", [
        "<b>蛋白質</b>：每餐一份（蛋、豆漿、雞、魚、豆腐）",
        "<b>目標</b>：約體重 × 1.2–1.5 g",
        "60 公斤大約 72–90 g",
        "<b>估量</b>：蛋 1 顆約 6 g，豆漿 1 杯約 7 g",
        "手掌大雞胸或魚約 20–25 g",
        "板豆腐一塊約 12 g",
        "吃過量沒有更好",
        "<b>蔬菜</b>：每餐約 1 碗",
        "<b>維他命 C</b>：每天芭樂半顆或奇異果 1–2 顆",
        "<b>鋅</b>：吃蛋、雞肉、牛肉、豆類就夠，不用另外補",
        "<b>水</b>：白天分次喝，尿液淡黃色即可",
        "沒過敏，海鮮不用忌口",
        "<b>辛辣、油炸</b>：術後前 3 天先少吃",
    ]),
    ("補充品怎麼吃", [
        "<b>維他命 C</b>：早餐後，照包裝劑量",
        "<b>膠原蛋白粉</b>：早上加進豆漿，連續 8–12 週",
        "<b>蔬菜粉</b>：早餐沖水；確認沒加維他命 A",
        "<b>益生菌</b>：早餐前後，照包裝，避開熱飲",
        "<b>抹茶粉</b>：早上或中午，最晚下午 2 點",
        f"<b>魚油等</b>：術前已停，恢復<b>{A}</b>",
        f"<b>口服 A 酸</b>：停藥與恢復一律<b>{A}</b>",
    ]),
    ("術後前 3 天怎麼吃", [
        "<b>07:30</b> 蛋 2 顆 + 豆漿 + 地瓜或吐司",
        "<b>12:00</b> 雞、魚或豆腐 + 青菜 + 飯",
        "<b>15:30</b> 優格加藍莓，或茶葉蛋",
        "<b>19:00</b> 清蒸魚、燙青菜、清湯",
        "<b>22:30</b> 晚間保養，23:00 上床",
    ]),
    ("睡眠怎麼排", [
        "<b>23:00</b> 上床，<b>07:00</b> 起，睡滿 8 小時",
        "<b>18:00</b> 下班後，19:00 左右吃晚餐",
        "<b>21:30</b> 螢幕調暗、關工作訊息",
        "<b>22:30</b> 晚間保養",
        "<b>週末</b> 起床不要比平日晚超過 1 小時",
        "<b>12/11（五）</b> 不熬夜、不喝酒",
        "<b>睡姿</b>：頭墊高、盡量仰睡",
        "<b>枕頭套</b>：術後前 3 晚換乾淨的",
        "12/12–16 盡量不排最累的事",
    ]),
    ("洗澡、流汗、運動", [
        "<b>12/12</b> 當天不淋浴、不運動",
        "<b>12/13</b> 起可溫水短淋浴、散步",
        "洗澡水不要燙，泡沫不要流過臉",
        "<b>12/17</b> 起輕度運動",
        "<b>12/20</b> 起恢復正常運動、可游泳",
        "<b>泡湯三溫暖</b> 至少等 12/19 之後",
    ]),
    ("酒、菸、咖啡因", [
        "<b>酒</b>：12/5–12/19 不碰；喝酒請<b>照醫師指示</b>",
        "<b>菸</b>：術前術後都避開",
        "<b>咖啡、茶、抹茶</b>：1–2 杯，下午 2 點前喝完",
        "以水和無糖豆漿為主，手搖飲別當水喝",
    ]),
]

SUN = [
    ("室內、不化妝", "雅漾 Hydrance UV（保濕加防曬）"),
    ("要化妝", "理膚寶水潤色防曬（兼打底）"),
    ("戶外、長時間曬", "Anessa 小金瓶，記得補擦"),
    ("術後頭一兩天", "雅漾 SPF30，出門加帽子"),
]
NIGHT = [
    ("普通", "洗臉 → CeraVe 乳液"),
    ("緊繃、乾", "洗臉 → B5 精華 → 乳液"),
    ("局部脫皮", "乳液後，乾處點 Cicaplast"),
    ("整臉很乾", "B5 → 乳液 → Cicaplast 薄擦"),
]
MAKEUP = [
    "保養每層等 2–3 分鐘，防曬等它乾",
    "衛生紙輕按吸油",
    "Fit Me 遮瑕 → 氣墊輕拍 → 再點一次遮瑕",
    "惹我蜜粉定妝；晚上一定卸乾淨",
]
WARN = [
    "超過 72 小時，紅、腫、熱、痛沒有變好反而變嚴重",
    "流膿、結黃痂、發燒",
    "出現成群的小水泡（可能是皰疹）",
    "大量爆痘，或兩週後皮膚還是很粗糙刺痛",
]
REFS = [
    ("Diet in Wound Care: Can Nutrition Impact Healing?（Cutis 2021）", "https://doi.org/10.12788/cutis.0407"),
    ("睡眠限制會延遲皮膚屏障修復（J Appl Physiol 2018）", "https://doi.org/10.1152/japplphysiol.00547.2017"),
    ("Stress-Induced Changes in Skin Barrier Function in Healthy Women（J Invest Dermatol 2001）", "https://www.jidonline.org/article/S0022-202X%2815%2941329-6/fulltext"),
    ("Factors Affecting Wound Healing（酒精、抽菸）", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2903966/"),
    ("Effects of Oral Collagen for Skin Anti-Aging（Nutrients 2023）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10180699/"),
    ("Caffeine Effects on Sleep Taken 0, 3, or 6 Hours before Going to Bed（J Clin Sleep Med 2013）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/"),
    ("Stone Oak Dermatology：微針術前術後衛教", "https://www.stoneoakdermatology.com/media/uploads/2023/07/Microneedling-Pre-and-Post-Care-Instructions.pdf"),
    ("荃威診所：微針電波術後護理及注意事項", "https://www.wholehealth8899.com/article_detail/47"),
]


def tag_ids(sec):
    n = 0
    out = []
    for g, items in sec["groups"]:
        its = []
        for t in items:
            its.append((f"{sec['id']}-{n}", t))
            n += 1
        out.append((g, its))
    return out


def render_item(i, t):
    return f'<li><label><input type="checkbox" data-k="{i}"><span>{t}</span></label></li>'


def render_sec(sec):
    tone = sec.get("tone", "")
    g = ""
    for name, its in tag_ids(sec):
        g += f"<h3>{name}</h3><ul class=\"list\">" + "".join(render_item(i, t) for i, t in its) + "</ul>"
    return (
        f'<details class="card {tone}" id="{sec["id"]}" data-sec="{sec["id"]}">'
        f"<summary><div><h2>{sec['title']}</h2><p class=\"dates\">{sec['dates']}</p></div>"
        f'<span class="prog" data-prog="{sec["id"]}">0/0</span></summary>'
        f'<p class="note">{sec["note"]}</p>{g}</details>'
    )


NAV = [("boost", "恢復更快")]
NAV += [(s["id"], s["title"].replace("如果加做 TCA CROSS", "TCA 加做")) for s in S]
NAV += [("ref", "快速對照"), ("warn", "回診警訊"), ("refs", "參考")]

chips = "".join(f'<a class="chip" href="#{i}">{t}</a>' for i, t in NAV)
secs = "".join(render_sec(s) for s in S)
four = "".join(f"<li><b>{a}</b>：{b}</li>" for a, b in FOUR)
sec_ids = ",".join(f'"{s["id"]}"' for s in S)

adv_bits = []
for name, items in ADV:
    adv_bits.append(f"<h3>{name}</h3><ul class=\"plain\">" + "".join(f"<li>{t}</li>" for t in items) + "</ul>")
boost_html = (
    '<section class="card boost" id="boost">'
    "<h2>怎麼恢復更快</h2>"
    '<p class="note" style="margin-top:.35rem">吃什麼、怎麼睡、什麼時候恢復運動。細節按階段看下面的時間軸。</p>'
    + "".join(adv_bits) +
    f'<p class="mini">口服 A 酸、魚油的停藥與恢復一律<b>{A}</b>。這不是醫療建議。</p>'
    "</section>"
)

sun = "".join(f"<li><b>{a}</b>：{b}</li>" for a, b in SUN)
night = "".join(f"<li><b>{a}</b>：{b}</li>" for a, b in NIGHT)
makeup = "".join(f"<li>{t}</li>" for t in MAKEUP)
ref_html = (
    '<details class="card" id="ref">'
    "<summary><div><h2>快速對照</h2><p class=\"dates\">防曬 · 晚上怎麼擦 · 上妝</p></div></summary>"
    "<h3>防曬怎麼選（每天都要擦）</h3><ul class=\"plain\">" + sun + "</ul>"
    "<h3>晚上怎麼擦</h3><ul class=\"plain\">" + night + "</ul>"
    '<p class="mini">B5 精華擦在乳液前面；Cicaplast 擦在最後一步。早上不擦 Cicaplast。</p>'
    "<h3>上妝順序</h3><ul class=\"plain\">" + makeup + "</ul>"
    "</details>"
)
warn = "".join(f"<li>{w}</li>" for w in WARN)
refs = "".join(f'<li><a href="{u}" rel="noopener noreferrer">{t}</a></li>' for t, u in REFS)
refs_html = (
    '<details class="card refs" id="refs">'
    "<summary><div><h2>參考</h2><p class=\"dates\">飲食、睡眠、診所衛教來源</p></div></summary>"
    f'<ol class="reflist">{refs}</ol></details>'
)

CSS = r"""
:root{color-scheme:light;--bg:#eef3f1;--fg:#16262a;--muted:#52666a;--paper:#fafcfb;--line:#cddad6;--mast:#0f5f66;--mast-fg:#f2fcfb;--mast-muted:#cfeeea;--accent:#0f5f66;--tca-bg:#fff3ea;--tca-line:#e3b08a;--tca-ink:#8a3d08;--warn-bg:#fdecec;--warn-line:#d89a9a;--warn-ink:#8a1f1f;--now:#c2410c;--sans:ui-sans-serif,system-ui,-apple-system,"Segoe UI","Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0c1517;--fg:#e4f2f1;--muted:#a9c3c2;--paper:#142225;--line:#2a4246;--mast:#08383d;--mast-fg:#eefcfb;--mast-muted:#b9e0dc;--accent:#6fd3cc;--tca-bg:#2b1d12;--tca-line:#a0693c;--tca-ink:#ffd7b0;--warn-bg:#2e1616;--warn-line:#a05555;--warn-ink:#ffc9c9;--now:#ff9a6e}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:3.6rem}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.55;font-size:16px;-webkit-text-size-adjust:100%}
.mast{background:var(--mast);color:var(--mast-fg);border-top:4px solid var(--now);padding:1.1rem 1rem 1rem}
.wrap{max-width:42rem;margin:0 auto}
.mast .kicker{margin:0;font-size:.78rem;letter-spacing:.08em;color:var(--mast-muted);font-weight:700}
.mast h1{margin:.15rem 0 .25rem;font-size:1.5rem;line-height:1.25}
.mast p{margin:0;color:var(--mast-muted);font-size:.88rem}
.count{display:flex;align-items:baseline;gap:.5rem;margin-top:.7rem}
.count b{font-size:2.4rem;line-height:1;color:#fff}
.count span{color:var(--mast-muted);font-size:.92rem}
.bar{height:.45rem;border-radius:999px;background:rgba(255,255,255,.22);margin-top:.6rem;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:#fff;transition:width .2s}
.barlabel{font-size:.76rem;color:var(--mast-muted);margin-top:.25rem}
nav.chips{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:.5rem 1rem}
nav.chips .in{display:flex;gap:.4rem;max-width:42rem;margin:0 auto;overflow-x:auto;scrollbar-width:none;overscroll-behavior-x:contain}
nav.chips .in::-webkit-scrollbar{display:none}
.chip{flex:none;border:1px solid var(--line);border-radius:999px;padding:.3rem .8rem;font-size:.82rem;font-weight:700;color:var(--fg);background:var(--paper);text-decoration:none;white-space:nowrap}
.chip.now{border-color:var(--now);color:var(--now)}
main{max-width:42rem;margin:0 auto;padding:1rem 1rem 3rem}
.card{background:var(--paper);border:1px solid var(--line);border-radius:.85rem;padding:1rem;margin:0 0 .75rem}
.card.now{border-color:var(--now);border-width:2px}
.card h2{margin:0;font-size:1.15rem}
.dates{margin:.1rem 0 0;color:var(--muted);font-size:.85rem;font-weight:700}
.card.now .dates::after{content:"　← 現在在這裡";color:var(--now)}
.prog{flex:none;border-radius:999px;border:1px solid var(--line);padding:.1rem .55rem;font-size:.78rem;font-weight:700;color:var(--muted)}
.prog.done{background:var(--accent);border-color:var(--accent);color:var(--paper)}
.note{margin:.45rem 0 0;color:var(--muted);font-size:.88rem}
h3{margin:1rem 0 .15rem;font-size:.8rem;letter-spacing:.06em;color:var(--accent)}
.list,.plain{list-style:none;margin:0;padding:0}
.list li{border-top:1px solid var(--line)}
.list li:first-child,.plain li:first-child{border-top:0}
label{display:flex;gap:.65rem;align-items:flex-start;padding:.5rem 0;cursor:pointer}
input[type=checkbox]{flex:none;width:1.25rem;height:1.25rem;margin:.12rem 0 0;accent-color:var(--accent)}
input:checked+span{color:var(--muted);text-decoration:line-through;text-decoration-color:var(--line)}
.plain li{padding:.4rem 0;border-top:1px solid var(--line);font-size:.95rem}
.plain li:first-child{border-top:0}
.four{background:var(--paper);border:1px solid var(--line);border-left:4px solid var(--now);border-radius:.85rem;padding:.9rem 1rem;margin:0 0 .75rem}
.four h2{margin:0 0 .35rem;font-size:1.05rem}
.four ul{margin:0;padding-left:1.15rem;font-size:.92rem}
.four li{margin:.28rem 0}
.card.tca{background:var(--tca-bg);border-color:var(--tca-line)}
.card.tca h2,.card.tca h3{color:var(--tca-ink)}
.card.tca .list li{border-color:var(--tca-line)}
.card.tca input{accent-color:var(--tca-ink)}
.card.warn{background:var(--warn-bg);border-color:var(--warn-line)}
.card.warn h2{color:var(--warn-ink)}
.card.warn ul{margin:.5rem 0 0;padding-left:1.15rem}
.card.warn li{margin:.3rem 0}
.mini{font-size:.78rem;color:var(--muted);margin:.7rem 0 0}
.reflist{margin:.6rem 0 0;padding-left:1.3rem;font-size:.85rem}
.reflist li{margin:.35rem 0}
.reflist a{color:var(--accent)}
details.card>summary{display:flex;justify-content:space-between;align-items:flex-start;gap:.6rem;cursor:pointer;list-style:none}
details.card>summary::-webkit-details-marker,details.card>summary::marker{display:none;content:""}
details.card>summary::after{content:"";flex:none;width:.55rem;height:.55rem;margin-top:.55rem;border-right:2px solid var(--muted);border-bottom:2px solid var(--muted);transform:rotate(45deg);transition:transform .15s}
details.card[open]>summary::after{transform:rotate(225deg);margin-top:.7rem}
details.card>summary{margin:-.15rem 0}
details.card[open]>summary{margin-bottom:.15rem}
.reset{display:block;margin:.25rem 0 1rem;width:100%;border:1px solid var(--line);border-radius:999px;background:var(--paper);color:var(--muted);padding:.55rem;font:inherit;font-size:.85rem;cursor:pointer}
footer{max-width:42rem;margin:0 auto;padding:0 1rem 2.5rem;color:var(--muted);font-size:.8rem}
footer p{margin:.3rem 0}
"""

JS = r"""
(function(){
var KEY="skincare-recovery-1212:v1";
var SECS=[%SECS%];
var DATES={pre14:["2026-11-28","2026-12-08"],pre3:["2026-12-09","2026-12-11"],d0:["2026-12-12","2026-12-12"],d01:["2026-12-12","2026-12-13"],d24:["2026-12-14","2026-12-16"],d57:["2026-12-17","2026-12-19"],w2:["2026-12-20","2026-12-26"]};
var st={};try{st=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
var boxes=[].slice.call(document.querySelectorAll("input[data-k]"));
boxes.forEach(function(b){b.checked=!!st[b.dataset.k];b.addEventListener("change",function(){if(b.checked)st[b.dataset.k]=1;else delete st[b.dataset.k];save();upd()})});
function upd(){
 var tot=0,done=0;
 SECS.forEach(function(id){var sec=document.getElementById(id);var bs=[].slice.call(sec.querySelectorAll("input[data-k]"));var d=bs.filter(function(b){return b.checked}).length;var p=document.querySelector('[data-prog="'+id+'"]');if(p){p.textContent=d+"/"+bs.length;p.classList.toggle("done",d===bs.length&&bs.length>0)}tot+=bs.length;done+=d});
 var pct=tot?Math.round(done*100/tot):0;
 document.getElementById("barfill").style.width=pct+"%";
 document.getElementById("barlabel").textContent="已完成 "+done+" / "+tot+"（"+pct+"%）";
}
function ymd(d){return d.getFullYear()+"-"+("0"+(d.getMonth()+1)).slice(-2)+"-"+("0"+d.getDate()).slice(-2)}
var now=new Date();var today=ymd(now);
var target=new Date(2026,11,12);var t0=new Date(now.getFullYear(),now.getMonth(),now.getDate());
var diff=Math.round((target-t0)/86400000);
var c=document.getElementById("cnt"),cl=document.getElementById("cntlabel");
if(diff>0){c.textContent=diff;cl.textContent="天後做微針（12/12 週六）"}
else if(diff===0){c.textContent="今天";cl.textContent="是微針日 12/12，照「療程當天」清單走"}
else{c.textContent="第 "+(-diff)+" 天";cl.textContent="術後恢復中"}
var cur=null;
["pre14","pre3","d0","d01","d24","d57","w2"].forEach(function(id){var r=DATES[id];if(!cur&&today>=r[0]&&today<=r[1]&&id!=="d0"&&id!=="d01")cur=id});
if(today==="2026-12-12")cur="d0";else if(today==="2026-12-13")cur="d01";
if(cur){var el=document.getElementById(cur);el.classList.add("now");el.open=true;var ch=document.querySelector('.chip[href="#'+cur+'"]');if(ch)ch.classList.add("now")}
document.querySelectorAll(".chip").forEach(function(ch){ch.addEventListener("click",function(){var t=document.getElementById(ch.getAttribute("href").slice(1));if(t&&t.tagName==="DETAILS")t.open=true})});
document.getElementById("reset").addEventListener("click",function(){if(confirm("要清除所有勾選嗎？")){st={};save();boxes.forEach(function(b){b.checked=false});upd()}});
upd();
})();
""".replace("%SECS%", sec_ids)

PAGE = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="2026/12/12 得美微針術前到術後兩週保養、飲食、作息清單。">
<meta name="robots" content="noindex">
<title>微針恢復清單 12/12</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="site.webmanifest">
<meta name="apple-mobile-web-app-title" content="微針恢復">
<meta name="theme-color" content="#0f5f66" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#08383d" media="(prefers-color-scheme: dark)">
<style>{CSS}</style>
</head>
<body>
<div class="mast"><div class="wrap">
<p class="kicker">得美微針 · 雅丰</p>
<h1>微針恢復清單</h1>
<p>2026/12/12（六），可能加做 TCA CROSS。勾選會記在這台裝置上。</p>
<div class="count"><b id="cnt">–</b><span id="cntlabel"></span></div>
<div class="bar"><i id="barfill"></i></div>
<div class="barlabel" id="barlabel"></div>
</div></div>
<nav class="chips" aria-label="章節"><div class="in">{chips}</div></nav>
<main>
<div class="four"><h2>先記住五件事</h2><ul>{four}</ul></div>
{boost_html}
{secs}
<section class="card warn" id="warn"><header><div><h2>出現這些要回診</h2><p class="dates">不要等，直接聯絡雅丰</p></div></header>
<ul>{warn}</ul></section>
{ref_html}
{refs_html}
<button class="reset" id="reset" type="button">清除所有勾選</button>
</main>
<footer>
<p>依據〈得美微針保養計畫〉整理。與醫師的指示衝突時，<b>以醫師為準</b>。這不是醫療建議。</p>
<p>口服 A 酸、魚油的停藥與恢復時間一律照醫師指示。</p>
</footer>
<script>{JS}</script>
</body>
</html>
"""
out = pathlib.Path(__file__).resolve().parent.parent / "index.html"
out.write_text(PAGE, encoding="utf-8")
print("wrote", out, len(PAGE))
