#!/usr/bin/env python3
"""由 content 產生 index.html。改內容改這支，再執行 python3 scripts/build.py。"""
import html, re, pathlib

A = "照醫師指示"
# 每個 section: id, title, dates, note, groups[(name, [items])], tone
S = []

S.append(dict(id="pre14", title="術前兩週", dates="11/28 – 12/8", note="打底期：把皮膚養穩，不要有新變化。", groups=[
 ("保養", [
  "早上：溫和洗臉 → 維他命 C 精華 → 防曬（照最下面「防曬怎麼選」）。維他命 C 如果刺痛就改隔天擦",
  "晚上：看當天膚況，照最下面「晚上怎麼擦」選一種",
  "保濕面膜一週 2–3 次，冬天乾可以增加",
  "不去角質，不做雷射、換膚等其他醫美",
  "不自己加擦 A 酸或 A 醇（已經在吃口服 A 酸，疊擦容易過乾、脫皮、屏障變差；想加先問醫師）",
  "不換新保養品，避免突然過敏",
 ]),
 ("飲食與補充品", [
  f"口服 A 酸：要不要停、什麼時候停，<b>{A}</b>。看診時要告訴醫師你在吃，不要自己決定停藥日",
  "停魚油（術前 1–2 週）",
  "如果有吃高劑量維他命 E、銀杏、薑黃，一起停",
  "照吃：口服維他命 C（早餐後）、膠原蛋白粉（每天，連續 8–12 週）、益生菌、蔬菜粉（確認沒有額外添加維他命 A）、抹茶類腸胃粉（早上或中午）、每天一小把冷凍藍莓",
 ]),
 ("作息與睡眠", [
  "睡滿 7–8 小時，入睡和起床時間盡量固定（睡太少會拖慢皮膚屏障修復）",
 ]),
 ("生活注意", [
  "避免曬傷（曬傷會讓術後更容易發炎、反黑）",
  "行事曆確認：12/12 之後 5–7 天沒有重要活動",
  "準備護唇膏（吃口服 A 酸嘴唇容易乾裂）",
 ]),
 ("化妝", [
  "要化妝或會出門曬太陽的日子，防曬照「防曬怎麼選」換",
 ]),
]))

S.append(dict(id="pre3", title="術前 2–3 天", dates="12/9 – 12/11", note="最後準備：停刺激、備好東西、確認皮膚狀況。", groups=[
 ("保養", [
  "從 12/9 起，停擦維他命 C 精華和任何酸類",
  "早上：溫和洗臉 → 雅漾 Hydrance UV（它本身保濕，不用再擦乳液）",
  "晚上：照平常，普通膚況就洗臉 → CeraVe 長效清爽保濕乳",
 ]),
 ("飲食與補充品", [
  "魚油、高劑量維他命 E／銀杏／薑黃維持停用（照前兩週）",
  "其他補充品照吃",
  f"口服 A 酸：<b>{A}</b>，並再提醒醫師你有在吃",
 ]),
 ("作息與睡眠", [
  "每天睡滿 7–8 小時、時間固定；12/11 晚上不要熬夜",
 ]),
 ("生活注意", [
  "檢查有沒有皰疹、發炎的大痘痘，有的話請醫師評估要不要延期",
  "洗枕頭套、毛巾、化妝刷",
  "術後用品放在一起：雅漾活泉水、CeraVe B5 精華、Cicaplast B5、保濕面膜、雅漾抗 UV 多效隔離乳 SPF30、護唇膏",
  "避免曬傷、避免新的刺激（不嘗試新產品）",
 ]),
 ("化妝", [
  "可以照常化妝，但保養不要用維他命 C 和酸類",
 ]),
]))

S.append(dict(id="d0", title="療程當天", dates="12/12（六）", note="早點到，讓麻藥有時間作用。", groups=[
 ("保養", [
  "素顏、洗好臉再去",
  "提早到診所，讓麻藥有時間作用",
 ]),
 ("飲食與補充品", [
  f"診所有交代的用藥或飲食，<b>{A}</b>",
  f"告訴醫師你在吃口服 A 酸；術後何時恢復、魚油何時恢復，<b>{A}</b>",
 ]),
 ("作息與睡眠", [
  "前一晚睡滿 7–8 小時",
 ]),
 ("生活注意", [
  "當天和之後 5–7 天沒有重要行程（口罩、帽子帶著）",
  "請醫師看過你的疤：深的疤會配合打深一點；問醫師這次要不要加做 TCA CROSS",
 ]),
 ("化妝", [
  "當天不化妝，不帶底妝去",
 ]),
]))

S.append(dict(id="tca", title="如果加做 TCA CROSS", dates="醫師決定要不要加", tone="tca", note="TCA 只點在深凹洞裡，是一顆一顆的小痂，不是整臉厚痂。", groups=[
 ("會怎麼恢復", [
  "點完當天點到的地方會變白，之後變成紅褐色小點、結薄痂",
  "小痂大約 3–7 天會自己掉，掉了以後會留下粉紅色，紅可能再持續幾週",
  "第 3–5 天最明顯：遮瑕蓋得掉顏色，但蓋不平那個小凸起，近看還是看得到",
 ]),
 ("要做到", [
  "<b>不摳、不撕、不搓</b>，痂讓它自己掉（自己摳痂是反黑的原因之一）",
  f"遮瑕：點到的地方等醫師說可以再上（<b>{A}</b>）；可以上之後用指腹或海綿<b>輕輕拍</b>，不推、不搓、不擦太厚",
  "卸妝動作要很輕，不要把痂搓下來",
  "<b>嚴格防曬</b>：這是預防反黑（色素沉澱）最重要的一步，亞洲膚色風險較高。出門 SPF 不能少，加帽子",
  f"告訴醫師你在吃口服 A 酸，能不能加做 TCA、什麼時候做，<b>{A}</b>",
 ]),
]))

S.append(dict(id="d01", title="術後當天～第 1 天", dates="12/12 – 12/13", note="泛紅、發熱、緊繃都屬正常。麻藥退後灼熱感會加重。", groups=[
 ("保養", [
  "0 小時：泛紅發熱緊繃是正常的，先什麼都不擦",
  "3–4 小時後開始第一次保養，睡前再做一次：",
  "　① 清水輕輕洗臉，乾淨毛巾輕拍乾（不用潔面乳、不要搓）",
  "　② 雅漾活泉水：噴完不擦乾，帶著微濕進下一步。發熱時隨時噴",
  "　③ CeraVe B5 精華：輕拍，不搓揉（有理膚寶水 B5 繃帶精華也可以替代）",
  "　④ Cicaplast B5：薄薄一層鎖水",
  "12/13（24 小時後）：可以用溫和潔面乳洗臉，開始擦防曬",
  "12/13 早上：溫和洗臉 → 活泉水 → CeraVe B5 精華 → 雅漾抗 UV 多效隔離乳 SPF30（頭一兩天首選，刺激性低）。早上不擦 Cicaplast，太厚會讓防曬和底妝搓屑",
  "保濕面膜：第 1–4 天可以加量",
 ]),
 ("飲食與補充品", [
  "少喝酒（會讓泛紅更明顯）",
  "蛋白質吃夠：魚、蛋、豆腐、雞肉",
  "水果照常吃，芒果、奇異果維他命 C 高；多喝水",
  "「熱性水果」「海鮮會發」是民間說法，沒有過敏不用忌口",
  "補充品照吃（口服維他命 C、膠原蛋白粉、益生菌、蔬菜粉、抹茶類腸胃粉）",
  "不要自己吃布洛芬（ibuprofen）這類消炎止痛藥，或口服類固醇來消腫，除非醫師說可以；醫師有開的藥，照醫師指示吃（多數診所建議避免，證據有限）",
  f"口服 A 酸何時恢復：<b>{A}</b>，回診時問醫師",
 ]),
 ("作息與睡眠", [
  "當天早點睡，睡滿 7–8 小時",
  "睡覺用乾淨枕頭套，頭墊高一點",
 ]),
 ("生活注意", [
  "當天：不淋浴、不流汗、不運動；24 小時內不泡澡、不去三溫暖",
  "要出門擦雅漾 SPF30 並戴帽子",
  "不抓、不摳、不撕皮",
 ]),
 ("化妝", [
  "當天不化妝",
  f"24–48 小時後，皮膚不刺痛、不泛紅、不滲液，才可以上淡妝（<b>{A}</b>）",
 ]),
]))

S.append(dict(id="d24", title="第 2–4 天", dates="12/14 – 12/16", note="乾燥、緊繃、可能脫屑或冒小白頭。不要撕、不要擠，保濕加量。", groups=[
 ("保養", [
  "晚上照膚況選：緊繃乾 → 洗臉 → CeraVe B5 精華 → CeraVe 乳液",
  "局部脫皮 → 洗臉 → CeraVe 乳液 → 乾的地方點 Cicaplast",
  "整臉很乾（冬天又吃口服 A 酸）→ 洗臉 → B5 精華 → 乳液 → Cicaplast 薄擦",
  "早上：洗臉 → 活泉水 → B5 精華 → 防曬（Hydrance UV 或雅漾 SPF30）；Cicaplast 只在晚上用",
  "保濕面膜：第 1–4 天加量，會刺痛就拿掉",
  "發熱、緊繃時隨時噴活泉水",
  "維他命 C 精華、酸類、A 醇還不要擦",
 ]),
 ("飲食與補充品", [
  "蛋白質、水分繼續顧好，少喝酒",
  "補充品照吃",
  "仍然不要自己吃布洛芬或口服類固醇消腫，除非醫師說可以",
 ]),
 ("作息與睡眠", [
  "睡滿 7–8 小時、時間固定",
  "枕頭套保持乾淨，頭墊高一點",
 ]),
 ("生活注意", [
  "脫屑、小白頭都不要撕、不要擠、不要摳，讓它自己掉",
  "不做激烈運動、不大量流汗（第 5 天前，或到不紅為止）",
  "不泡湯、不三溫暖、不游泳",
 ]),
 ("化妝", [
  "皮膚不刺痛就可以上妝；上妝和卸妝都要輕",
  "要化妝的日子：CeraVe 乳液薄擦 → 理膚寶水潤色防曬（兼打底）→ 上妝",
  "上妝順序：保養每層等 2–3 分鐘 → 防曬等它乾 → 衛生紙輕按全臉吸油 → Fit Me 遮瑕膏遮黑眼圈、鼻翼、痘疤 → Fit Me 氣墊全臉輕拍 → 還沒遮住的地方用手指點第二次遮瑕 → 惹我清爽吸油蜜粉定妝",
  "晚上一定要卸乾淨",
 ]),
]))

S.append(dict(id="d57", title="第 5–7 天", dates="12/17 – 12/19", note="大致恢復。可以運動；活性成分等不刺痛、不脫皮後再慢慢加回。", groups=[
 ("保養", [
  "CeraVe 長效清爽保濕乳在第 5 天後回來當晚上保濕主力",
  "維他命 C 精華：不刺痛、不脫皮再加回早上第一步；一次只加回一樣，刺痛就停",
  "B5 精華集中用在術後一週；局部乾的地方 Cicaplast 繼續點",
  "Anessa 小金瓶：皮膚不刺痛、不泛紅後，戶外或長時間曬太陽用",
  "保濕面膜回到一週 2–3 次",
  f"酸類、A 醇、高濃度維他命 C 停 5–7 天；吃口服 A 酸期間不要自己加擦 A 酸或 A 醇，<b>{A}</b>",
 ]),
 ("飲食與補充品", [
  "補充品繼續（膠原蛋白粉連續吃 8–12 週，要 4–6 週後才看得出效果）",
  f"魚油、口服 A 酸何時恢復：<b>{A}</b>，回診時問醫師",
 ]),
 ("作息與睡眠", [
  "睡滿 7–8 小時、時間固定（不要因為恢復了就開始熬夜）",
 ]),
 ("生活注意", [
  "可以開始運動（先從輕度開始，皮膚不紅、不刺痛再加強）",
  "一週內不游泳，要等第 7 天之後",
  "還是不撕皮、不摳臉、不去角質",
  "TCA 的小痂大約 3–7 天掉，沒掉的不要摳",
 ]),
 ("化妝", [
  "照平常的上妝順序，皮膚不刺痛即可",
  "上班出油：吸油面紙直接壓在出油處 2–3 秒再拿起，不要擦；妝變薄就用氣墊輕拍補一層；晚上一定卸乾淨",
 ]),
]))

S.append(dict(id="w2", title="第 2 週", dates="12/20 – 12/26", note="第 14 天（12/26）是第一個檢查點。", groups=[
 ("保養", [
  "保養回到日常流程，防曬每天照擦（室內也建議擦）",
  "活性成分慢慢加回，一次一樣，刺痛或脫皮就退回上一步",
  "第 14 天（12/26）後可以考慮做換膚類療程；其他醫美間隔 2–4 週。吃口服 A 酸期間，能不能做、什麼時候做，" + f"<b>{A}</b>",
 ]),
 ("飲食與補充品", [
  "補充品照吃，膠原蛋白粉繼續吃滿 8–12 週",
  f"口服 A 酸、魚油的恢復時間：<b>{A}</b>",
 ]),
 ("作息與睡眠", [
  "維持固定的 7–8 小時睡眠",
 ]),
 ("生活注意", [
  "運動恢復正常，游泳可以了（皮膚沒有破口、不刺痛）",
  "持續避免曬傷，這段時間仍是預防反黑的關鍵",
  "如果兩週後皮膚還是很粗糙、刺痛，回診",
 ]),
 ("化妝", [
  "照常化妝；TCA 點過的地方，掉痂後留下的紅可以遮瑕，輕拍、輕卸",
 ]),
]))

SUN = [
 ("室內上班、不化妝", "雅漾 Hydrance UV", "維他命 C 精華 → Hydrance UV（它本身保濕，不用再擦乳液）"),
 ("要化妝", "理膚寶水潤色防曬", "維他命 C 精華 → CeraVe 乳液薄擦 → 潤色防曬（兼打底）→ 上妝"),
 ("戶外、長時間曬", "Anessa 小金瓶", "維他命 C 精華 → CeraVe 乳液薄擦 → Anessa，外出記得補擦"),
 ("術後頭一兩天", "雅漾抗 UV 多效隔離乳 SPF30", "照術後保養；出門加戴帽子"),
]
NIGHT = [
 ("普通", "洗臉 → CeraVe 長效清爽保濕乳"),
 ("有點緊繃、乾", "洗臉 → CeraVe B5 精華 → CeraVe 乳液"),
 ("局部脫皮、乾到不舒服", "洗臉 → CeraVe 乳液 → 乾的地方點 Cicaplast"),
 ("整臉都很乾（冬天、吃口服 A 酸）", "洗臉 → CeraVe B5 精華 → CeraVe 乳液 → Cicaplast 薄擦"),
]
WARN = [
 "超過 72 小時，紅、腫、熱、痛沒有變好反而變嚴重",
 "流膿、結黃痂、發燒",
 "出現成群的小水泡（可能是皰疹）",
 "大量爆痘，或兩週後皮膚還是很粗糙刺痛",
]
FOUR = [
 ("口服 A 酸", f"是否停藥、何時停、何時恢復都<b>{A}</b>；看診時一定要告訴醫師你在吃。"),
 ("每天擦防曬", "口服 A 酸讓皮膚對光比較敏感，就算整天在室內也建議擦。"),
 ("不自己加 A 酸或 A 醇", "已經在吃口服 A 酸，再疊擦容易過乾、脫皮；想加先問醫師。"),
 ("冬天保濕要更積極", "冬天乾加上口服 A 酸，術後保濕要比上次更積極。"),
]

def tag_ids(sec):
    n = 0
    out = []
    for g, items in sec["groups"]:
        its = []
        for t in items:
            its.append((f'{sec["id"]}-{n}', t))
            n += 1
        out.append((g, its))
    return out

def render_item(i, t):
    sub = t.startswith("　")
    cls = ' class="sub"' if sub else ""
    return f'<li{cls}><label><input type="checkbox" data-k="{i}"><span>{t.lstrip("　")}</span></label></li>'

def render_sec(sec):
    tone = sec.get("tone", "")
    g = ""
    for name, its in tag_ids(sec):
        g += f'<h3>{name}</h3><ul class="list">' + "".join(render_item(i, t) for i, t in its) + "</ul>"
    return (f'<section class="card {tone}" id="{sec["id"]}" data-sec="{sec["id"]}">'
            f'<header><div><h2>{sec["title"]}</h2><p class="dates">{sec["dates"]}</p></div>'
            f'<span class="prog" data-prog="{sec["id"]}">0/0</span></header>'
            f'<p class="note">{sec["note"]}</p>{g}</section>')

nav = [(s["id"], s["title"].replace("如果加做 TCA CROSS", "TCA 加做")) for s in S] + [("ref", "快速對照"), ("warn", "回診警訊")]
chips = "".join(f'<a class="chip" href="#{i}">{t}</a>' for i, t in nav)
secs = "".join(render_sec(s) for s in S)
four = "".join(f"<li><b>{a}</b>：{b}</li>" for a, b in FOUR)
sun = "".join(f"<tr><th>{a}</th><td><b>{b}</b><br>{c}</td></tr>" for a, b, c in SUN)
night = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in NIGHT)
warn = "".join(f"<li>{w}</li>" for w in WARN)
sec_ids = ",".join(f'"{s["id"]}"' for s in S)

CSS = r"""
:root{color-scheme:light;--bg:#eef3f1;--fg:#16262a;--muted:#52666a;--paper:#fafcfb;--line:#cddad6;--mast:#0f5f66;--mast-fg:#f2fcfb;--mast-muted:#cfeeea;--accent:#0f5f66;--tca-bg:#fff3ea;--tca-line:#e3b08a;--tca-ink:#8a3d08;--warn-bg:#fdecec;--warn-line:#d89a9a;--warn-ink:#8a1f1f;--now:#c2410c;--sans:ui-sans-serif,system-ui,-apple-system,"Segoe UI","Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0c1517;--fg:#e4f2f1;--muted:#a9c3c2;--paper:#142225;--line:#2a4246;--mast:#08383d;--mast-fg:#eefcfb;--mast-muted:#b9e0dc;--accent:#6fd3cc;--tca-bg:#2b1d12;--tca-line:#a0693c;--tca-ink:#ffd7b0;--warn-bg:#2e1616;--warn-line:#a05555;--warn-ink:#ffc9c9;--now:#ff9a6e}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:3.6rem}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.6;font-size:16px;-webkit-text-size-adjust:100%}
.mast{background:var(--mast);color:var(--mast-fg);border-top:4px solid var(--now);padding:1.2rem 1rem 1.1rem}
.wrap{max-width:42rem;margin:0 auto}
.mast .kicker{margin:0;font-size:.78rem;letter-spacing:.08em;color:var(--mast-muted);font-weight:700}
.mast h1{margin:.2rem 0 .3rem;font-size:1.6rem;line-height:1.25}
.mast p{margin:0;color:var(--mast-muted);font-size:.9rem}
.count{display:flex;align-items:baseline;gap:.5rem;margin-top:.8rem}
.count b{font-size:2.6rem;line-height:1;color:#fff}
.count span{color:var(--mast-muted);font-size:.95rem}
.bar{height:.5rem;border-radius:999px;background:rgba(255,255,255,.22);margin-top:.7rem;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:#fff;transition:width .2s}
.barlabel{font-size:.78rem;color:var(--mast-muted);margin-top:.3rem}
nav.chips{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:.5rem 1rem}
nav.chips .in{display:flex;gap:.4rem;max-width:42rem;margin:0 auto;overflow-x:auto;scrollbar-width:none;overscroll-behavior-x:contain}
nav.chips .in::-webkit-scrollbar{display:none}
.chip{flex:none;border:1px solid var(--line);border-radius:999px;padding:.3rem .8rem;font-size:.82rem;font-weight:700;color:var(--fg);background:var(--paper);text-decoration:none;white-space:nowrap}
.chip.now{border-color:var(--now);color:var(--now)}
main{max-width:42rem;margin:0 auto;padding:1rem 1rem 3rem}
.card{background:var(--paper);border:1px solid var(--line);border-radius:.85rem;padding:1rem;margin:0 0 1rem;position:relative}
.card.now{border-color:var(--now);border-width:2px}
.card header{display:flex;justify-content:space-between;align-items:flex-start;gap:.6rem}
.card h2{margin:0;font-size:1.2rem}
.dates{margin:.1rem 0 0;color:var(--muted);font-size:.85rem;font-weight:700}
.card.now .dates::after{content:"　← 現在在這裡";color:var(--now)}
.prog{flex:none;border-radius:999px;border:1px solid var(--line);padding:.1rem .6rem;font-size:.8rem;font-weight:700;color:var(--muted)}
.prog.done{background:var(--accent);border-color:var(--accent);color:var(--paper)}
.note{margin:.6rem 0 .2rem;color:var(--muted);font-size:.9rem}
h3{margin:1rem 0 .2rem;font-size:.82rem;letter-spacing:.06em;color:var(--accent)}
.list{list-style:none;margin:0;padding:0}
.list li{border-top:1px solid var(--line)}
.list li:first-child{border-top:0}
.list li.sub{border-top:0}
.list li.sub label{padding-left:2rem;padding-top:.15rem;padding-bottom:.15rem}
label{display:flex;gap:.65rem;align-items:flex-start;padding:.55rem 0;cursor:pointer}
input[type=checkbox]{flex:none;width:1.3rem;height:1.3rem;margin:.15rem 0 0;accent-color:var(--accent)}
input:checked+span{color:var(--muted);text-decoration:line-through;text-decoration-color:var(--line)}
.card.tca{background:var(--tca-bg);border-color:var(--tca-line)}
.card.tca h2,.card.tca h3{color:var(--tca-ink)}
.card.tca .list li{border-color:var(--tca-line)}
.card.tca input{accent-color:var(--tca-ink)}
.four{background:var(--paper);border:1px solid var(--line);border-left:4px solid var(--now);border-radius:.85rem;padding:.9rem 1rem;margin:0 0 1rem}
.four h2{margin:0 0 .4rem;font-size:1.05rem}
.four ul{margin:0;padding-left:1.1rem;font-size:.92rem}
.four li{margin:.25rem 0}
table{width:100%;border-collapse:collapse;font-size:.9rem}
th,td{text-align:left;vertical-align:top;padding:.5rem .3rem;border-top:1px solid var(--line)}
tr:first-child th,tr:first-child td{border-top:0}
th{width:32%;font-weight:700}
.card.warn{background:var(--warn-bg);border-color:var(--warn-line)}
.card.warn h2{color:var(--warn-ink)}
.card.warn ul{margin:.5rem 0 0;padding-left:1.1rem}
.card.warn li{margin:.3rem 0}
.reset{display:block;margin:0 0 1rem;width:100%;border:1px solid var(--line);border-radius:999px;background:var(--paper);color:var(--muted);padding:.55rem;font:inherit;font-size:.85rem;cursor:pointer}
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
 SECS.forEach(function(id){var sec=document.getElementById(id);var bs=[].slice.call(sec.querySelectorAll("input[data-k]"));var d=bs.filter(function(b){return b.checked}).length;var p=document.querySelector('[data-prog="'+id+'"]');p.textContent=d+"/"+bs.length;p.classList.toggle("done",d===bs.length&&bs.length>0);tot+=bs.length;done+=d});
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
if(cur){document.getElementById(cur).classList.add("now");var ch=document.querySelector('.chip[href="#'+cur+'"]');if(ch)ch.classList.add("now")}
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
<p>2026/12/12（六）療程，可能加做 TCA CROSS。從術前兩週到術後第 2 週，勾選會記在這台裝置上。</p>
<div class="count"><b id="cnt">–</b><span id="cntlabel"></span></div>
<div class="bar"><i id="barfill"></i></div>
<div class="barlabel" id="barlabel"></div>
</div></div>
<nav class="chips" aria-label="章節"><div class="in">{chips}</div></nav>
<main>
<div class="four"><h2>先記住四件事</h2><ul>{four}</ul></div>
{secs}
<section class="card" id="ref"><header><div><h2>快速對照</h2><p class="dates">防曬怎麼選 · 晚上怎麼擦</p></div></header>
<h3>防曬怎麼選（每天都要擦）</h3><table>{sun}</table>
<h3>晚上怎麼擦</h3><table>{night}</table>
<p class="note">CeraVe B5 精華補水，擦在乳液前面；Cicaplast 鎖水修復，擦在最後一步。早上不擦 Cicaplast，太厚會讓防曬和底妝搓屑。</p>
</section>
<section class="card warn" id="warn"><header><div><h2>出現這些要回診</h2><p class="dates">不要等，直接聯絡雅丰</p></div></header>
<ul>{warn}</ul></section>
<button class="reset" id="reset" type="button">清除所有勾選</button>
</main>
<footer>
<p>依據〈得美微針保養計畫〉整理，並加入睡眠、避免自行吃消炎藥、嚴格防曬等一般建議。與醫師的指示衝突時，<b>以醫師為準</b>。</p>
<p>口服 A 酸的停藥與恢復時間一律照醫師指示。這不是醫療建議。</p>
</footer>
<script>{JS}</script>
</body>
</html>
"""
out = pathlib.Path(__file__).resolve().parent.parent / "index.html"
out.write_text(PAGE, encoding="utf-8")
print("wrote", out, len(PAGE))
