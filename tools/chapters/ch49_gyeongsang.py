# -*- coding: utf-8 -*-
"""Chapter 49 — The 경상 region.

Transcribed from the photos of pp. 250-253. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, TABLE, CELL,
               GLOSSARY)

CHAPTER = dict(
    number=49, slug="49-gyeongsang",
    unit="지리", title="경상 지역", titleEn="The 경상 region",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 경상 지역을 {대표하는|대표하다} 장소의 모습입니다.",
                  "Below are views of places that stand for the 경상 region."),
        FIGURE("부산 해운대", image="haeundae.jpg",
               alt="A curving city beach with tall towers behind it"),
        FIGURE("경주 역사유적지구", image="gyeongju.jpg",
               alt="The stone observatory 첨성대 standing on a lawn"),
        HEADING(4, "01 다음 장소 중에서 가장 가보고 싶은 곳은 어디입니까? 그 이유는 무엇입니까?",
                translation="Of these places, which would you most like to "
                            "visit? Why?"),
        FIGURE("안동 하회마을", image="hahoe.jpg",
               alt="The thatched and tiled roofs of a traditional village"),
        FIGURE("울산 조선소", image="shipyard-opener.jpg",
               alt="Large ships moored at a shipyard quay beside a crane"),
        HEADING(4, "02 다음의 장소를 보고 자신이 알고 있는 경상 지역의 정보를 이야기해 볼까요?",
                translation="Looking at these places, shall we talk about "
                            "what you know of the 경상 region?"),

        SECTION("goals", "학습목표"),
        BULLET("경상 지역의 위치, 자원, 산업에 대해 설명할 수 있다.", ordered=True,
               translation="Explain the location, resources and industries "
                           "of the 경상 region."),
        BULLET("경상 지역의 관광 명소와 축제에 관심을 가지고 참여할 수 있다.", ordered=True,
               translation="Take an interest in, and take part in, the "
                           "tourist sights and festivals of the 경상 region."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [[CELL("기본", down=2), CELL("역사", down=2),
                "39. 삼국시대와 남북국시대", "신라"],
               ["44. 한국의 문화 유산", "불교문화, 유교문화"]]),

        SECTION("part", "01 경상 지역의 모습은 어떠할까?"),
        HEADING(2, "경상 지역의 위치", translation=
                "Where the 경상 region lies" "\n\n"
                "The 경상 region lies in the south-east of Korea and is also "
                "called the 영남 region. To the north it borders 강원도, to the "
                "north-west 충청북도 and to the west 전라도. And to the east it "
                "faces the East Sea, to the south the South Sea."),
        PARAGRAPH("경상 지역은 한국의 {동남부}에 {위치하고|위치하다} 있고 {영남} 지역이라고도 "
                  "{불린다|불리다}. 북쪽으로는 강원도, 서북쪽으로는 충청북도, 서쪽으로는 전라도와 "
                  "{맞닿아|맞닿다} 있다. 그리고 동쪽으로는 {동해}, 남쪽으로는 {남해}를 "
                  "{마주하고|마주하다} 있다."),
        FIGURE("경상 지역의 위치", image="location.jpg",
               alt="A map of South Korea with the south-eastern region "
                   "coloured blue"),

        HEADING(2, "경상도", translation=
                "경상도" "\n\n"
                "The 경상 region is the area that takes in 경상남도 and "
                "경상북도, 대구광역시, 울산광역시 and 부산광역시. The name 경상도 "
                "was made by putting together the first letters of 경주 and "
                "상주, which were the big cities of this region in the past. "
                "Many industrial complexes making cars, ships, steel, "
                "machinery and so on have gone up in the 경상 region. "
                "Meanwhile, in 경상북도 a great deal of 신라’s Buddhist "
                "cultural heritage can be found around 경주, and of 조선’s "
                "Confucian cultural heritage around 안동. 독도, the island "
                "furthest to the right in Korea, belongs to 경상북도."),
        PARAGRAPH("경상 지역은 경상남도와 경상북도, {대구광역시}, 울산광역시, 부산광역시를 "
                  "{포함하는|포함하다} 지역이다. {경상도}는 과거에 이 지역의 큰 도시였던 경주와 상주의 "
                  "{앞글자}를 합하여 만들어졌다. 경상 지역에는 자동차, {조선|조선(造船)}, {철강}, 기계 "
                  "등을 만드는 {공업 단지}가 많이 {들어서|들어서다} 있다. 한편, 경상북도에서는 경주를 "
                  "중심으로 신라의 불교 {문화유산}을, 안동을 중심으로 조선의 유교 문화유산을 많이 찾아볼 "
                  "수 있다. 한국의 가장 오른쪽에 있는 섬인 {독도}는 경상북도에 {속한다|속하다}."),

        HEADING(2, "대구광역시", translation=
                "대구광역시" "\n\n"
                "대구광역시 sits in a basin whose surroundings are ringed by "
                "mountains. Being far from the sea as well, it tends to be "
                "hot compared with other regions. In the past the "
                "representative industry of 대구 was the textile industry, "
                "but recently it has been concentrating on car parts, the "
                "robot industry, the water industry and so on."),
        GLOSSARY(("분지", "주위가 더 높은 지형으로 둘러싸인 평지", "분지",
                  dict(en="flat land surrounded by higher terrain")),
                 ("물 산업", "인간의 삶에 꼭 필요한 깨끗한 물을 공급하기 위한 산업", "물 산업",
                  dict(en="the industry for supplying the clean water that "
                          "human life cannot do without"))),
        PARAGRAPH("대구광역시는 주변이 산으로 {둘러싸여|둘러싸이다} 있는 {분지}에 "
                  "{자리 잡고|자리 잡다} 있다. 바다에서도 멀리 떨어져 있어 다른 지역에 {비해|비하다} "
                  "더운 편이다. 과거에 대구의 대표적인 산업은 {섬유} 공업이었으나 최근에는 자동차 {부품}, "
                  "로봇 산업, {물 산업} 등에 {집중하고|집중하다} 있다."),
        FIGURE("분지", image="basin.jpg",
               alt="A cartoon of a sweating man lying in a hollow ringed by "
                   "mountains, with heat rising around him"),

        HEADING(2, "울산광역시", translation=
                "울산광역시" "\n\n"
                "울산광역시 is the largest city of heavy and chemical industry "
                "in Korea. In the late 1960s car and petrochemical "
                "industrial complexes appeared, and as shipyards appeared in "
                "the 1970s it grew into one of Korea’s representative "
                "industrial cities."),
        PARAGRAPH("울산광역시는 한국에서 가장 큰 {중화학 공업} 도시이다. 1960년대 후반에 자동차와 "
                  "{석유 화학} 공업 단지가 생겼고, 1970년대에 {조선소}가 생기면서 한국의 대표적인 공업 "
                  "도시로 {성장하였다|성장하다}."),
        FIGURE("울산 조선소", image="shipyard.jpg",
               alt="A harbour with cranes and a ship under construction, "
                   "seen from a hillside"),

        HEADING(2, "부산광역시", translation=
                "부산광역시" "\n\n"
                "부산 is the second-largest city in Korea and its number-one "
                "trading port. Because it borders the sea and is well placed "
                "for imports and exports, countless goods come in and go out "
                "through the port of 부산. The fishing industry has developed "
                "in 부산 too, and it has many famous bathing beaches such as "
                "해운대 and 광안리."),
        GLOSSARY(("해수욕장", "사람들이 바닷물에서 헤엄치고 놀 수 있도록 시설을 갖춘 바닷가", "해수욕장",
                  dict(en="a seashore fitted out with facilities so that "
                          "people can swim and play in the sea water"))),
        PARAGRAPH("부산은 한국에서 두 번째로 큰 도시이고 제1의 {무역항}이다. 바다와 {접해|접하다} 있어 "
                  "{수입}과 {수출}에 {유리하기|유리하다} 때문에 수많은 물품이 부산항을 통해 들어오고 "
                  "나간다. 부산은 {수산업}도 {발달했으며|발달하다} {해운대}, 광안리 등과 같이 유명한 "
                  "{해수욕장}도 많다."),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "경상도 음식 먹어 봤어요?", translation=
                "Have you tried the food of 경상도?" "\n\n"
                "경상도 is rich in the seafood produced in the East Sea and "
                "the South Sea. People there are so fond of eating fish that "
                "they call 물고기 (fish) simply 고기 (meat), and on the whole "
                "the food tends to be salty and spicy. In particular they "
                "enjoy dishes made by putting plenty of red pepper powder "
                "into seafood, and 아구찜, 가오리찜 and the like are famous. "
                "Besides these, the 식혜 of 안동, the 돼지 국밥 and 밀면 of "
                "부산, the 재첩국 of several parts of 경상도 and so on are "
                "widely known as well."),
        PARAGRAPH("경상도는 동해와 남해에서 {생산되는|생산되다} {해산물}이 {풍부하다}. 물고기를 고기라고 할 "
                  "정도로 생선을 {즐겨 먹고|즐겨 먹다} {대체로} 음식이 짜고 매운 편이다. 특히 해산물에 "
                  "{고춧가루}를 많이 넣어 만든 음식을 즐겨 먹는데 {아구찜}, {가오리찜} 등이 유명하다. "
                  "그 외에 안동의 {식혜}, 부산의 {돼지 국밥}과 {밀면}, 경상도 여러 지역의 {재첩국} "
                  "등도 널리 알려져 있다."),
        FIGURE("안동 식혜", image="sikhye.jpg",
               alt="Three white bowls on a dark table: one of reddish 식혜 "
                   "with a spoon, two of sweets"),

        SECTION("part", "02 경상 지역의 관광 명소와 축제에는 무엇이 있을까?"),
        HEADING(2, "경상 지역의 {명소}와 {축제}", translation=
                "Sights and festivals of the 경상 region"),
        GLOSSARY(("유등", "기름으로 켜는 등불", "유등",
                  dict(en="a lamp lit with oil")),
                 ("서원", "조선 시대에 선비들이 모여 학문을 토론하거나 뛰어난 학자 등에게 제사 지내던 곳",
                  "서원",
                  dict(en="a place where, in the 조선 period, scholars "
                          "gathered to debate learning or held rites for "
                          "outstanding scholars and the like")),
                 ("늪", "땅바닥이 진흙으로 우묵하고 깊게 파이고 항상 물이 많이 괴어 있는 곳", "늪",
                  dict(en="a place where the ground is hollowed deep in mud "
                          "and a great deal of water always stands")),
                 ("고분", "아주 먼 옛날에 만들어진 무덤", "고분",
                  dict(en="a tomb made in the very distant past")),
                 ("암각화", "바위에 새긴 그림", "암각화",
                  dict(en="a picture carved into rock")),
                 ("대첩", "크게 이김", "대첩",
                  dict(en="winning greatly"))),
        FIGURE("경상 지역의 명소와 축제", image="map.jpg", wide=True,
               alt="A map of the 경상 region divided into its cities and "
                   "counties, with boxes round the edge naming sights "
                   "(outlined in red) and festivals (outlined in blue), each "
                   "joined by a line to its place on the map"),
        TABLE([["영주 {부석사}", "신라시대에 지어진 절"],
               ["안동 국제{탈춤}페스티벌(9~10월)", "국내 최대 {전통문화} 콘텐츠 축제"],
               ["안동 도산서원", "{퇴계 이황}의 제자들이 지은 {서원}"],
               ["안동 {하회마을}", "조선시대 유교 문화를 알 수 있는 역사 마을"],
               ["영덕 {대게}축제(2월)", "매년 봄에 열리는 대게축제"],
               ["경주 {역사유적지구}", "{세계문화유산}"],
               ["경주 {불국사}와 {석굴암}", "신라의 불교문화유산"],
               ["경주 양동마을", "조선 시대 {양반}이 모여 살았던 곳. 세계문화유산"],
               ["대구 {치맥}페스티벌(7월)", "치킨과 맥주 축제"],
               ["합천 {해인사}", "고려의 {팔만대장경판}이 {보관되어|보관되다} 있는 절"],
               ["창녕 우포{늪}", "국내 최대의 자연 늪지"],
               ["울산 반구대 {암각화}", "바위그림, {선사시대} {유적}"],
               ["김해 대성동 {고분}", "{가야}의 유적지"],
               ["진주 남강 {유등} 축제(10월)", "전통적인 유등 놀이"],
               ["통영 한산{대첩}축제(8월)",
                "{이순신}의 {애국정신}과 {한산대첩}을 {기념하는|기념하다} 축제"],
               ["진해 {군항제}(4월)", "{벚꽃}과 {군악}의 만남"],
               ["부산국제{영화제}(10월)", "매년 10월에 열리는 아시아 최대의 영화제"],
               ["부산 해운대, 광안리", "해수욕장"],
               ["자갈치 {수산시장}", "{수산물} 시장"],
               ["남포동 국제시장", "{전통 시장}"]],
              en=[["부석사, 영주", "a temple built in the 신라 period"],
                  ["안동 International Mask Dance Festival (September–October)",
                   "the country’s largest festival of traditional-culture "
                   "content"],
                  ["도산서원, 안동", "a 서원 built by the pupils of 퇴계 이황"],
                  ["하회마을, 안동",
                   "a historic village where the Confucian culture of the "
                   "조선 period can be seen"],
                  ["영덕 Snow Crab Festival (February)",
                   "a snow crab festival held every spring"],
                  ["경주 Historic Areas", "World Cultural Heritage"],
                  ["불국사 and 석굴암, 경주",
                   "신라’s Buddhist cultural heritage"],
                  ["양동마을, 경주",
                   "a place where the 양반 of the 조선 period lived together. "
                   "World Cultural Heritage"],
                  ["대구 Chimac Festival (July)",
                   "a festival of fried chicken and beer"],
                  ["해인사, 합천",
                   "the temple where 고려’s 팔만대장경판 are kept"],
                  ["우포늪, 창녕", "the country’s largest natural wetland"],
                  ["반구대 rock carvings, 울산",
                   "pictures on rock, a prehistoric site"],
                  ["대성동 ancient tombs, 김해", "a historic site of 가야"],
                  ["진주 남강 Oil Lantern Festival (October)",
                   "the traditional pastime of floating oil lanterns"],
                  ["통영 한산대첩 Festival (August)",
                   "a festival commemorating 이순신’s patriotic spirit and "
                   "the great victory of 한산"],
                  ["진해 군항제, the Naval Port Festival (April)",
                   "cherry blossom meets military music"],
                  ["Busan International Film Festival (October)",
                   "the largest film festival in Asia, held every October"],
                  ["해운대 and 광안리, 부산", "bathing beaches"],
                  ["자갈치 fish market", "a seafood market"],
                  ["국제시장, 남포동", "a traditional market"]]),
        FIGURE("진주 남강 유등", image="yudeung.jpg",
               alt="Lit lanterns floating on a river at night below a "
                   "pavilion"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "경주에 가면 신라를 만날 수 있다", translation=
                "Go to 경주 and you can meet 신라" "\n\n"
                "경주 is the place that was the capital of 신라, a place that "
                "shows well the art and culture of 신라’s 1,000 years. "
                "Because outstanding Buddhist remains of the 신라 period such "
                "as 불국사 and 석굴암 are gathered there together with the "
                "remains of everyday life, the whole city has been "
                "designated UNESCO World Cultural Heritage. For this reason "
                "it used to be very popular as a place for school trips. "
                "불국사, 석굴암, 첨성대, 천마총, 안압지 and the 경주 National "
                "Museum, in and around the city of 경주, are the essential "
                "course of a trip to 경주. On top of that, as it borders the "
                "East Sea, if you go to the sea off 봉길리 you can also see "
                "문무대왕릉, the underwater tomb of 신라’s King 문무."),
        PARAGRAPH("경주는 신라의 수도였던 곳으로 신라 1,000년의 예술과 문화를 잘 보여주는 곳이다. 불국사, "
                  "석굴암 등 신라 시대의 뛰어난 불교 유적과 생활 유적이 모여 있어서 도시 전체가 유네스코 "
                  "세계문화유산으로 {지정되었다|지정되다}. 이런 이유로 예전에는 {수학여행지}로써 인기가 "
                  "많았다. 경주 시내에 있는 불국사, 석굴암, {첨성대}, {천마총}, {안압지}, 국립 경주 "
                  "박물관은 경주 여행의 {필수} 코스이다. {게다가} 동해와 접해 있어 봉길리 {앞바다}에 "
                  "가면 신라 {문무왕}의 {수중릉}인 문무대왕릉도 볼 수 있다."),
        FIGURE("석굴암 — 토함산 동쪽에 있는 통일신라 시대의 석굴 사원",
               image="seokguram.jpg",
               alt="A seated stone Buddha lit gold inside a dark grotto"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 경상 지역의 모습은 어떠할까?"),
        BULLET("경상 지역은 한국의 동남부에 위치하고 있으며 (        )지역이라고도 불린다."),
        BULLET("경상 지역에는 공업 단지가 많이 들어서 있고 (        )에서는 신라의 불교 문화유산을, "
               "안동에서는 조선의 유교 문화유산을 많이 찾아볼 수 있다."),
        BULLET("(                )는 분지 지형으로 다른 지역에 비해 더운 편이다."),
        BULLET("(                )는 한국에서 가장 큰 중화학 공업 도시이다."),
        BULLET("(                )는 한국에서 두 번째로 큰 도시이고 제1의 무역항이다."),
        HEADING(3, "02 경상 지역의 관광 명소와 축제에는 무엇이 있을까?"),
        BULLET("(                )에서는 매년 10월 아시아 최대의 국제 영화제가 열린다."),
        BULLET("합천 (        )에는 고려 시대에 만든 팔만대장경판이 보관되어 있다."),
        BULLET("안동 (        )은 조선 시대 유교 문화를 살펴볼 수 있는 역사 마을이다."),
        BULLET("통영의 한산대첩축제는 (        ) 장군의 애국 정신과 한산대첩을 기념하는 축제이다."),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[10월이 되면 국제 영화제로 뜨거워지는 부산]", translation=
                "부산, which heats up with its international film festival "
                "when October comes" "\n\n"
                "Every year when early October comes, the whole city of 부산 "
                "takes on a festival mood. This is because the Busan "
                "International Film Festival (BIFF), which began with its "
                "1st edition in 1996 and by 2023 had already passed its "
                "28th, is held then. The Busan International Film Festival "
                "is raising the standing of Korean film and, by introducing "
                "the varied films of Asia, doing much to help Asian film "
                "develop." "\n\n"
                "During the festival, film fans from all over the country "
                "and foreign tourists flock to 부산 to see the films that "
                "many countries have entered. And one can take part in "
                "various events, such as watching films all night long or "
                "enjoying a concert and a film together."),
        PARAGRAPH("부산은 매년 10월 초가 되면 도시 전체가 축제 {분위기}로 바뀐다. 1996년 1회를 시작으로 "
                  "2023년에 {어느덧} 28회를 넘긴 부산 국제 영화제(BIFF; Busan International "
                  "Film Festival)가 열리기 때문이다. 부산 국제 영화제는 한국 영화의 {위상}을 높이고 "
                  "아시아의 다양한 영화를 소개하여 아시아 영화 발전에 큰 도움을 주고 있다."),
        PARAGRAPH("영화제 기간에는 여러 나라에서 {출품한|출품하다} 영화를 보려고 전국의 영화 팬들과 외국인 "
                  "{관광객}들이 부산에 {몰려온다|몰려오다}. 그리고 {밤새도록} 영화를 보거나 콘서트와 "
                  "영화를 함께 즐기는 등의 다양한 행사에 참여할 수 있다."),
        FIGURE("부산 국제 영화제(BIFF) (사진 출처: 부산국제영화제 공식 홈페이지)",
               image="biff.jpg",
               alt="The poster of the 28th Busan International Film "
                   "Festival, 4-13 October 2023"),
        PARAGRAPH("★ 자신의 고향 나라에서 {특정} 지역이나 도시 이름을 넣어 진행하고 있는 국제 행사를 하나 "
                  "골라 소개해 봅시다.",
                  "Pick one international event in your home country that "
                  "is held under the name of a particular region or city, "
                  "and introduce it."),
    ],

    extraAnnotations={
        "대표하다": dict(
            hanja="代表하다", meaning="to represent, to stand for",
            characters=[("代", "대", "to stand in for — as in 대신, 시대"),
                        ("表", "표", "the surface, to show — as in 표현, 발표")],
            notes=["대표적 “representative, typical”, as in 대표적인 산업."],
            surfaces=["대표하는"],
        ),
        "동남부": dict(
            hanja="東南部", meaning="the south-east, the south-eastern part",
            characters=[("東", "동", "east — as in 동해, 동쪽"),
                        ("南", "남", "south — as in 남해, 영남"),
                        ("部", "부", "a part — as in 부분, 일부")],
        ),
        "위치하다": dict(
            hanja="位置하다", meaning="to be located, to lie",
            characters=[("位", "위", "a place, a rank — as in 위상, 지위"),
                        ("置", "치", "to put — as in 설치, 배치")],
            surfaces=["위치하고"],
        ),
        "영남": dict(
            hanja="嶺南", meaning="영남, another name for the 경상 region",
            characters=[("嶺", "영", "a mountain pass, a ridge — as in 대관령"),
                        ("南", "남", "south — as in 남해, 동남부")],
            notes=["“South of the pass”: the land south of 조령 (문경새재), "
                   "the pass through the 소백 mountains."],
        ),
        "불리다": dict(
            meaning="to be called",
            notes=["The passive of 부르다 “to call”. 영남 지역이라고도 불린다 "
                   "“it is also called the 영남 region”."],
            surfaces=["불린다"],
        ),
        "맞닿다": dict(
            meaning="to touch, to border on",
            notes=["맞- “facing each other” and 닿다 “to reach, to touch”."],
            surfaces=["맞닿아"],
        ),
        "동해": dict(
            hanja="東海", meaning="the East Sea",
            characters=[("東", "동", "east — as in 동남부, 동쪽"),
                        ("海", "해", "the sea — as in 남해, 해산물")],
        ),
        "남해": dict(
            hanja="南海", meaning="the South Sea",
            characters=[("南", "남", "south — as in 영남, 동남부"),
                        ("海", "해", "the sea — as in 동해, 해수욕장")],
            notes=["The 남해 printed on the map of p. 252 is the county of "
                   "that name in 경상남도."],
        ),
        "마주하다": dict(
            meaning="to face",
            notes=["남해를 마주하고 있다 “it faces the South Sea”."],
            surfaces=["마주하고"],
        ),
        "대구광역시": dict(
            hanja="大邱廣域市", meaning="대구 Metropolitan City",
            characters=[("大", "대", "great — as in 최대, 대첩"),
                        ("邱", "구", "a hill"),
                        ("廣", "광", "wide — as in 광장, 광고"),
                        ("域", "역", "an area — as in 지역, 구역"),
                        ("市", "시", "a city, a market — as in 도시, 시장")],
            notes=["A 광역시 is a large city that stands apart from its "
                   "province and ranks with one. 울산 and 부산 are 광역시 "
                   "too."],
        ),
        "포함하다": dict(
            hanja="包含하다", meaning="to include, to take in",
            characters=[("包", "포", "to wrap — as in 포장"),
                        ("含", "함", "to hold within")],
            surfaces=["포함하는"],
        ),
        "경상도": dict(
            hanja="慶尙道", meaning="경상도, the province of 경상",
            characters=[("慶", "경", "a happy event — the 慶 of 경주 (慶州)"),
                        ("尙", "상", "to esteem — the 尙 of 상주 (尙州)"),
                        ("道", "도", "a province, a way — as in 강원도, 도로")],
            notes=["Now divided into 경상북도 and 경상남도."],
        ),
        "앞글자": dict(
            meaning="the first letter, the first syllable",
            notes=["앞 “front” and 글자 “a letter, a character”. 경주 and "
                   "상주 give 경상."],
        ),
        "조선(造船)": dict(
            hanja="造船", meaning="shipbuilding",
            characters=[("造", "조", "to make — as in 제조, 구조"),
                        ("船", "선", "a ship — as in 어선, 선박")],
            notes=["Not the 조선 (朝鮮) of the 조선 period."],
        ),
        "철강": dict(
            hanja="鐵鋼", meaning="iron and steel",
            characters=[("鐵", "철", "iron — as in 지하철, 철도"),
                        ("鋼", "강", "steel")],
        ),
        "공업 단지": dict(
            hanja="工業團地", meaning="an industrial complex",
            characters=[("工", "공", "work, making — as in 공장, 공사"),
                        ("業", "업", "work, an industry — as in 산업, 수산업"),
                        ("團", "단", "a group — as in 단체, 집단"),
                        ("地", "지", "land — as in 분지, 지역")],
        ),
        "들어서다": dict(
            meaning="to go up, to be built (on a site)",
            notes=["공업 단지가 많이 들어서 있다 “many industrial complexes "
                   "have gone up”."],
            surfaces=["들어서"],
        ),
        "문화유산": dict(
            hanja="文化遺産", meaning="cultural heritage",
            characters=[("文", "문", "writing — as in 문화, 문자"),
                        ("化", "화", "to become — as in 변화"),
                        ("遺", "유", "to leave behind — as in 유적"),
                        ("産", "산", "to produce, property — as in 생산, 재산")],
            notes=["Chapter 44 is about it."],
        ),
        "독도": dict(
            hanja="獨島", meaning="독도, the island of Dokdo",
            characters=[("獨", "독", "alone — as in 독립, 단독"),
                        ("島", "도", "an island — as in 제주도, 반도")],
        ),
        "속하다": dict(
            hanja="屬하다", meaning="to belong to",
            characters=[("屬", "속", "to belong — as in 소속")],
            surfaces=["속한다"],
        ),
        "둘러싸이다": dict(
            meaning="to be surrounded",
            notes=["The passive of 둘러싸다 “to surround”. The margin has "
                   "its short form, 둘러싸인."],
            surfaces=["둘러싸여"],
        ),
        "분지": dict(
            hanja="盆地", meaning="a basin",
            characters=[("盆", "분", "a bowl, a basin — as in 화분"),
                        ("地", "지", "land — as in 평지, 단지")],
        ),
        "자리 잡다": dict(
            meaning="to sit, to be settled (in a place)",
            notes=["자리 “a place” and 잡다 “to take”."],
            surfaces=["자리 잡고"],
        ),
        "비하다": dict(
            hanja="比하다", meaning="to compare",
            characters=[("比", "비", "to compare — as in 비교, 비율")],
            notes=["다른 지역에 비해 “compared with other regions”."],
            surfaces=["비해"],
        ),
        "섬유": dict(
            hanja="纖維", meaning="textiles, fibre",
            characters=[("纖", "섬", "fine, slender — as in 섬세"),
                        ("維", "유", "a cord, to hold together — as in 유지")],
        ),
        "부품": dict(
            hanja="部品", meaning="a part, a component",
            characters=[("部", "부", "a part — as in 부분, 동남부"),
                        ("品", "품", "goods — as in 물품, 상품")],
        ),
        "물 산업": dict(
            hanja="물 産業", meaning="the water industry",
            characters=[("産", "산", "to produce — as in 생산, 수산업"),
                        ("業", "업", "work, an industry — as in 공업, 직업")],
            notes=["Supplying and treating water, and making the equipment "
                   "for it."],
        ),
        "집중하다": dict(
            hanja="集中하다", meaning="to concentrate",
            characters=[("集", "집", "to gather — as in 집단, 모집"),
                        ("中", "중", "the middle — as in 중심, 수중릉")],
            surfaces=["집중하고"],
        ),
        "중화학 공업": dict(
            hanja="重化學工業", meaning="the heavy and chemical industries",
            characters=[("重", "중", "heavy — as in 중요, 체중"),
                        ("化", "화", "to change — as in 화학, 문화"),
                        ("學", "학", "learning — as in 과학, 수학여행"),
                        ("工", "공", "work, making — as in 공장"),
                        ("業", "업", "an industry — as in 산업, 수산업")],
            notes=["중공업 (heavy industry) and 화학 공업 (the chemical "
                   "industry) said together."],
        ),
        "석유 화학": dict(
            hanja="石油化學", meaning="petrochemicals",
            characters=[("石", "석", "stone — as in 석굴암, 부석사"),
                        ("油", "유", "oil — as in 유등, 주유소"),
                        ("化", "화", "to change — as in 변화"),
                        ("學", "학", "learning — as in 과학")],
        ),
        "조선소": dict(
            hanja="造船所", meaning="a shipyard",
            characters=[("造", "조", "to make — as in 제조"),
                        ("船", "선", "a ship — as in 어선"),
                        ("所", "소", "a place — as in 장소, 명소")],
        ),
        "성장하다": dict(
            hanja="成長하다", meaning="to grow",
            characters=[("成", "성", "to become, to complete — as in 성공, 완성"),
                        ("長", "장", "long, to grow — as in 장점, 사장")],
            surfaces=["성장하였다"],
        ),
        "무역항": dict(
            hanja="貿易港", meaning="a trading port",
            characters=[("貿", "무", "to trade"),
                        ("易", "역", "to exchange — as in 교역"),
                        ("港", "항", "a harbour — as in 부산항, 공항, 군항제")],
        ),
        "접하다": dict(
            hanja="接하다", meaning="to border on, to adjoin",
            characters=[("接", "접", "to touch, to join — as in 직접, 접수")],
            notes=["바다와 접해 있다 “it borders the sea”."],
            surfaces=["접해"],
        ),
        "수입": dict(
            hanja="輸入", meaning="imports, importing",
            characters=[("輸", "수", "to carry, to transport — as in 수출, 운수"),
                        ("入", "입", "to enter — as in 입구, 입학")],
            notes=["Not 수입 (收入) “income”."],
        ),
        "수출": dict(
            hanja="輸出", meaning="exports, exporting",
            characters=[("輸", "수", "to carry, to transport — as in 수입, 운수"),
                        ("出", "출", "to go out — as in 출구, 출품")],
        ),
        "유리하다": dict(
            hanja="有利하다", meaning="to be advantageous, well placed",
            characters=[("有", "유", "to have — as in 유명, 소유"),
                        ("利", "리", "profit, advantage — as in 이익, 편리")],
            surfaces=["유리하기"],
        ),
        "수산업": dict(
            hanja="水産業", meaning="the fishing industry, fisheries",
            characters=[("水", "수", "water — as in 수중릉, 해수욕장"),
                        ("産", "산", "to produce — as in 수산물, 해산물"),
                        ("業", "업", "an industry — as in 공업, 산업")],
        ),
        "발달하다": dict(
            hanja="發達하다", meaning="to develop, to flourish",
            characters=[("發", "발", "to send out — as in 발전, 개발"),
                        ("達", "달", "to reach — as in 전달, 배달")],
            surfaces=["발달했으며"],
        ),
        "해운대": dict(
            hanja="海雲臺", meaning="해운대, the best-known beach of 부산",
            characters=[("海", "해", "the sea — as in 동해, 해수욕장"),
                        ("雲", "운", "a cloud"),
                        ("臺", "대", "a platform, a terrace — as in 첨성대")],
        ),
        "해수욕장": dict(
            hanja="海水浴場", meaning="a bathing beach",
            characters=[("海", "해", "the sea — as in 동해, 해산물"),
                        ("水", "수", "water — as in 수산업"),
                        ("浴", "욕", "to bathe — as in 목욕"),
                        ("場", "장", "a place — as in 시장, 운동장")],
        ),
        "생산되다": dict(
            hanja="生産되다", meaning="to be produced",
            characters=[("生", "생", "to be born, life — as in 생활, 생선"),
                        ("産", "산", "to produce — as in 해산물, 수산업")],
            surfaces=["생산되는"],
        ),
        "해산물": dict(
            hanja="海産物", meaning="seafood",
            characters=[("海", "해", "the sea — as in 동해, 해수욕장"),
                        ("産", "산", "to produce — as in 생산, 수산물"),
                        ("物", "물", "a thing — as in 물품, 박물관")],
        ),
        "풍부하다": dict(
            hanja="豊富하다", meaning="to be plentiful, rich",
            characters=[("豊", "풍", "abundant — as in 풍년"),
                        ("富", "부", "wealth — as in 부자, 부유")],
        ),
        "즐겨 먹다": dict(
            meaning="to be fond of eating, to eat often and gladly",
            notes=["즐기다 “to enjoy” with 먹다; 즐겨 찾다 “to visit often” "
                   "is made the same way."],
            surfaces=["즐겨 먹고"],
        ),
        "대체로": dict(
            hanja="大體로", meaning="on the whole, generally",
            characters=[("大", "대", "great — as in 최대, 대첩"),
                        ("體", "체", "a body — as in 전체, 신체")],
        ),
        "고춧가루": dict(
            meaning="red pepper powder",
            notes=["고추 “a chilli pepper” and 가루 “powder”, joined by ㅅ."],
        ),
        "아구찜": dict(
            meaning="아구찜, braised spicy monkfish",
            notes=["아구 is the everyday name of the monkfish; the standard "
                   "one is 아귀. 찜 is a steamed or braised dish. 마산 is "
                   "known for it."],
        ),
        "가오리찜": dict(
            meaning="가오리찜, steamed ray",
            notes=["가오리 “a ray, a skate” and 찜 “a steamed or braised "
                   "dish”."],
        ),
        "식혜": dict(
            hanja="食醯", meaning="식혜, a sweet drink of fermented rice",
            characters=[("食", "식", "food, to eat — as in 음식, 식사"),
                        ("醯", "혜", "a fermented, vinegary drink")],
            notes=["The 식혜 of 안동 is its own kind: red with pepper powder "
                   "and made with radish, as in the picture."],
        ),
        "돼지 국밥": dict(
            meaning="돼지 국밥, pork and rice soup",
            notes=["돼지 “a pig”, 국 “soup” and 밥 “rice”: rice served in a "
                   "pork broth."],
        ),
        "밀면": dict(
            hanja="밀麵", meaning="밀면, cold wheat noodles",
            characters=[("麵", "면", "noodles — as in 냉면, 라면")],
            notes=["밀 “wheat” is the native word. A 부산 dish, made like "
                   "냉면 but with wheat flour."],
        ),
        "재첩국": dict(
            meaning="재첩국, a clear soup of small freshwater clams",
            notes=["재첩 is the clam, 국 the soup."],
        ),
        "명소": dict(
            hanja="名所", meaning="a famous place, a sight",
            characters=[("名", "명", "a name, famous — as in 유명, 이름"),
                        ("所", "소", "a place — as in 장소, 조선소")],
            notes=["관광 명소 “a tourist sight”."],
        ),
        "축제": dict(
            hanja="祝祭", meaning="a festival",
            characters=[("祝", "축", "to celebrate — as in 축하"),
                        ("祭", "제", "a rite, a festival — as in 영화제, 군항제")],
        ),
        "유등": dict(
            hanja="油燈", meaning="an oil lamp, an oil lantern",
            characters=[("油", "유", "oil — as in 석유, 주유소"),
                        ("燈", "등", "a lamp — as in 등불, 신호등")],
            notes=["The lanterns floated on the 남강 at 진주 are 流燈, "
                   "“lanterns set adrift”, said the same way; the book’s "
                   "margin gives the oil lamp."],
        ),
        "서원": dict(
            hanja="書院", meaning="a 서원, a private Confucian academy",
            characters=[("書", "서", "a book, writing — as in 도서관"),
                        ("院", "원", "an institution — as in 병원, 법원")],
            notes=["도산서원 at 안동 was built in memory of 퇴계 이황. "
                   "Chapter 44 has the nine 서원 inscribed as World "
                   "Heritage."],
        ),
        "늪": dict(
            meaning="a swamp, a marsh",
            notes=["우포늪 at 창녕 is the largest in the country. 늪지 is "
                   "“marshland, wetland”."],
        ),
        "고분": dict(
            hanja="古墳", meaning="an ancient tomb",
            characters=[("古", "고", "old — as in 고대, 고궁"),
                        ("墳", "분", "a grave mound")],
        ),
        "암각화": dict(
            hanja="巖刻畫", meaning="a rock carving, a petroglyph",
            characters=[("巖", "암", "a rock — as in 암석"),
                        ("刻", "각", "to carve — as in 조각"),
                        ("畫", "화", "a picture — as in 영화, 만화")],
        ),
        "대첩": dict(
            hanja="大捷", meaning="a great victory",
            characters=[("大", "대", "great — as in 최대, 대구"),
                        ("捷", "첩", "to win, quick")],
        ),
        "부석사": dict(
            hanja="浮石寺", meaning="부석사, a temple at 영주",
            characters=[("浮", "부", "to float"),
                        ("石", "석", "a stone — as in 석굴암, 석유"),
                        ("寺", "사", "a temple — as in 불국사, 해인사")],
            notes=["“The temple of the floating stone”. Its 무량수전 is in "
                   "chapter 44."],
        ),
        "탈춤": dict(
            meaning="a mask dance",
            notes=["탈 “a mask” and 춤 “a dance”. The 하회 mask dance of "
                   "안동 is the best known."],
        ),
        "전통문화": dict(
            hanja="傳統文化", meaning="traditional culture",
            characters=[("傳", "전", "to hand down — as in 전달, 전하다"),
                        ("統", "통", "a line, to govern — as in 통일, 대통령"),
                        ("文", "문", "writing — as in 문화유산"),
                        ("化", "화", "to become — as in 변화")],
        ),
        "퇴계 이황": dict(
            hanja="退溪 李滉", meaning="이황 (1501–1570), pen name 퇴계",
            characters=[("退", "퇴", "to withdraw — as in 퇴직, 퇴근"),
                        ("溪", "계", "a stream — as in 계곡"),
                        ("李", "이", "the surname 이"),
                        ("滉", "황", "deep and wide")],
            notes=["The Confucian scholar of the 조선 period whose face is "
                   "on the 1,000-won note."],
        ),
        "하회마을": dict(
            hanja="河回마을", meaning="하회마을, the 하회 village at 안동",
            characters=[("河", "하", "a river — as in 하천"),
                        ("回", "회", "to turn round — as in 회전, 1회")],
            notes=["“The village the river turns round”: the 낙동강 bends "
                   "about it. 마을 “a village” is the native word."],
        ),
        "대게": dict(
            meaning="a snow crab",
            notes=["Not “big crab”: 대 is bamboo, for the long straight "
                   "legs. 영덕 is known for it."],
        ),
        "역사유적지구": dict(
            hanja="歷史遺跡地區", meaning="a historic area, historic areas",
            characters=[("歷", "역", "to pass through — as in 역사, 경력"),
                        ("史", "사", "history — as in 역사"),
                        ("遺", "유", "to leave behind — as in 유산"),
                        ("跡", "적", "a trace — as in 유적, 흔적"),
                        ("地", "지", "land — as in 지역"),
                        ("區", "구", "a district — as in 구역, 구청")],
            notes=["경주 역사유적지구 is the name under which the remains "
                   "of 경주 were inscribed as World Heritage in 2000."],
        ),
        "세계문화유산": dict(
            hanja="世界文化遺産", meaning="World Cultural Heritage",
            characters=[("世", "세", "a generation, the world — as in 세계"),
                        ("界", "계", "a boundary, a world — as in 세계"),
                        ("文", "문", "writing — as in 문화"),
                        ("化", "화", "to become — as in 변화"),
                        ("遺", "유", "to leave behind — as in 유적"),
                        ("産", "산", "property — as in 재산")],
        ),
        "불국사": dict(
            hanja="佛國寺", meaning="불국사, a temple at 경주",
            characters=[("佛", "불", "the Buddha — as in 불교, 불상"),
                        ("國", "국", "a country — as in 한국, 국제"),
                        ("寺", "사", "a temple — as in 부석사, 해인사")],
        ),
        "석굴암": dict(
            hanja="石窟庵", meaning="석굴암, the stone grotto at 경주",
            characters=[("石", "석", "a stone — as in 부석사, 석유"),
                        ("窟", "굴", "a cave — as in 동굴"),
                        ("庵", "암", "a hermitage")],
        ),
        "양반": dict(
            hanja="兩班", meaning="the 양반, the ruling class of 조선",
            characters=[("兩", "양", "both, two — as in 양쪽"),
                        ("班", "반", "a class, a group — as in 반장")],
            notes=["“The two orders”: the civil and the military officials."],
        ),
        "치맥": dict(
            meaning="chicken and beer",
            notes=["치킨 and 맥주 (麥酒) cut down to a syllable each."],
        ),
        "해인사": dict(
            hanja="海印寺", meaning="해인사, a temple at 합천",
            characters=[("海", "해", "the sea — as in 동해, 해운대"),
                        ("印", "인", "a seal — as in 인쇄, 인상"),
                        ("寺", "사", "a temple — as in 불국사, 부석사")],
        ),
        "팔만대장경판": dict(
            hanja="八萬大藏經板",
            meaning="the woodblocks of the Tripitaka Koreana",
            characters=[("八", "팔", "eight"),
                        ("萬", "만", "ten thousand"),
                        ("大", "대", "great — as in 최대"),
                        ("藏", "장", "to store — as in 저장"),
                        ("經", "경", "scripture — as in 불경, 성경"),
                        ("板", "판", "a board, a block — as in 간판")],
            notes=["Chapter 44 tells how they were made."],
        ),
        "보관되다": dict(
            hanja="保管되다", meaning="to be kept, stored",
            characters=[("保", "보", "to keep, to protect — as in 보호, 보존"),
                        ("管", "관", "to have charge of — as in 관리")],
            surfaces=["보관되어"],
        ),
        "선사시대": dict(
            hanja="先史時代", meaning="prehistoric times",
            characters=[("先", "선", "before — as in 선생, 우선"),
                        ("史", "사", "history, a record — as in 역사"),
                        ("時", "시", "time — as in 시간"),
                        ("代", "대", "an age — as in 시대, 현대")],
            notes=["The time before written records."],
        ),
        "유적": dict(
            hanja="遺跡", meaning="remains, a historic site",
            characters=[("遺", "유", "to leave behind — as in 유산, 문화유산"),
                        ("跡", "적", "a trace — as in 흔적")],
            notes=["유적지 (遺跡地) is the place where they are."],
        ),
        "가야": dict(
            hanja="伽倻", meaning="가야, the league of small states (42–562)",
            characters=[("伽", "가", "used for its sound"),
                        ("倻", "야", "used for its sound")],
            notes=["It lay on the lower 낙동강, between 백제 and 신라, and "
                   "was taken by 신라."],
        ),
        "이순신": dict(
            hanja="李舜臣", meaning="Admiral 이순신 (1545–1598)",
            characters=[("李", "이", "the surname 이"),
                        ("舜", "순", "the sage king Shun"),
                        ("臣", "신", "a minister, a subject — as in 대신")],
            notes=["The 조선 admiral who beat the Japanese fleets in the "
                   "임진왜란."],
        ),
        "애국정신": dict(
            hanja="愛國精神", meaning="patriotic spirit",
            characters=[("愛", "애", "to love — as in 애정, 연애"),
                        ("國", "국", "a country — as in 한국, 국내"),
                        ("精", "정", "refined, essence — as in 정성"),
                        ("神", "신", "spirit — as in 정신, 신화")],
            notes=["The review on p. 253 prints it apart, 애국 정신."],
        ),
        "한산대첩": dict(
            hanja="閑山大捷", meaning="the great victory of 한산 (1592)",
            characters=[("閑", "한", "leisurely — as in 한가"),
                        ("山", "산", "a mountain — as in 부산, 울산"),
                        ("大", "대", "great — as in 최대"),
                        ("捷", "첩", "to win")],
            notes=["이순신’s sea battle off 한산도, by 통영."],
        ),
        "기념하다": dict(
            hanja="紀念하다", meaning="to commemorate",
            characters=[("紀", "기", "to record — as in 세기"),
                        ("念", "념", "a thought — as in 개념, 이념")],
            surfaces=["기념하는"],
        ),
        "군항제": dict(
            hanja="軍港祭", meaning="the Naval Port Festival of 진해",
            characters=[("軍", "군", "an army, military — as in 군악, 군인"),
                        ("港", "항", "a harbour — as in 무역항, 공항"),
                        ("祭", "제", "a rite, a festival — as in 축제, 영화제")],
            notes=["진해 is a naval port, and the festival falls when its "
                   "cherry trees flower."],
        ),
        "벚꽃": dict(
            meaning="cherry blossom",
            notes=["벚 “a cherry” and 꽃 “a flower”."],
        ),
        "군악": dict(
            hanja="軍樂", meaning="military music",
            characters=[("軍", "군", "an army, military — as in 군항제, 군인"),
                        ("樂", "악", "music — as in 음악, 악기")],
        ),
        "영화제": dict(
            hanja="映畫祭", meaning="a film festival",
            characters=[("映", "영", "to project, to reflect — as in 영상"),
                        ("畫", "화", "a picture — as in 암각화, 만화"),
                        ("祭", "제", "a rite, a festival — as in 축제, 군항제")],
        ),
        "수산시장": dict(
            hanja="水産市場", meaning="a fish market",
            characters=[("水", "수", "water — as in 수산업"),
                        ("産", "산", "to produce — as in 해산물"),
                        ("市", "시", "a market, a city — as in 도시"),
                        ("場", "장", "a place — as in 해수욕장")],
        ),
        "수산물": dict(
            hanja="水産物", meaning="marine products, seafood",
            characters=[("水", "수", "water — as in 수산업, 수중릉"),
                        ("産", "산", "to produce — as in 해산물, 생산"),
                        ("物", "물", "a thing — as in 해산물, 물품")],
        ),
        "전통 시장": dict(
            hanja="傳統市場", meaning="a traditional market",
            characters=[("傳", "전", "to hand down — as in 전달"),
                        ("統", "통", "a line — as in 통일"),
                        ("市", "시", "a market, a city — as in 도시"),
                        ("場", "장", "a place — as in 해수욕장")],
        ),
        "지정되다": dict(
            hanja="指定되다", meaning="to be designated",
            characters=[("指", "지", "a finger, to point — as in 지시, 지도"),
                        ("定", "정", "to settle — as in 결정, 특정")],
            surfaces=["지정되었다"],
        ),
        "수학여행지": dict(
            hanja="修學旅行地", meaning="a place for school trips",
            characters=[("修", "수", "to cultivate, to study — as in 수리, 연수"),
                        ("學", "학", "learning — as in 학교"),
                        ("旅", "여", "to travel — as in 여행, 여권"),
                        ("行", "행", "to go — as in 행사, 진행"),
                        ("地", "지", "a place — as in 관광지, 분지")],
            notes=["수학여행 is the trip a school year takes together.",
                   "The book prints 수학여행지로써; the particle for “as” is "
                   "by rule 로서."],
        ),
        "첨성대": dict(
            hanja="瞻星臺", meaning="첨성대, the observatory at 경주",
            characters=[("瞻", "첨", "to look up at"),
                        ("星", "성", "a star"),
                        ("臺", "대", "a platform, a tower — as in 해운대")],
            notes=["The picture of 경주 on p. 250 shows it."],
        ),
        "천마총": dict(
            hanja="天馬塚", meaning="천마총, the Tomb of the Heavenly Horse",
            characters=[("天", "천", "the heavens — as in 천체"),
                        ("馬", "마", "a horse"),
                        ("塚", "총", "a grave mound")],
            notes=["A 신라 tomb named after the painting of a flying horse "
                   "found in it."],
        ),
        "안압지": dict(
            hanja="雁鴨池", meaning="안압지, the palace pond at 경주",
            characters=[("雁", "안", "a wild goose"),
                        ("鴨", "압", "a duck — as in 압록강"),
                        ("池", "지", "a pond — as in 저수지")],
            notes=["Now officially 동궁과 월지."],
        ),
        "필수": dict(
            hanja="必須", meaning="essential, a must",
            characters=[("必", "필", "without fail — as in 필요"),
                        ("須", "수", "to need")],
            notes=["필수 코스 “a course not to be missed”."],
        ),
        "게다가": dict(
            meaning="on top of that, besides",
            notes=["Short for 거기에다가."],
        ),
        "앞바다": dict(
            meaning="the sea just off the shore",
            notes=["앞 “front” and 바다 “the sea”: 봉길리 앞바다 “the sea "
                   "off 봉길리”."],
        ),
        "문무왕": dict(
            hanja="文武王", meaning="King 문무 of 신라 (reigned 661–681)",
            characters=[("文", "문", "letters, civil — as in 문화"),
                        ("武", "무", "military — as in 무기"),
                        ("王", "왕", "a king — as in 왕족, 대왕")],
            notes=["The king under whom 신라 unified the Three Kingdoms."],
        ),
        "수중릉": dict(
            hanja="水中陵", meaning="an underwater royal tomb",
            characters=[("水", "수", "water — as in 수산업, 해수욕장"),
                        ("中", "중", "the middle, in — as in 집중, 중심"),
                        ("陵", "릉", "a royal tomb — as in 문무대왕릉")],
        ),
        "분위기": dict(
            hanja="雰圍氣", meaning="a mood, an atmosphere",
            characters=[("雰", "분", "mist"),
                        ("圍", "위", "to surround — as in 주위, 범위"),
                        ("氣", "기", "air — as in 공기, 인기")],
        ),
        "어느덧": dict(
            meaning="before one knows it, already",
        ),
        "위상": dict(
            hanja="位相", meaning="standing, status",
            characters=[("位", "위", "a place, a rank — as in 위치, 지위"),
                        ("相", "상", "an aspect, each other — as in 상대")],
            notes=["위상을 높이다 “to raise the standing of”."],
        ),
        "출품하다": dict(
            hanja="出品하다", meaning="to enter (a work), to exhibit",
            characters=[("出", "출", "to put out — as in 수출, 출구"),
                        ("品", "품", "goods, a work — as in 작품, 부품")],
            surfaces=["출품한"],
        ),
        "관광객": dict(
            hanja="觀光客", meaning="a tourist",
            characters=[("觀", "관", "to look at — as in 관람, 관찰"),
                        ("光", "광", "light, scenery — as in 관광"),
                        ("客", "객", "a guest — as in 고객, 승객")],
        ),
        "몰려오다": dict(
            meaning="to come flocking, to come in crowds",
            notes=["몰리다 “to crowd together” with 오다."],
            surfaces=["몰려온다"],
        ),
        "밤새도록": dict(
            meaning="all night long",
            notes=["밤새다 “to stay up till the night is over” with -도록 "
                   "“until”."],
        ),
        "특정": dict(
            hanja="特定", meaning="particular, specific",
            characters=[("特", "특", "special — as in 특히, 특별"),
                        ("定", "정", "to settle — as in 지정, 결정")],
        ),
    },

    extraNotes=[
        "The pictures on pp. 250-253 are cut from the photographs of the "
        "pages. The drawing of a basin in the margin of p. 251 has no "
        "caption in the book; it stands under the margin’s 분지 and takes "
        "that word here.",
        "The map on p. 252 is followed by a table of its boxes, one row for "
        "each sight or festival, in the order of the places they point at: "
        "경상북도, 대구, 경상남도 and 울산, then 부산. The book puts 안동’s "
        "two sights in one box, 경주’s three in one and 부산’s three in one. "
        "On the map a star after a word (서원*, 늪*, 암각화*, 고분*, 유등*, "
        "대첩*) sends the reader to the margin glossary; the stars are left "
        "out here and the words marked instead.",
        "In the third 부산 box the book prints no description for 해운대, "
        "광안리 but the word 해수욕장 after them on the same line, and "
        "likewise 수산물 시장 and 전통 시장.",
        "진주 남강 유등 in the margin of p. 252 is the caption of the "
        "photograph under it, not a glossary row.",
        "The review gaps on p. 253 are blank in the book and left blank here.",
    ],
)
