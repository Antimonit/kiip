# -*- coding: utf-8 -*-
"""제6편 법 — the spread that closes the part, pp. 194-197.

Not a chapter: every 편 ends with four pages of its own — 대단원 정리 and a
가로세로 퀴즈, then 단원 종합 평가, then an illustrated feature. Transcribed
from the photos.

The answers to the quizzes and to the 종합 평가 agree with the book's
answer key, 정답보기 on pp. 267-271.
"""

from . import (SECTION, HEADING, PARAGRAPH, BULLET, FIGURE, TABLE,
               CROSSWORD)

PART = dict(
    number=6, slug="part-6", part=True,
    unit="법", title="대단원 마무리", titleEn="Part 6 review: summary, quiz and practice test",

    append=[
        SECTION("summary", "대단원 정리"),
        TABLE([["법치국가 대한민국", "치안과 준법이 잘 갖춰진 나라, 법을 잘 지키는 나라, "
                                    "외국인의 권리와 의무"],
               ["한국에 정착하기", "비자, 단기체류, 장기체류, 재한외국인처우기본법, "
                                  "외국인을 위한 제도"],
               ["한국인 되기", "대한민국의 국적, 속인주의, 일반귀화, 간이귀화, 특별귀화"],
               ["가족봐 법", "부부의 권리와 의무, 가정폭력과 이혼"],
               ["재산과 법", "계약, 차용증과 영수증, 부동산과 등기부등본"],
               ["생활 법률", "경범죄, 안전수칙, 쓰레기 무단투기, 무단횡단, 음주운전, 학교폭력"],
               ["범죄와 법", "형법, 죄형법정주의, 경찰과 검찰의 역할"],
               ["권리 보호와 법", "재판과 분쟁해결, 공정한 재판, 대안적 분쟁해결제도, "
                                 "권리 보호 기관"]]),
        HEADING(4, "찾아볼 곳"),
        BULLET("법무부 — http://www.moj.go.kr/"),
        BULLET("한국법교육센터 — http://www.lawedu.or.kr/"),
        BULLET("법사랑 사이버랜드 — http://www.lawnorder.go.kr/"),
        BULLET("대한법률구조공단 — www.klac.or.kr"),
        BULLET("법무부(2019). 『한국인의 법과 생활: 일반인들이 알아야 할 생활법률 가이드북』. 법무부."),

        SECTION("quiz", "가로 세로 퀴즈"),
        CROSSWORD(10, 10,
                  ("㉮", "across", 2, 1), ("㉯", "across", 1, 4),
                  ("㉰", "across", 7, 4), ("㉱", "across", 2, 5),
                  ("㉲", "across", 9, 7), ("㉳", "across", 1, 8),
                  ("㉴", "across", 8, 9),
                  ("①", "down", 2, 1), ("②", "down", 5, 1),
                  ("③", "down", 7, 3), ("④", "down", 10, 1),
                  ("⑤", "down", 3, 7), ("⑥", "down", 5, 8),
                  ("⑦", "down", 10, 7)),
        HEADING(4, "가로 열쇠"),
        BULLET("㉮ 2007년 한국에서는 외국인들의 적응을 돕고 처우를 개선하고자 ○○○○○○○기본법을 "
               "만듦 ( 재한외국인처우 )"),
        BULLET("㉯ 귀화에는 일반귀화, ○○귀화, 특별귀화가 있다 ( 간이 )"),
        BULLET("㉰ 법에 따라 나라를 다스리고 운영하는 것 ( 법치주의 )"),
        BULLET("㉱ 법적 부부로 인정받으려면 ○○○○를 해야 한다 ( 혼인 신고 )"),
        BULLET("㉲ 부동산을 빌려쓰는 것, 임대의 반대말 ( 임차 )"),
        BULLET("㉳ 한국에서 모든 사람들의 인권을 보호하기 위해 만든 국가기관 ( 국가인권위원회 )"),
        BULLET("㉴ 돈이나 물품 등을 받았음을 증명하는 문서 ( 영수증 )"),
        HEADING(4, "세로 열쇠"),
        BULLET("① 법원에 소송을 제기하여 판결을 통해 이혼하는 것 ( 재판상 이혼 )"),
        BULLET("② 한 사람이 특정한 국가의 구성원으로 공식적으로 인정받는 자격 ( 국적 )"),
        BULLET("③ 법을 잘 지키려는 정신 ( 준법 정신 )"),
        BULLET("④ 국민과 재한외국인이 서로 존중하며 살 것을 기념하는 날, 매년 5월 20일 "
               "( 세계인의 날 )"),
        BULLET("⑤ 국적을 부여할 때 태어난 아이의 부모를 중시하는 것, 태어난 장소를 중시하는 것을 "
               "속지주의라고 함 ( 속인주의 )"),
        BULLET("⑥ 이혼에 책임이 있는 배우자는 상대방에게 ○○○를 지급해야 한다 ( 위자료 )"),
        BULLET("⑦ 남의 돈이나 물건을 빌린 것을 증명하는 문서 ( 차용증 )"),

        SECTION("exam", "단원 종합 평가"),
        HEADING(4, "01 두 사례의 밑줄 친 (가)에 공통적으로 들어갈 내용으로 가장 적절한 것은?"),
        PARAGRAPH("좋은 법이 있다고 해도 국민들이 지키지 않는다면 법이 기능할 수 없다. 따라서 법이 제 "
                  "역할을 할 수 있도록 하기 위해서는 국민들이 (가)"),
        PARAGRAPH("한국에서는 법을 통해 외국인의 권리와 의무를 규정하고 있다. 따라서 외국인들 역시 (가)"),
        BULLET("① 직접 법을 제정해야 한다."),
        BULLET("② 법을 지키는 것이 중요하다."),
        BULLET("③ 처벌의 강도를 높여야 한다."),
        BULLET("④ 국민권익위원회를 잘 이용해야 한다."),
        PARAGRAPH("정답 ( ② )"),

        HEADING(4, "02 〈보기〉에서 설명하는 귀화 방식으로 알맞은 것은?"),
        BULLET("대한민국과 아무런 혈연적, 지연적 관계가 없는 외국인이 한국 국적을 취득하는 절차"),
        BULLET("한국에서 5년 이상 생활한 주소가 있고, 민법상 만 19세 이상 성인이어야 가능함"),
        BULLET("품행이 단정하고, 생계 유지 능력이 있으며, 국민으로서의 기본 소양을 갖추어야 함"),
        BULLET("① 영주권"),
        BULLET("② 간이귀화"),
        BULLET("③ 특별귀화"),
        BULLET("④ 일반귀화"),
        PARAGRAPH("정답 ( ④ )"),

        HEADING(4, "03 한국에서의 가족 관계 관련 법적 내용에 대한 옳은 설명을 〈보기〉에서 모두 고른 것은?"),
        BULLET("ㄱ. 결혼식을 하면 법적 부부로 인정받을 수 있다."),
        BULLET("ㄴ. 부부는 각자 자신의 재산을 소유하고 관리할 수 있다."),
        BULLET("ㄷ. 가정 폭력은 가족들 간의 문제로 국가가 개입하지 않는다."),
        BULLET("ㄹ. 이혼을 할 경우 자녀를 키우는 쪽은 상대방에게 자녀 양육 비용을 요구할 수 있다."),
        BULLET("① ㄱ, ㄷ"),
        BULLET("② ㄱ, ㄹ"),
        BULLET("③ ㄴ, ㄷ"),
        BULLET("④ ㄴ, ㄹ"),
        PARAGRAPH("정답 ( ④ )"),

        HEADING(4, "04 ㉠에 들어갈 법으로 옳은 것은?"),
        BULLET("한국에서는 2007년 ㉠을 제정하여 외국인에 대한 차별 금지 및 외국인의 사회 적응을 돕고 "
               "있다."),
        BULLET("㉠에 따라 매년 5월 20일을 세계인의 날로 정하여 운영하고 있다."),
        BULLET("① 민법"),
        BULLET("② 형법"),
        BULLET("③ 헌법"),
        BULLET("④ 재한외국인처우기본법"),
        PARAGRAPH("정답 ( ④ )"),

        HEADING(4, "05 (가), (나) 사례에 대한 설명으로 옳은 것은?"),
        PARAGRAPH("(가) 최근 일어난 살인 사건에 대해 경찰은 범죄용의자를 체포하여 수사하고 있습니다. "
                  "조만간 재판을 받고 법에 따라 처벌될 것으로 예상됩니다."),
        PARAGRAPH("(나) ○○ 지역에서는 아파트 층간 소음 문제로 피해를 받은 측에서 소송을 걸었습니다. "
                  "법에 따라 어떤 판결이 내려질지 기대됩니다."),
        BULLET("① (가)에 제시된 재판은 민사재판이다."),
        BULLET("② (가)에서는 검찰이 직접 재판에 참여한다."),
        BULLET("③ (나)는 가정법원에서 재판을 진행한다."),
        BULLET("④ (나)의 재판에서는 범죄 여부와 형벌의 종류를 결정한다."),
        PARAGRAPH("정답 ( ② )"),

        SECTION("feature", "법 관련 기관 이야기"),
        HEADING(4, "출입국·외국인청"),
        FIGURE(None, image="immigration.jpg",
               alt="Officials unveiling the sign of 인천출입국·외국인청 above a glass entrance"),
        PARAGRAPH("법무부 소속으로 내외국인의 출입국 심사, 국적 취득, 비자 발급 등과 관련된 업무를 "
                  "담당한다.",
                  "Part of the Ministry of Justice, it handles the work to do "
                  "with immigration control for Koreans and foreigners alike, "
                  "the acquisition of nationality and the issue of visas."),
        HEADING(4, "대법원"),
        FIGURE(None, image="supreme-court.jpg",
               alt="The tall white Supreme Court building"),
        PARAGRAPH("대법원은 한국 최고의 법원으로 심급제도에서 마지막 재판을 담당한다.",
                  "The Supreme Court is Korea’s highest court and hears the "
                  "final trial in the system of instances."),
        HEADING(4, "행정복지센터"),
        FIGURE(None, image="community-centre.jpg",
               alt="A low modern community centre with a square in front"),
        PARAGRAPH("행정복지센터는 과거 동사무소, 동주민센터로 불리던 것이 2016년부터 이름이 바뀌었다. "
                  "주민 자치와 주민 복리를 위한 행정을 담당하고 있다.",
                  "The community service centre is what used to be called the "
                  "동사무소 or 동주민센터; the name changed in 2016. It handles "
                  "the administration of local self-government and residents’ "
                  "welfare."),
        HEADING(4, "대한법률구조공단"),
        FIGURE(None, image="legal-aid.jpg",
               alt="The white office block of 대한법률구조공단"),
        PARAGRAPH("대한법률구조공단은 경제적으로 어렵거나 법을 모르기 때문에 법의 보호를 충분히 받지 "
                  "못하는 사람들을 위해 법률에 관한 각종 지원을 담당한다.",
                  "The Korea Legal Aid Corporation handles every kind of "
                  "legal support for those who do not have the full "
                  "protection of the law because they are in financial "
                  "difficulty or do not know the law."),
        HEADING(4, "경찰서"),
        FIGURE(None, image="police.jpg",
               alt="A police station building with cars parked in front"),
        PARAGRAPH("경찰서는 각 지역에서 경찰 행정을 맡아 하는 관청이다. 경찰서 밑에는 지구대 및 파출소가 "
                  "있어서 공공질서를 지키는 역할을 수행한다.",
                  "A police station is the office that carries out police "
                  "administration in each area. Under it are the district "
                  "units and the local posts, which do the work of keeping "
                  "public order."),
        HEADING(4, "검찰청"),
        FIGURE(None, image="prosecution.jpg",
               alt="The large office block of the prosecution service"),
        PARAGRAPH("검찰청은 범죄수사, 공소 제기 등 검사의 사무를 총괄하는 행정기관이다. 대검찰청과 "
                  "고등검찰청, 지방검찰청이 있다.",
                  "The prosecution service is the administrative body that "
                  "oversees prosecutors’ work — investigating crime, bringing "
                  "charges and so on. There is the Supreme Prosecutors’ "
                  "Office, the high prosecutors’ offices and the district "
                  "prosecutors’ offices."),
        HEADING(4, "국가인권위원회"),
        FIGURE(None, image="human-rights.jpg",
               alt="A glass building with the sign 국가인권위원회"),
        PARAGRAPH("국가인권위원회는 모든 사람의 인권 보호와 향상을 위한 업무를 수행한다. 입법, 행정, "
                  "사법 3부 어디에도 속하지 않는 독립적 지위를 가지고 있다.",
                  "The National Human Rights Commission carries out the work "
                  "of protecting and advancing everyone’s human rights. It "
                  "holds an independent standing, belonging to none of the "
                  "three branches — legislature, executive, judiciary."),
        HEADING(4, "국민권익위원회"),
        FIGURE(None, image="anti-corruption.jpg",
               alt="The entrance of a building with the sign 국민권익위원회"),
        PARAGRAPH("국민권익위원회는 국민들의 고충 처리와 관련된 업무를 담당하면서 불합리한 행정제도를 "
                  "개선하고 부정부패를 규제하는 업무를 담당한다.",
                  "The Anti-Corruption and Civil Rights Commission handles "
                  "the work to do with dealing with people’s grievances, "
                  "putting unreasonable administrative arrangements right and "
                  "curbing corruption."),
    ],

    extraNotes=[
        "대단원 정리 prints 가족봐 법 for chapter 33, where the chapter itself is "
        "가족과 법. It is set as printed.",
    ],
)
