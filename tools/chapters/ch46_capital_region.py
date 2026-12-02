# -*- coding: utf-8 -*-
"""Chapter 46 — The capital region.

Transcribed from the photos of pp. 238-241. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, LABELS, TABLE,
               CELL, GLOSSARY)

CHAPTER = dict(
    number=46, slug="46-capital-region",
    unit="지리", title="수도권", titleEn="The capital region",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 한국의 {수도권}에 있는 여러 장소를 보여주는 사진입니다.",
                  "Below are photographs showing several places in Korea’s "
                  "capital region."),
        FIGURE("남산", image="namsan.jpg",
               alt="N Seoul Tower and a broadcasting mast on top of 남산"),
        FIGURE("청계천", image="cheonggyecheon.jpg",
               alt="The 청계천 stream running between stone embankments in "
                   "central Seoul"),
        FIGURE("동대문", image="dongdaemun.jpg",
               alt="The curved roof of Dongdaemun Design Plaza"),
        FIGURE("민속촌", image="folk-village.jpg",
               alt="Tile-roofed and thatched houses of the folk village "
                   "below a wooded hill"),
        FIGURE("에버랜드", image="everland.jpg",
               alt="Visitors on the main street of the Everland theme park"),
        FIGURE("인천국제공항", image="incheon-airport.jpg",
               alt="Incheon International Airport seen from the air"),
        HEADING(4, "01 다음 사진 중에서 여러분이 알고 있는 곳은 어디입니까?",
                translation="Which of the places in these photographs do "
                            "you know?"),
        HEADING(4, "02 수도권에 많은 사람들이 모여 사는 이유는 무엇일까요?",
                translation="Why might so many people have gathered to live "
                            "in the capital region?"),

        SECTION("goals", "학습목표"),
        BULLET("수도권의 위치, 인구, 산업에 대해 설명할 수 있다.", ordered=True,
               translation="Explain the location, population and industry "
                           "of the capital region."),
        BULLET("수도권의 관광 명소와 축제에 관심을 가지고 참여할 수 있다.", ordered=True,
               translation="Take an interest in, and take part in, the "
                           "tourist sights and festivals of the capital "
                           "region."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [["기본", "사회", "6. 도시와 농촌", "도시의 특징과 변화"]]),

        SECTION("part", "01 수도권의 모습은 어떠할까?"),
        HEADING(2, "한국의 수도, 서울특별시", translation=
                "Korea’s capital, 서울특별시" "\n\n"
                "Seoul, the capital of Korea, is the centre of its politics, "
                "economy, culture and history. Major state institutions such "
                "as the National Assembly and the Supreme Court, the head "
                "offices of large companies and financial institutions, all "
                "kinds of cultural facilities, leisure facilities, "
                "universities, large-scale commercial facilities and so on "
                "are located there. Public transport facilities such as the "
                "underground and buses are also well provided. Seoul is no "
                "more than 0.6% of the whole area of the national territory, "
                "but its population, as of 2023, is about 9.4 million, which "
                "corresponds to about one fifth of Korea’s whole population."),
        GLOSSARY(("수도", "한 나라의 중앙 정부가 있는 도시", "수도",
                  dict(en="the city where a country’s central government is"))),
        PARAGRAPH("한국의 {수도}인 서울은 정치·경제·문화·역사의 {중심지}이다. {국회}, {대법원} 등과 "
                  "같은 주요 {국가 기관}, {대기업}과 {금융기관}의 {본사}, {각종} 문화 {시설}, {여가} "
                  "시설, 대학교, {대규모} {상업} 시설 등이 {자리잡고|자리잡다} 있다. 그리고 지하철, 버스 "
                  "등과 같은 {대중교통} 시설이 잘 {갖추어져|갖추어지다} 있다. 서울은 전체 {국토} "
                  "{면적}의 0.6%밖에 안 되지만 서울의 {인구}는 2023년 {기준}으로 약 940만 명 정도로 "
                  "한국 전체 인구의 약 1/5에 {해당한다|해당하다}."),
        FIGURE("수도권의 위치", image="location.jpg",
               alt="Outline map of South Korea with the capital region, in "
                   "the north-west, coloured blue"),

        HEADING(2, "경기도", translation=
                "경기도" "\n\n"
                "경기도 has the largest population of Korea’s nine provinces; "
                "as of 2023 about 14 million people live there. To take in "
                "Seoul’s overflowing population, new towns keep springing up "
                "in 경기도, and under that influence housing, education, "
                "culture and so on have developed. Because the underground "
                "and buses connect it well with Seoul, a great many office "
                "workers and students travel between Seoul and 경기도 every "
                "day. From early on, many kinds of industry — farming, "
                "manufacturing, livestock farming, fishing and others — "
                "developed evenly in 경기도."),
        GLOSSARY(("신도시", "대도시 근처에 계획적으로 새로 만든 도시", "신도시",
                  dict(en="a city newly made, to a plan, near a large city"))),
        PARAGRAPH("경기도는 한국의 9개 {도} 중에서 가장 많은 인구를 가진 곳으로 2023년 기준 약 "
                  "1,400만 명이 산다. 서울의 {넘쳐나는|넘쳐나다} 인구를 {수용하기|수용하다} 위해 "
                  "경기도에는 {신도시}가 계속 생겨나고 있고 그 영향으로 {주거} 시설, 교육, 문화 등이 "
                  "발달했다. 지하철과 버스가 서울과 잘 연결되어 있어서 매일 서울과 경기도를 "
                  "{오가는|오가다} 직장인과 학생이 매우 많다. 경기도는 일찍부터 농업, {공업}, {축산업}, "
                  "{어업} 등 여러 종류의 산업이 {골고루} 발달하였다."),

        HEADING(2, "인천광역시", translation=
                "인천광역시" "\n\n"
                "인천 is Korea’s second port city, and as of 2023 its "
                "population is about 3 million. Starting from a small port "
                "that was called 제물포, 인천 has from early on played a large "
                "part in exchange and trade as an important port city of "
                "Korea. In addition, 인천 International Airport, Korea’s "
                "largest airport, has established itself as a leading "
                "international airport of East Asia, and in 2014 the city "
                "hosted the 인천 Asian Games, so that the name 인천 came to be "
                "widely known."),
        PARAGRAPH("인천은 한국 제2의 {항구} 도시로 2023년 기준으로 인구는 약 300만 명이다. "
                  "{제물포}라고 {불렸던|불리다} 작은 항구에서 시작한 인천은 일찍부터 한국의 중요한 항구 "
                  "도시로서 교류와 {무역}에서 큰 역할을 {담당해|담당하다} 왔다. 또한, 한국 {최대}의 "
                  "{공항}인 인천국제공항이 {동아시아}의 대표적인 국제공항으로 자리잡았고, 2014년에는 "
                  "인천아시안게임을 {개최하여|개최하다} 인천이라는 이름이 널리 알려지게 되었다."),
        FIGURE("인천국제공항(사진 출처: 〈연합뉴스〉)", image="airport.jpg",
               alt="Aerial view of a terminal of Incheon International "
                   "Airport with gardens laid out in front of it"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "수도권의 도시 문제", translation=
                "The urban problems of the capital region" "\n\n"
                "The industrialisation that began together with economic "
                "development from the 1960s on brought about a concentration "
                "of population and functions in the capital region. Because "
                "a large population and important functions were gathered in "
                "one region, this helped in developing the economy quickly "
                "and efficiently; on the other hand, because population and "
                "industry are excessively concentrated in a small area, many "
                "urban problems have appeared, such as rising land prices, a "
                "shortage of housing, traffic congestion and environmental "
                "pollution."),
        PARAGRAPH("1960년대 이후 경제 개발과 함께 시작된 {산업화}는 수도권에 인구와 {기능}이 "
                  "{집중되는|집중되다} 결과를 가져왔다. 많은 인구와 중요한 기능이 한 지역에 "
                  "{몰려|몰리다} 있기 때문에 빠르고 {효율적}인 경제 개발을 하는 데 도움이 되었지만 "
                  "한편으로는 좁은 지역에 인구와 산업이 {지나치게} 집중되어 있어서 {땅값} {상승}, 주택 "
                  "부족, {교통난}, {환경오염}과 같은 도시 문제가 많이 나타났다."),
        FIGURE("교통난", image="traffic.jpg",
               alt="A riverside motorway in Seoul packed with cars, with "
                   "blocks of flats behind"),

        SECTION("part", "02 수도권의 관광 명소와 축제에는 무엇이 있을까?"),
        HEADING(2, "수도권의 명소와 축제", translation=
                "Sights and festivals of the capital region"),
        GLOSSARY(("명소", "아름다운 경치나 유적, 특산물 등으로 유명한 장소", "명소",
                  dict(en="a place famous for its beautiful scenery, its historic remains, its local speciality and the like")),
                 ("휴양림", "편안히 쉬면서 건강을 잘 돌보게 할 목적으로 만든 숲", "휴양림",
                  dict(en="a forest made for the purpose of letting people rest at ease and look after their health")),
                 ("인삼", "건강에 도움을 주는 약초로 뿌리를 먹는 두릅나뭇과의 여러해살이풀. 또는 그 뿌리",
                  "인삼",
                  dict(en="a perennial plant of the Araliaceae family, a medicinal herb good for the health whose root is eaten. Or that root"))),
        FIGURE("인삼", image="ginseng.jpg",
               alt="A ginseng root with its long fine rootlets, on a dark "
                   "ground"),
        FIGURE("수도권의 명소와 축제", image="map.jpg", wide=True,
               alt="Map of Seoul, 인천 and the cities and counties of 경기도, "
                   "with call-out boxes naming sights (red) and festivals "
                   "(blue)"),
        LABELS("서울특별시", "인천광역시", "강화도", "연천", "포천", "동두천", "파주", "가평", "김포",
               "고양", "남양주", "부천", "하남", "광명", "안양", "과천", "성남", "광주", "양평",
               "시흥", "안산", "수원", "용인", "이천", "여주", "화성", "오산", "평택", "안성"),
        TABLE([["서울 빛초롱 축제(12월)", "청계천 {일대}에서 열리는 {등불} 축제"],
               ["서울 거리예술축제(9~10월)", "한국 최대의 거리예술축제로 다양한 길거리 {공연}이 열림"],
               ["국회의사당", "한국의 정치를 대표하는 곳"],
               ["경복궁", "한국의 대표적인 {궁궐}"],
               ["명동, 동대문, 남대문", "상업과 쇼핑의 중심지"],
               ["청계천", "시민들의 {쉼터}"],
               ["대학로", "문화예술의 중심지"],
               ["이태원", "{초국적}, {이국적} 공간"],
               ["인천 차이나타운", "120년 넘게 {화교} {고유}의 문화와 {풍습}을 {간직한|간직하다} 곳"],
               ["송월동 동화마을", "{아기자기한|아기자기하다} {벽화}와 다양한 작품이 있는 곳"],
               ["강화도 갯벌", "매우 넓은 {갯벌}, {철새}가 모이는 곳"],
               ["강화 고려인삼 축제(10월)",
                "고려인삼의 전통을 {이어온|이어오다} 강화 {인삼}을 {소재}로 한 축제"],
               ["고양 국제 꽃박람회(4~5월)", "매년 봄에 열리는 국내 최대 규모의 꽃 축제"],
               ["가평 아침고요수목원", "아름다운 {정원}, 계절별 축제"],
               ["가평 쁘띠 프랑스", "아름다운 경치, 드라마 {촬영지}"],
               ["양평 용문산 관광단지", "자연 {휴양림}"],
               ["수원 화성", "{세계문화유산}"],
               ["안산 국경없는 마을",
                "{국적}이 서로 다른 사람들이 다양한 문화를 {존중하며|존중하다} 함께 살아가는 마을"],
               ["이천 도자기축제(4~5월)",
                "이천에서 {생산되는|생산되다} {도자기}를 전 세계에 널리 알리기 위한 목적으로 개최"]],
              en=[["서울 빛초롱 축제 (December)",
                   "a lantern festival held around 청계천"],
                  ["서울 거리예술축제 (September–October)",
                   "Korea’s largest street-arts festival, at which a variety "
                   "of street performances are put on"],
                  ["국회의사당 (the National Assembly building)",
                   "the place that stands for Korea’s politics"],
                  ["경복궁", "Korea’s leading royal palace"],
                  ["명동, 동대문, 남대문", "the centre of commerce and shopping"],
                  ["청계천", "a resting place for the citizens"],
                  ["대학로", "the centre of culture and the arts"],
                  ["이태원", "a transnational, exotic space"],
                  ["인천 Chinatown",
                   "a place that has kept the culture and customs of the "
                   "overseas Chinese for more than 120 years"],
                  ["송월동 동화마을 (fairy-tale village)",
                   "a place with charming murals and a variety of works"],
                  ["강화도 tidal flats",
                   "very wide tidal flats, a place where migratory birds "
                   "gather"],
                  ["강화 고려인삼 축제 (October)",
                   "a festival whose subject is 강화 ginseng, which has "
                   "carried on the tradition of 고려인삼"],
                  ["고양 International Flower Exhibition (April–May)",
                   "the largest flower festival in the country, held every "
                   "spring"],
                  ["가평 아침고요수목원 (arboretum)",
                   "beautiful gardens, festivals for each season"],
                  ["가평 Petite France",
                   "beautiful scenery, a filming location for dramas"],
                  ["양평 용문산 tourist complex", "a natural recreation forest"],
                  ["수원 화성", "World Cultural Heritage"],
                  ["안산 국경없는 마을 (the village without borders)",
                   "a village where people of different nationalities live "
                   "together respecting a variety of cultures"],
                  ["이천 도자기축제 (April–May)",
                   "held with the aim of making the ceramics produced in 이천 "
                   "widely known all over the world"]]),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "도심 속 한옥 마을 길을 걸어 볼까요?", translation=
                "Shall we walk the lanes of a 한옥 village in the heart of "
                "the city?" "\n\n"
                "북촌 한옥마을 is a village lying between 경복궁 and 창덕궁. From "
                "long ago this area was called by the name ‘북촌’ (north "
                "village), meaning the upper neighbourhood of 청계천 and 종로. "
                "With its many historic remains, cultural properties and "
                "folk materials, it is also a place called a museum in the "
                "heart of the city. Some 900 improved 한옥 built in the 1930s "
                "stand close together in this area. According to "
                "family-register records of 1906, 북촌 is said to have been "
                "an area made up chiefly of the houses of 양반 and officials."),
        PARAGRAPH("{북촌} 한옥마을은 경복궁과 창덕궁 사이에 있는 마을이다. 이 지역은 {예로부터} 청계천과 "
                  "종로의 {윗동네}라는 뜻으로 ‘북촌’이라는 이름으로 {불리었다|불리다}. 많은 역사적 "
                  "{유적}과 문화재, {민속자료}가 있어 {도심} 속의 박물관이라 불리는 곳이기도 하다. 이 "
                  "지역에는 1930년대 지은 {개량 한옥} 900여 {채}가 {밀집해|밀집하다} 있다. 1906년 "
                  "{호적} 자료에 따르면 북촌은 {양반}과 {관료}들의 집이 중심을 이루는 지역이었다고 "
                  "한다."),
        FIGURE("북촌한옥마을", image="bukchon.jpg",
               alt="A lane running downhill between tile-roofed 한옥 in 북촌"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 수도권의 모습은 어떠할까?"),
        BULLET("( 서울 )은 한국의 수도로 정치·경제·문화·역사의 중심지이다. 한국 전체 인구의 약 1/5 "
               "정도가 서울에 살고 있다."),
        BULLET("( 경기도 )는 한국의 9개 도 중에서 가장 많은 인구를 가진 곳으로 농업, 공업, 축산업, "
               "어업 등이 골고루 발달하였다."),
        BULLET("인천은 한국 제2의 항구 도시로 한국 최대의 공항인 ( 인천국제공항 )이 자리 잡고 "
               "있다."),
        HEADING(3, "02 수도권의 관광 명소와 축제에는 무엇이 있을까?(※ 맞으면 O, 틀리면 X 하시오.)"),
        BULLET("서울의 국회의사당은 한국의 역사를 대표하는 장소이다. ( X )"),
        BULLET("수원 화성은 세계문화유산이다. ( O )"),
        BULLET("인천의 강화도 갯벌은 넓은 규모와 아름다움을 자랑하는 곳으로 철새들이 많이 모이는 "
               "곳이기도 하다. ( O )"),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[걸어서 서울을 여행해 볼까? - 서울 두드림길]", translation=
                "Shall we travel round Seoul on foot? — 서울 두드림길" "\n\n"
                "서울 두드림길 is a set of routes centred on walking, on which "
                "one can feel, learn about and experience Seoul’s beautiful "
                "ecology (the state in which living things live), history, "
                "culture and so on while walking slowly. It is very popular "
                "as a course on which one can enjoy to the full ‘the "
                "slowness and ease of nature’ in the heart of the city. 서울 "
                "두드림길 is divided into the 서울 둘레길 and the other paths "
                "(the 한양 city-wall path, the hillside paths of the "
                "outskirts, the eco-culture paths and the 한강/stream paths). "
                "Anyone who walks the whole 157 km of the 서울 둘레길 and "
                "collects the 28 stamps can also receive a ‘서울 둘레길 "
                "completion certificate’ bearing the name of the Mayor of "
                "Seoul. Website: gil.seoul.go.kr"),
        PARAGRAPH("서울 {두드림길}은 서울의 아름다운 {생태}(생물이 살고 있는 상태), 역사, 문화 등을 "
                  "천천히 걸으면서 느끼고 배우고 {체험할|체험하다} 수 있는 {도보} 중심의 길이다. 도심에서 "
                  "‘자연의 느림과 {여유}’를 {만끽할|만끽하다} 수 있는 코스로 인기가 높다. 서울 두드림길은 "
                  "서울 {둘레길}과 그 밖의 길(한양 도성길, {근교} {산자락}길, 생태문화길, "
                  "한강/{지천}길)로 {구분된다|구분되다}. 서울 둘레길 157Km를 모두 걷고 28개의 스탬프를 "
                  "모으면 서울시장 이름이 적힌 ‘서울 둘레길 {완주} {인증서}’도 받을 수 있다. "
                  "({누리집}: gil.seoul.go.kr)"),
        FIGURE("서울 둘레길 8개 코스", image="dullegil.jpg", wide=True,
               alt="Illustrated map of Seoul with the eight numbered "
                   "courses of the 서울 둘레길 drawn round its edge and the "
                   "한강 across the middle"),
        PARAGRAPH("★ 서울을 걸어서 여행한다면 어디를 가보고 싶은지, 그 이유는 무엇인지 이야기해 봅시다. "
                  "(서울 이외에 수도권의 다른 곳을 여행하고 싶다면 그곳에 대해 이야기해도 좋습니다.)",
                  "If you were to travel round Seoul on foot, say where you "
                  "would like to go and why. If there is somewhere else in "
                  "the capital region, other than Seoul, that you would like "
                  "to travel to, you may talk about that place instead."),
    ],

    extraAnnotations={
        "수도권": dict(
            hanja="首都圈", meaning="the capital region",
            characters=[("首", "수", "the head, first — as in 수도, 수석"),
                        ("都", "도", "a capital, a city — as in 도시, 도심"),
                        ("圈", "권", "a sphere, a zone — as in 문화권, 생활권")],
            notes=["서울특별시, 인천광역시 and 경기도 taken together."],
        ),
        "수도": dict(
            hanja="首都", meaning="a capital city",
            characters=[("首", "수", "the head, first — as in 수도권, 수석"),
                        ("都", "도", "a capital, a city — as in 도시, 신도시")],
            notes=["Not 수도 (水道) “the water supply”."],
        ),
        "중심지": dict(
            hanja="中心地", meaning="a centre, a hub",
            characters=[("中", "중", "the middle — as in 중앙, 집중"),
                        ("心", "심", "the heart — as in 도심, 관심"),
                        ("地", "지", "land, a place — as in 지역, 촬영지")],
        ),
        "국회": dict(
            hanja="國會", meaning="the National Assembly",
            characters=[("國", "국", "a country — as in 국가, 국토"),
                        ("會", "회", "to meet, an assembly — as in 회의, 사회")],
            notes=["Its building is the 국회의사당 of the map on p. 240."],
        ),
        "대법원": dict(
            hanja="大法院", meaning="the Supreme Court",
            characters=[("大", "대", "great — as in 대기업, 대규모"),
                        ("法", "법", "law — as in 법률, 헌법"),
                        ("院", "원", "an institution — as in 법원, 병원")],
        ),
        "국가 기관": dict(
            hanja="國家機關", meaning="a state institution",
            characters=[("國", "국", "a country — as in 국회, 국토"),
                        ("家", "가", "a house — as in 가족, 국가"),
                        ("機", "기", "a mechanism — as in 기능, 기회"),
                        ("關", "관", "a gate, a connection — as in 관계, 금융기관")],
        ),
        "대기업": dict(
            hanja="大企業", meaning="a large company, a conglomerate",
            characters=[("大", "대", "great — as in 대규모, 대도시"),
                        ("企", "기", "to plan — as in 기획"),
                        ("業", "업", "work, an industry — as in 상업, 공업")],
        ),
        "금융기관": dict(
            hanja="金融機關", meaning="a financial institution",
            characters=[("金", "금", "gold, money — as in 요금, 현금"),
                        ("融", "융", "to melt, to circulate — as in 융자"),
                        ("機", "기", "a mechanism — as in 기능"),
                        ("關", "관", "a gate, a connection — as in 국가 기관, 관계")],
        ),
        "본사": dict(
            hanja="本社", meaning="a head office",
            characters=[("本", "본", "the root, the main — as in 기본, 본인"),
                        ("社", "사", "a company, a society — as in 회사, 사회")],
        ),
        "각종": dict(
            hanja="各種", meaning="every kind of, all sorts of",
            characters=[("各", "각", "each — as in 각각, 각자"),
                        ("種", "종", "a kind, a seed — as in 종류")],
        ),
        "시설": dict(
            hanja="施設", meaning="facilities",
            characters=[("施", "시", "to carry out — as in 실시, 시행"),
                        ("設", "설", "to set up — as in 설치, 건설")],
        ),
        "여가": dict(
            hanja="餘暇", meaning="leisure, spare time",
            characters=[("餘", "여", "left over — as in 여유"),
                        ("暇", "가", "free time — as in 휴가")],
        ),
        "대규모": dict(
            hanja="大規模", meaning="large-scale",
            characters=[("大", "대", "great — as in 대기업, 최대"),
                        ("規", "규", "a rule — as in 규칙"),
                        ("模", "모", "a pattern — as in 모양, 모범")],
        ),
        "상업": dict(
            hanja="商業", meaning="commerce",
            characters=[("商", "상", "trade — as in 상품, 상인"),
                        ("業", "업", "work, an industry — as in 공업, 어업")],
        ),
        "자리잡다": dict(
            meaning="to be located; to establish oneself",
            notes=["자리 “a place” and 잡다 “to take”. The article prints it "
                   "closed up; the review on p. 241 spaces it, 자리 잡고."],
            surfaces=["자리잡고"],
        ),
        "대중교통": dict(
            hanja="大衆交通", meaning="public transport",
            characters=[("大", "대", "great — as in 대규모"),
                        ("衆", "중", "a crowd, the many — as in 군중, 공중"),
                        ("交", "교", "to cross, to exchange — as in 교류, 교통난"),
                        ("通", "통", "to pass through — as in 통신, 유통")],
        ),
        "갖추어지다": dict(
            meaning="to be provided, to be in place",
            notes=["The passive of 갖추다 “to equip, to have ready”."],
            surfaces=["갖추어져"],
        ),
        "국토": dict(
            hanja="國土", meaning="the national territory",
            characters=[("國", "국", "a country — as in 국회, 국적"),
                        ("土", "토", "earth, land — as in 토지, 영토")],
        ),
        "면적": dict(
            hanja="面積", meaning="area (of land)",
            characters=[("面", "면", "a face, a surface — as in 표면, 장면"),
                        ("積", "적", "to pile up — as in 축적")],
        ),
        "인구": dict(
            hanja="人口", meaning="population",
            characters=[("人", "인", "a person — as in 인삼, 직장인"),
                        ("口", "구", "a mouth — as in 항구, 입구")],
        ),
        "기준": dict(
            hanja="基準", meaning="a standard, a basis",
            characters=[("基", "기", "a foundation — as in 기본, 기초"),
                        ("準", "준", "a level, to conform — as in 수준, 준비")],
            notes=["2023년 기준으로 “as of 2023”."],
        ),
        "해당하다": dict(
            hanja="該當하다", meaning="to correspond to, to amount to",
            characters=[("該", "해", "that, the said"),
                        ("當", "당", "to match, to be right — as in 담당, 당연")],
            surfaces=["해당한다"],
        ),
        "도": dict(
            hanja="道", meaning="a province",
            characters=[("道", "도", "a way; a province — as in 경기도, 도로")],
            notes=["Korea’s nine 도 include the special self-governing "
                   "provinces."],
        ),
        "넘쳐나다": dict(
            meaning="to overflow, to brim over",
            notes=["넘치다 “to overflow” with 나다 “to come out”."],
            surfaces=["넘쳐나는"],
        ),
        "수용하다": dict(
            hanja="收容하다", meaning="to take in, to accommodate",
            characters=[("收", "수", "to gather in — as in 수입, 회수"),
                        ("容", "용", "to hold, to contain — as in 내용, 용기")],
            surfaces=["수용하기"],
        ),
        "신도시": dict(
            hanja="新都市", meaning="a new town",
            characters=[("新", "신", "new — as in 신문, 신라"),
                        ("都", "도", "a capital, a city — as in 수도, 도심"),
                        ("市", "시", "a market, a city — as in 시민, 시장")],
        ),
        "주거": dict(
            hanja="住居", meaning="housing, residence",
            characters=[("住", "주", "to live — as in 주택, 주민"),
                        ("居", "거", "to dwell — as in 거주, 동거")],
        ),
        "오가다": dict(
            meaning="to come and go, to travel between",
            notes=["오다 and 가다 run together."],
            surfaces=["오가는"],
        ),
        "공업": dict(
            hanja="工業", meaning="manufacturing industry",
            characters=[("工", "공", "work, making — as in 공장, 공사"),
                        ("業", "업", "work, an industry — as in 상업, 어업")],
        ),
        "축산업": dict(
            hanja="畜産業", meaning="livestock farming",
            characters=[("畜", "축", "livestock — as in 가축"),
                        ("産", "산", "to produce — as in 생산, 산업화"),
                        ("業", "업", "work, an industry — as in 공업, 어업")],
        ),
        "어업": dict(
            hanja="漁業", meaning="fishing, the fishing industry",
            characters=[("漁", "어", "to fish — as in 어부, 어촌"),
                        ("業", "업", "work, an industry — as in 공업, 축산업")],
        ),
        "골고루": dict(
            meaning="evenly, all alike",
            notes=["Short for 고루고루."],
        ),
        "항구": dict(
            hanja="港口", meaning="a port, a harbour",
            characters=[("港", "항", "a harbour — as in 공항"),
                        ("口", "구", "a mouth — as in 인구, 입구")],
        ),
        "제물포": dict(
            hanja="濟物浦", meaning="제물포, the old name of the port of 인천",
            characters=[("濟", "제", "to cross over, to relieve — as in 경제"),
                        ("物", "물", "a thing — as in 물건, 특산물"),
                        ("浦", "포", "an inlet, a landing place — as in 김포")],
            notes=["Opened to foreign trade in 1883."],
        ),
        "불리다": dict(
            meaning="to be called",
            notes=["The passive of 부르다 “to call”. p. 240 has the "
                   "uncontracted 불리었다."],
            surfaces=["불렸던", "불리었다"],
        ),
        "무역": dict(
            hanja="貿易", meaning="trade (between countries)",
            characters=[("貿", "무", "to trade"),
                        ("易", "역", "to exchange — as in 교역")],
        ),
        "담당하다": dict(
            hanja="擔當하다", meaning="to take charge of, to play (a part)",
            characters=[("擔", "담", "to shoulder — as in 부담"),
                        ("當", "당", "to match, to take on — as in 해당")],
            notes=["역할을 담당하다 “to play a part”."],
            surfaces=["담당해"],
        ),
        "최대": dict(
            hanja="最大", meaning="the largest, the greatest",
            characters=[("最", "최", "most — as in 최고, 최초"),
                        ("大", "대", "great — as in 대규모, 대기업")],
        ),
        "공항": dict(
            hanja="空港", meaning="an airport",
            characters=[("空", "공", "the sky, empty — as in 공기, 항공"),
                        ("港", "항", "a harbour — as in 항구")],
        ),
        "동아시아": dict(
            hanja="東아시아", meaning="East Asia",
            characters=[("東", "동", "east — as in 동대문, 동양")],
        ),
        "개최하다": dict(
            hanja="開催하다", meaning="to hold, to host (an event)",
            characters=[("開", "개", "to open — as in 개발, 공개"),
                        ("催", "최", "to urge, to hold — as in 주최")],
            notes=["The map on p. 240 ends a line with the bare noun, "
                   "목적으로 개최."],
            surfaces=["개최하여"],
        ),
        "산업화": dict(
            hanja="産業化", meaning="industrialisation",
            characters=[("産", "산", "to produce — as in 생산, 축산업"),
                        ("業", "업", "work, an industry — as in 공업"),
                        ("化", "화", "to become, “-isation” — as in 문화, 도시화")],
        ),
        "기능": dict(
            hanja="機能", meaning="a function",
            characters=[("機", "기", "a mechanism — as in 국가 기관, 기회"),
                        ("能", "능", "ability — as in 능력, 가능")],
        ),
        "집중되다": dict(
            hanja="集中되다", meaning="to be concentrated",
            characters=[("集", "집", "to gather — as in 밀집, 모집"),
                        ("中", "중", "the middle — as in 중심지")],
            surfaces=["집중되는"],
        ),
        "몰리다": dict(
            meaning="to crowd together, to flock",
            surfaces=["몰려"],
        ),
        "효율적": dict(
            hanja="效率的", meaning="efficient",
            characters=[("效", "효", "an effect — as in 효과"),
                        ("率", "율", "a rate — as in 비율, 확률"),
                        ("的", "적", "the suffix “-al, -ic” — as in 이국적")],
        ),
        "지나치게": dict(
            meaning="excessively, too much",
            notes=["From 지나치다 “to go too far”."],
        ),
        "땅값": dict(
            meaning="the price of land",
            notes=["땅 “land” and 값 “a price”."],
        ),
        "상승": dict(
            hanja="上昇", meaning="a rise",
            characters=[("上", "상", "up, above — as in 이상, 향상"),
                        ("昇", "승", "to rise — as in 승진")],
        ),
        "교통난": dict(
            hanja="交通難", meaning="traffic congestion",
            characters=[("交", "교", "to cross — as in 대중교통, 교류"),
                        ("通", "통", "to pass through — as in 통신"),
                        ("難", "난", "difficulty — as in 주택난, 취업난")],
        ),
        "환경오염": dict(
            hanja="環境汚染", meaning="environmental pollution",
            characters=[("環", "환", "a ring, to surround — as in 순환"),
                        ("境", "경", "a boundary, a condition — as in 국경"),
                        ("汚", "오", "dirty — as in 오물"),
                        ("染", "염", "to dye, to stain — as in 감염")],
        ),
        "명소": dict(
            hanja="名所", meaning="a famous place, a sight",
            characters=[("名", "명", "a name, famous — as in 유명, 명절"),
                        ("所", "소", "a place — as in 장소, 주소")],
            notes=["관광 명소 “a tourist sight”."],
        ),
        "휴양림": dict(
            hanja="休養林", meaning="a recreation forest",
            characters=[("休", "휴", "to rest — as in 휴가, 휴일"),
                        ("養", "양", "to nourish, to care for — as in 영양, 교양"),
                        ("林", "림", "a forest — as in 산림")],
        ),
        "인삼": dict(
            hanja="人蔘", meaning="ginseng",
            characters=[("人", "인", "a person — as in 인구"),
                        ("蔘", "삼", "ginseng — as in 홍삼, 산삼")],
            notes=["So named because the root is shaped like a person. "
                   "고려인삼 is the name Korean ginseng goes by."],
        ),
        "일대": dict(
            hanja="一帶", meaning="the whole area around",
            characters=[("一", "일", "one, the whole — as in 통일"),
                        ("帶", "대", "a belt, a zone — as in 지대, 열대")],
        ),
        "등불": dict(
            hanja="燈불", meaning="a lantern, lamplight",
            characters=[("燈", "등", "a lamp — as in 전등, 신호등")],
            notes=["불 “fire, a light” is the native word."],
        ),
        "공연": dict(
            hanja="公演", meaning="a performance",
            characters=[("公", "공", "public — as in 공공, 공원"),
                        ("演", "연", "to perform — as in 연극, 연기")],
        ),
        "궁궐": dict(
            hanja="宮闕", meaning="a royal palace",
            characters=[("宮", "궁", "a palace — as in 경복궁, 창덕궁"),
                        ("闕", "궐", "a palace gate")],
        ),
        "쉼터": dict(
            meaning="a resting place",
            notes=["쉼, the noun of 쉬다 “to rest”, and 터 “a site”."],
        ),
        "초국적": dict(
            hanja="超國籍", meaning="transnational",
            characters=[("超", "초", "to go beyond — as in 초과"),
                        ("國", "국", "a country — as in 국적"),
                        ("籍", "적", "a register — as in 국적, 호적")],
        ),
        "이국적": dict(
            hanja="異國的", meaning="exotic, foreign in feel",
            characters=[("異", "이", "different — as in 차이"),
                        ("國", "국", "a country — as in 국가"),
                        ("的", "적", "the suffix “-al, -ic” — as in 효율적")],
        ),
        "화교": dict(
            hanja="華僑", meaning="the overseas Chinese",
            characters=[("華", "화", "splendid; China — as in 중화, 수원 화성"),
                        ("僑", "교", "to live abroad — as in 교포")],
        ),
        "고유": dict(
            hanja="固有", meaning="one’s own, peculiar to",
            characters=[("固", "고", "firm — as in 고정"),
                        ("有", "유", "to have — as in 소유, 유명")],
        ),
        "풍습": dict(
            hanja="風習", meaning="customs",
            characters=[("風", "풍", "wind, a manner — as in 풍속, 태풍"),
                        ("習", "습", "to practise, a habit — as in 습관, 학습")],
        ),
        "간직하다": dict(
            meaning="to keep, to cherish",
            surfaces=["간직한"],
        ),
        "아기자기하다": dict(
            meaning="to be charming, prettily put together",
            surfaces=["아기자기한"],
        ),
        "벽화": dict(
            hanja="壁畫", meaning="a mural",
            characters=[("壁", "벽", "a wall"),
                        ("畫", "화", "a picture — as in 영화, 화가")],
        ),
        "갯벌": dict(
            meaning="a tidal flat, a mudflat",
            notes=["개 “a tidal inlet” and 벌 “a wide plain”."],
        ),
        "철새": dict(
            meaning="a migratory bird",
            notes=["철 “a season” and 새 “a bird”."],
        ),
        "이어오다": dict(
            meaning="to carry on, to keep up (a tradition)",
            notes=["잇다 “to continue” with 오다."],
            surfaces=["이어온"],
        ),
        "소재": dict(
            hanja="素材", meaning="subject matter, material",
            characters=[("素", "소", "plain, an element — as in 요소"),
                        ("材", "재", "material — as in 재료, 인재")],
        ),
        "정원": dict(
            hanja="庭園", meaning="a garden",
            characters=[("庭", "정", "a yard — as in 가정"),
                        ("園", "원", "a garden — as in 공원, 수목원")],
        ),
        "촬영지": dict(
            hanja="撮影地", meaning="a filming location",
            characters=[("撮", "촬", "to take (a picture)"),
                        ("影", "영", "a shadow, an image — as in 영화, 영향"),
                        ("地", "지", "a place — as in 중심지")],
        ),
        "세계문화유산": dict(
            hanja="世界文化遺産", meaning="World Cultural Heritage",
            characters=[("世", "세", "a generation, the world"),
                        ("界", "계", "a boundary, a world — as in 세계"),
                        ("文", "문", "writing — as in 문화"),
                        ("化", "화", "to become — as in 산업화"),
                        ("遺", "유", "to leave behind — as in 유적"),
                        ("産", "산", "property, to produce — as in 재산")],
            notes=["수원 화성 was inscribed by UNESCO in 1997."],
        ),
        "국적": dict(
            hanja="國籍", meaning="nationality",
            characters=[("國", "국", "a country — as in 국토, 국회"),
                        ("籍", "적", "a register — as in 호적, 초국적")],
        ),
        "존중하다": dict(
            hanja="尊重하다", meaning="to respect",
            characters=[("尊", "존", "to honour — as in 존경"),
                        ("重", "중", "heavy, weighty — as in 중요")],
            surfaces=["존중하며"],
        ),
        "생산되다": dict(
            hanja="生産되다", meaning="to be produced",
            characters=[("生", "생", "to be born, to live — as in 생태, 생활"),
                        ("産", "산", "to produce — as in 산업화, 축산업")],
            surfaces=["생산되는"],
        ),
        "도자기": dict(
            hanja="陶瓷器", meaning="ceramics, pottery and porcelain",
            characters=[("陶", "도", "pottery"),
                        ("瓷", "자", "porcelain — as in 청자, 백자"),
                        ("器", "기", "a vessel — as in 용기, 식기")],
        ),
        "북촌": dict(
            hanja="北村", meaning="북촌, “the north village” of old Seoul",
            characters=[("北", "북", "north — as in 북쪽, 남북"),
                        ("村", "촌", "a village — as in 농촌, 민속촌")],
        ),
        "예로부터": dict(
            meaning="from long ago, since old times",
            notes=["예 “the old days” with 로부터 “from”."],
        ),
        "윗동네": dict(
            hanja="윗洞네", meaning="the upper neighbourhood",
            characters=[("洞", "동", "a neighbourhood — as in 명동, 송월동")],
            notes=["위 “above” and 동네 “a neighbourhood”."],
        ),
        "유적": dict(
            hanja="遺跡", meaning="historic remains, a historic site",
            characters=[("遺", "유", "to leave behind — as in 유산"),
                        ("跡", "적", "a trace — as in 흔적")],
        ),
        "민속자료": dict(
            hanja="民俗資料", meaning="folk materials",
            characters=[("民", "민", "the people — as in 시민, 민속촌"),
                        ("俗", "속", "customs — as in 풍속"),
                        ("資", "자", "resources — as in 자원, 투자"),
                        ("料", "료", "material — as in 재료, 요금")],
        ),
        "도심": dict(
            hanja="都心", meaning="the city centre",
            characters=[("都", "도", "a capital, a city — as in 수도, 도시"),
                        ("心", "심", "the heart — as in 중심지")],
        ),
        "개량 한옥": dict(
            hanja="改良韓屋", meaning="an improved (modernised) 한옥",
            characters=[("改", "개", "to change, to mend — as in 개선, 개혁"),
                        ("良", "량", "good — as in 불량, 양심"),
                        ("韓", "한", "Korea — as in 한국, 한복"),
                        ("屋", "옥", "a house — as in 가옥, 옥상")],
            notes=["The town 한옥 built in rows from the 1920s and 1930s."],
        ),
        "채": dict(
            meaning="the counter for houses and buildings",
            notes=["900여 채 “some 900 houses”."],
        ),
        "밀집하다": dict(
            hanja="密集하다", meaning="to stand close together, to be dense",
            characters=[("密", "밀", "dense, close — as in 비밀, 밀도"),
                        ("集", "집", "to gather — as in 집중")],
            surfaces=["밀집해"],
        ),
        "호적": dict(
            hanja="戶籍", meaning="the family register",
            characters=[("戶", "호", "a household, a door"),
                        ("籍", "적", "a register — as in 국적")],
        ),
        "양반": dict(
            hanja="兩班", meaning="the 양반, the ruling class of 조선",
            characters=[("兩", "양", "both, two — as in 양쪽"),
                        ("班", "반", "a rank, a group — as in 반장")],
            notes=["The “two ranks” of civil and military officials."],
        ),
        "관료": dict(
            hanja="官僚", meaning="an official, a bureaucrat",
            characters=[("官", "관", "an official — as in 장관, 경찰관"),
                        ("僚", "료", "a colleague — as in 동료")],
        ),
        "두드림길": dict(
            meaning="두드림길, the name of Seoul’s network of walking paths",
            notes=["A coined name playing on 두드리다 “to knock, to tap”."],
        ),
        "생태": dict(
            hanja="生態", meaning="ecology, the way living things live",
            characters=[("生", "생", "to live — as in 생물, 생산"),
                        ("態", "태", "a state, a form — as in 상태, 형태")],
        ),
        "체험하다": dict(
            hanja="體驗하다", meaning="to experience at first hand",
            characters=[("體", "체", "the body — as in 신체, 단체"),
                        ("驗", "험", "to test, to try — as in 경험, 시험")],
            surfaces=["체험할"],
        ),
        "도보": dict(
            hanja="徒步", meaning="walking, going on foot",
            characters=[("徒", "도", "on foot; a follower — as in 신도"),
                        ("步", "보", "a step — as in 산보, 보행")],
        ),
        "여유": dict(
            hanja="餘裕", meaning="ease, room to spare",
            characters=[("餘", "여", "left over — as in 여가"),
                        ("裕", "유", "plentiful — as in 부유")],
        ),
        "만끽하다": dict(
            hanja="滿喫하다", meaning="to enjoy to the full",
            characters=[("滿", "만", "full — as in 만족, 불만"),
                        ("喫", "끽", "to eat, to take in")],
            surfaces=["만끽할"],
        ),
        "둘레길": dict(
            meaning="a path running round (a city, a mountain)",
            notes=["둘레 “the circumference” and 길 “a path”."],
        ),
        "근교": dict(
            hanja="近郊", meaning="the outskirts, the suburbs",
            characters=[("近", "근", "near — as in 근처, 최근"),
                        ("郊", "교", "the land outside a city — as in 교외")],
        ),
        "산자락": dict(
            hanja="山자락", meaning="the foot of a mountain, the lower slopes",
            characters=[("山", "산", "a mountain — as in 남산, 용문산")],
            notes=["자락 “a hem, a skirt” is the native word."],
        ),
        "지천": dict(
            hanja="支川", meaning="a tributary stream",
            characters=[("支", "지", "a branch — as in 지점, 지사"),
                        ("川", "천", "a stream — as in 청계천, 인천")],
        ),
        "구분되다": dict(
            hanja="區分되다", meaning="to be divided, to be told apart",
            characters=[("區", "구", "a district, to divide — as in 구역"),
                        ("分", "분", "to divide — as in 부분, 분류")],
            surfaces=["구분된다"],
        ),
        "완주": dict(
            hanja="完走", meaning="finishing the whole course",
            characters=[("完", "완", "complete — as in 완성, 완료"),
                        ("走", "주", "to run — as in 경주")],
        ),
        "인증서": dict(
            hanja="認證書", meaning="a certificate",
            characters=[("認", "인", "to recognise — as in 인정, 확인"),
                        ("證", "증", "proof — as in 증명, 영수증"),
                        ("書", "서", "a document — as in 서류, 계약서")],
        ),
        "누리집": dict(
            meaning="a website",
            notes=["The native coinage for 홈페이지: 누리 “the world” and 집 "
                   "“a house”."],
        ),
    },

    extraNotes=[
        "The pictures on pp. 238-241 are cut from the photographs of the "
        "pages. The photograph of a ginseng root on p. 240 stands under the "
        "margin glossary with no caption; it takes the glossary’s word, 인삼, "
        "as its caption here.",
        "The map on p. 240 is one picture. Under it come the names printed "
        "on the map and then its call-out boxes as a table, one row to a "
        "sight or festival, ordered 서울, 인천, 경기도. The book prints the "
        "sights in red boxes and the festivals in blue ones, and sets no "
        "header over them. The asterisks it puts after 휴양림 and 고려인삼 "
        "point to the margin glossary and are left off.",
        "The small lettering on the 서울 둘레길 map on p. 241 is too fine to "
        "read in the photographs.",
        "The review gaps on p. 241 are blank in the book; the answers are filled in from the answer key on p. 266.",
    ],
)
