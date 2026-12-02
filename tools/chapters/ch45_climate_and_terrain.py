# -*- coding: utf-8 -*-
"""Chapter 45 — Korea's climate and terrain.

Transcribed from the photos of pp. 234-237. The pages carry no handwriting.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, LABELS, TABLE,
               CELL, GLOSSARY)

CHAPTER = dict(
    number=45, slug="45-climate-and-terrain",
    unit="지리", title="한국의 기후와 지형",
    titleEn="Korea’s climate and terrain",

    append=[
        SECTION("warmup", "생각해 봅시다"),
        PARAGRAPH("다음은 한국의 봄, 여름, 가을, 겨울의 모습을 보여주는 사진입니다.",
                  "Below are photographs showing what spring, summer, autumn "
                  "and winter look like in Korea."),
        FIGURE("한국의 봄, 여름, 가을, 겨울", image="four-seasons.jpg", wide=True,
               alt="Four photographs: cherry trees in blossom beside a path, "
                   "people on a summer beach, trees in autumn colours in a "
                   "park, and skiers on a snowy slope"),
        HEADING(4, "01 자신이 가장 좋아하는 {계절}과 그 이유를 말해 볼까요?",
                translation="Which season do you like best, and why?"),
        HEADING(4, "02 한국과 자신의 고향 나라의 계절을 {비교해서|비교하다} 말해 볼까요?",
                translation="How do the seasons of Korea compare with those "
                            "of your home country?"),

        SECTION("goals", "학습목표"),
        BULLET("한국의 기후와 계절의 특징을 설명할 수 있다.", ordered=True,
               translation="Explain the features of Korea’s climate and "
                           "seasons."),
        BULLET("한국의 지형적 특징을 설명할 수 있다.", ordered=True,
               translation="Explain the features of Korea’s terrain."),

        SECTION("related", "관련 단원 확인하기"),
        TABLE([CELL("영역", columns=2), "제목", "관련 내용"],
              [["기본", "사회", "6. 도시와 농촌", "도시와 농촌의 환경"]]),

        SECTION("part", "01 한국의 기후와 계절은 어떠할까?"),
        HEADING(2, "사계절이 나타나는 한국", translation=
                "Korea, a land of four seasons" "\n\n"
                "Korea lies in the middle latitudes of the northern "
                "hemisphere and has for the most part a temperate climate, "
                "so the change between the four seasons, called spring, "
                "summer, autumn and winter, is fairly distinct."),
        GLOSSARY(("온대", "열대와 한대 사이에 있으며, 일 년 동안의 평균 기온이 섭씨 0도에서 20도 "
                  "사이로 나타나는 지역", "온대",
                  dict(en="a region lying between the tropics and the polar "
                          "zone, where the average temperature over the year "
                          "comes out between 0 and 20 degrees Celsius"))),
        PARAGRAPH("{북반구} {중위도}에 {위치하고|위치하다} 있는 한국은 주로 {온대} {기후}가 나타나기 때문에 "
                  "봄, 여름, 가을, 겨울로 불리는 {사계절}의 변화가 {뚜렷한|뚜렷하다} 편이다."),
        FIGURE("세계 기후지도", image="climate-map.jpg", wide=True,
               alt="A world map coloured by climate zone, with a legend of "
                   "five climates; the Korean peninsula is in the temperate "
                   "and continental colours"),
        LABELS("열대 기후", "건조 기후", "냉대 기후", "한대 기후", "온대 기후"),

        HEADING(2, "사계절의 특징", translation=
                "The features of the four seasons" "\n\n"
                "In Korea the way people live differs from season to season. "
                "In early spring the 꽃샘추위 arrives. After that the weather "
                "turns warm and a great many flowers bloom. At this time many "
                "people go out to see the blossom. But there are days with "
                "yellow dust or fine dust, so on those days it is best to "
                "refrain from going out, or to wear a mask when one does."
                "\n\n"
                "In summer it is sultry and it rains a great deal. Recently, "
                "under the influence of global warming, summer has shown a "
                "tendency to grow longer and more sultry. The natural "
                "disasters that occur in summer include torrential rain, "
                "floods and typhoons. At the height of summer heatwaves "
                "appear. People lose sleep on tropical nights, and many go "
                "to the mountains or the rivers to get away from the heat."
                "\n\n"
                "In early autumn the sultry heat lingers during the day, but "
                "mornings and evenings turn cool. As autumn deepens, the "
                "amount of rain falls and the humidity drops, so there are "
                "many clear, bright days. At this time the many-coloured "
                "autumn leaves are beautiful, and many people go to the "
                "mountains to see them. In late autumn fallen leaves are to "
                "be seen everywhere in the streets."
                "\n\n"
                "Winter is cold and dry, and there are many days when a cold "
                "wind blows. Snow falls in some regions and not others, and "
                "in some regions natural disasters such as heavy snowfall "
                "occur too. In winter many people go skiing, sledging and "
                "skating. By the end of February the weather eases and "
                "spring draws near."),
        GLOSSARY(("꽃샘추위", "꽃이 피는 것을 시샘하여 찾아오는 추위라는 뜻", "꽃샘추위",
                  dict(en="meaning the cold that comes because it is jealous "
                          "of the flowers blooming")),
                 ("황사", "중국에서 날아오는 누런 모래", "황사",
                  dict(en="the yellow sand that blows over from China")),
                 ("자연재해", "태풍, 가뭄, 홍수, 지진, 화산 폭발 등의 피할 수 없는 자연 현상으로 인해 "
                  "받게 되는 피해", "자연재해",
                  dict(en="the damage suffered from unavoidable natural "
                          "phenomena such as typhoons, droughts, floods, "
                          "earthquakes and volcanic eruptions")),
                 ("집중 호우", "어느 한 지역에 짧은 시간에 내리는 많은 양의 비", "집중 호우",
                  dict(en="a large amount of rain falling on one area in a "
                          "short time")),
                 ("폭염", "매우 심한 더위", "폭염",
                  dict(en="very severe heat")),
                 ("열대야", "바깥 온도가 섭씨 25도 이상인 매우 더운 밤", "열대야",
                  dict(en="a very hot night on which the temperature outside "
                          "is 25 degrees Celsius or above")),
                 ("폭설", "갑자기 많이 내리는 눈", "폭설",
                  dict(en="snow that suddenly falls in great quantity"))),
        PARAGRAPH("한국은 계절마다 생활 모습이 다르다. {이른|이르다} 봄에는 {꽃샘추위}가 찾아온다. 이후에는 "
                  "날씨가 따뜻해지면서 꽃이 많이 핀다. 이때 {꽃구경}을 나가는 사람들이 많다. 그러나 "
                  "{황사}나 {미세먼지}가 있는 날이 있으므로 이때는 {외출}을 {삼가거나|삼가다} 마스크를 "
                  "쓰고 나가는 것이 좋다."),
        PARAGRAPH("여름에는 {무덥고|무덥다} 비가 많이 온다. 최근에는 {지구 온난화}의 영향으로 여름이 더 "
                  "길어지고 무더워지는 {경향}을 보인다. 여름철에 발생하는 {자연재해}로는 {집중 호우}, "
                  "{홍수}, {태풍} 등이 있다. 한여름이 되면 {폭염}이 나타난다. {열대야}로 {밤잠}을 "
                  "{설치기도|설치다} 하고 더위를 {피해|피하다} 산이나 강으로 {피서}를 가는 사람들도 많다."),
        PARAGRAPH("초가을에는 낮 동안 {무더위}가 남아 있지만, 아침, 저녁으로는 시원해진다. 가을이 더 "
                  "깊어지면 비 내리는 양이 줄어 {습도}가 낮아지면서 맑고 {화창한|화창하다} 날씨를 많이 볼 "
                  "수 있다. 이 시기에는 {울긋불긋한|울긋불긋하다} {단풍}이 아름다워서 산으로 단풍 구경을 "
                  "가는 사람들도 많다. 늦가을에는 거리에서 {낙엽}을 많이 볼 수 있다."),
        PARAGRAPH("겨울은 춥고 {건조하며|건조하다} {찬바람}이 부는 날이 많다. 지역에 따라 눈이 내리는데 일부 "
                  "지역에는 {폭설}과 같은 자연재해도 발생한다. 겨울에는 스키, {눈썰매}, 스케이트를 타는 "
                  "사람들이 많다. 2월 말이면 날씨가 {풀리면서|풀리다} 봄이 다가온다."),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "한국도 비껴가지 못하는 지구 온난화", translation=
                "Global warming, which Korea cannot escape either" "\n\n"
                "Global warming is the phenomenon of the average temperature "
                "of the earth’s surface rising little by little. Over the "
                "past 109 years (1912–2020) Korea’s summers have grown "
                "longer and its winters shorter, while spring and autumn "
                "have not changed greatly. Compared with the past 30 years "
                "(1912–1940), summer in the recent 30 years (1991–2020) has "
                "grown 20 days longer and winter 22 days shorter. Summer in "
                "particular, at 118 days, has become the longest season, "
                "lasting about four months. Source: the Korea "
                "Meteorological Administration website."),
        PARAGRAPH("지구 온난화란 지구 {표면}의 {평균} 온도가 점점 높아지는 {현상}이다. 한국은 지난 "
                  "109년간(1912~2020년) 여름은 길어지고 겨울은 짧아졌으며 봄과 가을은 큰 변화가 없었다. "
                  "과거 30년(1912~1940년)에 비해 최근 30년(1991~2020년)의 여름은 20일 길어지고, "
                  "겨울은 22일 짧아졌다. 특히 여름은 118일로 약 4개월간 {지속되는|지속되다} 가장 긴 "
                  "계절이 되었다. ({출처}: {기상청} 홈페이지)"),
        FIGURE("겨울 −22일 · 여름 +20일", image="season-lengths.jpg",
               alt="A ring chart of the length of the four seasons: an inner "
                   "ring for 1912–1940 and an outer ring for 1991–2020, with "
                   "arrows marking winter 22 days shorter and summer 20 days "
                   "longer"),
        TABLE(["계절", "과거 30년(1912~1940)", "최근 30년(1991~2020)"],
              [["봄", "85일", "91일"],
               ["여름", "98일", "118일"],
               ["가을", "73일", "69일"],
               ["겨울", "109일", "87일"]],
              en=(["Season", "The past 30 years (1912–1940)",
                   "The recent 30 years (1991–2020)"],
                  [["Spring", "85 days", "91 days"],
                   ["Summer", "98 days", "118 days"],
                   ["Autumn", "73 days", "69 days"],
                   ["Winter", "109 days", "87 days"]])),

        SECTION("part", "02 한국의 지형은 어떠할까?"),
        HEADING(2, "한국의 산지", translation=
                "Korea’s mountains" "\n\n"
                "지형, terrain, means the shape of the land. Korea’s terrain "
                "includes mountainous land, rivers, plains and coasts. About "
                "65% of Korea’s territory is mountainous. The mountains in "
                "the west are comparatively low and gentle, but those in the "
                "north-east stand more than 1000 m above sea level and are "
                "higher than the mountains in the west. This is referred to "
                "as ‘동고서저’, high in the east and low in the west. In the "
                "east is the 태백산맥, called the backbone of the Korean "
                "peninsula. 설악산, 오대산 and others belong to it. The highest "
                "mountain in Korea is 한라산 (1950 m), on 제주도."),
        GLOSSARY(("산지", "산이 많은 지대", "산지",
                  dict(en="a zone with many mountains")),
                 ("하천", "강이나 시내(작은 물줄기)", "하천",
                  dict(en="a river or a stream (a small watercourse)")),
                 ("평야", "지표면이 평평하고 넓은 들", "평야",
                  dict(en="a wide stretch of open land whose surface is "
                          "flat")),
                 ("해안", "바다와 육지가 맞닿은 곳", "해안",
                  dict(en="the place where sea and land meet")),
                 ("완만하다", "경사가 가파르지 않음", "완만하다",
                  dict(en="the slope not being steep")),
                 ("해발 고도", "평균적인 바다면을 기준으로 측정한 높이", "해발 고도",
                  dict(en="height measured from the average level of the "
                          "sea"))),
        PARAGRAPH("{지형}이란 땅의 모습을 말한다. 한국의 지형에는 {산지}, {하천}, {평야}, {해안} 등이 "
                  "있다. 한국은 {국토}의 약 65%가 산지다. 서쪽에 있는 산은 비교적 낮고 "
                  "{완만한|완만하다} 편이지만 북동쪽에 있는 산은 {해발 고도}가 1000m가 넘어 서쪽에 있는 "
                  "산보다 높다. 이를 가리켜 ‘{동고서저}’라고 한다. 동쪽에는 {한반도}의 {등줄기}라고 "
                  "불리는 {태백산맥}이 있다. 설악산, 오대산 등이 여기에 속한다. 한국에서 가장 높은 산은 "
                  "제주도에 있는 한라산(1950m)이다."),
        FIGURE("한반도의 산", image="mountains.jpg", wide=True,
               alt="A relief map of the Korean peninsula with its main peaks "
                   "marked by triangles and their heights in metres"),
        LABELS("해발 고도 1,000m 이상", "해발 고도 100m 이상"),
        LABELS("백두산 2744", "관모봉 2541", "남포태산 2435", "북수백산 2522", "낭림산",
               "묘향산 1909", "금강산 1638", "설악산 1708", "오대산 1563",
               "태백산 1567", "소백산 1440", "속리산 1058", "덕유산 1614",
               "지리산 1915", "한라산 1950"),

        HEADING(2, "한국의 하천과 평야", translation=
                "Korea’s rivers and plains" "\n\n"
                "The water that flows down from the mountains forms rivers, "
                "and because Korea has high mountains in the north-east, "
                "most river water flows away into the West Sea or the South "
                "Sea. The 한강, 금강, 낙동강 and 영산강 are the main rivers. In the "
                "south-west of Korea wide plains can be seen, spread out "
                "along the lower reaches of the rivers and around them. The "
                "김포평야, 호남평야 and 나주평야 are the main ones, and a great "
                "deal of rice, the staple food of Koreans, is produced "
                "there."),
        GLOSSARY(("하류", "하천의 아래 쪽", "하류",
                  dict(en="the lower part of a river"))),
        PARAGRAPH("산에서 흘러 내려오는 물은 강을 이루는데 한국은 북동쪽에 높은 산지가 있기 때문에 강물은 "
                  "대부분 서해나 남해로 {흘러간다|흘러가다}. 한강, 금강, 낙동강, 영산강 등이 대표적인 "
                  "강이다. 한국의 남서쪽에서는 강 {하류}와 그 주변으로 {펼쳐져|펼쳐지다} 있는 넓은 평야를 "
                  "볼 수 있다. 김포평야, 호남평야, 나주평야 등이 대표적이며 여기서는 한국인의 {주식}인 "
                  "쌀을 많이 {생산한다|생산하다}."),

        HEADING(2, "한국의 해안", translation=
                "Korea’s coasts" "\n\n"
                "Korea meets the sea on three sides, east, west and south, "
                "so a variety of coastal landforms can be seen. The east "
                "coast has a simple coastline and almost no islands. The "
                "water there (the depth of the sea) is also deep, and sandy "
                "beaches are well developed. The west and south coasts, on "
                "the other hand, have complicated coastlines and many "
                "islands. The water is also shallow, and the difference "
                "between high tide and low tide is great, so tidal flats are "
                "well developed. The tidal flats of the west coast in "
                "particular rank among the world’s five great tidal flats, "
                "together with the coast of Georgia in the eastern United "
                "States, the east coast of Canada, the coast of the Amazon "
                "basin in Brazil and the North Sea coast of Europe."),
        GLOSSARY(("해안선", "바다와 육지가 맞닿은 선", "해안선",
                  dict(en="the line along which sea and land meet")),
                 ("밀물", "바닷물이 들어와 있는 상태", "밀물",
                  dict(en="the state in which the sea water has come in")),
                 ("썰물", "바닷물이 빠져 있는 상태", "썰물",
                  dict(en="the state in which the sea water has gone out")),
                 ("갯벌", "바닷물이 빠졌을 때에 드러나는 넓은 진흙 벌판", "갯벌",
                  dict(en="the wide field of mud laid bare when the sea "
                          "water has gone out")),
                 ("연안", "강이나 바다 근처의 물가", "연안",
                  dict(en="the water’s edge near a river or the sea"))),
        PARAGRAPH("한국은 동쪽, 서쪽, 남쪽 이렇게 {삼면}이 바다와 {맞닿아|맞닿다} 있어 다양한 해안 지형을 볼 "
                  "수 있다. {동해안}은 {해안선}이 단순하며 섬이 거의 없다. 또한, {수심}(바다의 깊이)이 "
                  "깊고 {모래사장}이 {발달해|발달하다} 있다. {반면} 서해안과 남해안은 해안선이 복잡하고 "
                  "섬이 많다. 또한, 수심이 {얕고|얕다} {밀물}일 때와 {썰물}일 때의 차이가 커서 "
                  "{갯벌}이 발달해 있다. 특히 서해안의 갯벌은 미국 동부의 조지아 {연안}, 캐나다 동부 "
                  "연안, 브라질의 아마존 {유역} 연안, 유럽의 북해 연안과 함께 세계 5대 갯벌에 속한다."),
        FIGURE("세계 5대 갯벌", image="tidal-flats.jpg", wide=True,
               alt="A grey world map with five round labels marking the "
                   "world’s five great tidal flats"),
        LABELS("유럽 북해연안", "우리나라 서해", "캐나다 동부연안", "미국 동부 조지아",
               "아마존강 하구갯벌"),

        SECTION("aside", "알아두면 좋아요"),
        HEADING(3, "한반도라 불리는 한국", translation=
                "Korea, called the 한반도" "\n\n"
                "한반도, the Korean peninsula, is a name that calls Korea’s "
                "territory by the character of its terrain. A peninsula is "
                "land that is joined to the mainland on one side and "
                "surrounded by sea on three. It is the shape of land jutting "
                "out, narrow and long, from the continent towards the sea. "
                "From of old the Korean peninsula served as a passage that "
                "took in new culture and passed it on. It was also invaded "
                "from both sides, the continent and the sea. That Korea was "
                "able to achieve economic growth through trade is also "
                "because its position as a peninsula worked as a favourable "
                "condition. There are peninsulas in many parts of the world "
                "too; the Indochinese peninsula, the Italian peninsula and "
                "the Florida peninsula are the best-known."),
        PARAGRAPH("한반도는 한국의 국토를 지형적 특징으로 부르는 말이다. {반도}는 한 면이 {육지}와 "
                  "{이어져|이어지다} 있고 삼면이 바다로 {둘러싸여|둘러싸이다} 있는 땅을 말한다. "
                  "{대륙}에서 바다쪽으로 땅이 좁고 길게 {튀어나와|튀어나오다} 있는 모습이다. 한반도는 "
                  "{예로부터} 새로운 문화를 받아들여 {전파해|전파하다} 주는 {통로}의 역할을 하였다. 또한 "
                  "대륙과 바다 양쪽에서 한반도를 {침략하기도|침략하다} 하였다. 한국이 무역을 통한 "
                  "{경제성장}을 할 수 있었던 것도 반도적 위치가 {유리한|유리하다} {조건}으로 "
                  "{작용했기|작용하다} 때문이다. 세계 여러 곳에도 반도가 있는데 인도차이나 반도, 이탈리아 "
                  "반도, 플로리다 반도 등이 대표적이다."),
        FIGURE("한반도", image="peninsula.jpg",
               alt="A map of the Korean peninsula, in green against a pale "
                   "blue sea"),

        SECTION("review", "주요 내용정리"),
        HEADING(3, "01 한국의 기후와 계절은 어떠할까?"),
        BULLET("이른 봄에는 갑자기 추워지는 ( 꽃샘추위 )가 찾아온다."),
        BULLET("여름철에는 밤에도 기온이 25도 이상을 넘는 ( 열대야 ) 현상이 나타나기도 한다."),
        BULLET("가을은 화창한 날씨가 지속되며 울긋불긋한 ( 단풍 ) 구경을 가는 사람들이 많다."),
        BULLET("겨울에는 지역에 따라 눈이 내리는데 일부 지역에는 ( 폭설 )과 같은 자연재해도 발생한다."),
        HEADING(3, "02 한국의 지형은 어떠할까?"),
        BULLET("한국은 국토의 65%가 ( 산지 )이며 ‘동고서저’의 형태이다."),
        BULLET("강 하류는 넓은 ( 평야 )가 발달해 있는데 김포평야, 호남평야, 나주평야 등이 그 예이다."),
        BULLET("( 동해안 )은 해안선이 단순하며 섬이 거의 없고, 서해안과 남해안은 해안선이 복잡하고 섬이 "
               "많다. 서해안에는 매우 넓은 ( 갯벌 )이 발달해 있다."),

        SECTION("discuss", "이야기 나누기"),
        HEADING(3, "[제비가 낮게 날면 비가 올까?]", translation=
                "If the swallows fly low, will it rain?" "\n\n"
                "Is it really true that when swallows fly low it will soon "
                "rain? Human beings cannot easily feel it, but animals and "
                "insects readily notice a change in the humidity of the air. "
                "When there is a lot of moisture, an insect’s wings get wet "
                "and it becomes hard for it to use them. When the weather "
                "clouds over the moisture increases, and at such times "
                "insects find it hard to fly, so they settle in the "
                "undergrowth or on the ground and look for a place to hide. "
                "Since many insects have come down to the ground, the "
                "swallows fly about low, looking for their prey near the "
                "ground."
                "\n\n"
                "It is also said that if a halo is seen round the moon in "
                "the evening, it will rain the next day. A lunar halo is a "
                "phenomenon in which, because of small grains of ice in the "
                "air, there appears to be a round band of light about the "
                "moon. The appearance of a halo means that the surrounding "
                "area is under low pressure, so in many cases rain comes "
                "before long."),
        PARAGRAPH("{제비}가 낮게 날면 곧 비가 온다는 말은 정말일까? 인간은 쉽게 느끼지 못하지만 동물이나 "
                  "{곤충}은 공기 중의 습도 변화를 쉽게 {알아챈다|알아채다}. {습기}가 많으면 곤충은 날개가 "
                  "{젖게|젖다} 되어 날개를 사용하기 어렵게 된다. 날씨가 {흐려지면|흐려지다} 습기가 "
                  "많아지는데 이때 곤충들은 날기 힘들어져 {풀숲}이나 땅에 {내려앉아|내려앉다} 숨을 곳을 "
                  "찾는다. 곤충이 땅에 많이 내려와 있으니 제비는 땅 근처에서 {먹잇감}을 찾기 위해 낮게 "
                  "날아다니는 것이다."),
        PARAGRAPH("또한, 저녁에 {달무리}가 보이면 다음 날 비가 온다고도 한다. 달무리는 공기 중의 작은 얼음 "
                  "{알갱이} 때문에 달 주변에 동그란 빛의 {띠}가 있는 것처럼 보이는 현상이다. 달무리가 "
                  "나타나는 것은 주변이 {저기압}이라는 것을 {뜻하므로|뜻하다} {머지않아} 비가 오는 경우가 "
                  "많다."),
        FIGURE("달무리의 모습", image="moon-halo.jpg",
               alt="A bright moon in a dark sky with a ring of light around "
                   "it"),
        PARAGRAPH("★ 자신의 고향 나라에서 많이 알려져 있는 날씨와 관련된 {속담}이나 행동 방식을 이야기해 "
                  "봅시다.",
                  "Talk about the proverbs or the ways of behaving to do "
                  "with the weather that are well known in your home "
                  "country."),
    ],

    extraAnnotations={
        "계절": dict(
            hanja="季節", meaning="a season",
            characters=[("季", "계", "a season — as in 사계절, 동계"),
                        ("節", "절", "a joint, a division — as in 절기, 명절")],
        ),
        "비교하다": dict(
            hanja="比較하다", meaning="to compare",
            characters=[("比", "비", "to set side by side — as in 비율, 대비"),
                        ("較", "교", "to compare")],
            surfaces=["비교해서"],
        ),
        "북반구": dict(
            hanja="北半球", meaning="the northern hemisphere",
            characters=[("北", "북", "north — as in 북쪽, 북해"),
                        ("半", "반", "half — as in 반도, 절반"),
                        ("球", "구", "a ball, a globe — as in 지구, 야구")],
            notes=["The southern hemisphere is 남반구."],
        ),
        "중위도": dict(
            hanja="中緯度", meaning="the middle latitudes",
            characters=[("中", "중", "the middle — as in 중심, 중간"),
                        ("緯", "위", "the weft, east–west lines — as in 위도"),
                        ("度", "도", "a degree — as in 온도, 습도, 고도")],
            notes=["위도 is latitude and 경도 longitude."],
        ),
        "위치하다": dict(
            hanja="位置하다", meaning="to be situated, to lie",
            characters=[("位", "위", "a position — as in 지위, 단위"),
                        ("置", "치", "to put, to place — as in 설치, 배치")],
            surfaces=["위치하고"],
        ),
        "온대": dict(
            hanja="溫帶", meaning="the temperate zone",
            characters=[("溫", "온", "warm — as in 온도, 온난화, 기온"),
                        ("帶", "대", "a belt, a zone — as in 열대, 한대, 지대")],
            notes=["The legend of the map gives the five: 열대, 건조, 온대, "
                   "냉대 and 한대 기후."],
        ),
        "기후": dict(
            hanja="氣候", meaning="climate",
            characters=[("氣", "기", "air, weather — as in 기온, 공기, 습기"),
                        ("候", "후", "a sign, a season — as in 징후")],
            notes=["날씨 is the weather of a day; 기후 the pattern over "
                   "years."],
        ),
        "사계절": dict(
            hanja="四季節", meaning="the four seasons",
            characters=[("四", "사", "four"),
                        ("季", "계", "a season — as in 계절"),
                        ("節", "절", "a division — as in 계절, 절기")],
        ),
        "뚜렷하다": dict(
            meaning="to be clear, distinct",
            notes=["사계절의 변화가 뚜렷하다 “the change of the four seasons "
                   "is marked”."],
            surfaces=["뚜렷한"],
        ),
        "이르다": dict(
            meaning="to be early",
            notes=["이른 봄 “early spring”. The verb 이르다 “to reach” is a "
                   "different word."],
            surfaces=["이른"],
        ),
        "꽃샘추위": dict(
            meaning="the cold snap of early spring",
            notes=["꽃 “flower”, 샘 “jealousy” (as in 시샘) and 추위 “the "
                   "cold”: the cold that envies the blossom."],
        ),
        "꽃구경": dict(
            meaning="going to see the blossom",
            notes=["꽃 with 구경 “sightseeing, looking at”. The same "
                   "paragraphs print 단풍 구경 with a space."],
        ),
        "황사": dict(
            hanja="黃沙", meaning="yellow dust",
            characters=[("黃", "황", "yellow — as in 황금, 황도"),
                        ("沙", "사", "sand — as in 사막, 모래사장")],
        ),
        "미세먼지": dict(
            hanja="微細먼지", meaning="fine dust, particulate matter",
            characters=[("微", "미", "tiny — as in 미생물, 현미경"),
                        ("細", "세", "fine, thin — as in 세포, 섬세")],
            notes=["먼지 “dust” is the native word."],
        ),
        "외출": dict(
            hanja="外出", meaning="going out",
            characters=[("外", "외", "outside — as in 외국, 해외"),
                        ("出", "출", "to go out — as in 출구, 출처")],
        ),
        "삼가다": dict(
            meaning="to refrain from",
            notes=["외출을 삼가다 “to refrain from going out”. The "
                   "dictionary form is 삼가다, not 삼가하다."],
            surfaces=["삼가거나"],
        ),
        "무덥다": dict(
            meaning="to be sultry, hot and humid",
            notes=["Its noun is 무더위. 무더워지다 “to grow sultry”."],
            surfaces=["무덥고"],
        ),
        "지구 온난화": dict(
            hanja="地球溫暖化", meaning="global warming",
            characters=[("地球", "지구", "the earth — 地 the ground, 球 a "
                                        "globe"),
                        ("溫", "온", "warm — as in 온대, 온도"),
                        ("暖", "난", "warm — as in 난방"),
                        ("化", "화", "to become, “-isation” — as in 변화, "
                                    "도시화")],
        ),
        "경향": dict(
            hanja="傾向", meaning="a tendency, a trend",
            characters=[("傾", "경", "to lean — as in 경사"),
                        ("向", "향", "to face towards — as in 방향, 향상")],
            notes=["경향을 보이다 “to show a tendency”."],
        ),
        "자연재해": dict(
            hanja="自然災害", meaning="a natural disaster",
            characters=[("自然", "자연", "nature — 自 self, 然 so"),
                        ("災", "재", "a calamity — as in 재난, 화재"),
                        ("害", "해", "harm — as in 피해, 손해")],
        ),
        "집중 호우": dict(
            hanja="集中豪雨", meaning="torrential rain, a localised downpour",
            characters=[("集", "집", "to gather — as in 집단, 모집"),
                        ("中", "중", "the middle — as in 중심"),
                        ("豪", "호", "grand, mighty — as in 호화"),
                        ("雨", "우", "rain — as in 강우량, 우산")],
        ),
        "홍수": dict(
            hanja="洪水", meaning="a flood",
            characters=[("洪", "홍", "vast, a deluge"),
                        ("水", "수", "water — as in 수심, 수도")],
        ),
        "태풍": dict(
            hanja="颱風", meaning="a typhoon",
            characters=[("颱", "태", "a typhoon"),
                        ("風", "풍", "wind — as in 풍경, 단풍")],
        ),
        "폭염": dict(
            hanja="暴炎", meaning="a heatwave, scorching heat",
            characters=[("暴", "폭", "violent — as in 폭설, 폭력, 폭우"),
                        ("炎", "염", "a blaze, inflammation — as in 염증")],
        ),
        "열대야": dict(
            hanja="熱帶夜", meaning="a tropical night",
            characters=[("熱", "열", "heat — as in 열대, 가열"),
                        ("帶", "대", "a zone — as in 온대, 한대"),
                        ("夜", "야", "night — as in 야간, 심야")],
            notes=["A night on which the temperature stays at 25°C or "
                   "above."],
        ),
        "밤잠": dict(
            meaning="a night’s sleep",
            notes=["밤 “night” and 잠 “sleep”."],
        ),
        "설치다": dict(
            meaning="to have (one’s sleep) cut short",
            notes=["잠을 설치다 “to sleep badly, to lose sleep”."],
            surfaces=["설치기도"],
        ),
        "피하다": dict(
            hanja="避하다", meaning="to avoid, to get away from",
            characters=[("避", "피", "to avoid — as in 피서, 대피, 회피")],
            surfaces=["피해"],
            notes=["Here 피해 is 피하여; the noun 피해 (被害) “damage” in "
                   "the margin is another word."],
        ),
        "피서": dict(
            hanja="避暑", meaning="getting away from the summer heat",
            characters=[("避", "피", "to avoid — as in 피하다, 대피"),
                        ("暑", "서", "heat — as in 대서, 처서")],
            notes=["피서를 가다 “to go somewhere cool for the summer”."],
        ),
        "무더위": dict(
            meaning="sultry heat",
            notes=["The noun of 무덥다."],
        ),
        "습도": dict(
            hanja="濕度", meaning="humidity",
            characters=[("濕", "습", "damp — as in 습기"),
                        ("度", "도", "a degree — as in 온도, 고도, 위도")],
        ),
        "화창하다": dict(
            hanja="和暢하다", meaning="to be bright and mild (of weather)",
            characters=[("和", "화", "gentle, harmony — as in 평화, 조화"),
                        ("暢", "창", "free-flowing, cheerful")],
            surfaces=["화창한"],
        ),
        "울긋불긋하다": dict(
            meaning="to be a mass of bright colours",
            notes=["Said above all of autumn leaves and flowers; 불긋 is "
                   "from 붉다 “to be red”."],
            surfaces=["울긋불긋한"],
        ),
        "단풍": dict(
            hanja="丹楓", meaning="autumn colours, autumn leaves",
            characters=[("丹", "단", "red"),
                        ("楓", "풍", "the maple")],
            notes=["단풍 구경 “going to see the autumn leaves”."],
        ),
        "낙엽": dict(
            hanja="落葉", meaning="fallen leaves",
            characters=[("落", "낙", "to fall — as in 하락, 추락"),
                        ("葉", "엽", "a leaf — as in 엽서")],
        ),
        "건조하다": dict(
            hanja="乾燥하다", meaning="to be dry",
            characters=[("乾", "건", "dry — as in 건조 기후, 건배"),
                        ("燥", "조", "parched")],
            surfaces=["건조하며"],
        ),
        "찬바람": dict(
            meaning="a cold wind",
            notes=["찬 (from 차다 “to be cold”) and 바람 “wind”."],
        ),
        "폭설": dict(
            hanja="暴雪", meaning="heavy snowfall",
            characters=[("暴", "폭", "violent — as in 폭염, 폭우"),
                        ("雪", "설", "snow — as in 설악산, 대설")],
        ),
        "눈썰매": dict(
            meaning="a sledge (for snow)",
            notes=["눈 “snow” and 썰매 “a sledge”. 눈썰매를 타다 “to go "
                   "sledging”."],
        ),
        "풀리다": dict(
            meaning="to ease, to turn mild",
            notes=["날씨가 풀리다 “the weather turns milder”. The passive of "
                   "풀다 “to loosen”."],
            surfaces=["풀리면서"],
        ),
        "표면": dict(
            hanja="表面", meaning="a surface",
            characters=[("表", "표", "the outside, to show — as in 대표, 발표"),
                        ("面", "면", "a face, a side — as in 삼면, 지표면")],
        ),
        "평균": dict(
            hanja="平均", meaning="an average",
            characters=[("平", "평", "level, even — as in 평야, 평등"),
                        ("均", "균", "equal — as in 균형")],
        ),
        "현상": dict(
            hanja="現象", meaning="a phenomenon",
            characters=[("現", "현", "to appear, the present — as in 현재, 표현"),
                        ("象", "상", "a shape, an image — as in 인상, 기상")],
        ),
        "지속되다": dict(
            hanja="持續되다", meaning="to last, to continue",
            characters=[("持", "지", "to hold — as in 유지, 지지"),
                        ("續", "속", "to continue — as in 계속, 연속")],
            surfaces=["지속되는"],
        ),
        "출처": dict(
            hanja="出處", meaning="a source",
            characters=[("出", "출", "to come out — as in 외출, 출구"),
                        ("處", "처", "a place — as in 근처, 처리")],
        ),
        "기상청": dict(
            hanja="氣象廳",
            meaning="the Korea Meteorological Administration",
            characters=[("氣", "기", "air, weather — as in 기후, 기온"),
                        ("象", "상", "a shape, a phenomenon — as in 현상"),
                        ("廳", "청", "a government office — as in 시청, 경찰청")],
            notes=["기상 is the weather as a subject of observation."],
        ),
        "지형": dict(
            hanja="地形", meaning="terrain, the lie of the land",
            characters=[("地", "지", "the ground — as in 산지, 육지, 지구"),
                        ("形", "형", "a shape — as in 형태, 모형")],
        ),
        "산지": dict(
            hanja="山地", meaning="mountainous land",
            characters=[("山", "산", "a mountain — as in 산맥, 등산"),
                        ("地", "지", "land — as in 지형, 육지")],
        ),
        "하천": dict(
            hanja="河川", meaning="rivers and streams",
            characters=[("河", "하", "a river — as in 하류, 하구"),
                        ("川", "천", "a stream — as in 인천, 청계천")],
        ),
        "평야": dict(
            hanja="平野", meaning="a plain",
            characters=[("平", "평", "level, flat — as in 평균, 평평하다"),
                        ("野", "야", "open country — as in 야외, 야생")],
        ),
        "해안": dict(
            hanja="海岸", meaning="a coast",
            characters=[("海", "해", "the sea — as in 해발, 서해, 북해"),
                        ("岸", "안", "a shore — as in 연안, 동해안")],
        ),
        "국토": dict(
            hanja="國土", meaning="a country’s territory, its land",
            characters=[("國", "국", "a country — as in 한국, 국가"),
                        ("土", "토", "soil, land — as in 토지, 영토")],
        ),
        "완만하다": dict(
            hanja="緩慢하다", meaning="to be gentle (of a slope)",
            characters=[("緩", "완", "slack, slow — as in 완화"),
                        ("慢", "만", "slow — as in 만성")],
            notes=["Its opposite is 가파르다 “to be steep”."],
            surfaces=["완만한"],
        ),
        "해발 고도": dict(
            hanja="海拔高度", meaning="height above sea level",
            characters=[("海", "해", "the sea — as in 해안, 해수면"),
                        ("拔", "발", "to pull up, to rise above — as in 선발"),
                        ("高", "고", "high — as in 최고, 고등"),
                        ("度", "도", "a degree — as in 온도, 습도")],
        ),
        "동고서저": dict(
            hanja="東高西低", meaning="high in the east, low in the west",
            characters=[("東", "동", "east — as in 동해안, 동쪽"),
                        ("高", "고", "high — as in 고도"),
                        ("西", "서", "west — as in 서해, 서쪽"),
                        ("低", "저", "low — as in 저기압, 최저")],
        ),
        "한반도": dict(
            hanja="韓半島", meaning="the Korean peninsula",
            characters=[("韓", "한", "Korea — as in 한국"),
                        ("半", "반", "half — as in 북반구"),
                        ("島", "도", "an island — as in 제주도, 독도")],
            notes=["A peninsula is a “half-island”."],
        ),
        "등줄기": dict(
            meaning="the backbone, the line of the back",
            notes=["등 “the back” and 줄기 “a stem, a line”. 한반도의 등줄기 "
                   "“the spine of the peninsula”."],
        ),
        "태백산맥": dict(
            hanja="太白山脈", meaning="the Taebaek mountain range",
            characters=[("太白", "태백", "Taebaek — 太 great, 白 white"),
                        ("山", "산", "a mountain — as in 산지"),
                        ("脈", "맥", "a vein, a range — as in 맥박, 인맥")],
            notes=["It runs down the east coast."],
        ),
        "흘러가다": dict(
            meaning="to flow away, to flow on",
            notes=["흐르다 “to flow” with 가다; 흘러 내려오다 in the same "
                   "sentence is “to flow down”."],
            surfaces=["흘러간다"],
        ),
        "하류": dict(
            hanja="下流", meaning="the lower reaches of a river",
            characters=[("下", "하", "below — as in 지하, 이하"),
                        ("流", "류", "to flow — as in 유역, 교류")],
            notes=["The upper reaches are 상류."],
        ),
        "펼쳐지다": dict(
            meaning="to stretch out, to be spread out",
            notes=["The passive of 펼치다 “to spread, to open out”."],
            surfaces=["펼쳐져"],
        ),
        "주식": dict(
            hanja="主食", meaning="a staple food",
            characters=[("主", "주", "main — as in 주요, 주인"),
                        ("食", "식", "food, to eat — as in 음식, 식사")],
            notes=["Not 주식 (株式) “shares”."],
        ),
        "생산하다": dict(
            hanja="生産하다", meaning="to produce",
            characters=[("生", "생", "to be born, to make — as in 발생, 생활"),
                        ("産", "산", "to bring forth — as in 산업, 유산")],
            surfaces=["생산한다"],
        ),
        "삼면": dict(
            hanja="三面", meaning="three sides",
            characters=[("三", "삼", "three"),
                        ("面", "면", "a side, a face — as in 표면, 지표면")],
        ),
        "맞닿다": dict(
            meaning="to touch, to meet",
            notes=["맞- “face to face” and 닿다 “to reach, to touch”. The "
                   "margin defines 해안 with it."],
            surfaces=["맞닿아"],
        ),
        "동해안": dict(
            hanja="東海岸", meaning="the east coast",
            characters=[("東", "동", "east — as in 동고서저"),
                        ("海岸", "해안", "a coast — 海 the sea, 岸 a shore")],
            notes=["Likewise 서해안 and 남해안."],
        ),
        "해안선": dict(
            hanja="海岸線", meaning="a coastline",
            characters=[("海岸", "해안", "a coast"),
                        ("線", "선", "a line — as in 노선, 직선")],
        ),
        "수심": dict(
            hanja="水深", meaning="the depth of water",
            characters=[("水", "수", "water — as in 홍수, 수도"),
                        ("深", "심", "deep — as in 심야, 심각")],
        ),
        "모래사장": dict(
            hanja="모래沙場", meaning="a sandy beach",
            characters=[("沙", "사", "sand — as in 황사, 사막"),
                        ("場", "장", "a place, a ground — as in 시장, 운동장")],
            notes=["모래 “sand” is the native word, so the sand is said "
                   "twice."],
        ),
        "발달하다": dict(
            hanja="發達하다", meaning="to develop, to be well developed",
            characters=[("發", "발", "to send out — as in 발생, 발전"),
                        ("達", "달", "to reach — as in 전달, 배달")],
            surfaces=["발달해"],
        ),
        "반면": dict(
            hanja="反面", meaning="on the other hand",
            characters=[("反", "반", "opposite — as in 반대, 위반"),
                        ("面", "면", "a side — as in 삼면, 표면")],
        ),
        "얕다": dict(
            meaning="to be shallow",
            notes=["The opposite of 깊다 “to be deep”."],
            surfaces=["얕고"],
        ),
        "밀물": dict(
            meaning="the rising tide, high water",
            notes=["밀다 “to push” and 물 “water”."],
        ),
        "썰물": dict(
            meaning="the ebb tide, low water",
            notes=["From 써다 “to ebb” and 물 “water”."],
        ),
        "갯벌": dict(
            meaning="a tidal flat, a mudflat",
            notes=["개 “a tidal inlet” and 벌 “a wide field”."],
        ),
        "연안": dict(
            hanja="沿岸", meaning="a coast, the shore of a sea or river",
            characters=[("沿", "연", "to follow along — as in 연해"),
                        ("岸", "안", "a shore — as in 해안")],
        ),
        "유역": dict(
            hanja="流域", meaning="a river basin",
            characters=[("流", "유", "to flow — as in 하류, 교류"),
                        ("域", "역", "a region — as in 지역, 영역")],
        ),
        "반도": dict(
            hanja="半島", meaning="a peninsula",
            characters=[("半", "반", "half — as in 북반구, 절반"),
                        ("島", "도", "an island — as in 제주도")],
        ),
        "육지": dict(
            hanja="陸地", meaning="land, the mainland",
            characters=[("陸", "육", "dry land — as in 대륙, 육군"),
                        ("地", "지", "the ground — as in 산지, 지형")],
        ),
        "이어지다": dict(
            meaning="to be joined, to carry on",
            notes=["The passive of 잇다 “to join”."],
            surfaces=["이어져"],
        ),
        "둘러싸이다": dict(
            meaning="to be surrounded",
            notes=["The passive of 둘러싸다 “to surround”."],
            surfaces=["둘러싸여"],
        ),
        "대륙": dict(
            hanja="大陸", meaning="a continent",
            characters=[("大", "대", "great — as in 대표, 최대"),
                        ("陸", "륙", "dry land — as in 육지")],
        ),
        "튀어나오다": dict(
            meaning="to stick out, to jut out",
            notes=["튀다 “to spring” with 나오다 “to come out”."],
            surfaces=["튀어나와"],
        ),
        "예로부터": dict(
            meaning="from of old, since ancient times",
            notes=["예 “long ago” with 로부터 “from”."],
        ),
        "전파하다": dict(
            hanja="傳播하다", meaning="to spread, to pass on",
            characters=[("傳", "전", "to hand on — as in 전통, 전달"),
                        ("播", "파", "to sow, to scatter")],
            surfaces=["전파해"],
        ),
        "통로": dict(
            hanja="通路", meaning="a passage, a way through",
            characters=[("通", "통", "to pass through — as in 교통, 통신"),
                        ("路", "로", "a road — as in 도로, 진로")],
        ),
        "침략하다": dict(
            hanja="侵略하다", meaning="to invade",
            characters=[("侵", "침", "to encroach — as in 침입, 침해"),
                        ("略", "략", "to seize, a plan — as in 전략")],
            surfaces=["침략하기도"],
        ),
        "경제성장": dict(
            hanja="經濟成長", meaning="economic growth",
            characters=[("經濟", "경제", "the economy — 經 to manage, 濟 to "
                                        "relieve"),
                        ("成長", "성장", "growth — 成 to become, 長 to grow")],
        ),
        "유리하다": dict(
            hanja="有利하다", meaning="to be favourable, advantageous",
            characters=[("有", "유", "to have — as in 유명, 소유"),
                        ("利", "리", "a gain — as in 이익, 권리")],
            notes=["Its opposite is 불리하다."],
            surfaces=["유리한"],
        ),
        "조건": dict(
            hanja="條件", meaning="a condition",
            characters=[("條", "조", "a clause — as in 조항, 조약"),
                        ("件", "건", "a matter, an item — as in 사건, 물건")],
        ),
        "작용하다": dict(
            hanja="作用하다", meaning="to act, to work (as)",
            characters=[("作", "작", "to make — as in 작업, 제작"),
                        ("用", "용", "to use — as in 사용, 이용")],
            notes=["유리한 조건으로 작용하다 “to work as a favourable "
                   "condition”."],
            surfaces=["작용했기"],
        ),
        "제비": dict(meaning="a swallow"),
        "곤충": dict(
            hanja="昆蟲", meaning="an insect",
            characters=[("昆", "곤", "many, a swarm"),
                        ("蟲", "충", "an insect, a worm — as in 해충, 기생충")],
        ),
        "알아채다": dict(
            meaning="to notice, to sense",
            notes=["알다 “to know” with 채다 “to catch on”."],
            surfaces=["알아챈다"],
        ),
        "습기": dict(
            hanja="濕氣", meaning="moisture, damp",
            characters=[("濕", "습", "damp — as in 습도"),
                        ("氣", "기", "air — as in 기후, 공기")],
        ),
        "젖다": dict(
            meaning="to get wet",
            surfaces=["젖게"],
        ),
        "흐려지다": dict(
            meaning="to cloud over, to grow dull",
            notes=["흐리다 “to be cloudy” with -어지다 “to become”."],
            surfaces=["흐려지면"],
        ),
        "풀숲": dict(
            meaning="undergrowth, a thicket of grass",
            notes=["풀 “grass” and 숲 “a wood”."],
        ),
        "내려앉다": dict(
            meaning="to come down and settle, to alight",
            notes=["내리다 “to come down” with 앉다 “to sit”."],
            surfaces=["내려앉아"],
        ),
        "먹잇감": dict(
            meaning="prey",
            notes=["먹이 “feed, food for an animal” and 감 “material for”."],
        ),
        "달무리": dict(
            meaning="a halo round the moon",
            notes=["달 “the moon” and 무리 “a halo”. Round the sun it is "
                   "햇무리."],
        ),
        "알갱이": dict(
            meaning="a grain, a granule",
            notes=["얼음 알갱이 “a grain of ice”."],
        ),
        "띠": dict(
            meaning="a band, a belt",
            notes=["빛의 띠 “a band of light”."],
        ),
        "저기압": dict(
            hanja="低氣壓", meaning="low (atmospheric) pressure",
            characters=[("低", "저", "low — as in 동고서저, 최저"),
                        ("氣", "기", "air — as in 기후, 습기"),
                        ("壓", "압", "pressure — as in 혈압, 압력")],
            notes=["High pressure is 고기압."],
        ),
        "뜻하다": dict(
            meaning="to mean, to signify",
            surfaces=["뜻하므로"],
        ),
        "머지않아": dict(
            meaning="before long, soon",
            notes=["멀지 않아 “not far off”, written as one word."],
        ),
        "속담": dict(
            hanja="俗談", meaning="a proverb, a saying",
            characters=[("俗", "속", "popular, of the common people — as in "
                                    "풍속, 민속"),
                        ("談", "담", "talk — as in 상담, 농담")],
        ),
    },

    extraNotes=[
        "The pictures on pp. 234-237 are cut from the photographs of the "
        "pages. The four photographs of the seasons on p. 234 have no "
        "caption in the book; the one given here is taken from the sentence "
        "above them.",
        "The ring chart on p. 235 has no caption either: the two figures "
        "printed large beside it stand as its caption here, and the table "
        "under it gives the days printed on its two rings.",
        "Each map is followed by the labels printed on it. The lettering on "
        "the map of mountains on p. 236 is very small in the photograph: "
        "남포태산, 북수백산 and their heights are a best reading, and the "
        "height printed for 낭림산 could not be read and is left out.",
        "The review gaps on p. 237 are blank in the book; the answers are filled in from the answer key on p. 266.",
    ],
)
