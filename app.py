
import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageOps
import random, io, os

st.set_page_config(page_title="DiSC – What Cat Are You!!", page_icon="🐱", layout="wide")

# ===== Sidebar settings =====
COMBO_THRESHOLD = st.sidebar.slider("Combo threshold (points)", 1, 6, 3)
lang = st.sidebar.radio("Language / ภาษา", ["EN","TH"], index=1)
st.sidebar.caption("Questions, UI and poster follow this language.")
# ============================

# ---------- Data (EN + TH casual) ----------
WORKPLACE = [
    [("I take initiative in projects.", "D", "ฉันชอบเป็นคนเริ่มโปรเจกต์ก่อน"),
     ("I enjoy networking events.", "I", "ฉันชอบเข้าสังคม/รู้จักคนใหม่"),
     ("I support coworkers consistently.", "S", "ฉันคอยช่วยเพื่อนร่วมงานเสมอ"),
     ("I focus on policies and compliance.", "C", "ฉันใส่ใจกฎและทำตามเป๊ะๆ")],
    [("I am competitive about results.", "D", "ฉันจริงจังกับผลลัพธ์และชอบแข่งขัน"),
     ("I bring energy to the team.", "I", "ฉันชอบสร้างพลังบวกให้ทีม"),
     ("I value loyalty in coworkers.", "S", "ฉันให้ค่ากับความซื่อสัตย์"),
     ("I rely on facts before decisions.", "C", "ฉันต้องมีข้อมูลชัดก่อนตัดสินใจ")],
    [("I set ambitious targets.", "D", "ฉันตั้งเป้าท้าทายเสมอ"),
     ("I like recognition for my enthusiasm.", "I", "ฉันชอบถูกชมเวลามีพลัง"),
     ("I maintain long-term stability.", "S", "ฉันรักษาความนิ่งระยะยาว"),
     ("I want tasks done perfectly.", "C", "ฉันอยากให้งานออกมาสมบูรณ์")],
    [("I argue for my ideas strongly.", "D", "ฉันกล้าดันไอเดียตัวเองแบบตรงๆ"),
     ("I enjoy persuading others.", "I", "ฉันสนุกกับการโน้มน้าวคนอื่น"),
     ("I avoid workplace conflict.", "S", "ฉันเลี่ยงความขัดแย้งในที่ทำงาน"),
     ("I double-check data accuracy.", "C", "ฉันเช็กข้อมูลซ้ำเพื่อความชัวร์")],
    [("I like to control outcomes.", "D", "ฉันอยากคุมผลลัพธ์ได้เอง"),
     ("I enjoy team celebrations.", "I", "ฉันชอบกิจกรรมทีม/ฉลอง"),
     ("I prefer predictable workflows.", "S", "ฉันชอบงานที่คาดเดาได้"),
     ("I analyze risks before acting.", "C", "ฉันวิเคราะห์ความเสี่ยงก่อนลงมือ")],
    [("I move fast with tight deadlines.", "D", "พอเดดไลน์ใกล้ ฉันเร่งเครื่องได้ดี"),
     ("I am optimistic with coworkers.", "I", "ฉันมองบวกกับคนรอบข้าง"),
     ("I stay calm under pressure.", "S", "ฉันใจเย็นแม้กดดัน"),
     ("I plan carefully before action.", "C", "ฉันวางแผนละเอียดก่อนทำ")],
    [("I challenge colleagues directly.", "D", "ฉันท้าทาย/คุยตรงกับเพื่อนได้"),
     ("I build relationships easily.", "I", "ฉันคุยง่าย สนิทกับคนไม่ยาก"),
     ("I am seen as reliable.", "S", "คนมองว่าฉันไว้ใจได้"),
     ("I rely on procedures.", "C", "ฉันทำงานตามขั้นตอนเคร่งครัด")],
    [("I want to be a leader.", "D", "ฉันอยากเป็นผู้นำ"),
     ("I thrive in group brainstorming.", "I", "ฉันสนุกกับการระดมไอเดีย"),
     ("I prefer steady routines.", "S", "ฉันชอบรูทีนชัดเจน"),
     ("I prefer step-by-step methods.", "C", "ฉันชอบงานที่เป็นสเต็ปชัด")],
    [("I like taking bold decisions.", "D", "ฉันตัดสินใจเด็ดขาดได้"),
     ("I love being expressive at work.", "I", "ฉันชอบแสดงออก/แชร์ความคิด"),
     ("I ensure others feel comfortable.", "S", "ฉันทำให้คนอื่นรู้สึกสบายใจ"),
     ("I like systematic problem-solving.", "C", "ฉันชอบแก้ปัญหาแบบเป็นระบบ")],
    [("I focus on achieving results fast.", "D", "ฉันโฟกัสให้ได้ผลไว"),
     ("I inspire coworkers with my energy.", "I", "ฉันสร้างแรงบันดาลใจด้วยพลังบวก"),
     ("I prefer peace and balance.", "S", "ฉันชอบบรรยากาศสงบสมดุล"),
     ("I organize tasks carefully.", "C", "ฉันจัดระเบียบงานเรียบร้อย")],
    [("I compete for promotions.", "D", "ฉันตั้งใจแข่งเพื่อเติบโต"),
     ("I enjoy motivating people.", "I", "ฉันชอบปลุกพลังคนอื่น"),
     ("I patiently help teammates.", "S", "ฉันช่วยทีมด้วยความอดทน"),
     ("I value accuracy in reporting.", "C", "ฉันเน้นความแม่นยำของรายงาน")],
    [("I thrive on challenges.", "D", "ฉันสนุกกับความท้าทาย"),
     ("I encourage others positively.", "I", "ฉันพูดเชิงบวกให้กำลังใจ"),
     ("I stay loyal to leaders.", "S", "ฉันซื่อสัตย์และสนับสนุนหัวหน้า"),
     ("I ensure compliance with standards.", "C", "ฉันยึดมาตรฐานอย่างเคร่งครัด")]
]

NORMAL_LIFE = [
    [("I like making decisions for the group.", "D", "ฉันชอบตัดสินใจให้กลุ่ม"),
     ("I am outgoing with friends.", "I", "ฉันเฟรนด์ลี่กับเพื่อนๆ"),
     ("I enjoy predictable routines.", "S", "ฉันชอบกิจวัตรคาดเดาได้"),
     ("I keep track of small details.", "C", "ฉันใส่ใจรายละเอียดเล็กๆ")],
    [("I dislike delays.", "D", "ฉันไม่ชอบอะไรล่าช้า"),
     ("I tell stories often.", "I", "ฉันชอบเล่าเรื่อง"),
     ("I avoid arguments.", "S", "ฉันเลี่ยงการทะเลาะ"),
     ("I prefer structured plans.", "C", "ฉันชอบแผนที่เป็นระเบียบ")],
    [("I insist on my point in discussions.", "D", "ฉันยืนยันความคิดตัวเอง"),
     ("I like entertaining others.", "I", "ฉันชอบเอนเตอร์เทนคนรอบตัว"),
     ("I value harmony.", "S", "ฉันรักความกลมกลืน"),
     ("I want fairness in everything.", "C", "ฉันอยากให้ทุกอย่างยุติธรรม")],
    [("I love competition in games.", "D", "ฉันชอบความท้าทายในเกม"),
     ("I like to be noticed.", "I", "ฉันชอบเป็นที่สังเกตบ้าง"),
     ("I am steady and dependable.", "S", "ฉันนิ่งและไว้ใจได้"),
     ("I point out rules.", "C", "ฉันชี้ชัดเรื่องกติกา")],
    [("I make decisions quickly.", "D", "ฉันตัดสินใจเร็ว"),
     ("I am spontaneous.", "I", "ฉันค่อนข้างตามใจฉัน"),
     ("I prefer traditions.", "S", "ฉันชอบทำอะไรแบบเดิมที่คุ้น"),
     ("I track details carefully.", "C", "ฉันตามรายละเอียดอย่างระวัง")],
    [("I like control of situations.", "D", "ฉันชอบคุมสถานการณ์"),
     ("I talk easily to strangers.", "I", "ฉันคุยกับคนแปลกหน้าได้"),
     ("I am reliable to friends.", "S", "เพื่อนๆ ไว้ใจฉันได้"),
     ("I want things correct.", "C", "ฉันอยากให้ทุกอย่างถูกต้อง")],
    [("I enjoy being in charge.", "D", "ฉันชอบเป็นคนคุมงาน"),
     ("I am cheerful with others.", "I", "ฉันร่าเริงกับคนรอบๆ"),
     ("I provide emotional support.", "S", "ฉันคอยซัพพอร์ตด้านใจ"),
     ("I like structure in life.", "C", "ฉันชอบชีวิตที่เป็นระบบ")],
    [("I focus on winning.", "D", "ฉันโฟกัสการชนะ/ทำให้สำเร็จ"),
     ("I spread positivity.", "I", "ฉันชอบกระจายพลังบวก"),
     ("I build peace around me.", "S", "ฉันทำให้บรรยากาศสงบ"),
     ("I organize my money well.", "C", "ฉันจัดการเงินเป็นระบบดี")],
    [("I speak directly even if blunt.", "D", "ฉันพูดตรง แม้จะดูแรงบ้าง"),
     ("I love sharing experiences.", "I", "ฉันชอบแชร์ประสบการณ์"),
     ("I stay calm with family.", "S", "ฉันใจเย็นกับครอบครัว"),
     ("I analyze situations logically.", "C", "ฉันวิเคราะห์แบบมีเหตุผล")],
    [("I like to lead group activities.", "D", "ฉันชอบนำกิจกรรมกลุ่ม"),
     ("I enjoy being the center of fun.", "I", "ฉันชอบเป็นตัวเอนเตอร์เทน"),
     ("I support friends quietly.", "S", "ฉันช่วยเพื่อนแบบเงียบๆ"),
     ("I plan things step by step.", "C", "ฉันวางแผนทีละขั้น")],
    [("I push for my way.", "D", "ฉันผลักดันความคิดของฉัน"),
     ("I like being lively.", "I", "ฉันชอบบรรยากาศคึกคัก"),
     ("I try to compromise.", "S", "ฉันพยายามหาทางกลาง"),
     ("I want clarity before acting.", "C", "ฉันต้องชัดเจนก่อนลงมือ")],
    [("I want to win arguments.", "D", "ฉันอยากชนะเวลาถกเถียง"),
     ("I enjoy humor and chatting.", "I", "ฉันชอบคุยเล่นตลก"),
     ("I am patient with others.", "S", "ฉันอดทนกับคนอื่นได้"),
     ("I seek accurate information.", "C", "ฉันต้องการข้อมูลที่แม่นยำ")]
]

CRISIS = [
    [("I take charge fast.", "D", "ฉันเข้าคุมสถานการณ์ได้ไว"),
     ("I lift people’s spirits.", "I", "ฉันช่วยยกระดับกำลังใจ"),
     ("I stay calm.", "S", "ฉันยังใจเย็น"),
     ("I focus on facts.", "C", "ฉันยึดข้อเท็จจริง")],
    [("I give firm instructions.", "D", "ฉันสั่งการชัดเจน"),
     ("I encourage optimism.", "I", "ฉันชวนให้คิดบวก"),
     ("I keep stability.", "S", "ฉันรักษาสถานการณ์ให้คงที่"),
     ("I analyze risks.", "C", "ฉันวิเคราะห์ความเสี่ยง")],
    [("I confront problems head-on.", "D", "ฉันเผชิญปัญหาตรงๆ"),
     ("I use humor to ease stress.", "I", "ฉันใช้มุกช่วยลดความเครียด"),
     ("I comfort others.", "S", "ฉันปลอบและอยู่ข้างๆ"),
     ("I check for accurate info.", "C", "ฉันเช็กข้อมูลให้ชัวร์")],
    [("I decide quickly.", "D", "ฉันตัดสินใจไว"),
     ("I keep talking to reassure.", "I", "ฉันคุยให้คนอุ่นใจ"),
     ("I am patient.", "S", "ฉันอดทน รอได้"),
     ("I follow tested methods.", "C", "ฉันทำตามวิธีที่พิสูจน์ว่าเวิร์ก")],
    [("I push through obstacles.", "D", "ฉันดันงานฝ่าอุปสรรค"),
     ("I make people cooperate.", "I", "ฉันชวนทุกคนร่วมมือกัน"),
     ("I stay loyal and calm.", "S", "ฉันซื่อสัตย์และนิ่ง"),
     ("I check safety rules.", "C", "ฉันตรวจเรื่องความปลอดภัย/กฎ")],
    [("I control situations even if tough.", "D", "ต่อให้ยากฉันก็พยายามคุมอยู่"),
     ("I influence with encouragement.", "I", "ฉันชักชวนด้วยกำลังใจ"),
     ("I support consistently.", "S", "ฉันซัพพอร์ตสม่ำเสมอ"),
     ("I take logical steps.", "C", "ฉันเดินตามขั้นตอนแบบมีเหตุผล")],
    [("I demand fast action.", "D", "ฉันต้องการให้ลงมือเร็ว"),
     ("I talk to reduce fear.", "I", "ฉันใช้การคุยช่วยลดความกลัว"),
     ("I stabilize emotions.", "S", "ฉันประคองอารมณ์ให้คงที่"),
     ("I seek clarity.", "C", "ฉันหาความชัดเจนก่อน")],
    [("I fight to win.", "D", "ฉันลุยเพื่อชนะ"),
     ("I keep people united.", "I", "ฉันทำให้ทุกคนร่วมมือกัน"),
     ("I remain consistent.", "S", "ฉันคงเส้นคงวา"),
     ("I rely on rules.", "C", "ฉันยึดกฎระเบียบ")],
    [("I make bold emergency moves.", "D", "ฉันกล้าตัดสินใจฉุกเฉิน"),
     ("I use energy to inspire hope.", "I", "ฉันใช้พลังสร้างความหวัง"),
     ("I reassure people.", "S", "ฉันทำให้คนมั่นใจขึ้น"),
     ("I check data before acting.", "C", "ฉันตรวจข้อมูลก่อนลงมือ")],
    [("I give orders quickly.", "D", "ฉันสั่งงานเร็ว"),
     ("I use stories to motivate.", "I", "ฉันเล่าเรื่องกระตุ้นใจ"),
     ("I provide steady support.", "S", "ฉันช่วยเหลือสม่ำเสมอ"),
     ("I double-check details.", "C", "ฉันเช็กรายละเอียดอีกรอบ")],
    [("I drive decisions under pressure.", "D", "ฉันผลักดันการตัดสินใจแม้กดดัน"),
     ("I talk positively in crisis.", "I", "ฉันพูดให้กำลังใจยามวิกฤติ"),
     ("I remain peaceful.", "S", "ฉันรักษาความสงบ"),
     ("I need accurate procedures.", "C", "ฉันต้องการขั้นตอนที่แม่นยำ")],
    [("I push aggressively for solutions.", "D", "ฉันดันไปให้ถึงทางออก"),
     ("I keep morale high.", "I", "ฉันพยายามรักษากำลังใจให้สูง"),
     ("I stay patient under stress.", "S", "ฉันยังอดทนแม้เครียด"),
     ("I focus on logical steps.", "C", "ฉันโฟกัสขั้นตอนที่มีเหตุผล")]
]

CONTEXTS = {"Workplace": WORKPLACE, "Normal Life": NORMAL_LIFE, "Crisis": CRISIS}
CONTEXT_TITLES = {"EN":["Workplace","Normal Life","Crisis"], "TH":["ที่ทำงาน","ชีวิตประจำวัน","เวลาเจอวิกฤติ"]}
STYLE_EMOJI = {"D":"🔴","I":"🟠","S":"🟢","C":"🔵"}

BREED_MAP = {
    "D": {"EN":("Bengal","Bold, energetic, decisive."),
          "TH":("แมวเบงกอล","กล้าแสดงออก กระฉับกระเฉง ตัดสินใจไว")},
    "I": {"EN":("Abyssinian","Playful, social, inspiring."),
          "TH":("แมวอะบิสซิเนียน","ร่าเริง ชอบเข้าสังคม สร้างแรงบันดาลใจ")},
    "S": {"EN":("Oriental Shorthair","Calm, peace‑seeking, supportive."),
          "TH":("แมวโอเรียนทัล ชอร์ตแฮร์","ใจเย็น รักความสงบ คอยซัพพอร์ต")},
    "C": {"EN":("British Shorthair","Careful, precise, structured."),
          "TH":("แมวบริติช ชอร์ตแฮร์","ละเอียดรอบคอบ เป๊ะ เป็นระบบ")},
}
COMBO_DESC = {
    "DI": {"EN":"DI cat: bold challenger with social spark.",
           "TH":"DI: กล้าลุยและชอบชวนคนอื่นให้ฮึกเหิม"},
    "DS": {"EN":"DS cat: competitive but steady.",
           "TH":"DS: แข่งได้ แต่ประคองทีมให้นิ่ง"},
    "DC": {"EN":"DC cat: fast with standards.",
           "TH":"DC: เร็ว แต่ต้องได้คุณภาพ/มาตรฐาน"},
    "IS": {"EN":"IS cat: lively encourager, harmony builder.",
           "TH":"IS: ร่าเริง เสริมพลัง สร้างบรรยากาศดี"},
    "IC": {"EN":"IC cat: expressive yet detail-aware.",
           "TH":"IC: พูดเก่ง แต่ใส่ใจรายละเอียด"},
    "ID": {"EN":"ID cat: persuasive and daring.",
           "TH":"ID: โน้มน้าวเก่ง กล้าตัดสินใจ"},
    "SC": {"EN":"SC cat: patient organizer, reliable.",
           "TH":"SC: ใจเย็น จัดระบบเก่ง วางใจได้"},
    "SD": {"EN":"SD cat: calm but decisive when needed.",
           "TH":"SD: ใจเย็น แต่ถึงเวลาก็ตัดสินใจได้"},
    "SI": {"EN":"SI cat: warm, friendly, dependable.",
           "TH":"SI: อบอุ่น เข้ากับคนง่าย ไว้ใจได้"},
    "CD": {"EN":"CD cat: analytical driver—facts first.",
           "TH":"CD: ขับเคลื่อนด้วยข้อมูลและเหตุผล"},
    "CI": {"EN":"CI cat: precise communicator.",
           "TH":"CI: สื่อสารชัดเจน เป๊ะ สุภาพ"},
    "CS": {"EN":"CS cat: quality guardian—steady & consistent.",
           "TH":"CS: รักษามาตรฐานและความสม่ำเสมอ"},
}

def shuffled_groups(groups):
    out = []
    for g in groups:
        gg = g[:]
        random.shuffle(gg)
        out.append(gg)
    return out

if "questions" not in st.session_state:
    st.session_state.questions = {k: shuffled_groups(v) for k,v in CONTEXTS.items()}
if "answers" not in st.session_state:
    st.session_state.answers = {}
for ctx in CONTEXTS.keys():
    st.session_state.setdefault(f"{ctx}_g", 1)

# ======== Core: single-group forced flow ========
def show_context(ctx_name, label):
    TOTAL_GROUPS = 12

    st.subheader(label)
    groups = st.session_state.questions[ctx_name]
    gnum_key = f"{ctx_name}_g"
    gnum = st.session_state[gnum_key]

    answered = sum(1 for (c,_) in st.session_state.answers if c == ctx_name)
    st.progress(answered / TOTAL_GROUPS)
    st.caption(f"{answered}/{TOTAL_GROUPS}")

    idx = gnum - 1
    opts = groups[idx]

    def fmt(opt):
        return opt[0] if lang == "EN" else opt[2]

    st.markdown("**Pick one _Most (M)_ and one _Least (L)_**" if lang=="EN"
                else "**เลือก _มากที่สุด (M)_ และ _น้อยที่สุด (L)_ อย่างละ 1**")

    for i, opt in enumerate(opts):
        st.write(f"{i+1}. {fmt(opt)}")

    key = (ctx_name, idx)
    prev = st.session_state.answers.get(key, None)

    m_default = 0 if prev is None else prev["M"]
    m_sel = st.radio("Most (M)" if lang=="EN" else "มากที่สุด (M)",
                     list(range(4)),
                     index=m_default,
                     format_func=lambda i: f"Option {i+1}",
                     key=f"{ctx_name}_M_{idx}")

    l_candidates = [i for i in range(4) if i != m_sel]
    l_default = (l_candidates[0] if prev is None or prev["L"] == m_sel or prev["L"] not in l_candidates
                 else prev["L"])
    l_index = l_candidates.index(l_default)
    l_sel = st.radio("Least (L)" if lang=="EN" else "น้อยที่สุด (L)",
                     l_candidates,
                     index=l_index,
                     format_func=lambda i: f"Option {i+1}",
                     key=f"{ctx_name}_L_{idx}")

    st.session_state.answers[key] = {"M": m_sel, "L": l_sel}
    st.caption("Auto-saved ✅" if lang=="EN" else "บันทึกอัตโนมัติแล้ว ✅")

    c1, c2 = st.columns(2)
    if c1.button("⟵ Prev", key=f"{ctx_name}_prev_{idx}") and gnum > 1:
        st.session_state[gnum_key] -= 1
        st.rerun()
    if c2.button("Next ⟶", key=f"{ctx_name}_next_{idx}"):
        if gnum < TOTAL_GROUPS:
            st.session_state[gnum_key] += 1
            st.rerun()

def compute_scores():
    nets = {ctx: {"D":0,"I":0,"S":0,"C":0} for ctx in CONTEXTS}
    per = {ctx: {"D":{"M":0,"L":0},"I":{"M":0,"L":0},"S":{"M":0,"L":0},"C":{"M":0,"L":0}} for ctx in CONTEXTS}
    for (ctx, idx), choice in st.session_state.answers.items():
        opts = st.session_state.questions[ctx][idx]
        m_style = opts[choice["M"]][1]; l_style = opts[choice["L"]][1]
        per[ctx][m_style]["M"] += 1; per[ctx][l_style]["L"] += 1
    for ctx in CONTEXTS:
        for k in "DISC":
            nets[ctx][k] = per[ctx][k]["M"] - per[ctx][k]["L"]
    overall = {k: sum(nets[c][k] for c in CONTEXTS) for k in "DISC"}
    return per, nets, overall

def normalize_percent(overall):
    mn = min(overall.values())
    shift = abs(mn)+1 if mn<=0 else 0
    shifted = {k: overall[k]+shift for k in "DISC"}
    s = sum(shifted.values())
    return {k: round(100*shifted[k]/s) for k in "DISC"}

def top_two(overall):
    ordered = sorted(overall.items(), key=lambda x: x[1], reverse=True)
    return ordered[0][0], ordered[1][0], ordered[0][1]-ordered[1][1]

def load_icon(code, size):
    p = f"assets/{code}.png"
    if not os.path.exists(p): return None
    try:
        return Image.open(p).convert("RGBA").resize((size,size), Image.LANCZOS)
    except: return None

def icon_for(primary, secondary=None, size=1200):
    if secondary:
        key = (primary+secondary).lower()
        ic = load_icon(key, size)
        if ic: return ic, key.upper()
    pure_file = {"D":"bengal","I":"abyssinian","S":"oriental","C":"british_shorthair"}[primary]
    return load_icon(pure_file, size), primary

def circle_mask(size):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.ellipse((0,0,size[0],size[1]), fill=255)
    return m

def a4_poster(overall, perc, nets, poster_lang="TH", mode="PRINT_A4"):
    if mode == "SCREEN":
        W, H = 1800, 2400
        TITLE, BIG, SMALL = 96, 60, 42
        bubble_r_big, bubble_r_small = 150, 120
    else:
        W, H = 2480, 3508
        TITLE, BIG, SMALL = 110, 68, 46
        bubble_r_big, bubble_r_small = 170, 140

    canvas = Image.new("RGBA",(W,H),(247,250,255,255))
    d = ImageDraw.Draw(canvas)
    try:
        title_font = ImageFont.truetype("arial.ttf", TITLE)
        big_font   = ImageFont.truetype("arial.ttf", BIG)
        small_font = ImageFont.truetype("arial.ttf", SMALL)
    except:
        title_font = ImageFont.load_default(); big_font=title_font; small_font=title_font

    title = "DiSC – What Cat Are You!!" if poster_lang=="EN" else "DiSC – คุณเป็นแมวแบบไหน!!"
    d.text((W//2, int(0.05*H)), title, anchor="mm", font=title_font, fill=(50,60,90))

    p1,p2,diff = top_two(overall)
    use_combo = diff <= COMBO_THRESHOLD
    cat_size = int(0.52*W)  # a bit smaller to fit circle
    icon, which = icon_for(p1, p2 if use_combo else None, size=cat_size)

    # --- circle crop the cat icon automatically ---
    if icon:
        # make square crop then circle mask
        sq = ImageOps.fit(icon, (cat_size, cat_size), method=Image.LANCZOS, centering=(0.5,0.5))
        mask = circle_mask((cat_size, cat_size))
        circ = Image.new("RGBA", (cat_size, cat_size), (0,0,0,0))
        circ.paste(sq, (0,0), mask=mask)
        canvas.alpha_composite(circ, (W//2 - cat_size//2, int(0.14*H)))

    # percent bubbles
    color = {"D":(230,70,70), "I":(255,140,60), "S":(60,170,110), "C":(70,120,230)}
    pos = {"I":(W//2, int(0.12*H)), "D":(int(0.82*W), int(0.42*H)),
           "C":(int(0.18*W), int(0.42*H)), "S":(W//2, int(0.68*H))}
    for k in "DISC":
        cx,cy = pos[k]
        r = bubble_r_big if k=="I" else bubble_r_small
        d.ellipse((cx-r,cy-r,cx+r,cy+r), fill=color[k])
        d.text((cx, cy- int(0.015*H)), k, anchor="mm", font=big_font, fill=(255,255,255))
        d.text((cx, cy+ int(0.015*H)), f"{perc[k]}%", anchor="mm", font=small_font, fill=(255,255,255))

    y_title = int(0.78*H); y_desc = y_title + int(0.035*H)
    if len(which)==2:
        code = which
        desc = COMBO_DESC[code][poster_lang]
        title_line = f"Your style: {code} cat" if poster_lang=="EN" else f"สไตล์ของคุณ: {code}"
        b1 = BREED_MAP[code[0]][poster_lang][0]; b2 = BREED_MAP[code[1]][poster_lang][0]
        d.text((W//2, y_title), title_line, anchor="mm", font=big_font, fill=(40,50,90))
        d.text((W//2, y_title + int(0.045*H)), f"({b1} + {b2})", anchor="mm", font=small_font, fill=(90,90,120))
        d.text((W//2, y_desc + int(0.070*H)), desc, anchor="mm", font=small_font, fill=(90,90,120))
    else:
        code = which
        breed, bdesc = BREED_MAP[code][poster_lang]
        title_line = f"Your style: {code} → {breed}" if poster_lang=="EN" else f"สไตล์ของคุณ: {code} → {breed}"
        d.text((W//2, y_title), title_line, anchor="mm", font=big_font, fill=(40,50,90))
        d.text((W//2, y_desc + int(0.040*H)), bdesc, anchor="mm", font=small_font, fill=(90,90,120))

    labels = CONTEXT_TITLES[poster_lang]
    y = int(0.88*H)
    for ctx_name, label in zip(["Workplace","Normal Life","Crisis"], labels):
        d.text((int(0.10*W), y), f"{label}:", font=big_font, fill=(50,60,90))
        v = nets[ctx_name]
        d.text((int(0.28*W), y), f"D:{v['D']}  I:{v['I']}  S:{v['S']}  C:{v['C']}",
               font=big_font, fill=(90,90,120))
        y += int(0.035*H)

    d.text((W//2, int(0.97*H)),
           "Educational DiSC-style summary" if poster_lang=="EN" else "สรุปผลแบบ DiSC (เพื่อการเรียนรู้)",
           anchor="mm", font=small_font, fill=(120,120,140))
    return canvas.convert("RGB")

# ================== UI ==================
st.title("🐱 DiSC – What Cat Are You!!")

def answered_count(ctx):
    return sum(1 for (c, _) in st.session_state.answers if c == ctx)

labels = CONTEXT_TITLES[lang] + (["Results"] if lang == "EN" else ["ผลลัพธ์"])
tabs = st.tabs(labels)

with tabs[0]:
    show_context("Workplace", CONTEXT_TITLES[lang][0])

with tabs[1]:
    if answered_count("Workplace") == 12:
        show_context("Normal Life", CONTEXT_TITLES[lang][1])
    else:
        st.info("Finish Workplace first." if lang=="EN" else "ทำแท็บ 'ที่ทำงาน' ให้ครบก่อนนะ")

with tabs[2]:
    if answered_count("Workplace") == 12 and answered_count("Normal Life") == 12:
        show_context("Crisis", CONTEXT_TITLES[lang][2])
    else:
        st.info("ทำสองแท็บก่อนหน้าให้ครบก่อนนะ" if lang=="TH" else "Finish previous tabs first.")

with tabs[3]:
    total_done = answered_count("Workplace") + answered_count("Normal Life") + answered_count("Crisis")
    if total_done < 36:
        st.warning(f"Progress: {total_done}/36 – finish all groups to see results."
                   if lang=="EN" else f"ความคืบหน้า: {total_done}/36 – ต้องตอบครบทุกกลุ่มก่อนดูผลลัพธ์")
    else:
        per, nets, overall = compute_scores()
        perc = normalize_percent(overall)
        c1,c2,c3,c4 = st.columns(4)
        for c,k in zip([c1,c2,c3,c4],"DISC"):
            c.metric(f"{k} {STYLE_EMOJI[k]}", f"{perc[k]}%")
        poster_lang = st.radio("Poster language" if lang=="EN" else "ภาษาในโปสเตอร์", ["EN","TH"], index=0)
        poster_mode = st.selectbox("Poster mode" if lang=="EN" else "โหมดโปสเตอร์",
                                   ["SCREEN","PRINT_A4"], index=0)
        img = a4_poster(overall, perc, nets, poster_lang=poster_lang, mode=poster_mode)
        buf = io.BytesIO(); img.save(buf, format="PNG")
        st.download_button("🖼️ Download Poster", data=buf.getvalue(),
                           file_name="disc_cat_poster.png", mime="image/png")
        st.image(img, caption="Preview", use_column_width=True)
