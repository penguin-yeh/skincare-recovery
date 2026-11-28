#!/usr/bin/env python3
"""由 content 產生 index.html。改內容改這支，再執行 python3 scripts/build.py。"""
import html, re, pathlib

A = "照醫師指示"

def own(*pairs):
    """pairs: (標籤, 產品名) → 小標籤。"""
    out = []
    for label, prod in pairs:
        out.append(f'<span class="own">{label} → ✅ {prod}</span>')
    return f'<span class="owns">{"".join(out)}</span>' if out else ""
NO = '<span class="nohave">未有</span>'

def pack_bits(html):
    """證據標籤在句首，參考數字接在句尾；產品標籤另起一列。"""
    import re
    owns = []
    def take_owns(m):
        owns.extend(re.findall(r'<span class="own">.*?</span>', m.group(0)))
        return ""
    html = re.sub(r'<span class="owns">(?:<span class="own">.*?</span>)*</span>', take_owns, html)
    def take_own(m):
        owns.append(m.group(0))
        return ""
    html = re.sub(r'<span class="own">.*?</span>', take_own, html)
    refs = []
    def take_rf(m):
        refs.append(m.group(0))
        return ""
    html = re.sub(r'<sup class="rf">.*?</sup>', take_rf, html)
    tags = []
    def take_tg(m):
        tags.append(m.group(0))
        return ""
    html = re.sub(r'<span class="tg\b[^"]*">.*?</span>', take_tg, html)
    html = re.sub(r'<span>\s*</span>', '', html)
    html = html.strip()
    row = f'<span class="owns">{"".join(owns)}</span>' if owns else ""
    return "".join(tags) + html + "".join(refs) + row


def ev(kind, n=""):
    labels = {"ev": "研究支持", "ind": "間接證據", "cl": "診所衛教", "se": "常識"}
    t = f'<span class="tg {kind}">{labels[kind]}</span>'
    if n:
        t += f'<sup class="rf"><a href="#refs">{n}</a></sup>'
    return t

# 每個 section: id, title, dates, note, groups[(name, [items])], tone
S = []

S.append(dict(id="pre14", title="術前兩週", dates="11/28 – 12/8", note="打底期（到 12/11 都算術前）：把屏障養穩，不要有新刺激。", groups=[
 ("保養", [
  "早上：溫和洗臉 → 維他命 C 精華 → 防曬（照最下面「防曬怎麼選」）。維他命 C 如果刺痛就改隔天擦"
  + own(("早上精華", "維他命 C 精華"), ("室內防曬", "雅漾 Hydrance UV"), ("化妝防曬", "理膚寶水潤色防曬"), ("戶外", "Anessa 小金瓶")),
  "晚上：看當天膚況，照最下面「晚上怎麼擦」選一種。這兩週以神經醯胺、玻尿酸、B5 把屏障養穩"
  + ev("cl", "20")
  + own(("神經醯胺／玻尿酸", "CeraVe 長效清爽保濕乳"), ("玻尿酸／B5", "CeraVe B5 精華"), ("B5／積雪草", "理膚寶水 Cicaplast")),
  "保濕面膜一週 2–3 次，冬天乾可以增加" + own(("保濕面膜", "保濕面膜")),
  ev("cl", "18·19·21·24") + "不去角質，不做雷射、換膚、蠟除毛、脫毛（美、日診所常建議術前 1–2 週避開這些）",
  "不自己加擦 A 酸或 A 醇（已經在吃口服 A 酸，疊擦容易過乾、脫皮、屏障變差；想加先問醫師）",
  ev("cl") + "不換新保養品。術後要用的新品（精華、修護霜、防曬），這兩週先在耳後或下顎試用，不要等到術後才第一次用。新產品一律先問醫師",
  ev("cl", "20·21·24") + "嚴格防曬，避免曬傷、曬黑（韓、日診所常說術前 1–2 週少曝曬；美診所若當天曬傷會改期，曬傷也較容易術後反黑）",
  ev("cl", "18·20·21·22·23") + "從 12/5（術前一週）起：台、日、韓、美診所多建議停外用 A 醇、酸類、去角質；日本有的診所會提前到 2 週（含對苯二酚、痘藥）。你的計畫是 12/9 才停維他命 C 精華，想提前停先問醫師",
  ev("cl", "18·19·20") + "有唇皰疹病史一定要告訴醫師，可能需預防性用藥；正在發作、或臉上有明顯發炎大痘、感染，先請醫師評估要不要延期",
 ]),
 ("飲食與補充品", [
  f"口服 A 酸：要不要停、什麼時候停，<b>{A}</b>。看診時要告訴醫師你在吃，不要自己決定停藥日",
  ev("cl", "18·19·24·25") + f"停魚油（術前 1–2 週）；恢復時間<b>{A}</b>。診所常見是為了減少瘀青、點狀出血（停用天數各家從 3 天到 1–2 週都有）",
  ev("cl", "18·19·24·25") + "如果有吃高劑量維他命 E、銀杏、薑黃，一起停；有些診所也會提到高劑量大蒜補充品、月見草油，先問醫師。處方抗凝血藥不要自己停",
  ev("ev", "1") + "蛋白質每餐一份（蛋、豆腐、雞肉、魚）；維他命 C 照吃（口服；芭樂、奇異果也可以）"
  + own(("口服維他命 C", "口服維他命 C")),
  ev("ev", "1") + "鋅從食物來就好（蛋、肉、蚵），不必另買鋅錠，除非醫師說缺鋅",
  ev("se") + "水喝夠，不要等口渴才補",
  "照吃：膠原蛋白粉（每天，連續 8–12 週）、益生菌、蔬菜粉（確認沒有額外添加維他命 A）、抹茶類腸胃粉（早上或中午）、每天一小把冷凍藍莓"
  + own(("膠原蛋白粉", "膠原蛋白粉"), ("益生菌", "益生菌"), ("蔬菜粉", "蔬菜粉"), ("抹茶類腸胃粉", "抹茶類腸胃粉")),
  ev("cl", "18·21·24") + "這兩週開始少喝酒；12/11 起不碰（美診所有的建議術前 5 天，日診所多從前一天起）",
  ev("cl", "7·18·24") + "不要自己吃布洛芬、阿斯匹靈來預防不適（有的診所術前 3–5 天就建議停），除非醫師說可以；處方藥不要自己停",
 ]),
 ("作息與睡眠", [
  ev("ev", "2·3") + "睡滿 7–8 小時，入睡和起床時間盡量固定（睡太少會拖慢皮膚屏障修復）",
 ]),
 ("生活注意", [
  ev("cl", "20·24") + "避免曬傷（曬傷會讓術後更容易發炎、反黑；有曬傷通常要改期）",
  "行事曆確認：12/12 之後 5–7 天沒有重要活動",
  "準備護唇膏（吃口服 A 酸嘴唇容易乾裂）" + own(("護唇膏", "護唇膏")),
  ev("cl") + "可以開始把術後包放在一起，方便 12/9 之後再核對一次（活泉水、B5、Cicaplast、保濕面膜、雅漾 SPF30、護唇膏）",
 ]),
 ("化妝", [
  "要化妝或會出門曬太陽的日子，防曬照「防曬怎麼選」換",
 ]),
]))

S.append(dict(id="pre3", title="術前 2–3 天", dates="12/9 – 12/11", note="最後準備：停刺激、備好東西、確認皮膚狀況。", groups=[
 ("保養", [
  ev("cl", "18·24") + "從 12/9 起，停擦維他命 C 精華和任何酸類（美診所常在術前 3–5 天停低 pH 維他命 C 和酸類）"
  + own(("先停", "維他命 C 精華")),
  "早上：溫和洗臉 → 雅漾 Hydrance UV（它本身保濕，不用再擦乳液）" + own(("早上防曬", "雅漾 Hydrance UV")),
  "晚上：照平常，普通膚況就洗臉 → CeraVe 長效清爽保濕乳；需要再補水可加 B5，局部很乾再點 Cicaplast"
  + own(("乳液", "CeraVe 長效清爽保濕乳"), ("B5", "CeraVe B5 精華"), ("局部修護", "理膚寶水 Cicaplast")),
  ev("cl") + "保養越單純越好，不再試新品；術後包若還沒試過，現在只在耳後或下顎試，不要整臉換新",
 ]),
 ("飲食與補充品", [
  ev("cl", "18·24") + f"魚油、高劑量維他命 E／銀杏／薑黃維持停用（照前兩週）；恢復時間<b>{A}</b>",
  ev("ev", "1") + "蛋白質、水分繼續顧好；口服維他命 C、膠原蛋白粉照吃"
  + own(("口服維他命 C", "口服維他命 C"), ("膠原蛋白粉", "膠原蛋白粉")),
  ev("cl", "18·21·24") + "12/11 不喝酒（美診所有的建議術前 5 天，日診所多從前一天起）",
  ev("cl", "7·18·24") + "不要自己吃布洛芬、阿斯匹靈；處方藥不要自己停",
  f"口服 A 酸：<b>{A}</b>，並再提醒醫師你有在吃（若可能加做 TCA CROSS，一起講）",
 ]),
 ("作息與睡眠", [
  ev("ev", "2·26") + "每天睡滿 7–8 小時、時間固定；12/11 晚上不要熬夜（PTT 也常說術前睡飽，代謝較好）",
 ]),
 ("生活注意", [
  ev("cl", "18·20·24") + "檢查有沒有皰疹、發炎的大痘痘，有的話請醫師評估要不要延期",
  ev("cl", "7") + "洗枕頭套、毛巾、化妝刷",
  ev("cl") + "術後用品放在一起："
  + own(("活泉水", "雅漾活泉水"), ("B5", "CeraVe B5 精華"), ("修護", "理膚寶水 Cicaplast"), ("面膜", "保濕面膜"), ("術後防曬", "雅漾抗 UV 多效隔離乳 SPF30"), ("護唇膏", "護唇膏")),
  ev("cl") + "避免曬傷、避免新的刺激（不嘗試新產品）",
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
 ("每天擦防曬", "口服 A 酸讓皮膚對光比較敏感，就算整天在室內也建議擦。" + own(("室內", "雅漾 Hydrance UV"), ("化妝", "理膚寶水潤色防曬"), ("戶外", "Anessa 小金瓶"), ("術後頭一兩天", "雅漾 SPF30"))),
 ("不自己加 A 酸或 A 醇", "已經在吃口服 A 酸，再疊擦容易過乾、脫皮；想加先問醫師。"),
 ("冬天保濕要更積極", "冬天乾加上口服 A 酸，術後保濕要比上次更積極。"),
]


# ---------- 怎麼恢復更快：飲食與作息建議 ----------
T = {
 "ev":  '<span class="tg ev">研究支持</span>',
 "ind": '<span class="tg ind">間接證據</span>',
 "cl":  '<span class="tg cl">診所衛教</span>',
 "se":  '<span class="tg se">常識</span>',
}
def tip(tag, text, ref=""):
    r = f'<sup class="rf"><a href="#refs">{ref}</a></sup>' if ref else ""
    return f'<li>{pack_bits(T[tag] + text + r)}</li>'
def tips(rows):
    return '<ul class="tips">' + "".join(tip(*r) for r in rows) + "</ul>"
def tbl(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f'<td data-l="{head[i]}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="grid {cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

B = []
B.append(
    '<div class="legend">'
    '<div class="lg-row">' + T["ev"] + '<span class="lg-desc">有人體研究／整合分析</span></div>'
    '<div class="lg-row">' + T["ind"] + '<span class="lg-desc">來自其他傷口研究，沒有微針的直接研究</span></div>'
    '<div class="lg-row">' + T["cl"] + '<span class="lg-desc">多間診所衛教常見，沒有直接研究</span></div>'
    '<div class="lg-row">' + T["se"] + '<span class="lg-desc">一般健康常識，沒有針對微針的研究</span></div>'
    '</div>'
)

B.append('<h3>先抓這 5 件事（效果最大）</h3>' + tips([
 ("ev", "<b>睡好、睡固定：</b>每晚 23:00 前後上床、睡滿 7–8 小時。實驗中睡眠被限制的人，皮膚屏障修復比睡飽的人慢約 0.8 天（4.2 天 → 5.0 天）；睡眠不足和心理壓力也會讓屏障修復變慢", "2·3"),
 ("ind", "<b>每餐都吃到蛋白質：</b>傷口癒合需要蛋白質。一般成人 0.8 g/公斤；傷口研究常用 1.25–1.5 g/公斤當上限參考。沒有微針的直接研究，吃到這個範圍就夠，不用再多", "1"),
 ("ev", "<b>酒和菸先停：</b>酒精會影響傷口血管生成、膠原和感染抵抗力；抽菸會延長癒合、增加感染", "4"),
 ("cl", "<b>前 3 天少汗、少熱：</b>不流汗、不泡湯三溫暖、洗澡水不要燙；汗水和高溫會刺激還沒穩的皮膚", "7·8"),
 ("se", "<b>不摳、不搓、每天防曬：</b>這是你自己最能控制、也最影響反黑的兩件事（細節看下方各階段清單）。" + own(("室內", "雅漾 Hydrance UV"), ("化妝", "理膚寶水潤色防曬"), ("戶外", "Anessa 小金瓶"))),
]))

B.append('<h3>三個階段，各做什麼</h3>' + tbl(["階段", "吃", "作息與生活"], [
 ["<b>術前一週</b><br>12/5 – 12/11",
  "每餐一份蛋白質，不要節食或少吃一餐；芭樂或奇異果每天一份；酒停掉；不吃沒吃過的新東西（避免過敏）；魚油、高劑量維他命 E、銀杏、薑黃照計畫已停",
  "固定 23:00 睡、07:00 起（週末起床不要晚超過 1 小時）；12/11（五）不熬夜、不喝酒；開始少接工作壓力大的事；保養照計畫，不試新品"],
 ["<b>術後前 3 天</b><br>12/12 – 12/14",
  "清淡、好消化；蛋白質比平常更用心吃滿；多喝水；酒不碰；辛辣、油炸先少吃（診所常見建議，證據弱）；不自己吃布洛芬等消炎止痛藥或口服類固醇，要吃藥照醫師指示",
  "不流汗、不運動（散步可以）；洗澡溫水短時間；睡覺頭墊高、仰睡、乾淨枕頭套；23:00 前睡；少碰臉、手機和眼鏡擦乾淨"],
 ["<b>之後</b><br>12/15 – 12/26",
  "飲食回到均衡，但蛋白質、蔬果、水不要放掉；酒至少撐到第 1 週（12/19）之後再說，喝之前先問醫師，因為你在吃口服 A 酸；補充品照吃",
  "12/17 起輕度運動，12/20 起恢復正常；保持固定睡眠；每天防曬到底；掉痂、脫皮都不摳"],
]))

B.append('<h3>吃什麼、吃多少（台灣常見食物版）</h3>' + tips([
 ("ind", "<b>蛋白質目標：</b>體重 × 1.2–1.5 g。例如 60 公斤約 72–90 g。這是參考範圍，不用精算；<b>吃過量沒有更好</b>", "1"),
 ("se", "<b>一眼估量：</b>雞蛋 1 顆約 6 g；無糖豆漿 1 杯（240 ml）約 7 g；雞胸或魚一個手掌心大（約 100 g）約 20–25 g；板豆腐一塊（約 150 g）約 12 g；無糖優格一杯約 8–10 g。數字是約略值"),
 ("se", "<b>分散到三餐：</b>早餐 2 顆蛋 + 一杯豆漿，午晚餐各一個手掌心的雞、魚、豆腐或蛋，加點心補一份，比晚餐一次吃很多更好顧"),
 ("ind", "<b>維他命 C：</b>它是做膠原要用的原料，但研究只證明「缺乏時補充有用」，高劑量不會更快好。所以芭樂（半顆～1 顆）或奇異果（1–2 顆）每天一份加上正常蔬菜就夠，不用另外加量。" + own(("維他命 C", "維他命 C（口服）")), "1"),
 ("ind", "<b>鋅：</b>也是膠原和修復需要的，但沒缺乏時補充沒有好處，過量還會干擾銅。<b>吃食物就好</b>：雞蛋、雞肉、牛肉、豆類、蚵仔都有（你不用另外買鋅），沒有過敏的話海鮮不用忌口（照計畫）", "1"),
 ("se", "<b>每餐有兩份蔬菜</b>（約 1 碗煮熟）；自助餐、便當選一份蛋白質加青菜，滷肉飯、炸物少一點"),
 ("se", "<b>水：</b>白天分次喝，到睡前 2 小時前喝完；尿液淡黃色就夠。小型研究顯示多喝水可能讓皮膚含水量稍微上升，但不能證明修復更快；你吃口服 A 酸又是冬天，喝水本來就不嫌多"),
 ("cl", "<b>辛辣、火鍋麻辣、燒烤：</b>術後前 3 天先少吃，會讓臉更熱更紅的就避開；之後正常。海鮮不用忌口，除非你會過敏（照計畫）", "7·8"),
]))

B.append('<h3>手邊補充品怎麼吃</h3>' + tbl(["補充品", "什麼時候", "重點"], [
 ["<b>維他命 C</b>", "早餐後（空腹容易胃不舒服）", "照包裝劑量就好。研究顯示沒缺乏時加大劑量沒有更快好；術前沒要停，術後照吃"],
 ["<b>膠原蛋白粉</b>", "早上加進無糖豆漿或飲料，每天固定", "整合分析顯示連續 8 週以上對膚質有小幅幫助，但試驗品質參差；它不是傷口加速劑，也不能取代雞蛋、豆腐、魚這些蛋白質來源。連續吃 8–12 週再評估"],
 ["<b>蔬菜粉</b>", "早餐時沖水", "不能取代真的蔬菜。再確認一次沒有額外添加維他命 A；你在吃口服 A 酸，這點問醫師"],
 ["<b>益生菌</b>", "早餐前或早餐後，照包裝寫的", "避免熱飲沖。對微針恢復沒有直接研究，維持腸胃穩定、不要因為吃壞肚子而影響睡眠就好"],
 ["<b>抹茶類腸胃粉</b>", "早上或中午；23:00 睡的話最晚下午 2 點前", "含咖啡因。研究顯示睡前 6 小時內喝咖啡因（400 mg，約 3–4 杯咖啡）仍會讓總睡眠時間少約 1 小時，所以放在上午最安全", ],
 ["<b>魚油、高劑量維他命 E、銀杏、薑黃</b>", "術前已停", "術後何時恢復，<b>照醫師指示</b>，回診時問"],
 ["<b>口服 A 酸</b>", "—", "停藥、恢復時間一律<b>照醫師指示</b>；不要自己決定，並請醫師知道你在吃"],
]))
B.append('<p class="mini">補充品相關：維他命 C 與鋅 <sup class="rf"><a href="#refs">1</a></sup>，膠原蛋白 <sup class="rf"><a href="#refs">5</a></sup>，咖啡因 <sup class="rf"><a href="#refs">6</a></sup>。</p>')

B.append('<h3>術後前 3 天，一天怎麼吃（範例）</h3>' + tbl(["時間", "吃什麼", "備註"], [
 ["07:30 早餐", "水煮蛋或蒸蛋 2 顆 + 無糖豆漿 1 杯 + 地瓜或吐司", "豆漿加膠原蛋白粉、蔬菜粉；早餐後吃維他命 C；益生菌照包裝；抹茶粉可在這時喝"],
 ["12:00 午餐", "便當或自助餐：雞胸、魚或豆腐 1 個手掌心 + 青菜 2 份 + 飯半碗到一碗", "不吃辣、少油炸；加一份芭樂或奇異果"],
 ["15:30 點心", "無糖優格 + 冷凍藍莓一小把，或茶葉蛋 1 顆", "這之後不再碰咖啡因"],
 ["19:00 晚餐", "清蒸魚或豆腐蛋、燙青菜、清湯、飯", "吃清淡，睡前 3 小時吃完"],
 ["22:30–23:00", "喝水、做晚間保養", "保養照「術後每天怎麼擦」；23:00 上床"],
]))

B.append('<h3>睡眠怎麼排（平日上班、約 18:00 下班）</h3>' + tbl(["時間", "做什麼"], [
 ["18:00 下班", "不要想著補工作；晚餐在 19:00 左右吃"],
 ["21:30", "螢幕調暗、關工作訊息，看輕鬆的東西。睡前 30–60 分鐘減少滑手機（常識）"],
 ["22:30", "晚間保養（洗臉 → 保養）"],
 ["23:00", "上床；07:00 起，睡滿 8 小時。週末起床時間不要比平日晚超過 1 小時；午睡 30 分鐘內"],
 ["12/11（五）", "照 23:00 睡，不要因為緊張熬夜；酒不要碰"],
 ["12/12（六）", "早起到診所（照計畫提早到）。回家 3–4 小時後做第一次保養，睡前再做一次，23:00 上床"],
 ["12/13 – 12/14", "維持 23:00 睡 07:00 起，不要因為放假就晚睡晚起"],
]))
B.append(tips([
 ("ev", "睡眠不足或睡不好，皮膚屏障修復比較慢；心理壓力也會讓屏障修復變慢", "2·3"),
 ("cl", "<b>睡姿與枕頭：</b>前 2–3 晚頭墊高（2–3 個枕頭，照計畫頭墊高一點）、盡量仰睡，避免側臉壓著或臉朝下；枕頭套術前先洗，術後前 3 晚換乾淨的", "7"),
 ("cl", "<b>手機、眼鏡、化妝刷：</b>會碰到臉的東西擦乾淨；診所衛教建議保持臉部周邊乾淨，降低感染和冒痘機會", "7"),
 ("se", "<b>壓力：</b>12/12–12/16 盡量不要排最累的專案；睡前不要處理工作訊息；散步 15–20 分鐘比滑手機放鬆", "3"),
 ("se", "<b>夜晚少看亮的螢幕、少熬夜：</b>熬夜等於把睡眠縮短，上面的修復研究看的就是這個"),
]))

B.append('<h3>洗澡、流汗、運動，什麼時候恢復</h3>' + tbl(["項目", "日期", "怎麼做"], [
 ["淋浴", "12/12 當天不淋浴；12/13 起可以", "水溫微溫、不要燙，5–10 分鐘；洗頭時臉朝後，泡沫不要流過臉；臉照保養計畫洗。不泡澡、不三溫暖"],
 ["散步", "12/13 起", "輕鬆走路 20–30 分鐘可以，不要走到大量流汗；戴帽子、擦防曬"],
 ["一般運動", "12/17 起（第 5 天）", "先輕度（快走、伸展、輕負重），皮膚不紅不刺痛再加強；微針第 5 天前不做激烈運動"],
 ["正常運動", "12/20 起", "皮膚沒有發紅刺痛就恢復；TCA 的痂如果還在，大量流汗先避開"],
 ["游泳", "12/20 起", "一週內不游泳（照計畫），要等第 7 天之後"],
 ["泡湯／三溫暖", "至少 12/19 之後", "診所建議從 48 小時到 7 天不等，保守等皮膚不紅、不刺痛再去；有疑問照醫師指示"],
]))
B.append('<p class="mini">日期是照你的計畫（24 小時內不淋浴、第 5 天前不激烈運動、一週內不游泳）；診所衛教也建議前幾天避免流汗與高溫 <sup class="rf"><a href="#refs">7·8</a></sup>。</p>')

B.append('<h3>酒、菸、咖啡因</h3>' + tips([
 ("ev", "<b>酒：</b>12/5 – 12/19 滴酒不沾最理想；至少 12/12 前後各一週不要喝。酒精會影響血管新生、膠原和感染抵抗力；診所也常建議術後 1 週避免。你在吃口服 A 酸，喝酒的限制請另外問醫師", "4·8"),
 ("ev", "<b>菸（含電子菸）：</b>如果有，術前術後都要避開；抽菸會讓癒合變慢、增加感染（尼古丁會影響血流）", "4"),
 ("ev", "<b>咖啡、茶、抹茶：</b>一天 1–2 杯、全部放在下午 2 點前。睡前 6 小時內喝仍會讓睡眠少約 1 小時", "6"),
 ("se", "<b>飲料：</b>以水和無糖豆漿為主；含糖手搖飲偶爾喝就好，不要取代水"),
]))
B.append('<p class="mini">以上是一般建議，不是醫療建議。你在吃口服 A 酸，任何吃藥、停藥、恢復的決定都<b>照醫師指示</b>，並請醫師知道你要做微針、可能加 TCA。</p>')

E = []
E.append('<p class="note" style="margin-top:.35rem">這不是必買清單。你已經有 CeraVe 乳液、B5 精華、Cicaplast、保濕面膜，先把這些用好通常就夠。任何新的吃的、擦的、儀器，都<b>先問醫師</b>，並告訴醫師你在吃口服 A 酸；增減一律<b>照醫師指示</b>。</p>')
E.append("<h3>多吃</h3>" + tips([
 ("ind", "<b>蛋白質吃夠</b>：術前到術後都要，每餐一份。傷口研究支持吃夠，沒有微針的直接研究。計畫裡已有。", "1"),
 ("ind", "<b>口服維他命 C、芭樂或奇異果</b>：照計畫吃即可，不用另外加量。研究只證明缺乏時補充有用。" + own(("維他命 C", "維他命 C（口服）")), "1"),
 ("ind", "<b>膠原蛋白粉</b>：每天固定吃，連續 8–12 週。對膚質有小幅研究，不是傷口加速劑，也不能取代正餐蛋白質。" + own(("膠原蛋白", "膠原蛋白粉")), "5"),
 ("ind", "<b>鋅從食物來</b>：蛋、雞肉、牛肉、蚵仔就夠。沒有缺乏時不必另買鋅錠，過量會干擾銅。" + NO, "1"),
 ("ind", f"<b>口服穀胱甘肽</b>：亞洲網友在皮秒、雷射後常用來防反黑。目前研究多在美白，對微針後反黑的直接證據不足。不要自己加；你在吃口服 A 酸，<b>先問醫師，{A}</b>。" + NO, "16"),
 ("se", f"<b>口服神經醯胺、口服 PDRN</b>：網友討論多，證據有限，不是這次療程的必需品。想試要<b>先問醫師，{A}</b>。" + NO),
 ("cl", f"<b>鳳梨酵素、山金車</b>：有人用來消腫，但部分美國微針診所明確建議術後一週不要用（和自行吃消炎藥一樣，可能影響需要的發炎反應）。不要自己吃來消腫，<b>先問醫師，{A}</b>。" + NO, "7"),
]))
E.append("<h3>多擦</h3>" + tips([
 ("cl", "<b>玻尿酸補水</b>：台灣、日本、韓國、歐美診所和 PTT 都很常推。3–4 小時後開始保養時輕拍，刺痛就停。你的 CeraVe B5 精華已在做這件事。" + own(("玻尿酸", "CeraVe B5 精華"), ("玻尿酸", "CeraVe 長效清爽保濕乳")), "9·11·12"),
 ("cl", "<b>神經醯胺鎖水</b>：診所常見建議，用來支援屏障。你的 CeraVe 乳液已含神經醯胺；第 5 天後當晚上主力，更乾可依計畫搭配。不必再新買一堆。" + own(("神經醯胺", "CeraVe 長效清爽保濕乳"), ("神經醯胺", "CeraVe B5 精華")), "11·12·15"),
 ("cl", "<b>B5、積雪草（Cicaplast）</b>：PTT 和日本診所常推術後修復。你已有，術後照計畫薄擦；不要塗太厚，早上也不要厚擦再上防曬。" + own(("B5", "CeraVe B5 精華"), ("B5", "理膚寶水 Cicaplast"), ("積雪草／修復", "理膚寶水 Cicaplast")), "10·12"),
 ("cl", "<b>活泉水</b>：發熱、緊繃時隨時噴，噴完不擦乾再接下一步。計畫裡已有。" + own(("活泉水", "雅漾活泉水")), "12"),
 ("cl", f"<b>單純保濕面膜</b>：計畫第 1–4 天可加量。選無酒精、香精、酸類、美白的；敷 10–15 分鐘，不要敷到乾，取下輕拍再鎖水。有滲液、厚痂，或剛做完皮膚還不穩，先不要自己敷，<b>問過醫師再開始</b>。刺痛就拿掉。" + own(("保濕面膜", "保濕面膜")), "13"),
 ("se", f"<b>診所或醫美級修復面膜、凍膜</b>：網友有人說退紅比較快，但不是必須，也有人亂敷反而過敏。有滲液或 TCA 小痂，不要自己貼沒問過的面膜。<b>先問醫師</b>。" + NO, "10"),
 ("cl", f"<b>人工皮、敷料</b>：較常用在飛梭或較深的點狀傷口；微針全臉通常不必自己貼。TCA 小痂除非醫師交代，否則不要自行包覆或撕掉。<b>先問醫師，{A}</b>。" + NO),
 ("cl", f"<b>診所當下塗的修復精華、PDRN</b>：診所常在微針後立刻塗，跟醫師走即可。不要把外面買的安瓶，自己往還開放的針孔上塗。<b>先問醫師</b>。" + NO, "14"),
 ("cl", "<b>維他命 C 精華、酸類、A 醇先停</b>：照計畫，術前 2–3 天到術後 5–7 天、不刺痛不脫皮再加回。不要為了「更好」提早擦。你手上的維他命 C 精華這段時間先收起來。" + own(("維他命 C 精華", "維他命 C 精華")), "11·14"),
]))
E.append("<h3>多做</h3>" + tips([
 ("cl", f"<b>溫和冷敷</b>：日本診所常建議，美國也有說可用涼爽、但不要冰死的敷法。當天熱、紅時，用乾淨毛巾包保冷劑，一次約 5–10 分鐘；不要冰塊直接冰在臉上，也不要長時間冰。TCA 點到的地方<b>先問醫師</b>。", "12·7"),
 ("ind", f"<b>LED 紅光或近紅外光</b>：部分日、美診所術後會做。光線促進修復有間接研究，但針對微針加速恢復的直接研究不多。家用 LED 面罩：皮膚還在滲、很紅、很刺時先不要用；你在吃口服 A 酸，對光較敏感，<b>務必先問醫師，{A}</b>，並做好護眼。" + NO, "12·17"),
 ("cl", "診所當天如果有提供冷卻或 LED，可以問要不要加，不是必做。", "12"),
 ("cl", "<b>換乾淨枕頭套、頭墊高、出門戴帽子</b>：已在時間軸清單裡，這幾件不用花錢，對減少摩擦、腫和反黑很實際。", "7·12"),
]))
E.append("<h3>術前可以多做</h3>" + tips([
 ("cl", "<b>把屏障養滿</b>：術前兩週以神經醯胺、玻尿酸、B5 為主，保濕面膜 2–3 次；這比臨時再買一堆術後新品更實際。"
  + own(("神經醯胺／玻尿酸", "CeraVe 長效清爽保濕乳"), ("玻尿酸／B5", "CeraVe B5 精華"), ("B5／積雪草", "理膚寶水 Cicaplast"), ("保濕面膜", "保濕面膜")), "20·21"),
 ("cl", "<b>術後用品先在耳後試用</b>：活泉水、B5、Cicaplast、術後防曬不要等到 12/12 才第一次用。新產品一律先問醫師。"
  + own(("活泉水", "雅漾活泉水"), ("B5", "CeraVe B5 精華"), ("修護", "理膚寶水 Cicaplast"), ("術後防曬", "雅漾 SPF30")), ""),
 ("cl", "<b>唇皰疹病史、發炎大痘先告訴醫師</b>：美、韓診所常會評估預防性用藥或改期，不要自己撐到當天。", "18·19·20"),
 ("cl", "<b>12/11 不喝酒、睡飽、水喝夠</b>：PTT 也常推術前多吃維他命 C、保濕做滿、前一晚睡飽。", "21·24·26"),
]))
E.append(f'<p class="mini">以上是網友與診所常見建議，不是醫療建議，也不能取代雅丰醫師的指示。口服 A 酸、魚油與任何新補充品的增減，一律<b>{A}</b>。</p>')

extra_html = (
 '<section class="card boost extra" id="extra"><header><div><h2>可以多做的事（網友與診所推薦）</h2>'
 '<p class="dates">多吃、多擦、多做。先用手上的，新的都先問醫師</p></div></header>'
 + "".join(E) + "</section>"
)

REFS = [
 ("Diet in Wound Care: Can Nutrition Impact Healing?（Cutis 2021，蛋白質、維他命 C、鋅）", "https://doi.org/10.12788/cutis.0407"),
 ("睡眠限制會延遲皮膚屏障修復（J Appl Physiol 2018）", "https://doi.org/10.1152/japplphysiol.00547.2017"),
 ("Stress-Induced Changes in Skin Barrier Function in Healthy Women（J Invest Dermatol 2001，壓力、睡眠剝奪）", "https://www.jidonline.org/article/S0022-202X%2815%2941329-6/fulltext"),
 ("Factors Affecting Wound Healing（酒精、抽菸，PMC）", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2903966/"),
 ("Effects of Oral Collagen for Skin Anti-Aging: Systematic Review and Meta-Analysis（Nutrients 2023）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10180699/"),
 ("Caffeine Effects on Sleep Taken 0, 3, or 6 Hours before Going to Bed（J Clin Sleep Med 2013）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/"),
 ("Stone Oak Dermatology：微針術前術後衛教（睡姿、運動、酒精、布洛芬）", "https://www.stoneoakdermatology.com/media/uploads/2023/07/Microneedling-Pre-and-Post-Care-Instructions.pdf"),
 ("荃威診所：微針電波術後護理及注意事項（台灣診所衛教）", "https://www.wholehealth8899.com/article_detail/47"),
 ("PTT：術後保濕常推玻尿酸、神經醯胺、積雪草", "https://www.ptt.cc/bbs/facelift/M.1563246265.A.F18.html"),
 ("PTT：醫美術後保養品討論（理膚 B5、CeraVe）", "https://www.ptt.cc/bbs/facelift/M.1776672455.A.569.html"),
 ("得美漾皮膚專科：醫美術後保養成分與避開事項", "https://www.dermayoung.com.tw/aftercare/"),
 ("日本 IC Clinic：ダーマペン術後的冷卻、保濕與 LED", "https://ic-clinic-ueno.com/column/column-dermapen-redness-downtime/"),
 ("醫美術後面膜怎麼挑（保濕為主，避開酸與去角質）", "https://jiliskin.com/posters/10304"),
 ("韓國 MTS 術後照護：玻尿酸、神經醯胺、B5、積雪草；診所常塗 PDRN", "https://smeem.co.kr/guide/procedure-mts/"),
 ("韓國皮膚科：術後不必另買專用化妝品，神經醯胺、玻尿酸為主", "https://health.chosun.com/site/data/html_dir/2026/11/25/2026112502432.html"),
 ("Glutathione for skin lightening: a critical narrative review（口服穀胱甘肽證據有限）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13580517/"),
 ("Low-level laser (light) therapy (LLLT) in skin（光線治療的間接研究）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4126803/"),
 ("Renew Laser & Aesthetic Medicine：微針術前術後衛教（術前 3–5 天停活性成分；1 週停魚油／維他命 E；5 天少喝酒；皰疹預防）", "https://www.renewlasermed.com/treatment-guidelines/microneedling/"),
 ("LeMed Spa：Microneedling Pre-Care（2 週防曬、停血液變稀的補充品；1 週停 A 醇／酸類與蠟除毛；術前 24 小時不喝酒）", "https://lemedspa.com/care/pre/microneedling"),
 ("韓國世顏皮膚科：黃金微針術前術後（術前 3–7 天停 A 酸／A 醇／果酸／去角質；1–2 週防曬；皰疹病史告知）", "https://seyeclinic.com/zh-TW/posts/potenza-rf-microneedling-pre-post-care-guide-seyeclinic"),
 ("日本 IC Clinic：ダーマペン施術流程（1–2 週避免過度日曬與蠟除毛；1 週停 retinol／peel；前一天不喝酒）", "https://ic-clinic-ueno.com/treatment/nikibi/nikibiato/dermapen/column-dermapen-treatment-flow/"),
 ("日本 Proud Clinic：ダーマペン4 注意事項（對苯二酚、retinol、peel、痘藥常提前 2 週停）", "https://proudclinic.co.jp/sp/prior_confirmation/confirmation_dermapen.html"),
 ("日本 Melia Beauty Clinic：ダーマペン注意點（1 週停對苯二酚／retinol／peel）", "https://melia-beautyclinic.com/service/dermapen/"),
 ("DermSkinHealth：Microneedling Pre & Post Care（2 週避免蠟除毛／雷射／日曬；5 天停活性成分、魚油、銀杏、維他命 E；24 小時不喝酒）", "https://dermskinhealth.com/wp-content/uploads/2026/04/DSH-Pre-Post-Care-Microneedling.pdf"),
 ("Skin Clique：Microneedling Pre-Appointment（1 週停 A 醇與酸類；3 天停魚油／維他命 E／阿斯匹靈，處方藥除外）", "https://www.skinclique.com/treatments/articles/microneedling-pre-appointment-instructions"),
 ("PTT facelift：醫美術前準備（多吃維他命 C、多喝水、睡飽、保濕做滿）", "https://www.ptt.cc/bbs/facelift/M.1765187344.A.F39.html"),
]
refs = "".join(f'<li><a href="{u}" rel="noopener noreferrer">{t}</a></li>' for t, u in REFS)
boost_html = (
 '<section class="card boost" id="boost"><header><div><h2>怎麼恢復更快：飲食與作息建議</h2>'
 '<p class="dates">吃什麼、怎麼吃、什麼時候吃，加上睡眠和生活作息</p></div></header>'
 + "".join(B) + '</section>')
refs_html = ('<section class="card refs" id="refs"><header><div><h2>參考</h2><p class="dates">上方標示的數字對應這裡</p></div></header>'
 f'<ol class="reflist">{refs}</ol></section>')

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
    return f'<li{cls}>{pack_bits(t.lstrip("　"))}</li>'

def render_sec(sec):
    tone = sec.get("tone", "")
    g = ""
    for name, its in tag_ids(sec):
        g += f'<h3>{name}</h3><ul class="list">' + "".join(render_item(i, t) for i, t in its) + "</ul>"
    return (f'<section class="card {tone}" id="{sec["id"]}" data-sec="{sec["id"]}">'
            f'<header><div><h2>{sec["title"]}</h2><p class="dates">{sec["dates"]}</p></div></header>'
            f'<p class="note">{sec["note"]}</p>{g}</section>')

nav = [("boost", "恢復更快"), ("extra", "可以多做")] + [(s["id"], s["title"].replace("如果加做 TCA CROSS", "TCA 加做")) for s in S] + [("ref", "快速對照"), ("warn", "回診警訊"), ("refs", "參考")]
chips = "".join(f'<a class="chip" href="#{i}">{t}</a>' for i, t in nav)
secs = "".join(render_sec(s) for s in S)
four = "".join(f"<li><b>{a}</b>：{pack_bits(b)}</li>" for a, b in FOUR)
sun = "".join(f"<tr><th>{a}</th><td><b>{b}</b><br>{c}</td></tr>" for a, b, c in SUN)
night = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in NIGHT)
warn = "".join(f"<li>{w}</li>" for w in WARN)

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
.note{margin:.6rem 0 .2rem;color:var(--muted);font-size:.9rem}
h3{margin:1rem 0 .2rem;font-size:.82rem;letter-spacing:.06em;color:var(--accent)}
.list{list-style:disc;margin:0;padding:0 0 0 1.15rem}
.list li{border-top:1px solid var(--line);padding:.55rem 0 .55rem .1rem}
.list li:first-child{border-top:0}
.list li.sub{border-top:0;padding-top:.15rem;padding-bottom:.15rem;margin-left:.55rem}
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
.card.boost{border:2px solid var(--accent);border-top-width:6px}
.card.boost h2{font-size:1.3rem}
.card.boost h3{font-size:.95rem;margin:1.4rem 0 .4rem;padding-top:.8rem;border-top:1px solid var(--line);color:var(--fg)}
.legend{display:grid;gap:.4rem;margin:.7rem 0 0;font-size:.8rem;color:var(--muted);line-height:1.4}
.legend .lg-row{display:grid;grid-template-columns:5.4rem 1fr;column-gap:.6rem;align-items:center}
.legend .tg{width:5.4rem;margin-right:0;text-align:center;box-sizing:border-box}
.legend .lg-desc{min-width:0}
.owns{display:flex;flex-wrap:wrap;gap:.28rem .32rem;margin-top:.35rem;align-items:center;justify-content:flex-start}
.own{display:inline-flex;align-items:center;box-sizing:border-box;margin:0;border:1px solid var(--accent);border-radius:999px;padding:0 .55rem;height:1.6rem;font-size:.72rem;font-weight:700;color:var(--accent);line-height:1;background:var(--paper);white-space:nowrap;max-width:100%;min-width:0;overflow:hidden;text-overflow:ellipsis}
.nohave{display:inline-block;margin:.2rem .3rem 0 0;border:1px solid var(--line);border-radius:999px;padding:.08rem .5rem;font-size:.7rem;color:var(--muted);line-height:1.45;vertical-align:middle}
.card.extra{margin-top:0}
.tg{display:inline-block;flex:none;border-radius:999px;padding:.05rem .55rem;font-size:.7rem;font-weight:700;line-height:1.5;margin-right:.35rem;white-space:nowrap;border:1px solid transparent}
.tg.ev{background:var(--accent);color:var(--paper)}
.tg.ind{background:var(--paper);color:var(--accent);border-color:var(--accent)}
.tg.cl{background:var(--tca-bg);color:var(--tca-ink);border-color:var(--tca-line)}
.tg.se{background:var(--paper);color:var(--muted);border-color:var(--line)}
.tips{list-style:none;margin:0;padding:0}
.tips li{padding:.55rem 0;border-top:1px solid var(--line);font-size:.93rem}
.tips li:first-child{border-top:0}
.tips li .tg{margin-top:.2rem;vertical-align:top}
.rf{font-size:.7rem;margin-left:.12rem;font-weight:700;white-space:nowrap;vertical-align:super;line-height:0}
.rf a{color:var(--accent);text-decoration:none;font-weight:700}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
table.grid{font-size:.85rem}
table.grid th,table.grid td{padding:.5rem .5rem;border:1px solid var(--line);vertical-align:top}
table.grid thead th{background:var(--bg);width:auto;font-size:.78rem}
@media (max-width:640px){
table.grid thead{display:none}
table.grid,table.grid tbody,table.grid tr,table.grid td{display:block;width:100%}
table.grid tr{border:1px solid var(--line);border-radius:.6rem;margin:0 0 .6rem;padding:.2rem .6rem;background:var(--paper)}
table.grid td{border:0;border-top:1px solid var(--line);padding:.4rem 0}
table.grid td:first-child{border-top:0;font-weight:700}
table.grid td:not(:first-child)::before{content:attr(data-l);display:block;font-size:.72rem;font-weight:700;color:var(--accent);margin-bottom:.1rem}
}
.mini{font-size:.78rem;color:var(--muted);margin:.4rem 0 0}
.reflist{margin:.6rem 0 0;padding-left:1.3rem;font-size:.85rem}
.reflist li{margin:.4rem 0}
.reflist a{color:var(--accent)}
footer{max-width:42rem;margin:0 auto;padding:0 1rem 2.5rem;color:var(--muted);font-size:.8rem}
footer p{margin:.3rem 0}
"""

JS = r"""
(function(){
var DATES={pre14:["2026-11-28","2026-12-08"],pre3:["2026-12-09","2026-12-11"],d0:["2026-12-12","2026-12-12"],d01:["2026-12-12","2026-12-13"],d24:["2026-12-14","2026-12-16"],d57:["2026-12-17","2026-12-19"],w2:["2026-12-20","2026-12-26"]};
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
})();
"""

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
<p>2026/12/12（六）療程，可能加做 TCA CROSS。從術前兩週到術後第 2 週的保養、飲食與作息清單。</p>
<div class="count"><b id="cnt">–</b><span id="cntlabel"></span></div>
</div></div>
<nav class="chips" aria-label="章節"><div class="in">{chips}</div></nav>
<main>
<div class="four"><h2>先記住四件事</h2><ul>{four}</ul></div>
{boost_html}
{extra_html}
{secs}
<section class="card" id="ref"><header><div><h2>快速對照</h2><p class="dates">防曬怎麼選 · 晚上怎麼擦</p></div></header>
<h3>防曬怎麼選（每天都要擦）</h3><table>{sun}</table>
<h3>晚上怎麼擦</h3><table>{night}</table>
<p class="note">CeraVe B5 精華補水，擦在乳液前面；Cicaplast 鎖水修復，擦在最後一步。早上不擦 Cicaplast，太厚會讓防曬和底妝搓屑。</p>
</section>
<section class="card warn" id="warn"><header><div><h2>出現這些要回診</h2><p class="dates">不要等，直接聯絡雅丰</p></div></header>
<ul>{warn}</ul></section>
{refs_html}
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
