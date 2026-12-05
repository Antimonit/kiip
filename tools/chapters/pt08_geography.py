# -*- coding: utf-8 -*-
"""제8편 지리 — the spread that closes the part, pp. 258-261.

Not a chapter: every 편 ends with four pages of its own. This one has no
crossword — 대단원 정리 is a map of the regions with a box for each, two web
addresses, and a stepping-stones game — then 단원 종합 평가, then two pages
of photographs: 음식 이야기 and 명소 이야기. Transcribed from the photos.

The answers to the 종합 평가 are the book's own, taken from 정답보기 on
p. 271 (the block headed 지리). The stepping-stones game is answered from
the answer key on p. 267.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, TABLE, VERSE)

PART = dict(
    number=8, slug="part-8", part=True,
    unit="지리", title="대단원 마무리", titleEn="Closing the part",

    append=[
        SECTION("summary", "대단원 정리"),
        FIGURE("한국의 지역", image="regions-map.jpg",
               alt="A map of South Korea coloured by region, with a boxed "
                   "note joined by a line to each of the six regions",
               wide=True),
        TABLE([["수도권", "정치·경제·문화·역사의 중심지"],
               ["강원 지역", "고랭지농업, 목축업 / 관광 산업 발달"],
               ["충청 지역", "교통의 중심지 / 과학과 전통의 만남"],
               ["경상 지역", "공업 발달 / 불교, 유교 문화유산 / 유명한 해수욕장"],
               ["전라 지역", "음식문화 발달 / 전통과 현대의 다양한 문화 콘텐츠"],
               ["제주 지역", "관광 산업 발달"]]),
        BULLET("대한민국 구석구석 — https://korean.visitkorea.or.kr — 여행에 관한 알찬 정보가 "
               "가득한 사이트"),
        BULLET("한국관광공사 — http://www.visitkorea.or.kr — 한국의 관광 정보에 대하여 자세하고 "
               "다양하게 안내받을 수 있는 사이트"),
        HEADING(4, "수도권과 관련 있는 돌을 밟아서 물을 건너가세요."),
        FIGURE("징검다리", image="stepping-stones.jpg",
               alt="A girl on the left bank and a red flag on the right, "
                   "with eight labelled stepping stones in the water "
                   "between them",
               wide=True),
        TABLE([["스키장", "청계천", "한라산", "성산일출봉"],
               ["국회의사당", "해운대", "인천국제공항", "강화도 갯벌"]]),
        PARAGRAPH("정답 ( 국회의사당 – 청계천 – 인천국제공항 – 강화도 갯벌 )"),

        SECTION("exam", "단원 종합 평가"),
        HEADING(4, "01 〈보기〉에서 설명하는 지역으로 옳은 것은?"),
        VERSE("다양한 식량 자원을 바탕으로 음식 문화가 발달하였다.",
              "한국의 서남쪽에 위치해 있으며 호남 지역이라고도 불린다.",
              "전통 문화 등을 비롯한 다양한 문화 콘텐츠를 만날 수 있다."),
        BULLET("① 강원 지역"),
        BULLET("② 경상 지역"),
        BULLET("③ 전라 지역"),
        BULLET("④ 충청 지역"),
        PARAGRAPH("정답 ( ③ )"),

        HEADING(4, "02 한국의 지형에 관한 설명으로 옳은 것을 〈보기〉에서 모두 고른 것은?"),
        VERSE("ㄱ. 동해안에는 넓은 갯벌이 발달하였다.",
              "ㄴ. 한국에서 가장 높은 산은 한라산이다.",
              "ㄷ. 산이 전체 국토의 80%를 차지하고 있다.",
              "ㄹ. 동쪽, 서쪽, 남쪽은 바다를 마주하고 있다."),
        BULLET("① ㄱ, ㄷ"),
        BULLET("② ㄱ, ㄹ"),
        BULLET("③ ㄴ, ㄷ"),
        BULLET("④ ㄴ, ㄹ"),
        PARAGRAPH("정답 ( ④ )"),

        HEADING(4, "03 다음 중 바다와 접하지 않은 지역은?"),
        BULLET("① 충청북도"),
        BULLET("② 경상북도"),
        BULLET("③ 충청남도"),
        BULLET("④ 전라북도"),
        PARAGRAPH("정답 ( ① )"),

        HEADING(4, "04 다음 중 광역시가 속해 있지 않은 지역은?"),
        BULLET("① 수도권"),
        BULLET("② 강원 지역"),
        BULLET("③ 충청 지역"),
        BULLET("④ 전라 지역"),
        PARAGRAPH("정답 ( ② )"),

        HEADING(4, "05 지역 축제에 대한 설명으로 옳지 않은 것은?"),
        BULLET("① 보령 머드 축제는 외국인도 많이 참여하는 충청 지역의 축제이다."),
        BULLET("② 부산 국제 영화제는 매년 10월에 열리는 아시아 최대의 영화제이다."),
        BULLET("③ 강릉 단오제는 전라 지역의 대표 축제로 세계문화유산으로 {등재}되었다."),
        BULLET("④ 고양 국제 꽃 박람회는 매년 봄에 열리는 국내 최대 규모의 꽃 축제이다."),
        PARAGRAPH("정답 ( ③ )"),

        HEADING(4, "06 〈보기〉의 ㉠, ㉡에서 설명하는 명소로 옳은 것은?"),
        VERSE("ㄱ. 부산의 유명한 해수욕장으로 많은 관광객이 방문한다.",
              "ㄴ. 청동기 시대의 무덤으로 화순, 고창에 많이 분포되어 있다."),
        BULLET("① 해운대 / 고인돌"),
        BULLET("② 경포대 / 고인돌"),
        BULLET("③ 해운대 / 한옥마을"),
        BULLET("④ 경포대 / 한옥마을"),
        PARAGRAPH("정답 ( ① )"),

        SECTION("feature", "음식 이야기"),
        FIGURE("서울-너비아니", image="neobiani.jpg",
               alt="Thin slices of grilled beef on a white plate, topped "
                   "with chopped spring onion and red berries"),
        PARAGRAPH("얇게 저민 뒤 양념을 하여 구운 쇠고기 ({궁중}음식)",
                  "Beef sliced thin, seasoned and grilled (a dish of the "
                  "royal court)"),
        FIGURE("충청도-짜글이", image="jjageuri.jpg",
               alt="A red stew of pork and vegetables in a black pot"),
        PARAGRAPH("양념한 돼지고기에 감자와 양파 등의 채소를 넣어 자글자글 끓인 찌개 (충청도 "
                  "{향토} 음식)",
                  "A stew of seasoned pork simmered down with potato, onion "
                  "and other vegetables (a local dish of Chungcheong-do)"),
        FIGURE("전라도-추어탕", image="chueotang.jpg",
               alt="A dark bowl of brown soup with small fish in it, side "
                   "dishes around it"),
        PARAGRAPH("미꾸라지를 넣어 끓인 탕으로 전국적으로 많이 먹는 {보양} 음식 (남원의 향토 음식)",
                  "A soup boiled with loach, a restorative dish eaten all "
                  "over the country (a local dish of Namwon)"),
        FIGURE("경상도-밀면", image="milmyeon.jpg",
               alt="Thin noodles in cold broth in a steel bowl, topped with "
                   "half a boiled egg"),
        PARAGRAPH("밀가루와 전분을 넣고 반죽하여 만든 국수 (부산의 향토 음식)",
                  "Noodles made from a dough of wheat flour and starch (a "
                  "local dish of Busan)"),
        FIGURE("강원도-올챙이국수", image="olchaengi-guksu.jpg",
               alt="Short, stubby white noodles in a brown bowl, topped "
                   "with seasoned greens"),
        PARAGRAPH("옥수수 가루로 죽을 쑤어 올챙이 모양처럼 면발을 만든 후 양념장을 넣어 만든 국수 "
                  "(강릉의 향토 음식)",
                  "Noodles made by cooking maize flour into a porridge, "
                  "shaping it into strands like tadpoles and adding a "
                  "seasoning sauce (a local dish of Gangneung)"),
        FIGURE("제주도-각재기국", image="gakjaegi-guk.jpg",
               alt="A pale soup with cabbage in a black bowl, a piece of "
                   "fish held up with chopsticks"),
        PARAGRAPH("전갱이(바닷물고기의 하나)와 배추, 된장을 넣어 끓인 국(제주도의 향토 음식)",
                  "A soup boiled with horse mackerel (a sea fish), cabbage "
                  "and soybean paste (a local dish of Jeju-do)"),

        SECTION("feature", "명소 이야기"),
        FIGURE("인천-강화도 갯벌", image="ganghwa-tidal-flat.jpg",
               alt="Children and adults walking on a wide, wet mudflat"),
        PARAGRAPH("강화도의 길상면·화도면 연안에 넓게 펼쳐져 있는 갯벌",
                  "The tidal flat that spreads wide along the coast of "
                  "Gilsang-myeon and Hwado-myeon on Ganghwa-do"),
        FIGURE("충청도-단양팔경", image="danyang-palgyeong.jpg",
               alt="A sheer rock cliff among pine trees above a stony "
                   "stream"),
        PARAGRAPH("충북 단양군을 중심으로 주위 12km 정도에 위치해 있는 8곳의 {명승지}",
                  "Eight scenic spots lying within about 12 km of "
                  "Danyang-gun in Chungbuk"),
        FIGURE("전라도-한옥마을", image="hanok-village.jpg",
               alt="Tiled roofs of traditional houses packed together, "
                   "seen from above"),
        PARAGRAPH("전라북도 전주시 교동·풍남동 일대에 있는 전통 한옥마을",
                  "The village of traditional hanok houses around Gyo-dong "
                  "and Pungnam-dong in Jeonju, Jeollabuk-do"),
        FIGURE("경상도-우포늪", image="upo-wetland.jpg",
               alt="Still water with floating plants, reeds and a tree "
                   "standing in it"),
        PARAGRAPH("경상남도 창녕군에 있는 국내 최대의 자연 {늪지}",
                  "The largest natural wetland in the country, in "
                  "Changnyeong-gun, Gyeongsangnam-do"),
        FIGURE("강원도-대관령 양떼 목장", image="daegwallyeong-sheep-farm.jpg",
               alt="Sheep grazing on a green slope below a wood, visitors "
                   "along the fence"),
        PARAGRAPH("강원도 평창군에 있는 한국의 대표적인 양 목장",
                  "Korea’s best-known sheep farm, in Pyeongchang-gun, "
                  "Gangwon-do"),
        FIGURE("제주도-만장굴", image="manjanggul.jpg",
               alt="The inside of a lava cave, daylight coming through an "
                   "opening above a stairway"),
        PARAGRAPH("제주도 김녕리에 있는 동굴. 제주도 {사투리}로 ‘아주 깊다’는 뜻의 "
                  "‘만쟁이거머리굴’이라고 불렸음",
                  "A cave at Gimnyeong-ri on Jeju-do. It used to be called "
                  "‘만쟁이거머리굴’, which in Jeju dialect means ‘very deep’."),
    ],

    extraAnnotations={
        "등재": dict(
            hanja="登載", meaning="being entered on a register or list",
            characters=[("登", "등", "to climb, to enter — as in 등록, 등산"),
                        ("載", "재", "to load, to record — as in 게재, 기재")],
            notes=["The word for a site being inscribed by UNESCO: "
                   "세계문화유산으로 등재되다."],
        ),
        "궁중": dict(
            hanja="宮中", meaning="the royal court, inside the palace",
            characters=[("宮", "궁", "palace — as in 궁궐, 경복궁"),
                        ("中", "중", "middle, inside — as in 중심, 중앙")],
        ),
        "향토": dict(
            hanja="鄕土", meaning="one’s native district; local",
            characters=[("鄕", "향", "home village — as in 고향"),
                        ("土", "토", "earth, land — as in 국토, 토지")],
            notes=["향토 음식 is a dish that belongs to one district."],
        ),
        "보양": dict(
            hanja="補養", meaning="building up one’s strength",
            characters=[("補", "보", "to mend, to supplement — as in 보충, 후보"),
                        ("養", "양", "to nourish — as in 영양, 양육")],
            notes=["보양 음식 is food eaten to restore the body, in the "
                   "summer heat above all."],
        ),
        "명승지": dict(
            hanja="名勝地", meaning="a place of scenic beauty",
            characters=[("名", "명", "name, famous — as in 명소, 유명"),
                        ("勝", "승", "to excel, to win — as in 승리"),
                        ("地", "지", "land, place — as in 지역, 관광지")],
        ),
        "늪지": dict(
            hanja="늪地", meaning="marshland, a wetland",
            characters=[("地", "지", "land, place — as in 지역, 습지")],
            notes=["늪 is the native word for a marsh; 지(地) is added to "
                   "it."],
        ),
        "사투리": dict(meaning="a dialect"),
    },

    extraNotes=[
        "제8편's closing spread runs pp. 258-261. It has no crossword.",
        "The map of 대단원 정리 is shown as it is printed, with its six boxes. "
        "The boxes are also set as a table under it, the region in one cell "
        "and its lines in the next, joined with a slash, as a cell holds one "
        "run of text. The two web addresses printed beside the map are set "
        "as two lines, each joining its name, its address and its "
        "description with a dash.",
        "The stepping-stones game is shown as it is printed. Its eight "
        "stones are also set as two rows of four, in the order the page has "
        "them from left to right; on the page they are scattered across the "
        "water rather than set in a grid. The answer under them, the stones "
        "to step on, is the book's own, from the answer key on p. 267.",
        "The answers to the 종합 평가 are the book's own, from 정답보기 on "
        "p. 271.",
        "The 〈보기〉 boxes of questions 01, 02 and 06 are set as quoted "
        "lines, which is how the book boxes them. Question 06's stem names "
        "㉠ and ㉡ while its box is labelled ㄱ and ㄴ; that is the book's own "
        "slip and stands as printed. Its four choices are printed as a "
        "small table under ㉠ and ㉡; each is set on one line with a slash "
        "between the two.",
        "The photographs on pp. 260-261 are cut from the photographs of the "
        "pages. Each has its printed title for a caption, and the line "
        "printed under the title follows it.",
    ],
)
