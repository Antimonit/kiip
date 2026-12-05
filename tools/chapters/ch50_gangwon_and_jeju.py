# -*- coding: utf-8 -*-
"""Chapter 50 — The 강원 and 제주 regions.

Transcribed from the photos of pp. 254-257. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, SOURCE, FIGURE, TABLE,
               CELL, GLOSSARY)

CHAPTER = dict(
    number=50, slug="50-gangwon-and-jeju",
    unit="지리", title="강원, 제주 지역", titleEn="The 강원 and 제주 regions",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 한국의 {대표적인|대표적} {관광지}인 강원도와 제주도의 모습입니다.",
                  "Below are views of 강원도 and 제주도, Korea’s leading "
                  "tourist destinations."),
        FIGURE("강원도의 모습", image="gangwon-snow.jpg",
               alt="Cable-car gondolas going up a mountainside past trees "
                   "white with snow"),
        HEADING(4, "01 다음 사진 중 본인이 가보고 싶은 곳은 어디인지, 간다면 누구와 함께 가고 싶은지, "
                   "그 이유는 무엇인지 이야기해 볼까요?",
                translation="Which of the places in these photographs would "
                            "you like to visit, whom would you like to go "
                            "with if you went, and why? Shall we talk about "
                            "it?"),
        FIGURE("제주도의 모습", image="jeju-rape-field.jpg",
               alt="A wide field of yellow rape flowers with the sea and a "
                   "low hill behind it"),
        HEADING(4, "02 자신의 고향 나라에서 관광지로 유명한 곳의 이름과 특징을 소개해 볼까요?",
                translation="Shall we introduce the name and the features of "
                            "a place in your home country that is famous as "
                            "a tourist destination?"),

        SECTION("goals", "학습목표"),
        BULLET("강원 지역의 지리적 특징과 관광업이 발달한 이유를 설명할 수 있다.", ordered=True,
               translation="Explain the geographical features of the 강원 "
                           "region and why tourism has developed there."),
        BULLET("제주 지역의 특징을 이해하고 관광업이 발달한 이유에 대해 설명할 수 있다.",
               ordered=True,
               translation="Understand the features of the 제주 region and "
                           "explain why tourism has developed there."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [["기본", "지리", "45. 한국의 기후와 지형", "한국의 해안"]]),

        SECTION("part", "01 강원 지역의 모습은 어떠할까?"),
        HEADING(2, "강원 지역의 위치", translation=
                "Where the 강원 region lies" "\n\n"
                "The 강원 region lies in the east of the middle of the Korean "
                "peninsula. Taking the 태백산맥 as the line, the 강원 region "
                "is divided into the 영동 area to the east and the 영서 area "
                "to the west. The 영동 area tends to be a little warmer than "
                "the 영서 area."),
        PARAGRAPH("강원 지역은 {한반도} 중앙의 동쪽에 위치하고 있다. 강원 지역은 {태백산맥}을 "
                  "{기준}으로 동쪽을 {영동 지방}, 서쪽을 {영서 지방}으로 구분한다. 영동 지방이 영서 "
                  "지방에 {비해|비하다} 조금 따뜻한 편이다."),
        FIGURE("강원 지역의 위치", image="gangwon-location.jpg",
               alt="Outline map of South Korea with the 강원 region, in the "
                   "north-east, coloured blue"),

        HEADING(2, "강원특별자치도", translation=
                "강원특별자치도 (Gangwon Special Self-Governing Province)"
                "\n\n"
                "강원도 is a name made by taking the first syllables of 강릉 "
                "and 원주. About 80% of 강원도 is mountain, and the land that "
                "can be farmed comes to no more than about 10%, so the "
                "population is not large. Because it has so much mountain "
                "land, 강원도 tends to do a lot of dry-field farming, and "
                "highland agriculture has developed. Stock farming, centred "
                "on the 대관령 ranches and the like, has developed too. "
                "With its outstanding natural scenery, 강원도 is establishing "
                "itself as one of Korea’s leading tourist destinations. "
                "설악산 and 오대산, which lie in the 태백산맥, and 경포대, "
                "낙산 beach and other places are very popular, and in winter "
                "many people visit the ski resorts. Because 강원도 has many "
                "high mountains, getting around used to be inconvenient, but "
                "recently, as many railways, air routes, motorways and so on "
                "have appeared, travel to other regions has become "
                "convenient. 평창 in 강원도 also hosted the Winter Olympics "
                "in 2018."),
        GLOSSARY(("밭농사", "밭에서 하는 농사로 옥수수, 감자 등을 {재배함|재배하다}", "밭농사",
                  dict(en="farming done in dry fields, growing maize, "
                          "potatoes and the like")),
                 ("고랭지 농업",
                  "지대가 높고 기온이 낮은 지역에서 여름철에 하는 농업. 배추, 감자, 무 등을 심어 "
                  "{가꿈|가꾸다}", "고랭지 농업",
                  dict(en="farming done in summer in areas where the land "
                          "is high and the temperature low. Cabbages, "
                          "potatoes, radishes and the like are planted and "
                          "tended"))),
        PARAGRAPH("강원도는 강릉과 원주의 {앞글자}를 {따서|따다} {지어진|지어지다} 이름이다. 강원도의 80% "
                  "정도는 산이고 농사를 지을 수 있는 땅은 10% 정도밖에 되지 않아 인구가 많지 않다. "
                  "강원도는 {산지}가 많아 {밭농사}를 많이 하는 편이고 {고랭지 농업}이 발달하였다. "
                  "대관령 {목장} 등을 중심으로 한 {목축업}도 발달하였다. 강원도는 {자연 경관}이 "
                  "{뛰어나|뛰어나다} 한국의 대표적인 관광지로 {자리매김하고|자리매김하다} 있다. "
                  "태백산맥에 위치한 설악산, 오대산과 경포대, 낙산 {해수욕장} 등이 인기가 높고 겨울에는 "
                  "스키장을 찾는 사람들이 많다. 강원도는 높은 산이 많아 이동이 불편했는데 최근에는 철도, "
                  "항공, 고속도로 등이 많이 생기면서 다른 지역으로의 이동이 편리해졌다. 강원도의 "
                  "평창에서는 2018년 {동계} 올림픽을 {개최하기도|개최하다} 했다."),

        HEADING(2, "강원 지역의 명소와 축제", translation=
                "Sights and festivals of the 강원 region"),
        GLOSSARY(("화천 산천어 축제",
                  "{빙판} 위에서 즐기는 산천어 얼음낚시, 눈썰매와 봅슬레이, {각양각색}의 체험과 "
                  "{볼거리}가 있음", "화천 산천어 축제",
                  dict(en="there are ice fishing for 산천어 enjoyed out on "
                          "the ice, snow sledging and bobsleighing, and "
                          "things of every kind to try and to see"))),
        FIGURE("강원 지역의 명소와 축제", image="gangwon-map.jpg", wide=True,
               alt="Map of the 강원 region divided into its cities and "
                   "counties, with twelve boxes pointing to sights (red) "
                   "and festivals (blue)"),
        TABLE([["{화천 산천어 축제}(1~2월)", "산천어 {얼음낚시}, {썰매타기}"],
               ["평창 대관령 {눈꽃} 축제(1월)", "평창군 대표 겨울축제"],
               ["춘천 남이섬", "자연생태 문화공간"],
               ["횡성 {한우} 축제(10월)", "횡성한우의 {우수성}을 알리기 위한 축제"],
               ["정선 아리랑 축제(9월)", "정선 아리랑의 {전승}과 {보존}을 위한 축제"],
               ["양양 낙산해수욕장", ""],
               ["설악산 {국립공원}", ""],
               ["강릉 {단오제}(6월)", "{세계문화유산}"],
               ["경포대 해수욕장", ""],
               ["정동진", ""],
               ["{오죽헌}", "{신사임당}과 {율곡 이이}의 {생가}"],
               ["태백 {석탄박물관}", ""]],
              en=[["화천 산천어 Festival (January–February)",
                   "ice fishing for 산천어, sledging"],
                  ["평창 대관령 Snow Flower Festival (January)",
                   "평창군’s leading winter festival"],
                  ["남이섬, 춘천", "a space for nature, ecology and culture"],
                  ["횡성 Korean Beef Festival (October)",
                   "a festival to make known how good 횡성 beef is"],
                  ["정선 아리랑 Festival (September)",
                   "a festival for handing down and preserving the 정선 "
                   "아리랑"],
                  ["낙산 beach, 양양", ""],
                  ["설악산 National Park", ""],
                  ["강릉 단오제 (June)", "world cultural heritage"],
                  ["경포대 beach", ""],
                  ["정동진", ""],
                  ["오죽헌", "the house where 신사임당 and 율곡 이이 were "
                             "born"],
                  ["태백 Coal Museum", ""]]),
        FIGURE("화천 산천어 축제", image="sancheoneo.jpg",
               alt="A 산천어 fish being pulled up on to the ice beside a "
                   "fishing hole"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "무기 대신 자연이 있는 곳, 비무장지대(DMZ)", translation=
                "A place with nature instead of weapons: the Demilitarised "
                "Zone (DMZ)" "\n\n"
                "A demilitarised zone is an area in which, under an "
                "international agreement, arming (having the equipment "
                "needed for war) is forbidden. Two kilometres each to the "
                "north and to the south of the armistice line that lies "
                "between South and North Korea were set as the demilitarised "
                "zone. Its whole length from side to side is about 250 km. "
                "The demilitarised zone is a place that carries the painful "
                "history of the Republic of Korea, but because people have "
                "not set foot in it for a long time its ecosystem is well "
                "preserved, just as nature left it. With this ecological "
                "value recognised worldwide, the area adjoining the "
                "demilitarised zone was designated a UNESCO Biosphere "
                "Reserve in 2019."),
        PARAGRAPH("{비무장지대}란 국제적인 약속에 따라 {무장}(전쟁에 필요한 {장비}를 "
                  "{갖추는|갖추다} 것)이 {금지된|금지되다} 지역이다. 남한과 북한 사이에 있는 "
                  "{휴전선}에서 남북으로 각각 2Km씩을 비무장지대로 정하였다. {좌우}의 전체 길이는 "
                  "250km 정도이다. 비무장지대는 대한민국의 아픈 역사를 {지닌|지니다} 곳이지만 오랫동안 "
                  "사람들의 {발길}이 닿지 않아 자연 그대로의 {생태계}가 잘 {보존}되어 있다. 이러한 "
                  "생태계적 가치를 세계적으로 {인정 받아|인정받다} 비무장지대 {인접} 지역은 2019년 "
                  "유네스코 {생물권 보전지역}으로 {지정되었다|지정되다}."),
        FIGURE("비무장지대", image="dmz-map.jpg", wide=True,
               alt="Map of the middle of the Korean peninsula showing the "
                   "38th parallel, the military demarcation line (armistice "
                   "line) with the northern and southern limit lines either "
                   "side of it, and 평양, 개성, 판문점, 철원 and 서울"),

        SECTION("part", "02 제주 지역의 모습은 어떠할까?"),
        HEADING(2, "제주 지역의 위치", translation=
                "Where the 제주 region lies" "\n\n"
                "제주도 is the biggest island in Korea and lies to the south "
                "of the Korean peninsula. The name of the administrative "
                "district is 제주특별자치도. Most foreigners can visit 제주도 "
                "without a visa. 제주도 is shaped like an oval, long from "
                "east to west, and is divided into 제주시 in the upper part "
                "and 서귀포시 in the lower."),
        PARAGRAPH("제주도는 한국에서 가장 큰 섬으로 한반도 남쪽에 위치하고 있다. {행정 구역} {명칭}은 "
                  "{제주특별자치도}이다. 대부분의 외국인이 비자 없이 제주도를 방문할 수 있다. 제주도는 "
                  "동서로 긴 {타원형} 모양으로 되어있으며 위쪽은 제주시, 아래쪽은 서귀포시로 "
                  "{나뉜다|나뉘다}."),
        FIGURE("제주 지역의 위치", image="jeju-location.jpg",
               alt="Outline map of South Korea with the island of 제주, off "
                   "the south coast, coloured blue"),

        HEADING(2, "제주특별자치도", translation=
                "제주특별자치도 (Jeju Special Self-Governing Province)" "\n\n"
                "제주도 is an island made by volcanic activity, and many "
                "volcanic landforms can be seen there, such as 오름 (small "
                "volcanoes), lava caves and columnar joints. Many rare "
                "animals and plants live on 제주도 too. With this natural "
                "and ecological value recognised, 제주도 was designated a "
                "UNESCO World Natural Heritage site. In the central part of "
                "제주도 stands 한라산 (1950 m), the highest mountain in "
                "Korea. Thanks to its countless tourism resources, such as "
                "warm weather and beautiful nature, 제주도 is counted as a "
                "tourist destination that stands for Korea."),
        GLOSSARY(("주상절리",
                  "화산에서 나온 {용암}이 {식어서|식다} {굳을|굳다} 때 {육각기둥} 모양으로 굳어져 "
                  "생긴 것", "주상절리",
                  dict(en="something formed when lava that has come out of "
                          "a volcano cools and hardens, setting in the "
                          "shape of six-sided columns")),
                 ("희귀", "{드물고|드물다} 귀함", "희귀",
                  dict(en="being scarce and precious"))),
        PARAGRAPH("제주도는 {화산} 활동으로 만들어진 섬으로 {오름}(작은 화산), {용암동굴}, "
                  "{주상절리} 등과 같은 화산 {지형}을 많이 볼 수 있다. 제주도에는 {희귀한|희귀} "
                  "{동식물}도 많이 살고 있다. 이러한 자연적, 생태적 가치를 {인정받아|인정받다} 제주도는 "
                  "유네스코 {세계자연유산}으로 지정되었다. 제주도의 중앙 부분에는 한국에서 가장 높은 산인 "
                  "{한라산}(1950m)이 있다. 제주도는 따뜻한 날씨, 아름다운 자연 등 수많은 "
                  "{관광 자원} 덕분에 한국을 대표하는 관광지로 {꼽힌다|꼽히다}."),
        FIGURE("주상절리", image="jusangjeolli.jpg",
               alt="A cliff of dark columnar rock running down into the sea"),

        HEADING(2, "제주 지역의 명소와 축제", translation=
                "Sights and festivals of the 제주 region"),
        FIGURE("제주 지역의 명소와 축제", image="jeju-map.jpg", wide=True,
               alt="Picture map of the island of 제주 with its towns named, "
                   "and eight boxes pointing to sights (red) and festivals "
                   "(blue)"),
        TABLE([["한라산", "한국에서 가장 높은 산"],
               ["만장굴", "세계자연유산, 세계적인 {규모}의 용암동굴"],
               ["{탐라문화제}(10월)", "{종합적}인 {향토}문화축제"],
               ["비자림 {삼림욕장}", ""],
               ["협재해수욕장", ""],
               ["성산 {일출} 축제(12~1월)", "{기원}축제, 문화관광축제"],
               ["{성산일출봉}", "해가 뜨는 모습을 볼 수 있는 곳 ※섭지코지 드라마 {촬영지}"],
               ["{유채꽃} 축제(11~4월)", "유채꽃을 {소재}로 한 다양한 체험프로그램"]],
              en=[["한라산", "the highest mountain in Korea"],
                  ["만장굴", "World Natural Heritage; a lava cave on a "
                             "world scale"],
                  ["탐라 Culture Festival (October)",
                   "a comprehensive festival of local culture"],
                  ["비자림 forest-bathing ground", ""],
                  ["협재 beach", ""],
                  ["성산 Sunrise Festival (December–January)",
                   "a festival of wishes; a culture and tourism festival"],
                  ["성산일출봉",
                   "a place where the sun can be seen rising ※ 섭지코지, "
                   "a filming location for television dramas"],
                  ["Rape Flower Festival (November–April)",
                   "a variety of hands-on programmes on the theme of rape "
                   "flowers"]]),
        FIGURE("성산일출봉", image="seongsan.jpg",
               alt="성산일출봉 seen from the air: a broad green crater "
                   "ringed by cliffs, jutting into the sea"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "삼다도(三多島)를 아세요?", translation=
                "Do you know 삼다도 (三多島)?" "\n\n"
                "제주도 is called 삼다도 because it has a great deal of "
                "three things (wind, stones and women). Being an island, "
                "제주도 had a lot of wind, and because it is a volcanic "
                "island it had a lot of basalt (stones). And it is said that "
                "because the men who went out to sea to catch fish often "
                "died, women came to be relatively many. The women who were "
                "left had to take charge of the household, and many of them "
                "became 해녀 (women who go down into the sea and bring back "
                "seafood such as sea mustard and shellfish). In 2016 the "
                "해녀 culture of 제주도 was inscribed as a UNESCO Intangible "
                "Cultural Heritage of Humanity."),
        PARAGRAPH("제주도는 세 가지(바람, 돌, 여자)가 많아서 {삼다도}라고 {불린다|불리다}. 제주도는 "
                  "섬이라 바람이 많이 불었고, 화산섬이기 때문에 {현무암}(돌)이 많았다. 그리고 물고기를 "
                  "잡으러 바다로 나간 남자들이 죽는 경우가 많아 여자들이 {상대적}으로 많아졌다고 한다. "
                  "남은 여자들이 집안을 {책임져야|책임지다} 했는데 이들 중에는 {해녀}(바다 속에 들어가 "
                  "{미역}이나 조개 등 {해산물}을 {거두어|거두다} 오는 여성)가 되는 사람들이 많았다. "
                  "2016년에 제주도의 해녀 문화가 유네스코 {인류무형문화유산}으로 "
                  "{등재되었다|등재되다}."),
        FIGURE("제주 해녀", image="haenyeo.jpg",
               alt="Four 해녀 in black wetsuits in the sea beside their "
                   "orange floats"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 강원 지역의 모습은 어떠할까?"),
        BULLET("강원 지역은 태백산맥을 경계로 동쪽을 ( 영동 ) 지방, 서쪽을 ( 영서 ) 지방으로 "
               "구분한다."),
        BULLET("강원도는 산지가 많아 밭농사와 고랭지 농업이 발달하였고 대관령 목장 등을 중심으로 "
               "( 목축업 )도 발달하였다."),
        BULLET("2018년에는 강원도 평창에서 ( 동계 올림픽 )을 개최하였다."),
        BULLET("강릉 ( 단오제 )는 단오를 전후하여 강원도에서 벌이는 축제로 풍년과 집안의 태평을 "
               "기원하였다."),
        HEADING(3, "02 제주 지역의 모습은 어떠할까?"),
        BULLET("( 제주도 )는 한국에서 가장 큰 섬으로 한반도 남쪽에 위치하고 있다."),
        BULLET("제주도 중앙에는 ( 한라산 )이 있는데 한국에서 가장 높은 산이다."),
        BULLET("제주도는 아름다운 자연 경관과 따뜻한 날씨 덕분에 한국의 대표적인 ( 관광지 )가 "
               "되었다."),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[지역마다 다른 사투리, 무슨 뜻일까?]", translation=
                "Dialects differ from region to region: what do they mean?"
                "\n\n"
                "사투리 (or 방언, dialect) means speech, other than the "
                "standard language, that is mainly used in a particular "
                "region or part of the country. If you use dialect, you may "
                "not be well understood by people from other regions, but "
                "people who speak the same dialect can feel close to one "
                "another. Also, when dialect is used in a play or film set "
                "in a particular region, it can be portrayed a little more "
                "true to life. Let us join the dialect used in each region "
                "to its meaning."),
        PARAGRAPH("{사투리}(또는 {방언})란 어떤 지역이나 지방에서 주로 사용하는, {표준어}가 아닌 "
                  "말을 말한다. 사투리를 사용하면 다른 지역 사람과는 {의사소통}이 잘 되지 않을 수도 "
                  "있지만 같은 사투리를 쓰는 사람들끼리는 {친근한|친근하다} 느낌을 가질 수 있다. 또, "
                  "어떤 지역을 {배경}으로 하는 연극이나 영화에서 사투리를 쓰면 좀 더 "
                  "{실감나게|실감나다} 표현할 수 있다. 각 지역에서 사용하는 사투리와 그 뜻을 연결해 "
                  "보자."),
        TABLE(["지역 사투리", "표준어"],
              [["평안도: 이 노래 드더 봔?", "나무에 무엇이 달렸습니까?"],
               ["함경도: 낭게 무시기 달렸음메?", "근데 여긴 어쩐 일이야?"],
               ["황해도: 누구라 갖다 놔서?", "정말 오랜만이다."],
               ["강원도: 안녕히 가시래요.", "안녕히 가세요."],
               ["충청도: 근데 여긴 우쩐 일이여?", "명치가 아프다고 하지 않았니."],
               ["전라도: 겁나게 오랜만이구마잉.", "어서 오세요."],
               ["경상도: 멩치가 우리하다 안 카나.", "이 노래 들어봤니?"],
               ["제주도: 혼저옵서예.", "누가 갖다 놨어?"]],
              en=(["Regional dialect", "Standard Korean"],
                  [["평안도 dialect", "What is hanging on the tree?"],
                   ["함경도 dialect", "But what brings you here?"],
                   ["황해도 dialect", "It really has been a long time."],
                   ["강원도 dialect", "Goodbye. (to someone leaving)"],
                   ["충청도 dialect",
                    "Didn’t you say the pit of your stomach hurt?"],
                   ["전라도 dialect", "Welcome. Do come in."],
                   ["경상도 dialect", "Have you heard this song?"],
                   ["제주도 dialect", "Who brought it and put it here?"]])),
        SOURCE("[출처] 네이버 지식백과, 방언"),
        PARAGRAPH("★ 본인이 알고 있는 한국의 지역 사투리를 한 가지씩 이야기해 봅시다.",
                  "Let us each tell one piece of Korean regional dialect "
                  "that we know."),
    ],

    extraAnnotations={
        "대표적": dict(
            hanja="代表的", meaning="representative, leading",
            characters=[("代", "대", "to stand in for — as in 대신, 시대"),
                        ("表", "표", "to show, a surface — as in 표현, 발표"),
                        ("的", "적", "the suffix “-al, -ic” — as in 상대적, 종합적")],
            notes=["대표적인 관광지 “a leading tourist destination”. The "
                   "verb is 대표하다 “to stand for”, as in 한국을 대표하는 "
                   "관광지 on p. 256."],
            surfaces=["대표적인"],
        ),
        "관광지": dict(
            hanja="觀光地", meaning="a tourist destination",
            characters=[("觀", "관", "to look at — as in 관찰, 경관"),
                        ("光", "광", "light, a sight — as in 광복, 영광"),
                        ("地", "지", "land, a place — as in 지역, 촬영지")],
            notes=["관광업 “the tourist industry”, 관광 자원 “tourism "
                   "resources”."],
        ),
        "한반도": dict(
            hanja="韓半島", meaning="the Korean peninsula",
            characters=[("韓", "한", "Korea — as in 한국, 한우"),
                        ("半", "반", "half — as in 절반, 반도"),
                        ("島", "도", "an island — as in 삼다도, 독도")],
            notes=["반도 “a half-island” is a peninsula."],
        ),
        "태백산맥": dict(
            hanja="太白山脈", meaning="the 태백 mountain range",
            characters=[("太", "태", "great — as in 태평양, 태양"),
                        ("白", "백", "white — as in 백두산, 흑백"),
                        ("山", "산", "a mountain — as in 화산, 산지"),
                        ("脈", "맥", "a vein, a line — as in 맥박, 문맥")],
            notes=["The range that runs down the east coast of the "
                   "peninsula. 산맥 is a mountain range."],
        ),
        "기준": dict(
            hanja="基準", meaning="a standard, a reference line",
            characters=[("基", "기", "a base — as in 기본, 기초"),
                        ("準", "준", "a level, a standard — as in 표준어, 수준")],
            notes=["A을 기준으로 “taking A as the line”. The review on "
                   "p. 257 says 태백산맥을 경계로 “with the 태백산맥 as the "
                   "boundary”."],
        ),
        "영동 지방": dict(
            hanja="嶺東地方", meaning="the 영동 area, east of the passes",
            characters=[("嶺", "영", "a mountain pass — as in 대관령"),
                        ("東", "동", "east — as in 동서, 동해"),
                        ("地", "지", "land — as in 지역, 지형"),
                        ("方", "방", "a direction, a region — as in 방언, 방향")],
            notes=["“East of the pass”, the pass being 대관령."],
        ),
        "영서 지방": dict(
            hanja="嶺西地方", meaning="the 영서 area, west of the passes",
            characters=[("嶺", "영", "a mountain pass — as in 대관령"),
                        ("西", "서", "west — as in 동서, 서양"),
                        ("地", "지", "land — as in 지역, 지형"),
                        ("方", "방", "a direction, a region — as in 방언, 방향")],
        ),
        "비하다": dict(
            hanja="比하다", meaning="to compare",
            characters=[("比", "비", "to compare — as in 비교, 비율")],
            notes=["A에 비해 “compared with A”."],
            surfaces=["비해"],
        ),
        "따다": dict(
            meaning="to take (from); here, to take the first syllables of names",
            notes=["A native word with several uses: 사과를 따다 “to pick an "
                   "apple”, 자격증을 따다 “to get a certificate”, and here "
                   "앞글자를 따서 짓다 “to name by taking the first syllables”. "
                   "The common idea is taking something off a larger whole."],
        ),
        "앞글자": dict(
            hanja="앞글字", meaning="the first letter, the first syllable",
            characters=[("字", "자", "a character, a letter — as in 글자, 한자")],
            notes=["앞 “the front” and 글자 “a letter”. 앞글자를 따다 “to "
                   "take the first syllables”: 강릉 and 원주 give 강원."],
        ),
        "지어지다": dict(
            meaning="to be made, to be given (of a name)",
            notes=["The passive of 짓다 “to build, to make”; 이름을 짓다 "
                   "“to give a name”. The same 짓다 is in 농사를 짓다 “to "
                   "farm”."],
            surfaces=["지어진"],
        ),
        "산지": dict(
            hanja="山地", meaning="mountain land, hill country",
            characters=[("山", "산", "a mountain — as in 화산, 한라산"),
                        ("地", "지", "land — as in 지형, 고랭지")],
        ),
        "밭농사": dict(
            hanja="밭農事", meaning="dry-field farming",
            characters=[("農", "농", "farming — as in 농업, 농촌"),
                        ("事", "사", "a matter, work — as in 행사, 공사")],
            notes=["밭 is a dry field, against 논 “a paddy”: 논농사 is rice "
                   "farming."],
        ),
        "고랭지 농업": dict(
            hanja="高冷地農業", meaning="highland agriculture",
            characters=[("高", "고", "high — as in 고속도로, 최고"),
                        ("冷", "랭", "cold — as in 냉장고, 냉면"),
                        ("地", "지", "land — as in 산지, 지대"),
                        ("農", "농", "farming — as in 농사, 농촌"),
                        ("業", "업", "work, an industry — as in 목축업, 관광업")],
            notes=["고랭지 is high, cool land."],
        ),
        "재배하다": dict(
            hanja="栽培하다", meaning="to grow, to cultivate",
            characters=[("栽", "재", "to plant"),
                        ("培", "배", "to bank up, to nurture — as in 배양")],
            notes=["재배함 is the noun form the margin notes close on."],
            surfaces=["재배함"],
        ),
        "가꾸다": dict(
            meaning="to tend, to grow (plants)",
            notes=["심어 가꾸다 “to plant and tend”."],
            surfaces=["가꿈"],
        ),
        "목장": dict(
            hanja="牧場", meaning="a ranch, a stock farm",
            characters=[("牧", "목", "to graze, to herd — as in 목축업, 유목"),
                        ("場", "장", "a place, a ground — as in 해수욕장, 시장")],
        ),
        "목축업": dict(
            hanja="牧畜業", meaning="stock farming, the livestock industry",
            characters=[("牧", "목", "to graze, to herd — as in 목장"),
                        ("畜", "축", "livestock — as in 가축, 축산"),
                        ("業", "업", "work, an industry — as in 농업, 관광업")],
        ),
        "자연 경관": dict(
            hanja="自然景觀", meaning="natural scenery",
            characters=[("自", "자", "self — as in 자치, 자유"),
                        ("然", "연", "so, as it is — as in 당연, 우연"),
                        ("景", "경", "a view — as in 배경, 풍경"),
                        ("觀", "관", "to look at — as in 관광, 관찰")],
        ),
        "뛰어나다": dict(
            meaning="to be outstanding",
            surfaces=["뛰어나"],
        ),
        "자리매김하다": dict(
            meaning="to establish itself, to take its place",
            notes=["자리 “a place” and 매김, from 매기다 “to rate, to "
                   "assign”."],
            surfaces=["자리매김하고"],
        ),
        "해수욕장": dict(
            hanja="海水浴場", meaning="a bathing beach",
            characters=[("海", "해", "the sea — as in 해녀, 해산물"),
                        ("水", "수", "water — as in 수영, 홍수"),
                        ("浴", "욕", "to bathe — as in 목욕, 삼림욕장"),
                        ("場", "장", "a place, a ground — as in 목장, 스키장")],
            notes=["The maps print 낙산해수욕장 and 협재해수욕장 closed up."],
        ),
        "동계": dict(
            hanja="冬季", meaning="winter, the winter season",
            characters=[("冬", "동", "winter — as in 동지, 월동"),
                        ("季", "계", "a season — as in 계절, 하계")],
            notes=["동계 올림픽 “the Winter Olympics”; 하계 is the summer "
                   "one."],
        ),
        "개최하다": dict(
            hanja="開催하다", meaning="to hold, to host (an event)",
            characters=[("開", "개", "to open — as in 개방, 공개"),
                        ("催", "최", "to urge, to hold — as in 주최")],
            surfaces=["개최하기도"],
        ),
        "화천 산천어 축제": dict(
            hanja="華川山川魚祝祭",
            meaning="the 화천 산천어 (cherry salmon) Festival",
            characters=[("華", "화", "splendid — as in 화려"),
                        ("川", "천", "a stream — as in 춘천, 하천"),
                        ("山", "산", "a mountain"),
                        ("川", "천", "a stream"),
                        ("魚", "어", "a fish — as in 인어, 어업"),
                        ("祝", "축", "to celebrate — as in 축하"),
                        ("祭", "제", "a rite, a festival — as in 단오제, 제사")],
            notes=["산천어 “the fish of mountain streams” is the cherry "
                   "salmon that stays in fresh water. 화천 is a county in "
                   "the north of 강원."],
        ),
        "빙판": dict(
            hanja="氷板", meaning="a sheet of ice, an icy surface",
            characters=[("氷", "빙", "ice — as in 빙수, 빙하"),
                        ("板", "판", "a board — as in 간판, 칠판")],
        ),
        "각양각색": dict(
            hanja="各樣各色", meaning="every kind, all sorts",
            characters=[("各", "각", "each — as in 각각, 각자"),
                        ("樣", "양", "a shape, a manner — as in 모양, 다양"),
                        ("各", "각", "each"),
                        ("色", "색", "a colour — as in 색깔, 특색")],
            notes=["“Each shape, each colour”."],
        ),
        "볼거리": dict(
            meaning="things to see, a sight",
            notes=["보다 with 거리 “material for”: 먹을거리 “things to "
                   "eat”, 즐길 거리 “things to enjoy”."],
        ),
        "얼음낚시": dict(
            meaning="ice fishing",
            notes=["얼음 “ice” and 낚시 “fishing, angling”. The margin note "
                   "spaces it 얼음 낚시."],
        ),
        "썰매타기": dict(
            meaning="sledging",
            notes=["썰매 “a sledge” and 타기 “riding”. 눈썰매 is a snow "
                   "sledge."],
        ),
        "눈꽃": dict(
            meaning="snow flowers: snow lying on branches like blossom",
            notes=["눈 “snow” and 꽃 “a flower”."],
        ),
        "한우": dict(
            hanja="韓牛", meaning="Korean native cattle; their beef",
            characters=[("韓", "한", "Korea — as in 한국, 한반도"),
                        ("牛", "우", "cattle — as in 우유")],
        ),
        "우수성": dict(
            hanja="優秀性", meaning="excellence",
            characters=[("優", "우", "superior — as in 우승, 배우"),
                        ("秀", "수", "outstanding — as in 수재"),
                        ("性", "성", "a nature, “-ness” — as in 가능성, 중요성")],
        ),
        "전승": dict(
            hanja="傳承", meaning="handing down, transmission",
            characters=[("傳", "전", "to hand on — as in 전통, 전달"),
                        ("承", "승", "to receive, to carry on — as in 계승, 승인")],
        ),
        "보존": dict(
            hanja="保存", meaning="preservation",
            characters=[("保", "보", "to keep, to protect — as in 보호, 보전"),
                        ("存", "존", "to exist — as in 존재, 생존")],
            notes=["보존되다 “to be preserved”. 보전 (保全), in 생물권 "
                   "보전지역, is keeping something whole."],
        ),
        "국립공원": dict(
            hanja="國立公園", meaning="a national park",
            characters=[("國", "국", "a country — as in 한국, 국가"),
                        ("立", "립", "to stand, to set up — as in 설립, 독립"),
                        ("公", "공", "public — as in 공공, 공무원"),
                        ("園", "원", "a garden — as in 정원, 동물원")],
        ),
        "단오제": dict(
            hanja="端午祭", meaning="the 단오 festival (of 강릉)",
            characters=[("端", "단", "the beginning, an end — as in 첨단"),
                        ("午", "오", "noon; the fifth — as in 오전, 오후"),
                        ("祭", "제", "a rite, a festival — as in 축제, 탐라문화제")],
            notes=["단오 is the fifth day of the fifth lunar month. The "
                   "review on p. 257 says of it 풍년과 집안의 태평을 "
                   "기원하였다 “people prayed for a good harvest and peace "
                   "in the home”."],
        ),
        "세계문화유산": dict(
            hanja="世界文化遺産", meaning="world cultural heritage",
            characters=[("世", "세", "a generation, the world — as in 세대"),
                        ("界", "계", "a boundary, a sphere — as in 경계, 한계"),
                        ("文", "문", "writing, culture — as in 문화, 문자"),
                        ("化", "화", "to become — as in 변화, 문화"),
                        ("遺", "유", "to leave behind — as in 유적, 유물"),
                        ("産", "산", "to produce; property — as in 재산, 해산물")],
        ),
        "오죽헌": dict(
            hanja="烏竹軒", meaning="오죽헌, the “Black Bamboo House” in 강릉",
            characters=[("烏", "오", "a crow; black"),
                        ("竹", "죽", "bamboo — as in 죽순"),
                        ("軒", "헌", "a house with eaves, a pavilion")],
            notes=["Named after the black bamboo that grows round it."],
        ),
        "신사임당": dict(
            hanja="申師任堂", meaning="신사임당 (1504–1551)",
            characters=[("申", "신", "the surname 신"),
                        ("師", "사", "a teacher — as in 교사, 의사"),
                        ("任", "임", "to entrust — as in 책임, 담임"),
                        ("堂", "당", "a hall — as in 식당, 강당")],
            notes=["Painter and poet of the 조선 period and the mother of "
                   "율곡 이이. 사임당 is her pen name. She is on the "
                   "50,000-won note."],
        ),
        "율곡 이이": dict(
            hanja="栗谷 李珥", meaning="율곡 이이 (1536–1584)",
            characters=[("栗", "율", "a chestnut"),
                        ("谷", "곡", "a valley — as in 계곡"),
                        ("李", "이", "the surname 이"),
                        ("珥", "이", "an ear ornament")],
            notes=["Confucian scholar of the 조선 period. 율곡 “Chestnut "
                   "Valley” is his pen name, 이이 his name. He is on the "
                   "5,000-won note."],
        ),
        "생가": dict(
            hanja="生家", meaning="the house where someone was born",
            characters=[("生", "생", "to be born, to live — as in 생일, 생태계"),
                        ("家", "가", "a house — as in 가족, 국가")],
        ),
        "석탄박물관": dict(
            hanja="石炭博物館", meaning="a coal museum",
            characters=[("石", "석", "stone — as in 석유, 보석"),
                        ("炭", "탄", "charcoal, coal — as in 연탄, 탄소"),
                        ("博", "박", "wide, broad — as in 박사"),
                        ("物", "물", "a thing — as in 동식물, 해산물"),
                        ("館", "관", "a hall — as in 도서관, 대사관")],
            notes=["석탄 is coal; 태백 was a coal-mining town."],
        ),
        "비무장지대": dict(
            hanja="非武裝地帶", meaning="a demilitarised zone; the DMZ",
            characters=[("非", "비", "not — as in 비상, 비공개"),
                        ("武", "무", "military — as in 무기, 현무암"),
                        ("裝", "장", "to equip, to dress — as in 장비, 포장"),
                        ("地", "지", "land — as in 지역, 지대"),
                        ("帶", "대", "a belt, a zone — as in 열대, 휴대")],
        ),
        "무장": dict(
            hanja="武裝", meaning="arming, armament",
            characters=[("武", "무", "military — as in 무기, 무력"),
                        ("裝", "장", "to equip, to dress — as in 장비, 포장")],
        ),
        "장비": dict(
            hanja="裝備", meaning="equipment",
            characters=[("裝", "장", "to equip, to dress — as in 무장, 포장"),
                        ("備", "비", "to prepare — as in 준비, 대비")],
        ),
        "갖추다": dict(
            meaning="to have ready, to be equipped with",
            surfaces=["갖추는"],
        ),
        "금지되다": dict(
            hanja="禁止되다", meaning="to be forbidden",
            characters=[("禁", "금", "to forbid — as in 금연"),
                        ("止", "지", "to stop — as in 정지, 중지")],
            surfaces=["금지된"],
        ),
        "휴전선": dict(
            hanja="休戰線", meaning="the armistice line",
            characters=[("休", "휴", "to rest — as in 휴일, 휴가"),
                        ("戰", "전", "war — as in 전쟁"),
                        ("線", "선", "a line — as in 노선, 38도선")],
            notes=["The map calls it 군사 분계선 “the military demarcation "
                   "line”, with 북방 한계선 and 남방 한계선, the northern "
                   "and southern limit lines, on either side."],
        ),
        "좌우": dict(
            hanja="左右", meaning="left and right; from side to side",
            characters=[("左", "좌", "left — as in 좌회전, 좌측"),
                        ("右", "우", "right — as in 우회전, 우측")],
            notes=["Here the length of the zone from west to east."],
        ),
        "지니다": dict(
            meaning="to carry, to bear, to keep",
            notes=["아픈 역사를 지닌 곳 “a place that carries a painful "
                   "history”."],
            surfaces=["지닌"],
        ),
        "발길": dict(
            meaning="footsteps, one’s steps",
            notes=["발길이 닿다 “for steps to reach”, to set foot "
                   "somewhere; 발길이 닿지 않다 “to be untrodden”."],
        ),
        "생태계": dict(
            hanja="生態系", meaning="an ecosystem",
            characters=[("生", "생", "to live — as in 생물, 생활"),
                        ("態", "태", "a state, a form — as in 상태, 태도"),
                        ("系", "계", "a system — as in 체계, 계통")],
            notes=["생태 is ecology: 생태계적 가치 and 생태적 가치 are "
                   "both “ecological value”, and 자연생태 on the map is "
                   "“nature and ecology”."],
        ),
        "인정받다": dict(
            hanja="認定받다", meaning="to be recognised",
            characters=[("認", "인", "to recognise — as in 확인, 인증"),
                        ("定", "정", "to settle — as in 결정, 지정")],
            notes=["p. 255 prints it 인정 받아 with a space, p. 256 "
                   "인정받아 without."],
            surfaces=["인정 받아", "인정받아"],
        ),
        "인접": dict(
            hanja="隣接", meaning="adjoining, being next to",
            characters=[("隣", "인", "a neighbour — as in 인근"),
                        ("接", "접", "to touch, to join — as in 직접, 접촉")],
        ),
        "생물권 보전지역": dict(
            hanja="生物圈保全地域", meaning="a biosphere reserve",
            characters=[("生", "생", "to live — as in 생태계, 생활"),
                        ("物", "물", "a thing — as in 동식물, 박물관"),
                        ("圈", "권", "a sphere, a zone — as in 수도권, 문화권"),
                        ("保", "보", "to keep, to protect — as in 보존, 보호"),
                        ("全", "전", "whole — as in 안전, 전체"),
                        ("地", "지", "land — as in 지역, 지형"),
                        ("域", "역", "an area — as in 구역, 영역")],
        ),
        "지정되다": dict(
            hanja="指定되다", meaning="to be designated",
            characters=[("指", "지", "to point — as in 지시, 지도"),
                        ("定", "정", "to settle — as in 결정, 인정")],
            surfaces=["지정되었다"],
        ),
        "행정 구역": dict(
            hanja="行政區域", meaning="an administrative district",
            characters=[("行", "행", "to carry out — as in 행동, 시행"),
                        ("政", "정", "to govern — as in 정부, 정치"),
                        ("區", "구", "a district — as in 구분, 구청"),
                        ("域", "역", "an area — as in 지역, 영역")],
        ),
        "명칭": dict(
            hanja="名稱", meaning="a name, a designation",
            characters=[("名", "명", "a name — as in 유명, 명소"),
                        ("稱", "칭", "to call — as in 호칭, 칭찬")],
        ),
        "제주특별자치도": dict(
            hanja="濟州特別自治道",
            meaning="Jeju Special Self-Governing Province",
            characters=[("濟", "제", "to cross; to help — as in 경제"),
                        ("州", "주", "a province, a town — as in 원주, 경주"),
                        ("特", "특", "special — as in 특징, 독특"),
                        ("別", "별", "separate — as in 구별, 차별"),
                        ("自", "자", "self — as in 자연, 자유"),
                        ("治", "치", "to govern — as in 정치, 통치"),
                        ("道", "도", "a province — as in 강원도, 경상도")],
            notes=["자치 is self-government. 강원 carries the same title, "
                   "강원특별자치도, the heading on p. 255."],
        ),
        "타원형": dict(
            hanja="楕圓形", meaning="an oval, an ellipse",
            characters=[("楕", "타", "long and round"),
                        ("圓", "원", "round, a circle — as in 원형, 공원 (not this 園)"),
                        ("形", "형", "a shape — as in 지형, 형태")],
        ),
        "나뉘다": dict(
            meaning="to be divided",
            notes=["The passive of 나누다 “to divide”."],
            surfaces=["나뉜다"],
        ),
        "화산": dict(
            hanja="火山", meaning="a volcano",
            characters=[("火", "화", "fire — as in 화재, 화요일"),
                        ("山", "산", "a mountain — as in 산지, 한라산")],
            notes=["화산 활동 “volcanic activity”, 화산 지형 “volcanic "
                   "landforms”, 화산섬 “a volcanic island”."],
        ),
        "오름": dict(
            meaning="an 오름, one of the small volcanic cones of 제주",
            notes=["A 제주 word, from 오르다 “to climb”. The book glosses "
                   "it 작은 화산 “a small volcano”."],
        ),
        "용암동굴": dict(
            hanja="鎔巖洞窟", meaning="a lava cave, a lava tube",
            characters=[("鎔", "용", "to melt"),
                        ("巖", "암", "rock — as in 현무암, 암석"),
                        ("洞", "동", "a hollow, a cave — as in 동네"),
                        ("窟", "굴", "a cave — as in 만장굴")],
        ),
        "주상절리": dict(
            hanja="柱狀節理", meaning="columnar joints (in rock)",
            characters=[("柱", "주", "a pillar — as in 전신주"),
                        ("狀", "상", "a shape, a state — as in 상태, 형상"),
                        ("節", "절", "a joint — as in 관절, 계절"),
                        ("理", "리", "the grain, a principle — as in 지리, 이유")],
            notes=["“Pillar-shaped joints”: the cliffs of six-sided "
                   "columns on the south coast of 제주."],
        ),
        "용암": dict(
            hanja="鎔巖", meaning="lava",
            characters=[("鎔", "용", "to melt"),
                        ("巖", "암", "rock — as in 현무암, 암석")],
        ),
        "식다": dict(
            meaning="to cool, to go cold",
            surfaces=["식어서"],
        ),
        "굳다": dict(
            meaning="to harden, to set",
            notes=["굳어지다 “to become hard”."],
            surfaces=["굳을"],
        ),
        "육각기둥": dict(
            hanja="六角기둥", meaning="a six-sided column, a hexagonal prism",
            characters=[("六", "육", "six"),
                        ("角", "각", "an angle, a corner — as in 삼각형, 각도")],
            notes=["기둥 “a pillar” is the native word."],
        ),
        "지형": dict(
            hanja="地形", meaning="landforms, terrain",
            characters=[("地", "지", "land — as in 지역, 산지"),
                        ("形", "형", "a shape — as in 타원형, 형태")],
        ),
        "희귀": dict(
            hanja="稀貴", meaning="rarity; (희귀하다) to be rare",
            characters=[("稀", "희", "sparse, rare — as in 희박, 희소"),
                        ("貴", "귀", "precious — as in 귀중, 귀하다")],
            notes=["희귀한 동식물 “rare animals and plants”. The margin "
                   "explains it with the same 귀: 드물고 귀함."],
            surfaces=["희귀한"],
        ),
        "드물다": dict(
            meaning="to be scarce, uncommon",
            surfaces=["드물고"],
        ),
        "동식물": dict(
            hanja="動植物", meaning="animals and plants",
            characters=[("動", "동", "to move — as in 동물, 운동"),
                        ("植", "식", "to plant — as in 식물, 식목일"),
                        ("物", "물", "a thing — as in 해산물, 박물관")],
            notes=["동물 and 식물 run together."],
        ),
        "세계자연유산": dict(
            hanja="世界自然遺産", meaning="World Natural Heritage",
            characters=[("世", "세", "a generation, the world — as in 세대"),
                        ("界", "계", "a boundary, a sphere — as in 경계, 한계"),
                        ("自", "자", "self — as in 자치, 자유"),
                        ("然", "연", "so, as it is — as in 당연, 우연"),
                        ("遺", "유", "to leave behind — as in 유적, 유물"),
                        ("産", "산", "to produce; property — as in 재산, 해산물")],
        ),
        "한라산": dict(
            hanja="漢拏山", meaning="한라산, the mountain of 제주 (1950 m)",
            characters=[("漢", "한", "the Milky Way; Han — as in 한강, 한자"),
                        ("拏", "라", "to pull, to seize"),
                        ("山", "산", "a mountain — as in 화산, 설악산")],
            notes=["“The mountain high enough to pull down the Milky "
                   "Way”."],
        ),
        "관광 자원": dict(
            hanja="觀光資源", meaning="tourism resources",
            characters=[("觀", "관", "to look at — as in 관광지, 경관"),
                        ("光", "광", "light, a sight — as in 광복, 영광"),
                        ("資", "자", "resources, capital — as in 자료, 투자"),
                        ("源", "원", "a source — as in 근원, 원천")],
        ),
        "꼽히다": dict(
            meaning="to be counted as, to be named among",
            notes=["The passive of 꼽다 “to count on one’s fingers”."],
            surfaces=["꼽힌다"],
        ),
        "규모": dict(
            hanja="規模", meaning="scale, size",
            characters=[("規", "규", "a rule — as in 규칙, 규범"),
                        ("模", "모", "a pattern — as in 모양, 모범")],
        ),
        "탐라문화제": dict(
            hanja="耽羅文化祭", meaning="the 탐라 Culture Festival",
            characters=[("耽", "탐", "to be absorbed in (here for its sound)"),
                        ("羅", "라", "gauze, a net — as in 신라"),
                        ("文", "문", "writing, culture — as in 문화, 문자"),
                        ("化", "화", "to become — as in 변화, 문화"),
                        ("祭", "제", "a rite, a festival — as in 축제, 단오제")],
            notes=["탐라 is the old name of 제주."],
        ),
        "종합적": dict(
            hanja="綜合的", meaning="comprehensive, all-round",
            characters=[("綜", "종", "to gather together"),
                        ("合", "합", "to join — as in 합격, 연합"),
                        ("的", "적", "the suffix “-al, -ic” — as in 대표적, 상대적")],
        ),
        "향토": dict(
            hanja="鄕土", meaning="one’s native district; local",
            characters=[("鄕", "향", "a home village — as in 고향"),
                        ("土", "토", "earth — as in 국토, 토요일")],
            notes=["향토문화 “local culture”, 향토 음식 “local food”."],
        ),
        "삼림욕장": dict(
            hanja="森林浴場", meaning="a forest-bathing ground",
            characters=[("森", "삼", "a forest"),
                        ("林", "림", "woods — as in 산림, 비자림"),
                        ("浴", "욕", "to bathe — as in 목욕, 해수욕장"),
                        ("場", "장", "a place, a ground — as in 목장, 시장")],
            notes=["삼림욕 is walking in the woods for the good of the "
                   "air. 비자림 is a wood of 비자 (nutmeg yew) trees."],
        ),
        "일출": dict(
            hanja="日出", meaning="sunrise",
            characters=[("日", "일", "the sun, a day — as in 일요일, 생일"),
                        ("出", "출", "to come out — as in 출구, 수출")],
            notes=["Sunset is 일몰."],
        ),
        "기원": dict(
            hanja="祈願", meaning="a prayer, a wish",
            characters=[("祈", "기", "to pray — as in 기도"),
                        ("願", "원", "to wish — as in 소원, 원하다")],
            notes=["기원축제 “a festival of wishes” for the new year; "
                   "기원하다 “to pray for”."],
        ),
        "성산일출봉": dict(
            hanja="城山日出峰", meaning="성산일출봉, “Sunrise Peak” at 성산",
            characters=[("城", "성", "a fortress, a walled town"),
                        ("山", "산", "a mountain"),
                        ("日", "일", "the sun — as in 일출"),
                        ("出", "출", "to come out — as in 출구, 수출"),
                        ("峰", "봉", "a peak — as in 최고봉")],
        ),
        "촬영지": dict(
            hanja="撮影地", meaning="a filming location",
            characters=[("撮", "촬", "to take (a picture)"),
                        ("影", "영", "a shadow, an image — as in 영화, 영향"),
                        ("地", "지", "land, a place — as in 관광지, 지역")],
        ),
        "유채꽃": dict(
            hanja="油菜꽃", meaning="rape flowers, canola blossom",
            characters=[("油", "유", "oil — as in 석유, 주유소"),
                        ("菜", "채", "a vegetable — as in 채소, 야채")],
            notes=["유채 “the oil vegetable” is rape, grown for its seed."],
        ),
        "소재": dict(
            hanja="素材", meaning="material, subject matter",
            characters=[("素", "소", "plain; an element — as in 요소, 소박"),
                        ("材", "재", "material — as in 재료, 인재")],
            notes=["A를 소재로 한 “on the theme of A, made out of A”."],
        ),
        "삼다도": dict(
            hanja="三多島", meaning="“the island of three plenties”, 제주",
            characters=[("三", "삼", "three"),
                        ("多", "다", "many — as in 다양, 다문화"),
                        ("島", "도", "an island — as in 한반도, 독도")],
            notes=["The three are wind, stones and women."],
        ),
        "불리다": dict(
            meaning="to be called",
            notes=["The passive of 부르다 “to call”. A라고 불리다 “to be "
                   "called A”."],
            surfaces=["불린다"],
        ),
        "현무암": dict(
            hanja="玄武巖", meaning="basalt",
            characters=[("玄", "현", "dark, black"),
                        ("武", "무", "military — as in 무기, 무장"),
                        ("巖", "암", "rock — as in 용암, 암석")],
            notes=["The dark, pitted volcanic stone of 제주."],
        ),
        "상대적": dict(
            hanja="相對的", meaning="relative",
            characters=[("相", "상", "each other — as in 상담, 상호"),
                        ("對", "대", "to face — as in 반대, 대화"),
                        ("的", "적", "the suffix “-al, -ic” — as in 대표적, 종합적")],
            notes=["상대적으로 “relatively”."],
        ),
        "책임지다": dict(
            hanja="責任지다", meaning="to take responsibility for",
            characters=[("責", "책", "a duty, blame — as in 자책"),
                        ("任", "임", "to entrust — as in 담임, 임무")],
            notes=["집안을 책임지다 “to take charge of the household”."],
            surfaces=["책임져야"],
        ),
        "해녀": dict(
            hanja="海女", meaning="a 해녀, a woman diver of 제주",
            characters=[("海", "해", "the sea — as in 해산물, 해수욕장"),
                        ("女", "녀", "a woman — as in 여자, 남녀")],
        ),
        "미역": dict(
            meaning="sea mustard (wakame), a brown seaweed",
            notes=["The seaweed of 미역국."],
        ),
        "해산물": dict(
            hanja="海産物", meaning="seafood, produce of the sea",
            characters=[("海", "해", "the sea — as in 해녀, 해안"),
                        ("産", "산", "to produce — as in 생산, 산업"),
                        ("物", "물", "a thing — as in 동식물, 박물관")],
        ),
        "거두다": dict(
            meaning="to gather in, to harvest",
            surfaces=["거두어"],
        ),
        "인류무형문화유산": dict(
            hanja="人類無形文化遺産",
            meaning="Intangible Cultural Heritage of Humanity",
            characters=[("人", "인", "a person — as in 인구, 외국인"),
                        ("類", "류", "a kind — as in 종류, 분류"),
                        ("無", "무", "without — as in 무료, 무장 (not this 武)"),
                        ("形", "형", "a shape — as in 지형, 타원형"),
                        ("文", "문", "writing, culture — as in 문화, 문자"),
                        ("化", "화", "to become — as in 변화, 문화"),
                        ("遺", "유", "to leave behind — as in 유적, 유물"),
                        ("産", "산", "to produce; property — as in 재산, 해산물")],
            notes=["인류 is humankind; 무형 “without shape” is "
                   "intangible."],
        ),
        "등재되다": dict(
            hanja="登載되다", meaning="to be inscribed, to be entered on a list",
            characters=[("登", "등", "to climb; to enter — as in 등록, 등산"),
                        ("載", "재", "to load, to record — as in 기재, 연재")],
            surfaces=["등재되었다"],
        ),
        "사투리": dict(
            meaning="a dialect, regional speech",
            notes=["The everyday word; 방언 is the Sino-Korean one."],
        ),
        "방언": dict(
            hanja="方言", meaning="a dialect",
            characters=[("方", "방", "a direction, a region — as in 지방, 방향"),
                        ("言", "언", "speech — as in 언어, 발언")],
        ),
        "표준어": dict(
            hanja="標準語", meaning="the standard language",
            characters=[("標", "표", "a mark — as in 목표, 표시"),
                        ("準", "준", "a level, a standard — as in 기준, 수준"),
                        ("語", "어", "language — as in 언어, 한국어")],
        ),
        "의사소통": dict(
            hanja="意思疏通", meaning="communication, making oneself understood",
            characters=[("意", "의", "a meaning, an intent — as in 의미, 의견"),
                        ("思", "사", "to think — as in 사상, 사고"),
                        ("疏", "소", "to clear, to let through"),
                        ("通", "통", "to pass through — as in 교통, 통신")],
            notes=["의사 “what one means” and 소통 “getting through”."],
        ),
        "친근하다": dict(
            hanja="親近하다", meaning="to be close, familiar, friendly",
            characters=[("親", "친", "close, dear — as in 친구, 친척"),
                        ("近", "근", "near — as in 최근, 근처")],
            surfaces=["친근한"],
        ),
        "배경": dict(
            hanja="背景", meaning="a background, a setting",
            characters=[("背", "배", "the back — as in 배신"),
                        ("景", "경", "a view — as in 경관, 풍경")],
            notes=["A를 배경으로 하다 “to be set in A”."],
        ),
        "실감나다": dict(
            hanja="實感나다", meaning="to feel real, to be true to life",
            characters=[("實", "실", "real — as in 사실, 실제"),
                        ("感", "감", "to feel — as in 감정, 감사")],
            surfaces=["실감나게"],
        ),
    },

    extraNotes=[
        "The pictures on pp. 254-256 are cut from the photographs of the "
        "pages. The two photographs on p. 254 have no caption in the book; "
        "the captions here take their words from the sentence above them.",
        "Each of the two maps of sights and festivals, on pp. 255 and 256, "
        "is followed by a table of the boxes printed on it: the name in the "
        "first column, with its month where the book gives one, and the "
        "line printed under the name in the second. The maps print no "
        "caption of their own, so each stands under its sub-heading. The "
        "small * after 화천 산천어 축제 and 성산일출봉 on the maps, which "
        "sends the reader to the margin, is left out, as the red dots after "
        "the margin words in the prose are.",
        "화천 산천어 축제 in the margin of p. 255 has both a definition and "
        "a photograph, so it is a glossary row and a picture; 성산일출봉 in "
        "the margin of p. 256 is only a name over a photograph, so it is a "
        "caption.",
        "The review gaps on p. 257 are blank in the book; the answers are filled in from the answer key on p. 266.",
        "The matching exercise on p. 257 keeps both columns in the order "
        "printed, so a row of the table is not a matching pair. The English "
        "of the dialect column only names the region, so as not to give the "
        "answers away.",
    ],
)
