from pathlib import Path
import base64,json,html
ROOT=Path(__file__).resolve().parent
CLASSES=json.loads((ROOT/'models/class_names.json').read_text())
META=json.loads((ROOT/'models/model_metadata.json').read_text())
NAMES=dict(zip(CLASSES,['Ocellaris Anemonefish','Raccoon Butterflyfish','Blue-green Chromis','Bluespine Unicornfish','Emperor Angelfish','Lagoon Triggerfish','Blue-barred Parrotfish','Moon Wrasse']))
TH=dict(zip(CLASSES,['ปลาการ์ตูนส้มขาว','ปลาผีเสื้อแรคคูน','ปลาสลิดหินฟ้าเขียว','ปลาขี้ตังเบ็ดเขา','ปลาสินสมุทรจักรพรรดิ','ปลาวัวลายปิกัสโซ','ปลานกแก้วแถบฟ้า','ปลานกขุนทองพระจันทร์']))
def asset(name):
 return 'data:image/webp;base64,'+base64.b64encode((ROOT/'assets'/name).read_bytes()).decode()
def fish(k, cls=''):
 return f'<img class="{cls}" src="{asset(k+"_cut.webp")}" alt="Illustration of {NAMES[k]}">'
CSS='''
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600&family=Noto+Sans+Thai:wght@400;500;600&display=swap');
:root {color-scheme:dark;--ink:#edf7ff;--muted:#a9bfd6;--pink:#f18dd8;--bg:#06142d}*{box-sizing:border-box}html{scroll-behavior:smooth}body,.stApp{margin:0;background:#06142d;color:var(--ink);font-family:'DM Sans','Noto Sans Thai',sans-serif}body{overflow-x:hidden}.stApp [data-testid=stHeader]{background:transparent}.stApp .block-container{max-width:100%;padding:0 0 3rem!important}.stApp [data-testid=stToolbar]{right:12px}.stApp [data-testid=stVerticalBlock]{gap:0}.stApp [data-testid=stMainBlockContainer]{padding-top:0}.stApp [data-testid=stFileUploader],.stApp [data-testid=stButton],.stApp [data-testid=stAlert],.stApp [data-testid=stMetric],.stApp [data-testid=stDataFrame],.stApp [data-testid=stImage],.stApp [data-testid=stProgress],.stApp [data-testid=stHorizontalBlock],.stApp [data-testid=stArrowVegaLiteChart],.stApp [data-testid=stCaptionContainer],.stApp [data-testid=stMarkdownContainer]:not(:has(.rs)){max-width:1000px;width:100%;margin-left:auto;margin-right:auto}.stApp [data-tes

/* UI refinements */
[data-testid="stHeaderActionElements"], [data-testid="stHeadingWithActionElements"] a, a.anchor-link, a.header-anchor {display:none!important;}
.stApp, .stApp p, .stApp label, .stApp button, .stApp input, .stApp [data-testid="stFileUploader"] *, .stApp [data-testid="stAlert"] *, .stApp [data-testid="stCaptionContainer"] *, .stApp [data-testid="stExpander"] summary, .stApp [data-testid="stMetric"] {font-family: 'DM Sans', 'Noto Sans Thai', sans-serif!important;}
.rs h1,.rs h2 {font-family:'Playfair Display',Georgia,serif!important;}
@media(min-width:701px){.rs nav{display:grid!important;grid-template-columns:1fr auto 1fr;align-items:center;margin-inline:auto;}.rs .navlinks{grid-column:2;justify-content:center;}}
.stApp [data-testid="stElementContainer"]:has([data-testid="stDataFrame"], [data-testid="stArrowVegaLiteChart"], [data-testid="stVegaLiteChart"], [data-testid="stExpander"]) {width:calc(100% - 48px)!important;max-width:1200px!important;margin-inline:auto!important;align-self:center!important;}
.stApp [data-testid="stDataFrame"],.stApp [data-testid="stArrowVegaLiteChart"],.stApp [data-testid="stVegaLiteChart"],.stApp [data-testid="stExpander"] {width:100%!important;max-width:1200px!important;margin-inline:auto!important;}
@media(max-width:700px){.stApp [data-testid="stElementContainer"]:has([data-testid="stDataFrame"], [data-testid="stArrowVegaLiteChart"], [data-testid="stVegaLiteChart"], [data-testid="stExpander"]) {width:calc(100% - 24px)!important;}}
'''.replace('OCEAN',asset('ocean.webp'))
def section(content): return '<div class="rs">'+content+'</div>'
def hero():
 return section(f'''<section id="home" class="hero"><nav><a class="logo" href="#home">ReefSnap<em> AI</em></a><div class="navlinks"><a href="#about">About</a><a href="#species">Species</a><a href="#performance">AI model</a><a href="#identify">Identify</a></div></nav>{fish('amphiprion_ocellaris','hero-fish left')}{fish('pomacanthus_imperator','hero-fish right')}{fish('chromis_viridis','hero-fish small')}<div class="hero-copy"><div class="eyebrow">An AI-powered underwater field guide</div><h1>Reef<i>Snap</i><br>AI</h1><p>ดำดิ่งสู่โลกใต้ทะเล ทำความรู้จักปลาแนวปะการังจากภาพถ่าย<br>ด้วยเทคโนโลยี Deep Learning</p><a class="pill" href="#identify">สำรวจและจำแนกปลา ↓</a></div></section>''')
def about():
 return section(f'''<section id="about" class="wrap intro"><div class="art">{fish('scarus_ghobban')}</div><div><div class="eyebrow">01 / beneath the surface</div><h2>Get to know<br>the reef.</h2><div class="rule"></div><p class="copy">ReefSnap AI คือระบบจำแนกชนิดปลาแนวปะการังจากภาพถ่าย สำหรับผู้ที่สนใจโลกใต้ทะเลและนักดำน้ำมือใหม่ พัฒนาด้วย MobileNetV2 และ Fine-tuning เพื่อช่วยให้การเรียนรู้ความหลากหลายทางทะเลเป็นเรื่องง่ายขึ้น</p><div class="stats"><div><b>{len(CLASSES):02d}</b><small>FISH SPECIES</small></div><div><b>{META['test_accuracy']:.2%}</b><small>TEST ACCURACY</small></div><div><b>2,400</b><small>DATASET IMAGES</small></div></div><a class="pill" href="#identify">ลองจำแนกปลาของคุณ ↗</a></div></section>''')
def identify():
 return section('''<section id="identify" class="identify-head"><div class="wrap"><div class="eyebrow">02 / image recognition</div><h2>What fish is this?</h2><p class="copy">อัปโหลดภาพถ่ายปลาที่ชัดเจนหนึ่งภาพ เพื่อให้โมเดลวิเคราะห์ชนิดปลาใน 8 กลุ่มที่รองรับ</p></div></section>''')
def species():
 items=''.join(f'<article class="specimen"><div class="number">SPECIES / {i+1:02d}</div>{fish(k)}<h3>{NAMES[k]}</h3><em>{k.replace("_"," ").capitalize()}</em><a href="https://www.fishbase.se/summary/{k.replace("_","-")}.html" target="_blank" rel="noopener">Species information ↗</a></article>' for i,k in enumerate(CLASSES))
 return section(f'''<section id="species" class="species"><div class="wrap"><div class="eyebrow">03 / species explorer</div><h2>Life in colour.</h2><div class="rule"></div><p class="copy">สำรวจปลาแนวปะการังทั้ง 8 ชนิดที่ระบบรู้จัก ภาพประกอบสร้างด้วย AI เพื่อการตกแต่ง ไม่ใช่ภาพถ่ายอ้างอิงสำหรับระบุชนิดปลา</p><div class="species-grid">{items}</div></div></section>''')
def performance(): return section('''<section id="performance" class="wrap performance"><div class="eyebrow">04 / behind the science</div><h2>Intelligence<br>beneath the waves.</h2><div class="rule"></div><p class="copy">ผลการทดลองจากชุดข้อมูลที่ศึกษา เปรียบเทียบ 5 การทดลองโดยใช้ชุดทดสอบเดียวกัน ไม่ใช่ค่ารับประกันความแม่นยำสำหรับภาพทั่วไป</p></section>''')
def footer(): return section('''<footer class="footer"><div class="wrap"><div class="logo">ReefSnap<em> AI</em></div><p>Individual PBL Project · Image Classification · Deep Learning</p><p>โมเดลรองรับเพียง 8 ชนิด อาจทำนายผิดแม้มีคะแนน Softmax สูง ไม่สามารถรับประกันการตรวจจับปลานอกกลุ่มหรือภาพไม่มีปลา ภาพคล้ายกันอาจอยู่ข้ามชุดข้อมูลได้</p><p>เคารพธรรมชาติ ไม่สัมผัสหรือรบกวนปลาและแนวปะการังเพื่อถ่ายภาพ</p><p>Dataset: <a href="https://huggingface.co/datasets/fish-gang/deepscan-dataset">DeepScan Tropical Reef Fish Dataset</a> · TensorFlow / Keras · MobileNetV2</p></div></footer>''')
