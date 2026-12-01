# -*- coding: utf-8 -*-
"""Chapter 48 — The 전라 region.

Transcribed from the photos of pp. 246-249. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, SOURCE, FIGURE, LABELS,
               TABLE, CELL, GLOSSARY, VERSE)

CHAPTER = dict(
    number=48, slug="48-jeolla",
    unit="지리", title="전라 지역", titleEn="The 전라 region",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 전라 지역의 유명한 음식입니다.",
                  "Below are well-known dishes of the 전라 region."),
        FIGURE("전주의 비빔밥", image="bibimbap.jpg",
               alt="A brass bowl of rice topped with vegetables and a fried "
                   "egg"),
        FIGURE("나주의 곰탕", image="gomtang.jpg",
               alt="A black earthenware pot of clear beef soup with sliced "
                   "green onion"),
        FIGURE("남원의 추어탕", image="chueotang.jpg",
               alt="A black bowl of thick brown loach soup topped with chives "
                   "and red chilli"),
        FIGURE("광주의 삼합", image="samhap.jpg",
               alt="A white plate of sliced skate and boiled pork with "
                   "lettuce and kimchi"),
        HEADING(4, "01 사진 속의 음식을 먹어 보았거나 본 적이 있습니까? 어떤 맛이었습니까?",
                translation="Have you ever eaten, or seen, the dishes in the "
                            "photos? What did they taste like?"),
        HEADING(4, "02 자신의 고향이나 고향 나라를 {대표하는|대표하다} 음식에 대해 말해 볼까요?",
                translation="Shall we talk about a dish that stands for your "
                            "home town or home country?"),

        SECTION("goals", "학습목표"),
        BULLET("전라 지역의 위치, 자원, 산업에 대해 설명할 수 있다.", ordered=True,
               translation="Explain the location, resources and industry of "
                           "the 전라 region."),
        BULLET("전라 지역의 관광 명소와 축제에 관심을 가지고 참여할 수 있다.", ordered=True,
               translation="Take an interest in, and take part in, the "
                           "tourist sights and festivals of the 전라 region."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [["기본", "문화", "14. 전통 의식주", "한국 음식의 종류와 특징"]]),

        SECTION("part", "01 전라 지역의 모습은 어떠할까?"),
        HEADING(2, "전라 지역의 위치", translation=
                "Where the 전라 region lies" "\n\n"
                "The 전라 region lies in the south-west of Korea and is also "
                "called the 호남 region. To the north it borders 충청남도, and "
                "to the east 경상도. To the west and the south it faces the "
                "sea (the West Sea and the South Sea), and in the coastal "
                "areas there are wide tidal flats."),
        PARAGRAPH("전라 지역은 한국의 {서남부}에 {위치하고|위치하다} 있으며 {호남} 지역이라고 불리기도 "
                  "한다. 북쪽으로는 충청남도와, 동쪽으로는 경상도와 {맞닿아|맞닿다} 있다. 그리고 서쪽과 "
                  "남쪽으로는 바다({서해}, 남해)와 {마주하고|마주하다} 있고 {해안} 지역에는 넓은 "
                  "{갯벌}이 있다."),
        FIGURE("양식장", image="fish-farm.jpg",
               alt="Rows of floating rafts on a calm grey sea"),
        FIGURE("전라 지역의 위치", image="location-map.jpg",
               alt="An outline map of South Korea with the south-west "
                   "coloured blue"),

        HEADING(2, "전라도", translation=
                "전라도" "\n\n"
                "The 전라 region is the area that takes in 전라남도, 전라북도 and "
                "광주광역시. 전라도 is a name made by putting together the "
                "first letters of 전주 and 나주, which were the big cities of "
                "this region in the past. 전라도 produces a great deal of rice "
                "on its plains, and a variety of seafood in the fish farms "
                "of the West Sea and the South Sea. On the basis of such "
                "abundant food resources, 전라도’s food culture has developed "
                "greatly. Traditional culture such as 판소리 and folk songs "
                "is also rather well preserved." "\n\n"
                "Meanwhile, as exchange with China has grown in recent "
                "years, the commerce and trade of the 전라 region have been "
                "developing around the 새만금 reclamation district, the port "
                "of 목포 and other places. As transport has become still more "
                "convenient with the West Coast Expressway, the KTX and so "
                "on, the number of companies and people coming to the 전라 "
                "region is rising too, and further development is expected "
                "accordingly. In 2012 a world exposition was even held in "
                "여수."),
        GLOSSARY(("양식장", "물고기, 김, 미역, 조개 등을 인공적으로 길러서 자라게 하는 곳", "양식장",
                  dict(en="a place where fish, laver, sea mustard, shellfish "
                          "and the like are raised artificially and made to "
                          "grow")),
                 ("판소리", "이야기를 긴 노래로 만들어 부르는 한국 전통 음악", "판소리",
                  dict(en="traditional Korean music in which a story is made "
                          "into a long song and sung")),
                 ("민요", "서민의 생활과 감정 등을 담은 노래", "민요",
                  dict(en="a song that holds the life, feelings and so on of "
                          "ordinary people")),
                 ("간척", "바다나 호수를 막아 그 안의 물을 빼내어 육지로 만드는 일", "간척",
                  dict(en="damming off a sea or a lake and draining the water "
                          "inside it to turn it into land"))),
        PARAGRAPH("전라 지역은 전라남도와 전라북도, {광주광역시}를 {포함하는|포함하다} 지역이다. 전라도는 "
                  "과거에 이 지역의 큰 도시였던 전주와 나주의 {앞글자}를 합하여 만든 이름이다. 전라도는 "
                  "{평야} 지역에서 쌀을 많이 생산하고 서해와 남해의 {양식장}에서는 다양한 {해산물}을 "
                  "생산하고 있다. 전라도는 이와 같이 {풍부한|풍부하다} {식량} {자원}을 {바탕}으로 음식 "
                  "문화가 크게 발달하였다. 또한, {판소리}, {민요} 등과 같은 전통문화도 잘 "
                  "{보존되어|보존되다} 있는 편이다."),
        PARAGRAPH("한편, 최근에는 중국과의 교류가 늘어나면서 {새만금} {간척}{지구|지구(地區)}, 목포항 등을 "
                  "중심으로 전라 지역의 {상업}과 무역이 발달하고 있다. 서해안 {고속도로}, KTX 등으로 "
                  "교통이 더욱 {편리해지면서|편리해지다} 전라 지역을 찾는 {기업체}와 사람들의 수도 "
                  "{증가하고|증가하다} 있고 이에 따라 발전이 더욱 {기대된다|기대되다}. 2012년에는 "
                  "여수에서 세계 {박람회}가 {개최되기도|개최되다} 하였다."),

        HEADING(2, "광주광역시", translation=
                "광주광역시" "\n\n"
                "광주광역시 is the largest city of the 전라 region and has "
                "developed as its political, economic, social and cultural "
                "centre. Industrial complexes in a variety of fields, such "
                "as cars, tyres, high-tech industry and household "
                "appliances, have also been set up there. And through the "
                "국립아시아문화전당, the 광주비엔날레 and so on, it offers a "
                "variety of cultural content as well."),
        PARAGRAPH("광주광역시는 전라 지역 최대의 도시로 정치, 경제, 사회, 문화의 {중심지}로 발전해 왔다. "
                  "또한 자동차, 타이어, {첨단} 산업, {가전제품} 등 다양한 분야의 {공업} {단지}가 "
                  "{들어서|들어서다} 있다. 그리고 {국립아시아문화전당}, 광주{비엔날레} 등을 통해 다양한 "
                  "문화 콘텐츠도 제공하고 있다."),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "전라도에 가서 {푸짐하게|푸짐하다} 먹어 볼까요?", translation=
                "Shall we go to 전라도 and eat our fill?" "\n\n"
                "Many people, at the mention of 전라도, think of food first. "
                "Even within 전라도 the famous dishes differ from area to "
                "area and from city to city. 전주 is famous for 비빔밥, "
                "bean-sprout soup with rice and so on, and 나주 for 곰탕, "
                "skate and so on. 광주’s 삼합 (skate, boiled pork and kimchi), "
                "화순’s 기정떡, 담양’s 떡갈비 and 영광’s 굴비 set meal are widely "
                "known too. 남원’s 추어탕, 보성’s cockle set meal and green-tea "
                "떡갈비, and 목포’s 세발낙지 cannot be left out either. If you "
                "travel to 전라도, you really must call in at the "
                "restaurants."),
        PARAGRAPH("많은 사람들이 전라도 하면 음식을 먼저 {떠올리는|떠올리다} 경우가 많다. 전라도 내에서도 "
                  "지역마다 도시마다 유명한 음식이 다르다. 전주는 비빔밥, {콩나물국밥} 등이 유명하고 나주는 "
                  "{곰탕}, {홍어} 등이 유명하다. 광주의 {삼합}(홍어, {삶은|삶다} 돼지고기, 김치), 화순의 "
                  "{기정떡}, 담양의 {떡갈비}, 영광의 {굴비} {정식|정식(定食)}도 널리 알려져 있다. 남원의 "
                  "{추어탕}, 보성의 {꼬막} 정식과 녹차 떡갈비, 목포의 {세발낙지} 등도 "
                  "{빼놓을|빼놓다} 수 없다. 전라도로 여행을 간다면 음식점에는 꼭 {들러야|들르다} 한다."),
        FIGURE("전라 지역의 한정식", image="hanjeongsik.jpg",
               alt="A table crowded with bowls and plates of side dishes, "
                   "fish and rice with vegetables"),

        SECTION("part", "02 전라 지역의 관광 명소와 축제에는 무엇이 있을까?"),
        HEADING(2, "전라 지역의 {명소}와 축제", translation=
                "The sights and festivals of the 전라 region"),
        GLOSSARY(("비엔날레",
                  "비엔날레의 사전적 의미는 ‘2년마다’이다. 일반적으로 2년에 한 번씩 열리는 미술 "
                  "행사를 가리킨다.", "비엔날레",
                  dict(en="the dictionary meaning of 비엔날레 is ‘every two "
                          "years’. It generally refers to an art event held "
                          "once every two years.")),
                 ("춘향", "춘향전이라는 이야기의 여자 주인공", "춘향",
                  dict(en="the heroine of the story called 춘향전")),
                 ("유적지", "역사적인 사건이 일어난 곳", "유적지",
                  dict(en="a place where a historical event happened")),
                 ("잔치", "여러 사람이 함께 모여 기쁜 일을 축하하며 즐기는 것", "잔치",
                  dict(en="a number of people gathering together to "
                          "celebrate and enjoy a happy occasion"))),
        FIGURE("전라 지역의 명소와 축제", image="map.jpg", wide=True,
               alt="A map of the 전라 region divided into its cities and "
                   "counties, with twelve boxes around it naming sights and "
                   "festivals and lines pointing to where each is"),
        TABLE([["전주 {대사습놀이}(6월)", "한국 최고의 {국악} {잔치}"],
               ["전주 세계 소리 축제(9월)", "전통 음악과 세계 음악을 중심으로 하는 축제"],
               ["전주 {한옥마을}", "600여 {채}의 한옥이 있는 한옥촌"],
               ["고창 {고인돌} {유적지}", "{세계문화유산}"],
               ["남원 춘향제(4~5월)", "{춘향}의 사랑과 {의지}를 주제로 한 축제"],
               ["광주 디자인 비엔날레(9~10월)", "2년마다 열리는 세계 {종합} 디자인 축제"],
               ["광주 김치축제(11월)",
                "김치에 {담긴|담기다} 우리 {고유}의 음식문화 {체험}의 {장|장(場)}"],
               ["함평 나비 대축제(4~5월)", "다양한 종류의 나비를 볼 수 있는 축제"],
               ["화순 고인돌 유적지", "세계문화유산"],
               ["순천 {남도}음식문화큰잔치(10월)", "다양한 건강음식을 {맛볼|맛보다} 수 있는 축제"],
               ["보성 녹차밭", "50여만 {평|평(坪)}의 {차밭}, 드라마, 광고 {촬영지}"],
               ["해남 {땅끝마을}", "한반도의 가장 남쪽 끝"]],
              en=[["전주 대사습놀이 (June)",
                   "Korea’s finest feast of traditional music"],
                  ["전주 International Sori Festival (September)",
                   "a festival centred on traditional music and world music"],
                  ["전주 한옥마을",
                   "a village of traditional houses, with some 600 한옥"],
                  ["고창 dolmen site", "World Cultural Heritage"],
                  ["남원 춘향제 (April–May)",
                   "a festival on the theme of 춘향’s love and will"],
                  ["광주 Design Biennale (September–October)",
                   "a world festival of design of every kind, held every "
                   "two years"],
                  ["광주 Kimchi Festival (November)",
                   "a place to experience our own food culture, held in "
                   "kimchi"],
                  ["함평 Butterfly Festival (April–May)",
                   "a festival where butterflies of many kinds can be seen"],
                  ["화순 dolmen site", "World Cultural Heritage"],
                  ["순천 남도 Food Culture Festival (October)",
                   "a festival where a variety of healthy food can be tasted"],
                  ["보성 green-tea fields",
                   "tea fields of some 500,000 평; a filming location for "
                   "dramas and advertisements"],
                  ["해남 땅끝마을",
                   "the southernmost tip of the Korean peninsula"]]),
        LABELS("군산", "익산", "완주", "무주", "김제", "전주", "진안", "부안", "정읍", "임실",
               "장수", "고창", "순창", "남원", "영광", "장성", "담양", "곡성", "구례", "함평",
               "광주광역시", "나주", "화순", "순천", "광양", "무안", "목포", "영암", "보성",
               "여수", "강진", "장흥", "고흥", "해남", "진도"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "고창과 화순의 고인돌 유적지를 찾아가 보자.", translation=
                "Let us visit the dolmen sites of 고창 and 화순." "\n\n"
                "The dolmen is a representative relic of the Bronze Age. In "
                "Korea, 고창군 in 전북, 화순군 in 전남 and 강화군 in 인천광역시 are "
                "the areas where many dolmens can be seen. At the 고창 "
                "dolmens, 447 dolmens run on in a line for as much as about "
                "1.8 km along the foot of the hills. The area is famous as "
                "the one where dolmens are most densely gathered (standing "
                "packed close together), not only in Korea but in the world "
                "as well. At the 화순 dolmen site a quarry showing how "
                "dolmens were built has been found, and the site is judged "
                "to be remains in which the skill of working stone at the "
                "time, and the methods of building and transport, can be "
                "confirmed. In particular, the marks left where the "
                "capstones of dolmens were split off remain just as they "
                "were on the rock faces round about, so that one can see how "
                "the dolmens were made."),
        PARAGRAPH("고인돌은 {청동기} 시대의 대표적인 {유물}이다. 한국에서는 전북 고창군과 전남 화순군, "
                  "인천광역시 강화군이 고인돌을 많이 볼 수 있는 지역이다. 고창 고인돌은 {산기슭}을 따라 "
                  "447{기|기(基)}의 고인돌이 약 1.8Km나 쭉 {이어져|이어지다} 있다. 한국뿐만 아니라 "
                  "세계적으로도 고인돌이 가장 많이 {밀집}({빽빽하게|빽빽하다} 붙어 있음)되어 있는 지역으로 "
                  "유명하다. 화순 고인돌 유적지에는 고인돌의 {축조} 과정을 보여주는 {채석장}이 "
                  "{발견돼|발견되다} 당시의 {석재}를 {다루는|다루다} 기술, 축조와 {운반} 방법 등을 "
                  "확인할 수 있는 {유적}으로 {평가된다|평가되다}. 특히 주변 {암벽}에 고인돌의 {덮개돌}을 "
                  "떼었던 {흔적}이 그대로 남아 있어 고인돌을 만들었던 과정을 알 수 있다."),
        FIGURE("화순 고인돌 유적지", image="dolmen.jpg",
               alt="A large dark boulder resting on smaller stones in a "
                   "grassy clearing among pine trees"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 전라 지역의 모습은 어떠할까?"),
        BULLET("전라 지역은 한국의 서남부에 위치하고 있으며 (      )지역이라고 불리기도 한다."),
        BULLET("전라 지역은 다양한 농산물, 수산물 등 식량 자원을 바탕으로 (            )가 크게 "
               "발달하였다."),
        BULLET("(            )는 전라 지역 최대의 도시로 자동차, 타이어, 첨단 산업 등이 발달하였다."),
        HEADING(3, "02 전라 지역의 관광 명소와 축제에는 무엇이 있을까?"),
        BULLET("(        )은 청동기 시대의 무덤으로 전북 고창군과 전남 화순군에 많이 분포되어 있다."),
        BULLET("(      )의 한옥 마을은 600여 채의 한옥이 있는 곳으로 한국의 전통 집을 볼 수 있다."),
        BULLET("(      ) 디자인 비엔날레는 2년마다 열리는 세계 종합 디자인 축제이다."),
        BULLET("전주 (              )는 한국 전통음악을 알리고, 세계의 음악과 소통하기 위해 열리는 "
               "축제이다."),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[〈여수 밤바다〉 노래에 {푹 빠져|푹 빠지다} 보자]", translation=
                "Let us lose ourselves in the song 〈여수 밤바다〉"),
        SOURCE("노래: 버스커버스커"),
        VERSE("여수 {밤바다} 이 {조명}에 담긴 아름다운 얘기가 있어",
              "네게 {들려 주고파|들려주다} 전활 걸어 뭐하고 있냐고",
              "나는 지금 여수 밤바다 여수 밤바다",
              translation=
              "The night sea at 여수: there is a beautiful story held in "
              "these lights" "\n\n"
              "I want to tell it to you, so I ring you and ask what you "
              "are doing" "\n\n"
              "I am at the night sea at 여수 now, the night sea at 여수"),
        VERSE("아 아 아 아 아 어 어",
              translation="Ah ah ah ah ah, oh oh"),
        VERSE("너와 함께 걷고 싶다",
              "이 바다를 너와 함께 걷고 싶어",
              "이 거리를 너와 함께 걷고 싶다",
              "이 바다를 너와 함께 걷고 싶어",
              translation=
              "I want to walk with you" "\n\n"
              "I want to walk by this sea with you" "\n\n"
              "I want to walk down this street with you" "\n\n"
              "I want to walk by this sea with you"),
        VERSE("여수 밤바다 이 바람에 {걸린|걸리다} 알 수 없는 {향기}가 있어",
              "네게 전해 주고파 전활 걸어 뭐하고 있냐고",
              "나는 지금 여수 밤바다 여수 밤바다",
              translation=
              "The night sea at 여수: there is a scent I cannot name caught "
              "on this breeze" "\n\n"
              "I want to pass it on to you, so I ring you and ask what you "
              "are doing" "\n\n"
              "I am at the night sea at 여수 now, the night sea at 여수"),
        VERSE("아 아 아 아 아 어 어",
              translation="Ah ah ah ah ah, oh oh"),
        VERSE("너와 함께 걷고 싶다",
              "이 바다를 너와 함께 걷고 싶어",
              "이 거리를 너와 함께 걷고 싶다",
              "이 바다를 너와 함께 너와 함께 오",
              translation=
              "I want to walk with you" "\n\n"
              "I want to walk by this sea with you" "\n\n"
              "I want to walk down this street with you" "\n\n"
              "By this sea with you, with you, oh"),
        VERSE("여수 밤바다",
              translation="The night sea at 여수"),
        PARAGRAPH("★ 위의 노래를 듣고 어떤 느낌이 드는지 이야기해 봅시다. 그리고 자신의 고향 나라의 지역 명소 "
                  "이름이 들어간 노래를 소개해 봅시다.",
                  "Listen to the song above and talk about how it makes you "
                  "feel. Then introduce a song that has the name of a "
                  "well-known place in your home country in it."),
    ],

    extraAnnotations={
        "대표하다": dict(
            hanja="代表하다", meaning="to represent, to stand for",
            characters=[("代", "대", "to stand in for — as in 시대, 현대"),
                        ("表", "표", "to show, the surface — as in 발표, 표현")],
            surfaces=["대표하는"],
        ),
        "서남부": dict(
            hanja="西南部", meaning="the south-west (part)",
            characters=[("西", "서", "west — as in 서해, 서쪽"),
                        ("南", "남", "south — as in 남해, 호남"),
                        ("部", "부", "a part — as in 부분, 중부")],
            notes=["Korean names the pair west first: 서남, where English "
                   "says south-west."],
        ),
        "위치하다": dict(
            hanja="位置하다", meaning="to be situated, to lie",
            characters=[("位", "위", "a place, a rank — as in 단위, 지위"),
                        ("置", "치", "to put — as in 설치, 배치")],
            surfaces=["위치하고"],
        ),
        "호남": dict(
            hanja="湖南", meaning="호남, the 전라 region",
            characters=[("湖", "호", "a lake — as in 호수"),
                        ("南", "남", "south — as in 서남부, 남도")],
            notes=["Literally “south of the lake”. 경상도 is likewise called "
                   "영남."],
        ),
        "맞닿다": dict(
            meaning="to touch, to border on",
            notes=["맞- “facing each other” with 닿다 “to touch, to reach”."],
            surfaces=["맞닿아"],
        ),
        "서해": dict(
            hanja="西海", meaning="the West Sea (the Yellow Sea)",
            characters=[("西", "서", "west — as in 서남부, 서쪽"),
                        ("海", "해", "the sea — as in 남해, 해안")],
            notes=["남해 “the South Sea” and 동해 “the East Sea” are named "
                   "the same way."],
        ),
        "마주하다": dict(
            meaning="to face",
            notes=["From 마주 “face to face”."],
            surfaces=["마주하고"],
        ),
        "해안": dict(
            hanja="海岸", meaning="the coast, the seashore",
            characters=[("海", "해", "the sea — as in 서해, 해산물"),
                        ("岸", "안", "a shore, a bank — as in 연안")],
            notes=["서해안 “the west coast”, as in 서해안 고속도로."],
        ),
        "갯벌": dict(
            meaning="a tidal flat, a mudflat",
            notes=["개 “an inlet where the tide comes in” and 벌 “a wide "
                   "flat”."],
        ),
        "광주광역시": dict(
            hanja="光州廣域市", meaning="광주 Metropolitan City",
            characters=[("光", "광", "light — as in 관광"),
                        ("州", "주", "a province, a town — as in 전주, 나주"),
                        ("廣", "광", "wide — as in 광장, 광고"),
                        ("域", "역", "an area — as in 지역, 구역"),
                        ("市", "시", "a city — as in 도시, 시민")],
            notes=["A 광역시 is a large city that stands on its own beside "
                   "the provinces."],
        ),
        "포함하다": dict(
            hanja="包含하다", meaning="to include, to take in",
            characters=[("包", "포", "to wrap — as in 포장"),
                        ("含", "함", "to hold in, to contain")],
            surfaces=["포함하는"],
        ),
        "앞글자": dict(
            hanja="앞글字", meaning="the first letter, the first syllable",
            characters=[("字", "자", "a character, a letter — as in 글자, 한자")],
            notes=["앞 “the front” and 글자 “a letter”: 전 from 전주, 라 from "
                   "나주 (once written 라주)."],
        ),
        "평야": dict(
            hanja="平野", meaning="a plain",
            characters=[("平", "평", "flat, level — as in 평화, 평등"),
                        ("野", "야", "a field — as in 야외, 분야")],
        ),
        "양식장": dict(
            hanja="養殖場", meaning="a fish farm, a sea farm",
            characters=[("養", "양", "to raise — as in 양육, 영양"),
                        ("殖", "식", "to breed, to multiply — as in 번식"),
                        ("場", "장", "a place — as in 시장, 채석장")],
        ),
        "해산물": dict(
            hanja="海産物", meaning="seafood, marine products",
            characters=[("海", "해", "the sea — as in 서해, 해안"),
                        ("産", "산", "to produce — as in 생산, 산업"),
                        ("物", "물", "a thing — as in 유물, 동물")],
        ),
        "풍부하다": dict(
            hanja="豊富하다", meaning="to be abundant, rich",
            characters=[("豊", "풍", "abundant — as in 풍년"),
                        ("富", "부", "wealth — as in 부자")],
            surfaces=["풍부한"],
        ),
        "식량": dict(
            hanja="食糧", meaning="food, provisions",
            characters=[("食", "식", "to eat, food — as in 음식, 정식"),
                        ("糧", "량", "grain, provisions")],
        ),
        "자원": dict(
            hanja="資源", meaning="resources",
            characters=[("資", "자", "goods, capital — as in 자본, 투자"),
                        ("源", "원", "a source — as in 기원")],
        ),
        "바탕": dict(
            meaning="a basis, a foundation",
            notes=["…을 바탕으로 “on the basis of …”."],
        ),
        "판소리": dict(
            meaning="판소리, a long story sung by one singer to a drum",
            notes=["판 “a place where people gather” and 소리 “sound, song”."],
        ),
        "민요": dict(
            hanja="民謠", meaning="a folk song",
            characters=[("民", "민", "the people — as in 국민, 서민"),
                        ("謠", "요", "a song — as in 가요, 동요")],
        ),
        "보존되다": dict(
            hanja="保存되다", meaning="to be preserved",
            characters=[("保", "보", "to keep, to protect — as in 보호, 보장"),
                        ("存", "존", "to exist — as in 존재")],
            surfaces=["보존되어"],
        ),
        "새만금": dict(
            hanja="새萬金", meaning="새만금, the reclaimed land on the 전북 coast",
            characters=[("萬", "만", "ten thousand — the 만 of the 만경 plain"),
                        ("金", "금", "gold — the 金 of 김제")],
            notes=["새 “new” put before 만금, a name made from the 만경 and "
                   "김제 plains beside it."],
        ),
        "간척": dict(
            hanja="干拓", meaning="land reclamation",
            characters=[("干", "간", "to dry up, to ebb — as in 간조"),
                        ("拓", "척", "to open up land — as in 개척")],
        ),
        "지구(地區)": dict(
            hanja="地區", meaning="a district, a zone",
            characters=[("地", "지", "land — as in 지역, 중심지"),
                        ("區", "구", "a district, to divide — as in 구역, 구분")],
            notes=["Not 지구 (地球) “the Earth”."],
        ),
        "상업": dict(
            hanja="商業", meaning="commerce",
            characters=[("商", "상", "trade — as in 상품, 상인"),
                        ("業", "업", "work, an industry — as in 공업, 산업")],
        ),
        "고속도로": dict(
            hanja="高速道路", meaning="an expressway, a motorway",
            characters=[("高", "고", "high — as in 최고, 고등"),
                        ("速", "속", "fast — as in 속도"),
                        ("道", "도", "a way — as in 도로, 남도"),
                        ("路", "로", "a road — as in 도로, 통로")],
        ),
        "편리해지다": dict(
            hanja="便利해지다", meaning="to become convenient",
            characters=[("便", "편", "convenient, easy — as in 편안, 불편"),
                        ("利", "리", "benefit — as in 이익, 유리")],
            notes=["편리하다 with -아/어지다 “to become”."],
            surfaces=["편리해지면서"],
        ),
        "기업체": dict(
            hanja="企業體", meaning="a business, a company",
            characters=[("企", "기", "to plan — as in 기획"),
                        ("業", "업", "work, an industry — as in 상업, 공업"),
                        ("體", "체", "a body — as in 단체, 체험")],
        ),
        "증가하다": dict(
            hanja="增加하다", meaning="to increase",
            characters=[("增", "증", "to grow, to add to — as in 증대"),
                        ("加", "가", "to add — as in 참가, 추가")],
            surfaces=["증가하고"],
        ),
        "기대되다": dict(
            hanja="期待되다", meaning="to be expected, to be looked forward to",
            characters=[("期", "기", "a period, to expect — as in 기간"),
                        ("待", "대", "to wait — as in 초대, 대기")],
            surfaces=["기대된다"],
        ),
        "박람회": dict(
            hanja="博覽會", meaning="an exposition, a fair",
            characters=[("博", "박", "wide, broad — as in 박물관, 박사"),
                        ("覽", "람", "to view — as in 관람"),
                        ("會", "회", "a meeting — as in 회의, 대회")],
            notes=["세계 박람회 “a world exposition”: Expo 2012 was held in "
                   "여수."],
        ),
        "개최되다": dict(
            hanja="開催되다", meaning="to be held (of an event)",
            characters=[("開", "개", "to open — as in 개방, 공개"),
                        ("催", "최", "to hold, to urge — as in 주최")],
            surfaces=["개최되기도"],
        ),
        "중심지": dict(
            hanja="中心地", meaning="a centre, a hub",
            characters=[("中", "중", "the middle — as in 중앙, 집중"),
                        ("心", "심", "the heart — as in 관심, 중심"),
                        ("地", "지", "land, a place — as in 유적지, 촬영지")],
        ),
        "첨단": dict(
            hanja="尖端", meaning="the cutting edge, high technology",
            characters=[("尖", "첨", "pointed, sharp"),
                        ("端", "단", "an end, a tip")],
            notes=["첨단 산업 “high-tech industry”."],
        ),
        "가전제품": dict(
            hanja="家電製品", meaning="household electrical appliances",
            characters=[("家", "가", "a house — as in 가족, 가정"),
                        ("電", "전", "electricity — as in 전기, 전화"),
                        ("製", "제", "to make — as in 제조"),
                        ("品", "품", "goods — as in 상품, 식품")],
        ),
        "공업": dict(
            hanja="工業", meaning="manufacturing industry",
            characters=[("工", "공", "work, making — as in 공장, 공사"),
                        ("業", "업", "work, an industry — as in 상업, 산업")],
        ),
        "단지": dict(
            hanja="團地", meaning="a complex, an estate",
            characters=[("團", "단", "a group — as in 단체, 집단"),
                        ("地", "지", "land — as in 지역, 중심지")],
            notes=["공업 단지 “an industrial complex”; 아파트 단지 “a block of "
                   "flats laid out together”."],
        ),
        "들어서다": dict(
            meaning="to be put up, to be set up (in a place)",
            notes=["Said of buildings and facilities: 공업 단지가 들어서 있다."],
            surfaces=["들어서"],
        ),
        "국립아시아문화전당": dict(
            hanja="國立아시아文化殿堂",
            meaning="the Asia Culture Center, a national arts complex in 광주",
            characters=[("國", "국", "a country — as in 국악, 한국"),
                        ("立", "립", "to stand, to set up — as in 설립, 독립"),
                        ("文", "문", "writing, patterns — as in 문화"),
                        ("化", "화", "to become — as in 문화, 변화"),
                        ("殿", "전", "a hall — as in 궁전"),
                        ("堂", "당", "a hall — as in 식당, 성당")],
        ),
        "비엔날레": dict(
            meaning="a biennale, an art event held every two years",
            notes=["From the Italian biennale. The 광주비엔날레 began in "
                   "1995; the 광주 디자인 비엔날레 on the map is a separate "
                   "event."],
        ),
        "푸짐하다": dict(
            meaning="to be generous, plentiful (of food)",
            notes=["푸짐하게 먹다 “to eat one’s fill”."],
            surfaces=["푸짐하게"],
        ),
        "떠올리다": dict(
            meaning="to call to mind, to think of",
            notes=["The causative of 떠오르다 “to come to mind”."],
            surfaces=["떠올리는"],
        ),
        "콩나물국밥": dict(
            meaning="bean-sprout soup with rice",
            notes=["콩나물 “bean sprouts”, 국 “soup” and 밥 “rice”."],
        ),
        "곰탕": dict(
            hanja="곰湯", meaning="곰탕, a soup of beef simmered for hours",
            characters=[("湯", "탕", "a hot soup — as in 추어탕, 목욕탕")],
            notes=["곰 is from 고다 “to simmer for a long time”."],
        ),
        "홍어": dict(
            hanja="洪魚", meaning="skate (the fish)",
            characters=[("洪", "홍", "vast, a flood — as in 홍수"),
                        ("魚", "어", "a fish — as in 추어탕, 어업")],
            notes=["Eaten fermented in 전라도, with a sharp smell."],
        ),
        "삼합": dict(
            hanja="三合", meaning="삼합, three foods eaten together",
            characters=[("三", "삼", "three"),
                        ("合", "합", "to join — as in 종합, 합하다")],
            notes=["Here 홍어, boiled pork and kimchi."],
        ),
        "삶다": dict(meaning="to boil (food)", surfaces=["삶은"]),
        "기정떡": dict(
            meaning="기정떡, a rice cake raised with 막걸리",
            notes=["Also called 증편 or 술떡."],
        ),
        "떡갈비": dict(
            meaning="떡갈비, minced rib meat shaped into patties and grilled",
            notes=["떡 “rice cake”, for the shape, and 갈비 “ribs”."],
        ),
        "굴비": dict(
            meaning="굴비, salted and dried yellow croaker",
        ),
        "정식(定食)": dict(
            hanja="定食", meaning="a set meal",
            characters=[("定", "정", "to fix, to settle — as in 결정, 일정"),
                        ("食", "식", "to eat, food — as in 음식, 식량")],
            notes=["한정식 is a Korean set meal with many side dishes. Not "
                   "정식 (正式) “formal”."],
        ),
        "추어탕": dict(
            hanja="鰍魚湯", meaning="loach soup",
            characters=[("鰍", "추", "a loach"),
                        ("魚", "어", "a fish — as in 홍어"),
                        ("湯", "탕", "a hot soup — as in 곰탕")],
        ),
        "꼬막": dict(meaning="cockles"),
        "세발낙지": dict(
            hanja="細발낙지", meaning="a small octopus with thin legs",
            characters=[("細", "세", "thin, fine — as in 상세, 세심")],
            notes=["세 is 細 “thin”, not “three”: an octopus with fine 발 "
                   "“legs”."],
        ),
        "빼놓다": dict(
            meaning="to leave out",
            notes=["빼놓을 수 없다 “cannot be left out”."],
            surfaces=["빼놓을"],
        ),
        "들르다": dict(
            meaning="to stop by, to call in at",
            notes=["들러야 한다 “must call in”. Not 들리다 “to be heard”."],
            surfaces=["들러야"],
        ),
        "명소": dict(
            hanja="名所", meaning="a famous place, a sight",
            characters=[("名", "명", "a name, famous — as in 유명, 명절"),
                        ("所", "소", "a place — as in 장소, 주소")],
            notes=["관광 명소 “a tourist sight”."],
        ),
        "대사습놀이": dict(
            hanja="大私習놀이",
            meaning="the 대사습놀이, 전주’s contest of 판소리 and other "
                    "traditional music",
            characters=[("大", "대", "great — as in 최대, 대축제"),
                        ("私", "사", "private — as in 사립, 사생활"),
                        ("習", "습", "to practise — as in 연습, 학습")],
        ),
        "국악": dict(
            hanja="國樂", meaning="Korean traditional music",
            characters=[("國", "국", "a country — as in 한국, 국립"),
                        ("樂", "악", "music — as in 음악, 악기")],
        ),
        "잔치": dict(
            meaning="a feast, a party",
            notes=["큰잔치 “a great feast”, as in 남도음식문화큰잔치."],
        ),
        "한옥마을": dict(
            hanja="韓屋마을", meaning="a village of traditional Korean houses",
            characters=[("韓", "한", "Korea — as in 한국, 한복"),
                        ("屋", "옥", "a house — as in 옥상, 가옥")],
            notes=["한옥촌 says the same with 촌 (村) “a village”."],
        ),
        "채": dict(
            meaning="the counter for houses and buildings",
            notes=["600여 채 “some 600 (houses)”."],
        ),
        "고인돌": dict(
            meaning="a dolmen",
            notes=["고이다 “to prop up” and 돌 “a stone”: a stone propped "
                   "up on others."],
        ),
        "유적지": dict(
            hanja="遺跡地", meaning="a historic site",
            characters=[("遺", "유", "to leave behind — as in 유산, 유물"),
                        ("跡", "적", "a trace — as in 흔적, 추적"),
                        ("地", "지", "land, a place — as in 중심지, 촬영지")],
        ),
        "세계문화유산": dict(
            hanja="世界文化遺産", meaning="World Cultural Heritage",
            characters=[("世", "세", "a generation, the world — as in 세계"),
                        ("界", "계", "a boundary, a world — as in 세계, 한계"),
                        ("文", "문", "writing, patterns — as in 문화"),
                        ("化", "화", "to become — as in 문화, 변화"),
                        ("遺", "유", "to leave behind — as in 유적, 유물"),
                        ("産", "산", "property, to produce — as in 재산, 해산물")],
            notes=["The dolmen sites of 고창, 화순 and 강화 were inscribed "
                   "together in 2000."],
        ),
        "춘향": dict(
            hanja="春香", meaning="춘향, the heroine of 춘향전",
            characters=[("春", "춘", "spring — as in 청춘"),
                        ("香", "향", "fragrance — as in 향기, 향수")],
            notes=["The story is set in 남원. 춘향제 is the 제 (祭) “festival” "
                   "held for her."],
        ),
        "의지": dict(
            hanja="意志", meaning="will, resolve",
            characters=[("意", "의", "a meaning, an intention — as in 의미, 의견"),
                        ("志", "지", "the will — as in 지원")],
        ),
        "종합": dict(
            hanja="綜合", meaning="bringing everything together; general, all-round",
            characters=[("綜", "종", "to gather into one"),
                        ("合", "합", "to join — as in 삼합, 합하다")],
            notes=["종합 병원 “a general hospital”."],
        ),
        "담기다": dict(
            meaning="to be put in, to be held in",
            notes=["The passive of 담다 “to put in”. 이 조명에 담긴 얘기 “a "
                   "story held in these lights”."],
            surfaces=["담긴"],
        ),
        "고유": dict(
            hanja="固有", meaning="one’s own, native, peculiar to",
            characters=[("固", "고", "firm, fixed — as in 고정, 고체"),
                        ("有", "유", "to have — as in 소유, 유명")],
            notes=["우리 고유의 “our very own”."],
        ),
        "체험": dict(
            hanja="體驗", meaning="experience at first hand",
            characters=[("體", "체", "the body — as in 신체, 기업체"),
                        ("驗", "험", "to test — as in 경험, 시험")],
        ),
        "장(場)": dict(
            hanja="場", meaning="a place, a venue",
            characters=[("場", "장", "a place — as in 시장, 양식장")],
            notes=["체험의 장 “a place for trying something oneself”."],
        ),
        "남도": dict(
            hanja="南道", meaning="the southern provinces, above all 전라남도",
            characters=[("南", "남", "south — as in 호남, 남해"),
                        ("道", "도", "a province, a way — as in 전라도, 도로")],
        ),
        "맛보다": dict(
            meaning="to taste, to try",
            surfaces=["맛볼"],
        ),
        "평(坪)": dict(
            hanja="坪", meaning="a 평, a unit of area of about 3.3 m²",
            characters=[("坪", "평", "a level piece of ground, the unit 평")],
            notes=["50여만 평 “some 500,000 평”."],
        ),
        "차밭": dict(
            hanja="茶밭", meaning="a tea field",
            characters=[("茶", "차", "tea — as in 녹차, 홍차")],
            notes=["밭 is a dry field: 녹차밭 “a green-tea field”."],
        ),
        "촬영지": dict(
            hanja="撮影地", meaning="a filming location",
            characters=[("撮", "촬", "to take (a picture)"),
                        ("影", "영", "a shadow, an image — as in 영화, 영향"),
                        ("地", "지", "land, a place — as in 유적지, 중심지")],
        ),
        "땅끝마을": dict(
            meaning="땅끝마을, “Land’s End village”",
            notes=["땅 “land”, 끝 “the end” and 마을 “a village”."],
        ),
        "청동기": dict(
            hanja="靑銅器", meaning="bronze ware; (청동기 시대) the Bronze Age",
            characters=[("靑", "청", "blue-green — as in 청년, 청색"),
                        ("銅", "동", "copper — as in 동메달"),
                        ("器", "기", "a vessel, a tool — as in 악기, 무기")],
        ),
        "유물": dict(
            hanja="遺物", meaning="a relic, an artefact",
            characters=[("遺", "유", "to leave behind — as in 유적, 유산"),
                        ("物", "물", "a thing — as in 해산물, 건물")],
        ),
        "산기슭": dict(
            hanja="山기슭", meaning="the foot of a hill",
            characters=[("山", "산", "a mountain — as in 등산, 강산")],
        ),
        "기(基)": dict(
            hanja="基", meaning="the counter for tombs, towers and monuments",
            characters=[("基", "기", "a base — as in 기본, 기초")],
            notes=["447기의 고인돌 “447 dolmens”."],
        ),
        "이어지다": dict(
            meaning="to run on, to continue",
            notes=["쭉 이어져 있다 “run on in an unbroken line”."],
            surfaces=["이어져"],
        ),
        "밀집": dict(
            hanja="密集", meaning="being densely gathered",
            characters=[("密", "밀", "dense, close — as in 비밀, 밀접"),
                        ("集", "집", "to gather — as in 모집, 집단")],
        ),
        "빽빽하다": dict(
            meaning="to be dense, packed tight",
            surfaces=["빽빽하게"],
        ),
        "축조": dict(
            hanja="築造", meaning="building, construction (of a structure)",
            characters=[("築", "축", "to construct — as in 건축"),
                        ("造", "조", "to make — as in 제조, 구조")],
        ),
        "채석장": dict(
            hanja="採石場", meaning="a quarry",
            characters=[("採", "채", "to pick, to gather — as in 채용, 채택"),
                        ("石", "석", "stone — as in 석재, 석탑"),
                        ("場", "장", "a place — as in 양식장, 시장")],
        ),
        "발견되다": dict(
            hanja="發見되다", meaning="to be discovered, found",
            characters=[("發", "발", "to send out — as in 발달, 발전"),
                        ("見", "견", "to see — as in 의견, 견학")],
            notes=["발견돼 is 발견되어 run together."],
            surfaces=["발견돼"],
        ),
        "석재": dict(
            hanja="石材", meaning="stone (as a material)",
            characters=[("石", "석", "stone — as in 채석장, 석탑"),
                        ("材", "재", "material — as in 재료, 목재")],
        ),
        "다루다": dict(
            meaning="to handle, to work (a material)",
            surfaces=["다루는"],
        ),
        "운반": dict(
            hanja="運搬", meaning="carrying, transport",
            characters=[("運", "운", "to move, to carry — as in 운동, 운전"),
                        ("搬", "반", "to move, to shift")],
        ),
        "유적": dict(
            hanja="遺跡", meaning="remains, a historic site",
            characters=[("遺", "유", "to leave behind — as in 유물, 유산"),
                        ("跡", "적", "a trace — as in 흔적, 유적지")],
        ),
        "평가되다": dict(
            hanja="評價되다", meaning="to be judged, to be rated",
            characters=[("評", "평", "to judge — as in 비평, 평판"),
                        ("價", "가", "a price, worth — as in 가격, 가치")],
            surfaces=["평가된다"],
        ),
        "암벽": dict(
            hanja="巖壁", meaning="a rock face",
            characters=[("巖", "암", "a rock — as in 암석"),
                        ("壁", "벽", "a wall — as in 벽화")],
        ),
        "덮개돌": dict(
            meaning="a capstone",
            notes=["덮개 “a lid, a cover” and 돌 “a stone”: the slab on top "
                   "of a dolmen."],
        ),
        "흔적": dict(
            hanja="痕跡", meaning="a trace, a mark",
            characters=[("痕", "흔", "a scar, a mark"),
                        ("跡", "적", "a trace — as in 유적, 추적")],
        ),
        "푹 빠지다": dict(
            meaning="to fall deep into, to be lost in",
            notes=["푹 “deeply, right in” with 빠지다 “to fall into”."],
            surfaces=["푹 빠져"],
        ),
        "밤바다": dict(
            meaning="the sea at night",
            notes=["밤 “night” and 바다 “the sea”."],
        ),
        "조명": dict(
            hanja="照明", meaning="lighting, lights",
            characters=[("照", "조", "to shine on — as in 대조, 참조"),
                        ("明", "명", "bright — as in 설명, 발명")],
        ),
        "들려주다": dict(
            meaning="to tell, to let someone hear",
            notes=["들려 주고파 is 들려주고 싶어 “I want to tell (you)” "
                   "shortened, as songs do; 전활 is 전화를."],
            surfaces=["들려 주고파"],
        ),
        "걸리다": dict(
            meaning="to be caught, to hang (on)",
            notes=["바람에 걸린 향기 “a scent caught on the breeze”."],
            surfaces=["걸린"],
        ),
        "향기": dict(
            hanja="香氣", meaning="a scent, a fragrance",
            characters=[("香", "향", "fragrance — as in 춘향, 향수"),
                        ("氣", "기", "air, a feeling — as in 공기, 분위기")],
        ),
    },

    extraNotes=[
        "The pictures on pp. 246-248 are cut from the photographs of the "
        "pages.",
        "The map on p. 248 is shown whole, and its twelve call-out boxes are "
        "set out under it as a table, the name in the first column and the "
        "line under it in the second, ordered 전북, 광주, 전남. The names of "
        "the cities and counties printed on the map follow the table. On "
        "the map an asterisk after 유적지, 춘향, 비엔날레 and 잔치 points to the "
        "margin glossary; the asterisks are left out here.",
        "The song on p. 249 is printed in two columns, read here down the "
        "left column and then the right, with the closing line last.",
        "The review gaps on p. 249 are blank in the book and left blank here.",
    ],
)
