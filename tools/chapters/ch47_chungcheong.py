# -*- coding: utf-8 -*-
"""Chapter 47 — The 충청 region.

Transcribed from the photos of pp. 242-245. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, LABELS, TABLE,
               CELL, GLOSSARY)

CHAPTER = dict(
    number=47, slug="47-chungcheong",
    unit="지리", title="충청 지역", titleEn="The 충청 region",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 충청 지역의 {축제} 모습입니다.",
                  "Below are scenes from festivals of the 충청 region."),
        FIGURE("백제 문화제", image="baekje-festival.jpg",
               alt="A street parade in old court costume, with flags and a "
                   "king carried on a palanquin"),
        FIGURE("대전 사이언스 페스티벌", image="science-festival.jpg",
               alt="People in virtual-reality headsets sitting in a row of "
                   "ride seats"),
        HEADING(4, "01 다음 축제 중 가장 {체험해|체험하다} 보고 싶은 축제는 무엇입니까?",
                translation="Which of these festivals would you most like to "
                            "experience?"),
        FIGURE("보령 머드축제", image="mud-festival.jpg",
               alt="Three people covered in mud standing on one leg in a "
                   "pool of mud"),
        FIGURE("금산 인삼축제", image="ginseng-festival.jpg",
               alt="A man and a woman holding up ginseng roots and smiling"),
        HEADING(4, "02 축제 사진을 봤을 때 충청 지역은 어떤 특징을 가지고 있을 거라고 생각합니까?",
                translation="Looking at the festival photographs, what "
                            "characteristics do you think the 충청 region "
                            "has?"),

        SECTION("goals", "학습목표"),
        BULLET("충청 지역의 지리적 특징을 설명할 수 있다.", ordered=True,
               translation="Explain the geographical characteristics of the "
                           "충청 region."),
        BULLET("충청 지역의 관광 명소와 축제에 관심을 가지고 참여할 수 있다.", ordered=True,
               translation="Take an interest in, and take part in, the "
                           "tourist sights and festivals of the 충청 region."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [["기본", "역사", "39. 삼국시대와 남북국시대", "백제"]]),

        SECTION("part", "01 충청 지역의 모습은 어떠할까?"),
        HEADING(2, "충청 지역의 위치", translation=
                "Where the 충청 region lies" "\n\n"
                "The 충청 region meets the sea to the west, and borders 경상도 "
                "to the east and 전라도 to the south. To the north-east it "
                "touches 강원도, and to the north the 경기도 area. Because the "
                "충청 region is in the middle part of Korea, from the 조선 "
                "period, when 한양 (today’s Seoul) was the capital, down to "
                "the present it has played the part of a transport hub "
                "linking the capital area with the 경상 region and the 전라 "
                "region."),
        PARAGRAPH("충청 지역은 서쪽으로 바다와 만나고 동쪽으로는 경상도, 남쪽으로는 전라도와 "
                  "{맞닿아|맞닿다} 있다. 그리고 동북쪽으로는 강원도, 북쪽으로는 경기도 지역과 {닿아|닿다} "
                  "있다. 충청 지역은 한국의 중간 부분에 있어서 {한양}(지금의 서울)이 {수도}였던 "
                  "{조선 시대}부터 지금까지 {수도권}과 경상 지역, 전라 지역을 {이어주는|이어주다} "
                  "{교통}의 {중심지} {역할}을 하고 있다."),
        FIGURE("충청 지역의 위치", image="location-map.jpg",
               alt="An outline map of South Korea with the 충청 region, in "
                   "the middle of the country, coloured blue"),

        HEADING(2, "충청도", translation=
                "충청도" "\n\n"
                "The 충청 region is the region that takes in 충청남도, 충청북도, "
                "대전광역시 and 세종특별자치시. The name 충청도 was taken from "
                "the first characters of 충주 and 청주, which were the large "
                "towns of this region in the past. 충청남도 was the central "
                "region of 백제 in the Three Kingdoms period. In 공주 and 부여, "
                "which were capitals of 백제, a great many pieces of 백제 "
                "cultural heritage can be found. 충청북도 is the only one of "
                "Korea’s nine provinces that does not touch the sea. It has "
                "청주, with an international airport and the KTX 오송 station, "
                "충주, with the lake 충주호, and others."),
        GLOSSARY(("도읍지", "(옛날에) 한 나라의 수도인 곳", "도읍지",
                  dict(en="(in the old days) the place that is a country’s "
                          "capital"))),
        PARAGRAPH("충청 지역은 충청남도, 충청북도, {대전광역시}, {세종특별자치시}를 {포함하는|포함하다} "
                  "지역이다. {충청도}의 이름은 과거에 이 지역의 큰 도시였던 충주와 청주의 {앞글자}에서 "
                  "{따왔다|따오다}. 충청남도는 {삼국 시대}에 {백제}의 중심 지역이었다. 백제의 "
                  "{도읍지}였던 공주와 부여에서는 {수많은|수많다} 백제 {문화유산}을 "
                  "{찾아볼|찾아보다} 수 있다. 충청북도는 한국의 9개 도 중에서 {유일하게|유일하다} "
                  "바다와 {접하지|접하다} 않는 지역이다. {국제공항}과 KTX 오송역이 있는 청주, "
                  "{충주호}가 있는 충주 등이 있다."),

        HEADING(2, "세종특별자치시", translation=
                "세종특별자치시" "\n\n"
                "세종특별자치시 is a city that was created in order to solve "
                "the problems of the balanced development of the national "
                "territory and the concentration of population in the "
                "capital area. Central administrative bodies such as the "
                "Office of the Prime Minister, the Ministry of Economy and "
                "Finance, the Ministry of Education and the Ministry of "
                "Employment and Labour, and research bodies, are located "
                "there, so it is in charge of part of the state’s "
                "administrative functions. 세종특별자치시 is expected to play "
                "the part of a new centre for the 충청 region."),
        PARAGRAPH("세종특별자치시는 {국토}의 {균형} 발전과 수도권의 인구 {집중}을 {해결하기|해결하다} "
                  "위하여 만들어진 도시이다. {국무총리실}, {기획재정부}, 교육부, {고용노동부} 등 중앙 "
                  "{행정} {기관}과 연구 기관이 {위치하고|위치하다} 있어서 국가 행정 {기능}의 일부를 "
                  "{담당하고|담당하다} 있다. 세종특별자치시는 충청 지역의 새로운 중심지 역할을 할 것으로 "
                  "{기대되고|기대되다} 있다."),
        FIGURE("세종특별자치시", image="sejong.jpg",
               alt="A view over a lake and parkland towards a large "
                   "building, with tower blocks in the distance"),

        HEADING(2, "대전광역시", translation=
                "대전광역시" "\n\n"
                "대전광역시, together with 세종특별자치시, is a city that "
                "represents the 충청 region. The 대덕 research complex, built "
                "from 1974 on, established 대전 as a city of science. The "
                "World Science Expo was held in 대전광역시 in 1993, and every "
                "October the 대전 Science Festival takes place."),
        PARAGRAPH("대전광역시는 세종특별자치시와 함께 충청 지역을 {대표하는|대표하다} 도시이다. 1974년부터 "
                  "만들어진 대덕연구 {단지}는 대전을 과학 도시로 {자리 잡게|자리 잡다} 했다. "
                  "대전광역시에서는 1993년 세계 과학 엑스포가 {개최되었고|개최되다} 매년 10월에는 대전 "
                  "사이언스 페스티벌이 열리고 있다."),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "정도전과 도담삼봉", translation=
                "정도전 and 도담삼봉" "\n\n"
                "‘단양 팔경’, in 단양 in 충청북도, means the places that have "
                "eight beautiful views. The one counted first among the 단양 "
                "팔경 is 도담삼봉. 도담삼봉 is an island made up of three peaks, "
                "in 도담리 in 단양읍. 도담삼봉 is famous for the story about "
                "정도전, the scholar who helped 이성계 when he founded 조선. "
                "정도전 was so fond of 도담삼봉 that he built a pavilion (a "
                "house built for resting in a place with a fine view) on the "
                "peak in the middle and would also recite poems there. "
                "정도전’s 호 (another name besides one’s original name) is "
                "삼봉, and this was taken from 도담삼봉."),
        PARAGRAPH("충청북도 단양에 있는 ‘{단양 팔경}’은 여덟 가지의 아름다운 {경치}를 가진 곳을 말한다. "
                  "단양 팔경 중 첫 번째로 {꼽히는|꼽히다} 것이 {도담삼봉}이다. 도담삼봉은 단양읍 "
                  "도담리에 있는 세 개의 {봉우리}로 된 섬이다. 도담삼봉은 {이성계}가 조선을 세울 때 "
                  "그를 도왔던 {학자} {정도전}에 관한 이야기로 유명하다. 정도전은 도담삼봉을 무척 "
                  "좋아해서 중앙에 있는 봉우리에 {정자}(경치가 좋은 곳에 휴식을 위해 지은 집)를 짓고 "
                  "시를 {읊기도|읊다} 했다. 정도전의 {호}(본래 이름 외에 또 다른 이름)는 삼봉인데 "
                  "이는 도담삼봉에서 따온 것이다."),
        FIGURE("도담삼봉", image="dodamsambong.jpg",
               alt="Three rocky peaks rising out of a river, the middle one "
                   "with a small pavilion on it"),

        SECTION("part", "02 충청 지역의 관광 명소와 축제에는 무엇이 있을까?"),
        HEADING(2, "충청 지역의 {명소}와 축제", translation=
                "Sights and festivals of the 충청 region"),
        GLOSSARY(("왕릉", "임금의 무덤", "왕릉",
                  dict(en="the tomb of a king")),
                 ("명승지", "경치가 좋아서 유명한 곳", "명승지",
                  dict(en="a place famous for its fine scenery")),
                 ("진흙", "빛깔이 붉고 물기가 있어 잘 들러붙는 흙", "진흙",
                  dict(en="earth that is reddish in colour, holds moisture "
                          "and sticks well"))),
        FIGURE("충청 지역의 명소와 축제", image="sights-map.jpg", wide=True,
               alt="A map of the 충청 region divided into its cities and "
                   "counties, with eight call-out boxes naming sights (red) "
                   "and festivals (blue) and lines to the places they "
                   "belong to"),
        LABELS("태안", "서산", "당진", "아산", "천안", "예산", "홍성", "청양", "공주",
               "보령", "부여", "서천", "논산", "금산", "세종특별자치시", "대전광역시",
               "진천", "음성", "충주", "제천", "단양", "증평", "괴산", "청주", "보은",
               "옥천", "영동"),
        TABLE([["{태안반도}", "{해수욕장}과 자연 {휴양림}이 유명한 곳"],
               ["보령 머드축제(7월)", "머드({진흙})를 이용하여 {각종} 놀이를 즐기는 축제"],
               ["공주 무령{왕릉}", "백제 제25대 {무령왕}과 {왕비}의 {능}"],
               ["부여 부소산성", "백제시대의 {산성}"],
               ["백제문화제(9~10월)", "백제 문화를 {되돌아보는|되돌아보다} {종합예술제}"],
               ["금산 인삼축제(10월)", "{인삼}과 {관련된|관련되다} 여러 가지 체험을 할 수 있는 건강축제"],
               ["대전 사이언스 페스티벌(10월)", "과학과 예술 문화가 함께하는 대전 최고의 {행사}"],
               ["단양 8경", "충청북도 단양군에 있는 여덟 곳의 {명승지}"]],
              en=[["The 태안 peninsula",
                   "a place famous for its bathing beaches and its natural "
                   "recreation forests"],
                  ["보령 Mud Festival (July)",
                   "a festival where people enjoy all kinds of games using "
                   "mud (진흙)"],
                  ["The tomb of King 무령 at 공주",
                   "the tomb of 무령왕, the 25th king of 백제, and his queen"],
                  ["부소산성 at 부여", "a mountain fortress of the 백제 period"],
                  ["백제 Cultural Festival (September–October)",
                   "a festival of all the arts that looks back on the "
                   "culture of 백제"],
                  ["금산 Ginseng Festival (October)",
                   "a health festival where one can try many kinds of "
                   "activity to do with ginseng"],
                  ["대전 Science Festival (October)",
                   "대전’s finest event, where science and the arts and "
                   "culture come together"],
                  ["The eight views of 단양",
                   "eight scenic spots in 단양군, 충청북도"]]),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "대통령의 별장, 청남대에 가볼까요?", translation=
                "Shall we go to 청남대, the president’s villa?" "\n\n"
                "청남대 is located in 청주시 in 충청북도, and is a place that was "
                "used as the president’s villa for some twenty years. Since "
                "President 노무현 handed its ownership over to 충청북도 in 2003 "
                "its function as a presidential villa has gone, and now, "
                "opened to the general public, it has become a popular "
                "tourist site. Various cultural events are held there too. "
                "The approach road to 청남대, famous also as a filming "
                "location for television dramas, is a place where one can "
                "feel the beauty of nature. Entry by car is limited to 500 "
                "vehicles a day, so if you mean to go to 청남대 it is best to "
                "book in advance on the website before you go. (Website: "
                "http://chnam.chungbuk.go.kr/)"),
        PARAGRAPH("{청남대}는 충청북도 청주시에 위치하고 있으며, 20여 년간 대통령의 {별장}으로 "
                  "사용되었던 곳이다. 2003년에 노무현 대통령이 {소유권}을 충청북도에 {넘긴|넘기다} "
                  "뒤로는 대통령 별장으로서의 기능은 {사라졌고|사라지다}, 현재는 {일반인}에게 "
                  "{개방되면서|개방되다} 인기 있는 {관광지}가 되었다. 다양한 문화 행사가 열리기도 한다. "
                  "드라마 {촬영지}로도 유명한 청남대 {진입로}는 아름다운 자연을 느낄 수 있는 곳이다. "
                  "{승용차} {입장}을 하루 500대로 {제한하고|제한하다} 있으니 청남대에 가려면 "
                  "{누리집}에서 미리 예약을 하고 가는 것이 좋다.(누리집: "
                  "http://chnam.chungbuk.go.kr/)"),
        FIGURE("청남대", image="cheongnamdae.jpg",
               alt="A long, low two-storey building behind a wide lawn"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 충청 지역의 모습은 어떠할까?"),
        BULLET("충청 지역은 수도권과 경상 지역, 전라 지역을 이어주는 ( 교통 )의 중심지로서의 역할을 "
               "하고 있다."),
        BULLET("충청도에는 ( 백제 )의 도읍지였던 공주와 부여가 있어 많은 문화유산을 찾아볼 수 있다."),
        BULLET("( 세종특별자치시 )는 국토의 균형 발전과 수도권의 인구 집중을 해결하기 위하여 "
               "만들어진 도시이다."),
        BULLET("대전광역시는 대덕연구단지가 있는 곳으로 ( 과학 ) 기술 발전에 중요한 역할을 담당하는 "
               "도시이다."),
        HEADING(3, "02 충청지역의 관광 명소와 축제에는 무엇이 있을까?"),
        BULLET("( 보령 )에서는 진흙을 이용한 머드 축제가 열린다."),
        BULLET("( 대전 )에서는 과학과 예술 문화가 함께하는 사이언스 페스티벌이 열린다."),
        BULLET("충청남도 공주와 부여에서는 역사·문화 축제인 ( 백제문화제 )가 열린다."),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[꽃이 떨어진 절벽, 낙화암(落花岩)의 전설]", translation=
                "The cliff where the flowers fell: the legend of 낙화암 "
                "(落花岩)" "\n\n"
                "낙화암 is a rock on 부소산, beside the 백마강 in 부여군, "
                "충청남도. It is a place of which the legend is handed down "
                "that, in the 백제 period, when the allied army of 신라 and "
                "the 당 dynasty of China occupied the capital of 백제, the "
                "royal concubines (women the king keeps and lives with "
                "besides the queen) and the court ladies (women who serve "
                "the king and queen in the palace) of 의자왕, who was the king "
                "of 백제, jumped from 낙화암. 부소산성, where 낙화암 stands, is "
                "part of the 백제 Historic Areas inscribed as World Cultural "
                "Heritage. And 고란사, on the cliff at the edge of the 백마강 "
                "below 낙화암, is a temple built in 1028 (the 19th year of "
                "현종 of 고려) to console the souls of the court ladies said "
                "to have died at 낙화암 when 백제 fell."),
        PARAGRAPH("{낙화암}은 충청남도 부여군 {백마강}변의 부소산에 있는 바위이다. 백제 시대에 신라와 "
                  "중국 {당나라}의 {연합군}이 백제의 도읍지를 {점령하자|점령하다} 백제의 왕이었던 "
                  "{의자왕}의 {후궁}(왕비 외에 왕이 {데리고|데리다} 사는 여인)과 {궁녀}({궁궐}에서 "
                  "왕과 왕비를 돕는 여인)들이 낙화암에서 {뛰어내렸다는|뛰어내리다} {전설}이 "
                  "{전해지는|전해지다} 곳이다. 낙화암이 있는 부소산성은 {세계문화유산}으로 "
                  "{등재된|등재되다} {백제역사유적지구}이다. 그리고 낙화암 아래 백마강가 {절벽}에 있는 "
                  "{고란사}는 백제가 {멸망할|멸망하다} 때 낙화암에서 죽었다고 하는 궁녀들의 {영혼}을 "
                  "{위로하기|위로하다} 위하여 1028년(고려 현종 19년)에 지어진 절이다."),
        FIGURE("낙화암", image="nakhwaam.jpg",
               alt="A wooded hill with a bare rock face rising straight out "
                   "of a river"),
        PARAGRAPH("★ 자신의 고향 나라 또는 지역에 {전해 내려오는|전해 내려오다} 전설에 대해 이야기해 "
                  "봅시다.",
                  "Talk about a legend handed down in your home country or "
                  "region."),
    ],

    extraAnnotations={
        "축제": dict(
            hanja="祝祭", meaning="a festival",
            characters=[("祝", "축", "to celebrate — as in 축하"),
                        ("祭", "제", "a rite, a festival — as in 제사, 문화제")],
        ),
        "체험하다": dict(
            hanja="體驗하다", meaning="to experience, to try for oneself",
            characters=[("體", "체", "the body — as in 신체, 단체"),
                        ("驗", "험", "to test — as in 경험, 시험")],
            surfaces=["체험해"],
        ),
        "맞닿다": dict(
            meaning="to touch each other, to border on",
            notes=["맞- “facing each other” on 닿다 “to touch”. 전라도와 맞닿아 "
                   "있다 “it borders 전라도”."],
            surfaces=["맞닿아"],
        ),
        "닿다": dict(
            meaning="to touch, to reach",
            surfaces=["닿아"],
        ),
        "한양": dict(
            hanja="漢陽", meaning="한양, the old name of Seoul",
            characters=[("漢", "한", "the 한 river — as in 한강"),
                        ("陽", "양", "the sunny side — as in 태양")],
            notes=["The capital of 조선."],
        ),
        "수도": dict(
            hanja="首都", meaning="a capital city",
            characters=[("首", "수", "the head, the first — as in 수석"),
                        ("都", "도", "a capital, a city — as in 도시, 도읍지")],
        ),
        "조선 시대": dict(
            hanja="朝鮮時代", meaning="the 조선 period (1392–1910)",
            characters=[("朝鮮", "조선", "Joseon — 朝 morning, 鮮 fresh"),
                        ("時代", "시대", "a period, an age — 時 time, "
                                         "代 a generation")],
        ),
        "수도권": dict(
            hanja="首都圈", meaning="the capital area (Seoul, 인천 and 경기도)",
            characters=[("首都", "수도", "a capital city"),
                        ("圈", "권", "a sphere, a zone — as in 문화권")],
        ),
        "이어주다": dict(
            meaning="to link, to join up",
            notes=["잇다 “to join” with 주다; the page prints it closed up."],
            surfaces=["이어주는"],
        ),
        "교통": dict(
            hanja="交通", meaning="transport, traffic",
            characters=[("交", "교", "to cross, to exchange — as in 교류, 외교"),
                        ("通", "통", "to pass through — as in 통신, 통과")],
        ),
        "중심지": dict(
            hanja="中心地", meaning="a centre, a hub",
            characters=[("中", "중", "the middle — as in 집중, 중앙"),
                        ("心", "심", "the heart — as in 관심"),
                        ("地", "지", "land, a place — as in 도읍지, 관광지")],
        ),
        "역할": dict(
            hanja="役割", meaning="a role, a part",
            characters=[("役", "역", "a duty, service"),
                        ("割", "할", "to divide — as in 할인")],
            notes=["역할을 하다 “to play a part”."],
        ),
        "대전광역시": dict(
            hanja="大田廣域市", meaning="대전 Metropolitan City",
            characters=[("大田", "대전", "Daejeon — 大 great, 田 a field"),
                        ("廣域", "광역", "a wide area — 廣 wide, 域 a region"),
                        ("市", "시", "a city — as in 도시, 시장")],
        ),
        "세종특별자치시": dict(
            hanja="世宗特別自治市",
            meaning="세종 Special Self-Governing City",
            characters=[("世宗", "세종", "Sejong, after the king"),
                        ("特別", "특별", "special — 特 special, 別 separate"),
                        ("自治", "자치", "self-government — 自 self, "
                                         "治 to govern"),
                        ("市", "시", "a city")],
        ),
        "포함하다": dict(
            hanja="包含하다", meaning="to include, to take in",
            characters=[("包", "포", "to wrap — as in 포장"),
                        ("含", "함", "to hold in")],
            surfaces=["포함하는"],
        ),
        "충청도": dict(
            hanja="忠淸道", meaning="충청도, the 충청 provinces",
            characters=[("忠", "충", "loyal — the 충 of 충주 (忠州)"),
                        ("淸", "청", "clear — the 청 of 청주 (淸州)"),
                        ("道", "도", "a province — as in 경기도, 강원도")],
        ),
        "앞글자": dict(
            hanja="앞글字", meaning="the first character (of a word)",
            characters=[("字", "자", "a character, a letter — as in 한자, 문자")],
            notes=["앞 “front” and 글자 “a character”."],
        ),
        "따오다": dict(
            meaning="to take (a name, a phrase) from somewhere",
            notes=["따다 “to pick” with 오다. The 알아두면 좋아요 has 도담삼봉에서 "
                   "따온 것이다."],
            surfaces=["따왔다"],
        ),
        "삼국 시대": dict(
            hanja="三國時代", meaning="the Three Kingdoms period",
            characters=[("三", "삼", "three"),
                        ("國", "국", "a country — as in 한국, 국토"),
                        ("時代", "시대", "a period, an age")],
            notes=["The age of 고구려, 백제 and 신라; chapter 39."],
        ),
        "백제": dict(
            hanja="百濟", meaning="백제 (18 BC–660)",
            characters=[("百", "백", "a hundred"),
                        ("濟", "제", "to cross over, to help — as in 경제")],
            notes=["Its later capitals were 웅진 (공주) and 사비 (부여)."],
        ),
        "도읍지": dict(
            hanja="都邑地", meaning="a capital (of an old kingdom)",
            characters=[("都", "도", "a capital, a city — as in 수도, 도시"),
                        ("邑", "읍", "a town — as in 단양읍"),
                        ("地", "지", "land, a place — as in 중심지")],
        ),
        "수많다": dict(
            hanja="數많다", meaning="to be numerous, a great many",
            characters=[("數", "수", "a number — as in 수학, 다수")],
            surfaces=["수많은"],
        ),
        "문화유산": dict(
            hanja="文化遺産", meaning="cultural heritage",
            characters=[("文化", "문화", "culture — 文 writing, 化 to become"),
                        ("遺産", "유산", "an inheritance, a legacy — 遺 to "
                                         "leave behind, 産 property")],
        ),
        "찾아보다": dict(
            meaning="to look for, to find",
            surfaces=["찾아볼"],
        ),
        "유일하다": dict(
            hanja="唯一하다", meaning="to be the only one",
            characters=[("唯", "유", "only"),
                        ("一", "일", "one — as in 통일")],
            surfaces=["유일하게"],
        ),
        "접하다": dict(
            hanja="接하다", meaning="to touch, to adjoin",
            characters=[("接", "접", "to touch, to join — as in 직접, 접촉")],
            surfaces=["접하지"],
        ),
        "국제공항": dict(
            hanja="國際空港", meaning="an international airport",
            characters=[("國際", "국제", "international — 國 a country, "
                                         "際 between"),
                        ("空港", "공항", "an airport — 空 the sky, "
                                         "港 a harbour")],
        ),
        "충주호": dict(
            hanja="忠州湖", meaning="충주호, the lake at 충주",
            characters=[("忠州", "충주", "Chungju"),
                        ("湖", "호", "a lake — as in 호수")],
        ),
        "국토": dict(
            hanja="國土", meaning="the national territory, the land",
            characters=[("國", "국", "a country — as in 국가, 국제"),
                        ("土", "토", "soil, land — as in 토지, 영토")],
        ),
        "균형": dict(
            hanja="均衡", meaning="balance",
            characters=[("均", "균", "even — as in 평균"),
                        ("衡", "형", "a balance, scales")],
            notes=["국토의 균형 발전 “balanced development of the country”."],
        ),
        "집중": dict(
            hanja="集中", meaning="concentration",
            characters=[("集", "집", "to gather — as in 모집, 집단"),
                        ("中", "중", "the middle — as in 중심지")],
        ),
        "해결하다": dict(
            hanja="解決하다", meaning="to solve, to resolve",
            characters=[("解", "해", "to undo, to solve — as in 이해, 해석"),
                        ("決", "결", "to decide — as in 결정")],
            surfaces=["해결하기"],
        ),
        "국무총리실": dict(
            hanja="國務總理室", meaning="the Office of the Prime Minister",
            characters=[("國務", "국무", "affairs of state"),
                        ("總理", "총리", "the prime minister — 總 all, "
                                         "理 to manage"),
                        ("室", "실", "a room, an office — as in 교실")],
        ),
        "기획재정부": dict(
            hanja="企劃財政部", meaning="the Ministry of Economy and Finance",
            characters=[("企劃", "기획", "planning"),
                        ("財政", "재정", "public finance"),
                        ("部", "부", "a ministry — as in 교육부")],
        ),
        "고용노동부": dict(
            hanja="雇用勞動部", meaning="the Ministry of Employment and Labour",
            characters=[("雇用", "고용", "employment"),
                        ("勞動", "노동", "labour"),
                        ("部", "부", "a ministry — as in 교육부")],
        ),
        "행정": dict(
            hanja="行政", meaning="administration",
            characters=[("行", "행", "to carry out — as in 행사, 실행"),
                        ("政", "정", "government — as in 정부, 정치")],
        ),
        "기관": dict(
            hanja="機關", meaning="a body, an institution",
            characters=[("機", "기", "a mechanism — as in 기능, 기회"),
                        ("關", "관", "a gate, a connection — as in 관련, 관계")],
        ),
        "위치하다": dict(
            hanja="位置하다", meaning="to be located",
            characters=[("位", "위", "a position — as in 지위"),
                        ("置", "치", "to place — as in 설치, 조치")],
            surfaces=["위치하고"],
        ),
        "기능": dict(
            hanja="機能", meaning="a function",
            characters=[("機", "기", "a mechanism — as in 기관"),
                        ("能", "능", "ability — as in 능력, 가능")],
        ),
        "담당하다": dict(
            hanja="擔當하다", meaning="to be in charge of",
            characters=[("擔", "담", "to shoulder — as in 부담"),
                        ("當", "당", "to take on — as in 해당, 당연")],
            surfaces=["담당하고"],
        ),
        "기대되다": dict(
            hanja="期待되다", meaning="to be expected, to be looked forward to",
            characters=[("期", "기", "to expect, a period — as in 기간"),
                        ("待", "대", "to wait — as in 대기, 초대")],
            surfaces=["기대되고"],
        ),
        "대표하다": dict(
            hanja="代表하다", meaning="to represent",
            characters=[("代", "대", "in place of — as in 시대, 대신"),
                        ("表", "표", "to show, the surface — as in 발표, 표현")],
            surfaces=["대표하는"],
        ),
        "단지": dict(
            hanja="團地", meaning="a complex, an estate",
            characters=[("團", "단", "a group — as in 단체"),
                        ("地", "지", "land — as in 토지")],
            notes=["대덕연구 단지 “the 대덕 research complex”; the review on "
                   "p. 245 prints it closed up, 대덕연구단지. 아파트 단지 “a "
                   "housing estate”."],
        ),
        "자리 잡다": dict(
            meaning="to settle, to become established",
            notes=["대전을 과학 도시로 자리 잡게 했다 “it established 대전 as a "
                   "city of science”."],
            surfaces=["자리 잡게"],
        ),
        "개최되다": dict(
            hanja="開催되다", meaning="to be held (of an event)",
            characters=[("開", "개", "to open — as in 개방, 공개"),
                        ("催", "최", "to urge, to hold")],
            surfaces=["개최되었고"],
        ),
        "단양 팔경": dict(
            hanja="丹陽八景", meaning="the eight views of 단양",
            characters=[("丹陽", "단양", "Danyang"),
                        ("八", "팔", "eight"),
                        ("景", "경", "a view — as in 경치, 풍경")],
            notes=["The box on the map on p. 244 writes it with a figure, "
                   "단양 8경."],
        ),
        "경치": dict(
            hanja="景致", meaning="scenery, a view",
            characters=[("景", "경", "a view — as in 풍경, 팔경"),
                        ("致", "치", "to bring about; charm — as in 일치")],
        ),
        "꼽히다": dict(
            meaning="to be counted, to be ranked (as)",
            notes=["The passive of 꼽다 “to count on one’s fingers”. 첫 번째로 "
                   "꼽히다 “to be counted first”."],
            surfaces=["꼽히는"],
        ),
        "도담삼봉": dict(
            hanja="島潭三峰", meaning="도담삼봉, the three peaks in the river "
                                    "at 단양",
            characters=[("島", "도", "an island — as in 반도"),
                        ("潭", "담", "a deep pool"),
                        ("三", "삼", "three"),
                        ("峰", "봉", "a peak — as in 봉우리")],
        ),
        "봉우리": dict(
            meaning="a peak",
            notes=["Short for 산봉우리; the 봉 is 峰."],
        ),
        "이성계": dict(
            hanja="李成桂", meaning="Yi Seong-gye (1335–1408)",
            notes=["The founder and first king, 태조, of 조선."],
        ),
        "학자": dict(
            hanja="學者", meaning="a scholar",
            characters=[("學", "학", "to learn — as in 학교, 과학"),
                        ("者", "자", "a person — as in 기자")],
        ),
        "정도전": dict(
            hanja="鄭道傳", meaning="Jeong Do-jeon (1342–1398)",
            notes=["The scholar and statesman who laid out the institutions "
                   "of 조선; his 호 was 삼봉 (三峰)."],
        ),
        "정자": dict(
            hanja="亭子", meaning="a pavilion",
            characters=[("亭", "정", "a pavilion"),
                        ("子", "자", "a suffix for things — as in 의자, 모자")],
        ),
        "읊다": dict(
            meaning="to recite (a poem)",
            notes=["Said [읍따]. 시를 읊다 “to recite a poem”."],
            surfaces=["읊기도"],
        ),
        "호": dict(
            hanja="號", meaning="a pen name, a literary name",
            characters=[("號", "호", "a name, a number — as in 번호, 신호")],
        ),
        "명소": dict(
            hanja="名所", meaning="a famous place, a sight",
            characters=[("名", "명", "a name, famous — as in 유명, 명승지"),
                        ("所", "소", "a place — as in 장소")],
            notes=["관광 명소 “a tourist sight”."],
        ),
        "태안반도": dict(
            hanja="泰安半島", meaning="the 태안 peninsula",
            characters=[("泰安", "태안", "Taean"),
                        ("半", "반", "half — as in 절반"),
                        ("島", "도", "an island — as in 독도")],
        ),
        "해수욕장": dict(
            hanja="海水浴場", meaning="a bathing beach",
            characters=[("海水", "해수", "sea water — 海 the sea, 水 water"),
                        ("浴", "욕", "to bathe — as in 목욕"),
                        ("場", "장", "a place — as in 시장, 운동장")],
        ),
        "휴양림": dict(
            hanja="休養林", meaning="a recreation forest",
            characters=[("休", "휴", "to rest — as in 휴식, 휴일"),
                        ("養", "양", "to nourish — as in 양육, 영양"),
                        ("林", "림", "a forest — as in 산림")],
        ),
        "진흙": dict(
            meaning="mud, clay",
            notes=["흙 “earth, soil”. The festival itself uses the loanword "
                   "머드."],
        ),
        "각종": dict(
            hanja="各種", meaning="all kinds of",
            characters=[("各", "각", "each — as in 각각, 각자"),
                        ("種", "종", "a kind — as in 종류")],
        ),
        "왕릉": dict(
            hanja="王陵", meaning="a royal tomb",
            characters=[("王", "왕", "a king — as in 왕비, 무령왕"),
                        ("陵", "릉", "a royal tomb, a mound")],
        ),
        "무령왕": dict(
            hanja="武寧王", meaning="King 무령 of 백제 (reigned 501–523)",
            notes=["His tomb at 공주 was found untouched in 1971."],
        ),
        "왕비": dict(
            hanja="王妃", meaning="a queen, a king’s consort",
            characters=[("王", "왕", "a king"),
                        ("妃", "비", "a consort")],
        ),
        "능": dict(
            hanja="陵", meaning="a royal tomb",
            characters=[("陵", "능", "a royal tomb — the 릉 of 왕릉")],
        ),
        "산성": dict(
            hanja="山城", meaning="a mountain fortress",
            characters=[("山", "산", "a mountain"),
                        ("城", "성", "a fortress, a walled town")],
        ),
        "되돌아보다": dict(
            meaning="to look back on",
            surfaces=["되돌아보는"],
        ),
        "종합예술제": dict(
            hanja="綜合藝術祭", meaning="a festival of all the arts",
            characters=[("綜合", "종합", "putting together, comprehensive"),
                        ("藝術", "예술", "the arts — 藝 an art, 術 a skill"),
                        ("祭", "제", "a festival — as in 축제, 문화제")],
        ),
        "인삼": dict(
            hanja="人蔘", meaning="ginseng",
            characters=[("人", "인", "a person"),
                        ("蔘", "삼", "ginseng — as in 홍삼")],
            notes=["So called because the root is shaped like a person."],
        ),
        "관련되다": dict(
            hanja="關聯되다", meaning="to be connected with",
            characters=[("關", "관", "a connection — as in 관계, 기관"),
                        ("聯", "련", "to link — as in 연합군")],
            surfaces=["관련된"],
        ),
        "행사": dict(
            hanja="行事", meaning="an event",
            characters=[("行", "행", "to carry out — as in 행정"),
                        ("事", "사", "a matter — as in 공사, 사건")],
        ),
        "명승지": dict(
            hanja="名勝地", meaning="a scenic spot",
            characters=[("名", "명", "a name, famous — as in 명소, 유명"),
                        ("勝", "승", "to excel, to win — as in 승리"),
                        ("地", "지", "land, a place — as in 관광지")],
        ),
        "청남대": dict(
            hanja="靑南臺", meaning="청남대, the former presidential villa",
            characters=[("靑", "청", "blue — the 청 of 청와대"),
                        ("南", "남", "south — as in 남쪽"),
                        ("臺", "대", "a terrace, a tall building — as in 청와대")],
            notes=["“The 청와대 of the south”."],
        ),
        "별장": dict(
            hanja="別莊", meaning="a villa, a country house",
            characters=[("別", "별", "separate — as in 특별, 구별"),
                        ("莊", "장", "a manor, a villa")],
        ),
        "소유권": dict(
            hanja="所有權", meaning="ownership",
            characters=[("所有", "소유", "possession — 所 that which, "
                                         "有 to have"),
                        ("權", "권", "a right — as in 권리, 인권")],
        ),
        "넘기다": dict(
            meaning="to hand over",
            notes=["The causative of 넘다 “to cross over”."],
            surfaces=["넘긴"],
        ),
        "사라지다": dict(
            meaning="to disappear",
            surfaces=["사라졌고"],
        ),
        "일반인": dict(
            hanja="一般人", meaning="the general public, an ordinary person",
            characters=[("一般", "일반", "general, ordinary"),
                        ("人", "인", "a person")],
        ),
        "개방되다": dict(
            hanja="開放되다", meaning="to be opened (to the public)",
            characters=[("開", "개", "to open — as in 개최, 공개"),
                        ("放", "방", "to let go — as in 방송, 해방")],
            surfaces=["개방되면서"],
        ),
        "관광지": dict(
            hanja="觀光地", meaning="a tourist site",
            characters=[("觀光", "관광", "sightseeing — 觀 to look at, "
                                         "光 light"),
                        ("地", "지", "land, a place — as in 명승지, 촬영지")],
        ),
        "촬영지": dict(
            hanja="撮影地", meaning="a filming location",
            characters=[("撮", "촬", "to take (a picture)"),
                        ("影", "영", "a shadow, an image — as in 영화, 영향"),
                        ("地", "지", "land, a place — as in 관광지")],
        ),
        "진입로": dict(
            hanja="進入路", meaning="an approach road",
            characters=[("進", "진", "to advance — as in 진행"),
                        ("入", "입", "to enter — as in 입장, 입구"),
                        ("路", "로", "a road — as in 도로")],
        ),
        "승용차": dict(
            hanja="乘用車", meaning="a passenger car",
            characters=[("乘", "승", "to ride — as in 승객, 탑승"),
                        ("用", "용", "use — as in 이용, 사용"),
                        ("車", "차", "a vehicle — as in 자동차")],
        ),
        "입장": dict(
            hanja="入場", meaning="admission, entry",
            characters=[("入", "입", "to enter — as in 진입로, 입구"),
                        ("場", "장", "a place — as in 해수욕장")],
            notes=["Not 입장 (立場) “a standpoint”."],
        ),
        "제한하다": dict(
            hanja="制限하다", meaning="to limit, to restrict",
            characters=[("制", "제", "to restrain, a system — as in 제도"),
                        ("限", "한", "a limit — as in 한계, 기한")],
            surfaces=["제한하고"],
        ),
        "누리집": dict(
            meaning="a website",
            notes=["The native coinage for 홈페이지: 누리 “the world” and 집 "
                   "“a house”."],
        ),
        "낙화암": dict(
            hanja="落花岩", meaning="낙화암, “the rock of the falling flowers”",
            characters=[("落", "낙", "to fall — as in 탈락, 추락"),
                        ("花", "화", "a flower — as in 무궁화, 국화"),
                        ("岩", "암", "a rock — as in 암석")],
        ),
        "백마강": dict(
            hanja="白馬江", meaning="the 백마강, “White Horse River”",
            characters=[("白", "백", "white"),
                        ("馬", "마", "a horse"),
                        ("江", "강", "a river — as in 한강")],
            notes=["The name of the 금강 where it flows past 부여. 백마강변 "
                   "“the banks of the 백마강”, 백마강가 “the edge of the "
                   "백마강”."],
        ),
        "당나라": dict(
            hanja="唐나라", meaning="Tang China (618–907)",
            characters=[("唐", "당", "Tang")],
        ),
        "연합군": dict(
            hanja="聯合軍", meaning="an allied army",
            characters=[("聯合", "연합", "a union, an alliance — 聯 to link, "
                                         "合 to join"),
                        ("軍", "군", "an army — as in 군인")],
        ),
        "점령하다": dict(
            hanja="占領하다", meaning="to occupy, to capture",
            characters=[("占", "점", "to occupy — as in 독점"),
                        ("領", "령", "to hold, to command — as in 영토, 대통령")],
            surfaces=["점령하자"],
        ),
        "의자왕": dict(
            hanja="義慈王", meaning="King 의자 (reigned 641–660)",
            notes=["The last king of 백제."],
        ),
        "후궁": dict(
            hanja="後宮", meaning="a royal concubine",
            characters=[("後", "후", "behind, after — as in 이후"),
                        ("宮", "궁", "a palace — as in 궁궐, 궁녀")],
        ),
        "데리다": dict(
            meaning="to have (someone) with one",
            notes=["데리고 살다 “to keep and live with”."],
            surfaces=["데리고"],
        ),
        "궁녀": dict(
            hanja="宮女", meaning="a court lady, a palace woman",
            characters=[("宮", "궁", "a palace — as in 궁궐, 후궁"),
                        ("女", "녀", "a woman — as in 여자, 여인")],
        ),
        "궁궐": dict(
            hanja="宮闕", meaning="a royal palace",
            characters=[("宮", "궁", "a palace — as in 경복궁"),
                        ("闕", "궐", "a palace gate")],
        ),
        "뛰어내리다": dict(
            meaning="to jump down",
            surfaces=["뛰어내렸다는"],
        ),
        "전설": dict(
            hanja="傳說", meaning="a legend",
            characters=[("傳", "전", "to hand down — as in 전통, 전하다"),
                        ("說", "설", "a saying, a story — as in 소설, 설명")],
        ),
        "전해지다": dict(
            hanja="傳해지다", meaning="to be handed down, to be told",
            characters=[("傳", "전", "to hand down — as in 전설, 전통")],
            surfaces=["전해지는"],
        ),
        "세계문화유산": dict(
            hanja="世界文化遺産", meaning="World Cultural Heritage",
            characters=[("世界", "세계", "the world"),
                        ("文化", "문화", "culture"),
                        ("遺産", "유산", "an inheritance, a legacy")],
        ),
        "등재되다": dict(
            hanja="登載되다", meaning="to be inscribed, to be entered (on a list)",
            characters=[("登", "등", "to climb, to register — as in 등록, 등산"),
                        ("載", "재", "to carry, to record — as in 기재")],
            surfaces=["등재된"],
        ),
        "백제역사유적지구": dict(
            hanja="百濟歷史遺跡地區", meaning="the 백제 Historic Areas",
            characters=[("百濟", "백제", "Baekje"),
                        ("歷史", "역사", "history"),
                        ("遺跡", "유적", "remains, ruins — 遺 left behind, "
                                         "跡 traces"),
                        ("地區", "지구", "a district")],
            notes=["Eight sites in 공주, 부여 and 익산, inscribed by UNESCO in "
                   "2015."],
        ),
        "절벽": dict(
            hanja="絶壁", meaning="a cliff",
            characters=[("絶", "절", "to cut off — as in 거절"),
                        ("壁", "벽", "a wall")],
        ),
        "고란사": dict(
            hanja="皐蘭寺", meaning="고란사, the temple below 낙화암",
            characters=[("皐蘭", "고란", "the 고란초, a fern that grows on "
                                         "the cliff there"),
                        ("寺", "사", "a temple — as in 불국사")],
        ),
        "멸망하다": dict(
            hanja="滅亡하다", meaning="to fall, to be destroyed",
            characters=[("滅", "멸", "to destroy — as in 소멸"),
                        ("亡", "망", "to perish — as in 사망, 망하다")],
            surfaces=["멸망할"],
        ),
        "영혼": dict(
            hanja="靈魂", meaning="a soul, a spirit",
            characters=[("靈", "영", "a spirit"),
                        ("魂", "혼", "a soul")],
        ),
        "위로하다": dict(
            hanja="慰勞하다", meaning="to console, to comfort",
            characters=[("慰", "위", "to comfort"),
                        ("勞", "로", "toil — as in 노동, 근로")],
            surfaces=["위로하기"],
        ),
        "전해 내려오다": dict(
            meaning="to be handed down (through the generations)",
            notes=["전하다 “to pass on” with 내려오다 “to come down”."],
            surfaces=["전해 내려오는"],
        ),
    },

    extraNotes=[
        "The pictures on pp. 242-245 are cut from the photographs of the "
        "pages.",
        "Article 02 on p. 244 is a map with eight call-out boxes and no "
        "running text. The map is shown whole, followed by the names of the "
        "cities and counties printed on it and then by the boxes as a table, "
        "one row to a box: 충청남도 first, then 대전, then 충청북도. The book "
        "prints no such table.",
        "In the boxes the words explained in the margin (왕릉, 진흙, 명승지) "
        "carry an asterisk, as 도읍지 carries a red dot on p. 243; the marks "
        "are left out here.",
        "The review gaps on p. 245 are blank in the book; the answers are filled in from the answer key on p. 266. "
        "For the second part the key lists four answers, 단양 팔경, 보령, 대전 and 백제, "
        "but the page has only three gaps; 단양 팔경 matches none of them and is left out. "
        "The key gives the last answer as 백제; the festival is named in full, 백제문화제, "
        "as on the map on p. 244. "
        "Its second heading is printed 충청지역, closed up.",
    ],
)
