# -*- coding: utf-8 -*-
from build_lib import *

# ======================================================================
# IM
# ======================================================================
def build_im():
    prs=new_prs()
    plan=[]
    def C(kicker,title,fn): plan.append(('content',kicker,title,fn))
    def D(no,kr,en): plan.append(('div',no,kr,en))

    # ---- Exec Summary ----
    D("Ⅰ","Executive Summary","투자 요약")
    def f_exec1(s):
        y=kpi_row(s,40,[("25","년+","시뮬레이션 원천기술 트랙레코드"),
                        ("Top 3","","도로주행 시뮬레이터(아시아 유일)"),
                        ("23.9","%","자율주행 시뮬레이션 시장 CAGR"),
                        ("80","개국+","국방·XR 공급 레퍼런스")])
        y=cards_grid(s,y,[
            ("① 검증된 원천기술·진입장벽",["국내 최초 자동차 시뮬레이터 개발·OEM 공급","HW(모션)–SW(엔진)–콘텐츠 수직통합","기어VR 모션플랫폼 1,000대 양산 납품"]),
            ("② 구조적 성장 시장 포지셔닝",["자율주행 검증·국방 가상훈련 동시 확대","Physical AI·디지털트윈으로 신사업 확장","국산화·기술특례 → 정책·수입대체 수혜"]),
            ("③ 실적 Turnaround 모멘텀",["'24년 일시 매출 감소 → '25년 +68% 회복 전망","1Q'25 별도 매출 전년동기 +27.6%","수주 기반 가시성 + 영업레버리지 기대"]),
        ],cols=3,ch=33,tint=SOFT2)
        callout(s,y+1,"요약 —","모션·실시간 시뮬레이션 원천기술을 보유한 국내 유일 수직통합 XR 기업으로, 자율주행·국방 검증시장의 구조적 성장과 Physical AI 전환의 교차점에 위치함.")
    C("Executive Summary","핵심 투자 하이라이트",f_exec1)

    def f_exec2(s):
        table(s,40,["구분","내용"],[
            ["회사명","이노시뮬레이션 (INNOSIMULATION)"],
            ["설립 / 상장","2000년 5월 / 2023년 7월 코스닥(기술특례)"],
            ["종목 / 공모가","KOSDAQ 274400 / 15,000원"],
            ["사업영역","XR 시뮬레이터·국방 가상훈련·Physical AI·메타버스"],
        ],[40,225],fs=9.6,rh=8)
        y=120
        cards_grid(s,82,[
            ("자동차·자율주행",["OEM 개발·검증용 시뮬레이터"]),
            ("국방",["80여개국 무기체계 가상훈련"]),
            ("철도·중장비·항공·해양",["멀티 인더스트리 레퍼런스"]),
            ("Physical AI·메타버스",["디지털트윈·실감 트레이닝"]),
        ],cols=4,ch=26,tint=WHITE)
        callout(s,116,"한눈에 —","국내 최초 자동차 시뮬레이터 개발사를 기점으로 XR 기반 모빌리티 시뮬레이터 시장의 선도기업으로 자리매김함.",color=GOOD,h=14)
    C("Company Snapshot","회사 한눈에 보기",f_exec2)

    # ---- 회사 개요 ----
    D("Ⅱ","Company Overview","회사 개요")
    def f_co1(s):
        bullets(s,ML,42,CW*0.52,[
            ("2000  ","회사 설립 — 시뮬레이션 기술 사업 개시"),
            ("2000s  ","국내 최초 자동차 시뮬레이터 개발·OEM 공급"),
            ("~2010s  ","도로주행 시뮬레이터(DIL)·다자유도 모션 고도화"),
            ("2010s  ","국방 가상훈련 시뮬레이터 다국 확대"),
            ("2015~16  ","삼성 기어VR 체감형 모션플랫폼 1,000대 납품"),
            ("2020~22  ","메타버스·실감콘텐츠 확장, 매출 성장"),
            ("2023.7  ","코스닥 기술특례 상장"),
            ("2024~  ","Physical AI·VILS 실차검증 신기술 전개"),
        ],size=10.5)
        x2=ML+CW*0.55
        rect(s,x2,42,CW*0.45,55, fill=SOFT, line=LINE, rounded=True)
        txt(s,x2+4,44,CW*0.45-8,8, P(P(R("지배구조",f=KFONT,s=11,b=True,c=NAVY))))
        bullets(s,x2+4,52,CW*0.45-8,[
            ("최대주주  ","조준희 대표 외 특수관계인 27.46%"),
            "기술특례 상장 기업 (성장성 기반)",
            "본사 서울 · 자체 R&D·생산 역량 보유",
        ],size=10)
        callout(s,102,"포지셔닝 —","25년간 모션·실시간 시뮬레이션 기술을 일관 축적한 국내 희소 기업. HW·SW·콘텐츠 자체 보유로 턴키(Turn-key) 공급이 가능함.",color=GOOD,h=15)
    C("Company Overview","회사 개요 및 연혁",f_co1)

    # ---- 핵심 기술 (가중) ----
    D("Ⅲ","Core Technology","핵심 기술 / 제품")
    def f_tech_over(s):
        y=cards_grid(s,40,[
            ("🛞 다자유도 모션플랫폼",["6-DOF 다자유도 모션 제어","모션큐잉 알고리즘이 핵심","양산 납품 검증된 신뢰성"]),
            ("🚗 도로주행 시뮬레이터(DIL)",["Driver-in-the-Loop 고정밀 주행","세계 Top3 규모·성능, 아시아 유일","OEM 개발·검증 활용"]),
            ("🤖 Physical AI 시뮬레이션",["디지털트윈 기반 자율주행 학습","Synthetic Data 대량 생성","AI 훈련·안전성 검증"]),
            ("🔗 VILS 실차 검증",["Vehicle-in-the-Loop","실차+가상환경 연동","ADAS·자율주행 무위험 검증"]),
            ("🛡️ 국방 가상훈련 시스템",["무기체계 운용·정비·전술 훈련","80여개국 공급 레퍼런스","디지털트윈 시각화"]),
            ("🎮 실시간 엔진·실감콘텐츠",["실시간 3D·물리엔진","메타버스·스마트 트레이닝","HW–SW–콘텐츠 통합"]),
        ],cols=3,ch=34)
        callout(s,y+1,"기술적 해자 —","모션 제어(HW)·실시간 엔진(SW)·산업별 검증 콘텐츠를 한 회사가 모두 보유 → 외산 대비 국산화·맞춤화·유지보수 우위. 장기 레퍼런스가 진입장벽으로 작용함.")
    C("Core Technology","핵심 기술 개요",f_tech_over)

    def f_tech_dil(s):
        rect(s,ML,42,CW*0.55,48, fill=SOFT2, line=LINE, rounded=True)
        txt(s,ML+4,44,CW*0.55-8,8, P(P(R("도로주행 시뮬레이터 (DIL) · 모션플랫폼",f=KFONT,s=11.5,b=True,c=NAVY))))
        bullets(s,ML+4,53,CW*0.55-8,[
            "운전자가 직접 참여(Driver-in-the-Loop)하는 고정밀 주행 시뮬레이터임",
            "6-DOF 등 다자유도 모션으로 실제 가·감속·요잉을 재현함",
            "세계 Top3 규모·성능 보유, 아시아에서는 유일함",
            "완성차 OEM·부품사·연구기관 개발·검증 단계에 투입됨",
        ],size=10)
        x2=ML+CW*0.58
        bullets(s,x2,44,CW*0.42,[
            ("활용  ","승차감·ADAS·HMI·자율주행 시나리오 검증"),
            ("강점  ","실차 시험 대비 비용·안전·반복성 우위"),
            ("레퍼런스  ","현대차 등 국내 OEM 공급 이력"),
        ],size=10.5)
        callout(s,96,"핵심 차별점 —","HW(모션)부터 SW(실시간 엔진)·콘텐츠까지 단일 공급하는 수직통합 역량은 외산 전문업체 대비 맞춤·유지보수에서 명확한 우위를 제공함.")
    C("Core Technology","주력기술 ① 도로주행 시뮬레이터·모션플랫폼",f_tech_dil)

    def f_tech_ai(s):
        y=cards_grid(s,42,[
            ("Physical AI · 디지털트윈",["가상환경에서 자율주행·로보틱스 학습/검증","희귀·위험 시나리오를 가상으로 대량 생성","실도로 주행거리를 시뮬레이션으로 대체"]),
            ("VILS 실차 연동 검증",["실제 차량과 가상 교통환경을 실시간 결합","위험 없이 ADAS·자율주행 기능 통합 테스트","개발 후반 검증 비용·기간 단축"]),
        ],cols=2,ch=40,tint=WHITE)
        y=cards_grid(s,y+1,[
            ("국방 가상훈련",["전차·항공·함정 운용/정비/전술 훈련","실사격·실기동 대체 → 비용·안전·반복성","80여개국 공급으로 공공 안정 수요 확보"]),
            ("실감콘텐츠·메타버스",["산업 안전·작업 숙련 VR 트레이닝","전시·체험형 실감콘텐츠","모션플랫폼 연계 체감형 솔루션"]),
        ],cols=2,ch=40,tint=SOFT)
    C("Core Technology","주력기술 ② Physical AI · 국방 · 실감콘텐츠",f_tech_ai)

    # ---- 시장 분석 (가중) ----
    D("Ⅳ","Market Analysis","시장 분석")
    def f_mkt(s):
        y=table(s,40,["세부 시장","2024","전망","CAGR"],[
            ["자율주행 시뮬레이션 솔루션","$0.51B","$3.53B('33)","+23.9%"],
            ["가상현실(VR) 전체","$31.4B","$186.8B('31)","+28.7%"],
            ["드라이빙 시뮬레이터(HW+SW)","—","중장기 확대","+15%"],
            ["자동차 시뮬레이션 SW","—","SW 비중↑","+27.7%"],
        ],[95,40,70,60],fs=9.6,rh=8)
        cards_grid(s,y+2,[
            ("자율주행 고도화",["L2+→L4 전환, 실주행 수십억km를 가상 대체","글로벌 OEM 70%+ 시뮬레이션 도입"]),
            ("안전·인증 규제",["ADAS·기능안전(ISO 26262) 검증 의무 강화","검증(Validation) 수요의 구조적 확대"]),
            ("국방·Physical AI",["국방 현대화·무인화 예산 배분 확대","로보틱스 학습용 가상데이터 수요 급증"]),
        ],cols=3,ch=30)
        callout(s,118,"시사점 —","회사가 속한 자율주행 시뮬레이션·VR 세부 시장은 모두 두 자릿수 후반 CAGR로 성장하는 고성장 영역으로, 시장 성장률이 회사의 구조적 외형 확대를 뒷받침함.",h=14)
    C("Market Analysis","시장 규모 및 성장 동인",f_mkt)

    def f_mkt2(s):
        labels=[("TAM — 글로벌 시뮬레이션·XR",1.0,"VR·시뮬레이션 전체(수백억 달러)"),
                ("SAM — 모빌리티·국방 시뮬레이터",0.62,"자동차/국방/철도 검증·훈련 시스템"),
                ("SOM — 국내+아시아 수직통합 수요",0.30,"아시아 유일 Top3 DIL 기반 획득가능시장")]
        yy=44
        for name,ratio,desc in labels:
            txt(s,ML,yy,CW,7, P(P(R(name,f=KFONT,s=11,b=True,c=NAVY))))
            rect(s,ML,yy+7,CW,6, fill=SOFT, rounded=True)
            rect(s,ML,yy+7,CW*ratio,6, fill=INO, rounded=True)
            txt(s,ML,yy+13.5,CW,6, P(P(R(desc,f=KFONT,s=9,c=MUTED))))
            yy+=27
        callout(s,yy-2,"전략 함의 —","고성장 TAM 안에서 수직통합·국산화 강점이 통하는 SAM/SOM에 집중. 자율주행 검증·국방·Physical AI를 우선 공략 영역으로 설정함.",color=GOOD)
    C("Market Analysis","TAM / SAM / SOM 및 공략 우선순위",f_mkt2)

    # ---- 산업/경쟁 (가중) ----
    D("Ⅴ","Industry & Competition","산업 / 경쟁 분석")
    def f_ind(s):
        txt(s,ML,40,CW,7,P(P(R("산업 밸류체인 내 위치",f=KFONT,s=11.5,b=True,c=NAVY))))
        seg=[("모션 HW","액추에이터·플랫폼",WHITE),("실시간 엔진 SW","물리·시각화",WHITE),
             ("시스템 통합 (이노시뮬레이션)","HW+SW+콘텐츠 턴키",SOFT2),("최종 수요","OEM·국방·연구",WHITE)]
        n=len(seg); w=(CW-3*7)/n
        for i,(t,d,bg) in enumerate(seg):
            x=ML+i*(w+7)
            rect(s,x,48,w,18, fill=bg, line=LINE if bg==WHITE else INO, rounded=True)
            txt(s,x+2,50,w-4,7,P(P(R(t,f=KFONT,s=9.8,b=True,c=NAVY))),align=PP_ALIGN.CENTER)
            txt(s,x+2,57,w-4,7,P(P(R(d,f=KFONT,s=8.5,c=MUTED))),align=PP_ALIGN.CENTER)
            if i<n-1: txt(s,x+w,50,7,14,P(P(R("▶",f=KFONT,s=11,c=MUTED))),align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
        cards_grid(s,72,[
            ("🌐 거시 트렌드",["자율주행 L2+→L4 가속","SDV(소프트웨어 정의 차량) 확산","국방 디지털·무인화 예산 확대"]),
            ("🧱 진입장벽",["모션제어·실시간 엔진 난이도","OEM·국방 레퍼런스/인증 요구","장기 납품·유지보수 신뢰"]),
            ("⚠️ 산업 리스크",["수주산업 분기 변동성","대형 외산 플랫폼 경쟁","공공 예산 사이클 의존"]),
        ],cols=3,ch=30)
        callout(s,108,"국산화·정책 모멘텀 —","핵심 검증 인프라의 해외 의존도를 낮추려는 국산화 기조와 기술특례 기업 지원 정책이 수입대체·공공 수요 측면에서 우호적으로 작용함.",color=GOOD,h=14)
    C("Industry Analysis","산업 구조 · 밸류체인 · 트렌드",f_ind)

    def f_comp(s):
        y=table(s,40,["구분","대표 기업","강점","한계"],[
            ["주행 시뮬레이터(HW+SW)","VI-grade·IPG·dSPACE·AVSimulation","브랜드·OEM 점유","고가·외산 의존"],
            ["AV 시나리오 SW","Cognata·NVIDIA·Siemens·ESI","AI·클라우드 확장","HW·모션 비보유"],
            ["국방 시뮬레이션","글로벌 방산 SI·국내 방산","공공 네트워크","모빌리티 약함"],
            ["이노시뮬레이션","HW+SW+콘텐츠 수직통합","턴키·국산화·멀티산업","규모·SW비중 확대 과제"],
        ],[42,86,70,67],fs=9.0,rh=9)
        cards_grid(s,y+2,[
            ("경쟁 우위 (Differentiation)",["HW~콘텐츠 단일 공급(수직통합)","아시아 유일 Top3 DIL 보유","자동차+국방 동시 레퍼런스(80개국)","국산화 → 수입대체·정책 수혜"]),
            ("경쟁 과제 (To-do)",["글로벌 대형사 대비 외형·자본력 열위","SW·플랫폼(고마진) 비중 상향","해외 OEM·방산 채널 확대","Physical AI 선제 레퍼런스 확보"]),
        ],cols=2,ch=34,tint=SOFT)
    C("Competitive Landscape","경쟁업체 분석 및 차별화",f_comp)

    # ---- 사업모델/성장전략 ----
    D("Ⅵ","Business Model & Strategy","사업모델 / 성장전략")
    def f_bm(s):
        y=cards_grid(s,42,[
            ("① 시스템 통합(SI)",["시뮬레이터 턴키 구축(HW+SW+콘텐츠)","대형 프로젝트 단위 매출"]),
            ("② 유지보수·업그레이드",["설치 기반 반복(Recurring) 매출","국방 다년 계약으로 가시성 보강"]),
            ("③ 플랫폼·SW 라이선스",["Physical AI·디지털트윈 확대","고마진 SW 비중 상향 추진"]),
        ],cols=3,ch=32,tint=SOFT2)
        cards_grid(s,y+1,[
            ("성장축 A — 자율주행 검증",["DIL·VILS·Physical AI로 OEM 검증시장 침투"]),
            ("성장축 B — 국방·공공 확대",["80개국 레퍼런스 기반 안정 수주 확대"]),
            ("성장축 C — SW·플랫폼화",["프로젝트형 → 라이선스형 수익 전환"]),
        ],cols=3,ch=26,tint=WHITE)
        callout(s,112,"전략 방향 —","수주산업 변동성은 국방 다년계약·수주잔고로 완충하고, Physical AI·SW 비중 확대로 수익성과 매출 가시성을 동시에 끌어올림.",color=GOOD,h=14)
    C("Business Model","사업모델 및 성장전략",f_bm)

    # ---- 재무 ----
    D("Ⅶ","Financials","재무")
    def f_fin(s):
        table(s,40,["구분(별도, 억원)","2022","2023","2024","2025E"],[
            ["매출액","164","194","93","157"],
            ["YoY","—","+18%","!-52%","+68%"],
            ["영업손익","—","!-1","!-46","!-36"],
            ["당기순손익","—","!-2","!-57","—"],
        ],[70,40,40,40,45],fs=9.4,rh=7.6)
        # 막대
        bx=ML; by=92; bw=CW*0.5
        vals=[("'22",164,INO),("'23",194,INO),("'24",93,BAD),("'25E",157,GOOD)]
        maxv=200; bh=40
        cw=bw/len(vals)
        for i,(lb,v,col) in enumerate(vals):
            hh=bh*v/maxv; x=bx+i*cw+6
            rect(s,x,by+bh-hh,cw-12,hh, fill=col, rounded=True)
            txt(s,x-3,by+bh+1,cw,6,P(P(R(f"{lb}",f=EFONT,s=9,c=MUTED),R(f"  {v}",f=EFONT,s=9,b=True,c=NAVY))),align=PP_ALIGN.CENTER)
        x2=ML+CW*0.56
        bullets(s,x2,90,CW*0.44,[
            "'24년 적자는 XR·모빌리티 부문의 일시적 매출 인식 감소(프로젝트 타이밍)가 주원인임",
            "고정비 레버리지로 손실이 확대됨 → 매출 정상화 시 손익 개선 폭이 큰 구조임",
            "1Q'25 별도 매출 전년동기 +27.6%로 회복 시그널 확인됨",
            "부채총계 256억원('24) — 재무구조 관리 필요함",
        ],size=10)
        callout(s,142,"재무 관전 포인트 —","수주잔고·신규수주 인식 시점, SW·플랫폼 비중에 따른 마진 개선, 적자 구간 자금 소요 관리가 핵심 변수임.",h=14)
    C("Financials","요약 재무 및 관전 포인트",f_fin)

    # ---- 투자포인트·거래개요 ----
    D("Ⅷ","Investment Points & Transaction","투자포인트 · 거래개요")
    def f_inv(s):
        rect(s,ML,40,CW*0.5-2,95, fill=RGBColor(0xF0,0xFA,0xF4), line=GOOD, rounded=True)
        txt(s,ML+4,42,CW*0.5-10,8,P(P(R("✅ 투자 포인트",f=KFONT,s=11.5,b=True,c=GOOD))))
        bullets(s,ML+4,51,CW*0.5-10,[
            "희소 원천기술 — 모션·실시간 시뮬레이션 수직통합 국내 유일급",
            "고성장 시장 — 자율주행 시뮬레이션 ~24%, VR ~29% CAGR",
            "국산화·정책 수혜 — 수입대체·기술특례 지원",
            "멀티 인더스트리 — 자동차+국방 80개국 레퍼런스",
            "Turnaround — '25년 매출 +68% 회복 전망",
            "신성장 — Physical AI/디지털트윈으로 SW 비중 확대",
        ],size=9.8)
        x2=ML+CW*0.5+2
        rect(s,x2,40,CW*0.5-2,95, fill=RGBColor(0xFE,0xF4,0xF4), line=BAD, rounded=True)
        txt(s,x2+4,42,CW*0.5-10,8,P(P(R("⚠️ 리스크 & 완화",f=KFONT,s=11.5,b=True,c=BAD))))
        bullets(s,x2+4,51,CW*0.5-10,[
            "실적 변동성 — 국방 다년계약·수주잔고로 완화",
            "적자 지속 — 매출 정상화·고정비 효율화로 개선",
            "경쟁 강도 — 수직통합·국산화·유지보수로 차별화",
            "자금 소요 — 재무구조 관리·전략적 투자유치 대응",
            "기술 변화 — Physical AI 선제 투자로 대비",
        ],size=9.8)
        callout(s,138,"밸류에이션 관점 —","적자 구간으로 이익 기반 멀티플은 제한적. 기술가치·시장 성장성·수주 가시성 기반 EV/Sales 및 글로벌 시뮬레이션 SW peer 비교 접근이 적정함.",h=14)
    C("Investment Points","투자 포인트 및 리스크",f_inv)

    def f_deal(s):
        y=table(s,40,["거래 개요","내용"],[
            ["거래 유형","투자유치 / 전략적 제휴 검토"],
            ["주관사(FA)","교보증권"],
            ["대상","이노시뮬레이션 (KOSDAQ 274400)"],
            ["자금 용도","신성장(Physical AI) 투자·운전자본"],
        ],[55,210],fs=9.6,rh=8)
        bullets(s,ML,y+4,CW,[
            ("1단계  ","비밀유지계약(NDA) 체결"),
            ("2단계  ","상세 IM·데이터룸 제공"),
            ("3단계  ","경영진 미팅(Mgmt Presentation)"),
            ("4단계  ","실사(DD)·구속력 제안"),
            ("5단계  ","협상·계약·종결(Closing)"),
        ],size=10)
        callout(s,y+45,"문의처 —","본 거래 및 자료 관련 문의는 주관사 교보증권 담당 부서로 연락 바람. 회사 임직원에 대한 직접 접촉은 삼가 주시기 바람.",color=GOOD,h=15)
    C("Transaction","거래 개요 및 진행 절차",f_deal)

    # ===== 렌더 =====
    total=sum(1 for it in plan if it[0]=='content')+1  # +면책
    cover(prs,"INFORMATION MEMORANDUM",
          ["XR · Physical AI 시뮬레이션","토탈 솔루션 기업"],
          "핵심기술 · 경쟁환경 · 시장/산업 분석 중심 투자설명자료 (IM)",
          ["KOSDAQ 274400","설립 2000년","자동차·국방·모빌리티","아시아 유일 Top3 DIL"])
    # 면책
    pg=1
    s=blank(prs); chrome(s,pg,total); sec_head(s,"Important Notice","면책 조항 (Disclaimer)")
    cards_grid(s,40,[
        ("자료의 성격",["검토 목적으로 교보증권이 작성한 자료임","증권의 매수·매도·청약 권유가 아님","NDA에 따라 수령인에게만 제공됨"]),
        ("정보 출처·한계",["공개 IR·사업보고서·언론·시장조사 기반","일부 수치는 추정치 포함, 정확성 미보증","독립적 실사(DD) 필요함"]),
        ("미래예측 진술",["시장규모·실적 전망은 가정에 기초함","다수 위험·불확실성 내포","실제 결과는 상이할 수 있음"]),
        ("주관사",["본 거래 재무자문(FA)은 교보증권임","문의는 교보증권 담당 부서로 한정","회사 직접 접촉 자제 바람"]),
    ],cols=2,ch=34,tint=SOFT)
    pg+=1
    for it in plan:
        if it[0]=='div':
            divider(prs,it[1],it[2],it[3])
        else:
            _,kicker,title,fn=it
            s=blank(prs); chrome(s,pg,total); sec_head(s,kicker,title); fn(s); pg+=1
    prs.save("inno_IM.pptx")
    return len(prs.slides._sldIdLst)

# ======================================================================
# TEASER (~9장, 동일 크롬)
# ======================================================================
def build_teaser():
    prs=new_prs(); total=8
    cover(prs,"INVESTMENT TEASER",
          ["XR·Physical AI 시뮬레이션","선도기업, 이노시뮬레이션"],
          "핵심기술 · 경쟁 · 시장/산업 요약 (Teaser)",
          ["KOSDAQ 274400","아시아 유일 Top3 DIL","80개국 국방 레퍼런스"])
    def head(s,k,t): chrome2(s); sec_head(s,k,t)
    def chrome2(s):
        rect(s,ML,9.0,5.2,5.2,fill=INO,rounded=True)
        txt(s,ML+6,7,90,9,P(P(R("이노시뮬레이션 ",f=KFONT,s=12,b=True,c=INO),R("INNOSIMULATION",f=EFONT,s=7.5,b=True,c=MUTED))),anchor=MSO_ANCHOR.MIDDLE)
        txt(s,PW-MR-70,7,64,9,P(P(R("교보증권  ",f=KFONT,s=11.5,b=True,c=KYOBO),R("KYOBO SECURITIES",f=EFONT,s=7.5,b=True,c=MUTED))),align=PP_ALIGN.RIGHT,anchor=MSO_ANCHOR.MIDDLE)
        rect(s,PW-MR-5.2,9.0,5.2,5.2,fill=KYOBO,rounded=True)
        rect(s,ML,15.2,CW,0.5,fill=NAVY)
        rect(s,ML,PH-9.5,CW,0.3,fill=LINE)
        txt(s,ML,PH-9,200,6,P(P(R("CONFIDENTIAL — 공개자료 기반 추정 포함, 확정치 아님",f=KFONT,s=8,b=True,c=NAVY))),anchor=MSO_ANCHOR.MIDDLE)

    # P1 1pager
    s=blank(prs); head(s,"Investment Teaser · 비밀유지","XR·Physical AI 시뮬레이션 선도기업")
    kpi_row(s,40,[("2000","년","설립(25년+ 트랙)"),("Top 3","","DIL(아시아 유일)"),("80","개국+","국방 레퍼런스"),("'23.7","","코스닥 상장")])
    cards_grid(s,68,[
        ("회사 개요",["설립 2000 · '23 코스닥(공모 15,000원)","최대주주 외 27.46%","현대차에 국내최초 자동차 시뮬레이터 공급"]),
        ("핵심 기술",["6-DOF 모션플랫폼·DIL 도로주행","VILS 실차검증·Physical AI","국방 가상훈련·실시간 엔진"]),
        ("적용 산업",["자동차·자율주행·국방","철도·중장비·항공·해양","실감콘텐츠·메타버스"]),
    ],cols=3,ch=34)
    callout(s,108,"Thesis —","모션·실시간 시뮬레이션 원천기술과 자율주행·국방 검증시장의 구조적 성장(자율주행 시뮬레이션 CAGR ≈24%) 교차점에 위치. 국산화·기술특례 정책 수혜 보유함.")

    # P2 시장·경쟁·재무
    s=blank(prs); head(s,"시장 · 경쟁 · 재무 스냅샷","시장 성장성과 차별화 포지셔닝")
    table(s,40,["시장","'24","전망","CAGR"],[
        ["자율주행 시뮬레이션 SW","$0.51B","$3.53B('33)","+23.9%"],
        ["가상현실(VR)","$31.4B","$186.8B('31)","+28.7%"],
        ["드라이빙 시뮬레이터","—","HW+SW","+15%"],
    ],[78,32,52,40],x=ML,fs=9.2,rh=7.6)
    table(s,40,["재무(별도,억원)","'22","'23","'24","'25E"],[
        ["매출액","164","194","93","157"],
        ["영업손익","—","!-1","!-46","!-36"],
    ],[40,22,22,22,26],x=ML+CW*0.62,fs=9.2,rh=7.6)
    cards_grid(s,78,[
        ("경쟁 포지셔닝",["글로벌: VI-grade·IPG·dSPACE·Cognata·NVIDIA","국내 차별화: HW–SW–콘텐츠 수직통합","아시아 유일 Top3 DIL → 진입장벽·국산화"]),
        ("Turnaround",["'24 일시 매출감소 → '25 +68% 회복 전망","1Q'25 별도 매출 전년比 +27.6%","SW·플랫폼 비중 확대로 수익성 개선"]),
    ],cols=2,ch=34,tint=SOFT)
    callout(s,118,"거래 개요 —","투자유치/전략적 제휴 검토 · 주관 교보증권(FA) · 다음 단계: NDA → 상세 IM → 경영진 미팅.",color=GOOD,h=14)

    prs.save("inno_Teaser.pptx")
    return len(prs.slides._sldIdLst)

if __name__=="__main__":
    n1=build_im(); n2=build_teaser()
    print(f"IM slides={n1}  Teaser slides={n2}")
