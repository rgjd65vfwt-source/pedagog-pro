import streamlit as st
import json
st.set_page_config(page_title='PEDAGOG PRO',page_icon='✦',layout='wide')
st.markdown('<style>\n@import url(\'https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap\');\n:root{color-scheme:light} .stApp{background:#f7f7fc;color:#24233b} .stApp, .stMarkdown, p, label, input, textarea, button, h1,h2,h3, [data-testid="stMetricValue"]{font-family:Manrope,-apple-system,BlinkMacSystemFont,sans-serif!important} .block-container{max-width:1240px;padding:2.5rem 3rem 4rem} [data-testid="stHeader"]{background:#f7f7fc} [data-testid="stSidebar"]{background:#fff;border-right:1px solid #e9e7f1} [data-testid="stSidebar"] .stMarkdown p,[data-testid="stSidebar"] label{color:#39344e!important} [data-testid="stSidebar"] [role="radiogroup"]{gap:5px} [data-testid="stSidebar"] [role="radiogroup"] label{padding:10px 12px;border-radius:12px;transition:background .2s} [data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#f0ebff} [data-testid="stSidebar"] label:has(input:checked){background:#eae4ff} h1,h2,h3{color:#25223e!important;letter-spacing:-.035em;font-weight:800!important} h2{font-size:30px!important} .brand{display:flex;align-items:center;gap:12px;margin:12px 0 35px}.brandmark{background:#6c4ce7;color:white;border-radius:14px;padding:10px 15px;font-size:24px}.brand b{font-size:19px;color:#27233f}.brand small{display:block;color:#817b99;font-size:10px;letter-spacing:1px}.topline{font-size:11px;font-weight:800;letter-spacing:2px;color:#7563b5;margin-bottom:14px}.hero{position:relative;overflow:hidden;background:linear-gradient(115deg,#34236e,#7654e8 75%,#9c82f5);border-radius:28px;padding:38px;color:white;margin-bottom:20px;min-height:220px}.hero h1{color:white!important;font-size:clamp(29px,4vw,46px)!important;line-height:1.12;max-width:650px;margin:12px 0}.hero p{color:#e9e3ff;max-width:520px;line-height:1.7}.hero small{color:#e5dfff;letter-spacing:2px;font-weight:800}.orb{position:absolute;right:-50px;top:-65px;width:250px;height:250px;border:36px solid #ffffff18;border-radius:50%;pointer-events:none}.orb2{position:absolute;right:65px;bottom:-90px;width:190px;height:190px;border:25px solid #ffffff20;border-radius:50%;pointer-events:none}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:18px 0 28px}.stat{background:white;border:1px solid #ebe8f5;border-radius:20px;padding:22px}.stat b{display:block;font-size:34px;color:#6445d6;letter-spacing:-2px}.stat span{font-size:13px;color:#716b86}.tile{background:#fff;border:1px solid #e9e5f3;border-radius:20px;padding:22px;min-height:175px}.tile .symbol{display:inline-block;background:#eee9ff;color:#6948dc;border-radius:12px;padding:8px 13px;font-size:23px}.tile h3{font-size:19px!important;margin:12px 0 5px}.tile p{color:#716b86;font-size:14px;line-height:1.6}.stButton button,.stDownloadButton button,[data-testid="stFormSubmitButton"] button{background:#6848df!important;color:white!important;border:0!important;border-radius:12px!important;font-weight:700!important;padding:10px 20px!important;min-height:44px;transition:all .2s}.stButton button:hover,.stDownloadButton button:hover{background:#5032bf!important;transform:translateY(-2px)} [data-testid="stExpander"],[data-testid="stForm"],[data-testid="stMetric"]{background:white;border:1px solid #e8e5f2!important;border-radius:18px!important;padding:12px;box-shadow:0 5px 18px #35246708} [data-testid="stExpander"] summary{padding:12px} [data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,[data-baseweb="select"]>div{background:white!important;color:#25223e!important;border-radius:12px!important} [data-testid="stAlert"]{border-radius:14px} [data-testid="stProgress"] [role="progressbar"]>div{background:#7857e8!important} [data-testid="stCaptionContainer"]{color:#77718b} @media(max-width:700px){.block-container{padding:1.5rem 1rem}.hero{padding:25px}.stats{gap:8px}.stat{padding:12px}.stat b{font-size:25px}.orb,.orb2{display:none}}\n</style>',unsafe_allow_html=True)
st.sidebar.markdown('<div class="brand"><span class="brandmark">✦</span><div><b>PEDAGOG PRO</b><small>LEARNING STUDIO</small></div></div>',unsafe_allow_html=True)
pages=['Басты бет','Кәсіби даму академиясы','Диагностика','Менторинг','Коучинг','Кейс тапсырмалар','Жеке даму жоспары','Кітапхана']
p=st.sidebar.radio('БӨЛІМДЕР',pages,key='navigation')
st.markdown('<div class="topline">PEDAGOG PRO &nbsp; / &nbsp; КӘСІБИ ДАМУ КЕҢІСТІГІ</div>',unsafe_allow_html=True)
forms=[('Менторинг','Тәжірибелі педагогпен жүйелі жұмыс.','Бірлескен жоспар құрып, іс-әрекетті бақылаңыз.'),('Коучинг','Сұрақтар арқылы дербес шешім табу.','GROW моделі бойынша мақсат қойыңыз.'),('Әдістемелік бірлестік','Ұжымдық кәсіби мәселелерді шешу.','Ортақ ойындар жинағын әзірлеңіз.'),('Шеберлік сыныбы','Әдісті көрсету және сынау.','Бір жаңа әдісті әріптестерге көрсетіңіз.'),('Ашық іс-әрекет','Өзара бақылау және талдау.','Бақылау парағын толтырыңыз.'),('Біліктілікті арттыру','Жүйелі бағдарлама бойынша білім алу.','Курстан алған әдісті тәжірибеге енгізіңіз.'),('Кәсіби қауымдастық','Әріптестермен желілік байланыс.','Ортақ ресурс қорын жасаңыз.'),('Өзіндік білім','Дербес іздену және оқу.','Мақала оқып, үш идея жазыңыз.'),('Рефлексия','Өз тәжірибесін талдау.','Апталық рефлексия күнделігін жүргізіңіз.')]
months=['Қыркүйек','Қазан','Қараша','Желтоқсан','Қаңтар','Ақпан','Наурыз','Сәуір','Мамыр','Маусым','Шілде','Тамыз']
tasks=['Бастапқы диагностика және мақсат','Жоспарлау және құжаттама','Балалардың жас ерекшеліктері','Ойын арқылы оқыту','Инклюзивті тәсілдер','Ата-аналармен серіктестік','Цифрлық әдістемелік өнім','Ашық ұйымдастырылған іс-әрекет','Аралық рефлексия және портфолио','Жеке жоспарды түзету','Өзіндік білім жетілдіру','Қорытынды бағалау және жаңа мақсат']
if p==pages[0]:
 st.markdown('<div class="hero"><div class="orb"></div><div class="orb2"></div><small>✦ &nbsp; LEARN · GROW · INSPIRE</small><h1>Кәсіби өсуіңді<br>бүгіннен баста.</h1><p>Мектепке дейінгі ұйым педагогтеріне арналған үздіксіз даму және әдістемелік қолдау кеңістігі.</p></div>',unsafe_allow_html=True)
 def navigate(page):
  st.session_state.navigation=page
 st.button('Диагностиканы бастау →',on_click=navigate,args=(pages[2],))
 st.markdown('<div class="stats"><div class="stat"><b>09</b><span>Кәсіби даму формасы</span></div><div class="stat"><b>12</b><span>Менторинг айы</span></div><div class="stat"><b>05</b><span>Практикалық кейс</span></div></div>',unsafe_allow_html=True)
 st.subheader('Өзіңізге қажетті бағытты таңдаңыз')
 items=[('◈','Академия','Кәсіби дамудың тиімді формаларын меңгеріңіз.',1),('◎','Диагностика','Өз қажеттіліктеріңізді анықтаңыз.',2),('↗','Менторинг','Жылдық даму жоспарын орындаңыз.',3),('✦','Коучинг','GROW моделімен мақсат қойыңыз.',4),('◇','Кейс тапсырмалар','Практикалық жағдаяттарды шешіңіз.',5),('▤','Жеке даму жоспары','Өзіңіздің даму картаңызды құрыңыз.',6)]
 for start in (0,3):
  for col,(symbol,title,desc,idx) in zip(st.columns(3),items[start:start+3]):
   with col:
    st.markdown(f'<div class="tile"><span class="symbol">{symbol}</span><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
    st.button('Бөлімге өту →',key=f'nav{idx}',on_click=navigate,args=(pages[idx],),use_container_width=True)
 st.caption('№4 МӨЖ · Авторлық әдістемелік жоба')
elif p==pages[1]:
 st.header('Кәсіби даму академиясы')
 for t,d,a in forms:
  with st.expander(t): st.write(d); st.success('Практикалық тапсырма: '+a)
elif p==pages[2]:
 st.header('Кәсіби өзін-өзі бағалау')
 qs=['Заманауи әдістерді қолданамын','Балалардың жеке қажеттіліктерін ескеремін','Цифрлық құралдарды қауіпсіз қолданамын','Әріптестермен тәжірибе алмасамын','Өз тәжірибемді жүйелі талдаймын','Ата-аналармен серіктестік орнатамын','Кәсіби әдебиеттерді оқимын','Ойын арқылы оқытуды жоспарлаймын','Жаңа әдістердің нәтижесін бағалаймын','Кәсіби даму мақсаттарын белгілеймін']
 st.write('1 — мүлде келіспеймін, 5 — толық келісемін.')
 with st.form('diagnosis'):
  scores=[st.radio(q,[1,2,3,4,5],index=None,horizontal=True,key=f'q{i}') for i,q in enumerate(qs)]
  go=st.form_submit_button('Нәтижені анықтау')
 if go:
  if None in scores: st.warning('Барлық сұраққа жауап беріңіз.')
  else:
   total=sum(scores); st.metric('Жалпы балл',f'{total}/50'); st.progress(total/50)
   st.info('Менторинг және жеке қолдау ұсынылады.' if total<=24 else 'Коучинг және шеберлік сыныптары ұсынылады.' if total<=39 else 'Кәсіби қауымдастық және тәжірибе тарату ұсынылады.')
   st.write('Жетілдіру бағыттары:', '; '.join(q for q,s in zip(qs,scores) if s<=3) or 'Барлық бағытты әрі қарай дамыту.')
 st.caption('Авторлық өзін-өзі бағалау құралы; ғылыми валидтелген немесе ресми аттестациялық тест емес.')
elif p==pages[3]:
 st.header('12 айлық менторинг жоспары')
 for i,(m,t) in enumerate(zip(months,tasks)):
  st.checkbox(f'{m} — {t}',key=f'm{i}')
 n=sum(bool(st.session_state.get(f'm{i}')) for i in range(12)); st.progress(n/12); st.write(f'Орындалды: {n}/12')
 st.download_button('Жоспарды жүктеу','\n'.join(f'{m}: {t}' for m,t in zip(months,tasks)),file_name='mentoring.txt')
elif p==pages[4]:
 st.header('Коучинг: GROW моделі')
 answers={q:st.text_area(q,key=q) for q in ['Goal — Қандай мақсатқа жеткім келеді?','Reality — Қазіргі жағдай қандай?','Options — Қандай шешімдер бар?','Will — Қандай әрекетті қашан орындаймын?']}
 st.download_button('Рефлексияны сақтау',json.dumps(answers,ensure_ascii=False,indent=2),'coaching.json')
elif p==pages[5]:
 st.header('Педагогикалық кейстер')
 cases=[('Жас педагог жоспарлауда қиналады.','Менторинг','Тәлімгермен жоспар құру және кері байланыс.'),('Балалардың белсенділігі төмен.','Коучинг','Себептерді талдап, жаңа ойын тәсілін сынау.'),('Педагогтер ортақ әдістемелік мәселені шеше алмай жүр.','Әдістемелік бірлестік','Бірлескен талқылау және ортақ шешім.'),('Педагог жаңа цифрлық құралды меңгергісі келеді.','Шеберлік сыныбы','Құралды көрсету және қауіпсіз практика.'),('Педагог өз жұмысының нәтижесін түсінгісі келеді.','Рефлексия','Бақылау деректерін талдау және өзгеріс жоспарлау.')]
 for i,(q,a,d) in enumerate(cases):
  st.subheader(f'{i+1}. {q}'); v=st.radio('Қолдау формасын таңдаңыз',['Таңдаңыз','Менторинг','Коучинг','Әдістемелік бірлестік','Шеберлік сыныбы','Рефлексия'],key=f'c{i}')
  if v!='Таңдаңыз':
   if v==a: st.success('Ұсынылған жауап: '+a+'. '+d)
   else: st.info('Бұл жағдайда ұсынылатын форма: '+a+'. '+d+' Басқа формалар да қосымша қолданылуы мүмкін.')
elif p==pages[6]:
 st.header('Жеке кәсіби даму картасы')
 data={'Педагог':st.text_input('Аты-жөні'),'Мақсат':st.text_area('SMART мақсат'),'Форма':st.selectbox('Қолдау формасы',[x[0] for x in forms]),'Әрекет':st.text_area('Практикалық әрекеттер'),'Мерзім':str(st.date_input('Аяқтау мерзімі')),'Индикатор':st.text_area('Өлшенетін нәтиже'),'Рефлексия':st.text_area('Күтілетін өзгеріс')}
 st.download_button('Жеке жоспарды жүктеу','\n'.join(f'{k}: {v}' for k,v in data.items()),'development_plan.txt')
else:
 st.header('Әдістемелік кітапхана')
 for t,u in [('Білім туралы заң','https://adilet.zan.kz/kaz/docs/Z070000319_'),('Педагог мәртебесі туралы заң','https://adilet.zan.kz/kaz/docs/Z1900000293'),('МЖМБС №348','https://adilet.zan.kz/kaz/docs/V2200029031'),('Дамыту моделі №137','https://adilet.zan.kz/kaz/docs/P2100000137'),('Тұжырымдама №249','https://adilet.zan.kz/kaz/docs/P2300000249')]: st.markdown(f'[{t}]({u})')
 for t in ['Schön (1983). The Reflective Practitioner.','Kolb (1984). Experiential Learning.','Wenger (1998). Communities of Practice.','Darling-Hammond et al. (2017). Effective Teacher Professional Development.','OECD (2019). Providing Quality Early Childhood Education and Care.']: st.write(t)
 st.caption('Нормативтік құжаттардың қолданыстағы редакциясын ресми сайттан тексеріңіз.')
st.sidebar.caption('Деректер осы сессияда ғана сақталады. Қажетті нәтижелерді файлға жүктеп алыңыз.')
