// 캐릭터 외형 설명(자연스러운 서술). 줄 하나 = [한국어, 영어]. 한 인물에 한두 문장.
const B = {
'10004': [
 [['만복은 회색 저고리에 남색 바지를 입었고, 눈썹이 굽어 있어요.','Manbok wears a gray jeogori and indigo trousers, and his eyebrows are crooked.']],
 [['순덕은 풀색 저고리에 붉은 치마를 입고 있어요.','Sundeok wears a grass-green jeogori and a red skirt.']],
 [['갈색 앞치마를 두르고 머리에는 수건을 썼어요.','She wears a brown apron and a cloth tied around her head.']],
 [['머리에 작은 뿔이 나 있고, 누런 베옷을 입고 있어요.','They have small horns on their heads and wear yellowish hemp clothes.']],
 [['낡은 검은 천으로 만들었는데, 붉은 조각이 한 군데 붙어 있어요.','It is made of worn black cloth, with a single red patch sewn onto it.']]],
'10005': [
 [['덕수는 흰 수염을 길렀고 청회색 두루마기를 입었어요.','Deoksu has a white beard and wears a blue-gray overcoat.'],['왼쪽 볼에는 혹이 달려 있어요.','A lump hangs from his left cheek.']],
 [['칠복은 짧은 수염을 기르고 자주색 두루마기를 입었어요.','Chilbok has a short beard and wears a purple overcoat.'],['혹은 오른쪽 볼에 있어요.','His lump is on the right cheek.']],
 [['구릿빛 뿔이 나 있고, 황토색 조끼를 입고 있어요.','It has copper-colored horns and wears an ocher vest.']],
 [['어린아이 셋이 겨자색, 옥색, 갈색 저고리를 하나씩 입었고, 머리 모양도 저마다 달라요.','The three young children wear mustard, jade, and brown jeogori, and each has a different hairstyle.']],
 [['갈색 저고리를 입고 검은 머리끈으로 머리를 묶은 젊은 남자예요.','He is a young man in a brown jeogori, with his hair tied back by a black band.']],
 [['몸집이 작고 둥근 뿔이 나 있으며, 잿빛 조끼를 입고 있어요.','It is small, with round horns, and wears an ash-gray vest.']]],
'10006': [
 [['미색 포대기에 폭 싸여 있어요.','The baby is snugly wrapped in a cream-colored baby wrap.']],
 [['연분홍 저고리에 남색 치마를 입고 있어요.','She wears a light pink jeogori and an indigo skirt.']],
 [['주황색 털에 굵고 검은 줄무늬가 있어요.','It has orange fur with thick black stripes.']],
 [['머리에 먹색 두건을 쓰고 낡은 갈색 겉옷을 걸치고 있어요.','He wears an ink-black headcloth and a worn brown coat.']]],
'10007': [
 [['삼베 저고리를 입고 허리에는 푸른 띠를 맸어요.','He wears a hemp jeogori with a blue sash tied around his waist.']],
 [['연보라 치마를 입고 은빛 날개옷을 걸치고 있어요.','She wears a pale purple skirt and a silvery feathered robe.']],
 [['밤색 털에 흰 반점이 박혀 있어요.','It has chestnut-brown fur dotted with white spots.']],
 [['분홍 저고리와 옥색 저고리를 하나씩 입은 어린 남매예요.','They are two small children, one in a pink jeogori and the other in a jade-green one.']],
 [['적갈색 조끼를 입고 활을 든 중년 남자예요.','He is a middle-aged man in a reddish-brown vest, holding a bow.']],
 [['연두색 치마에 은빛 날개옷을 입은 젊은 여인이에요.','She is a young woman in a light green skirt and a silvery feathered robe.']],
 [['흰 도포를 입고 푸른 띠를 두른 어른이에요.','He is an adult in a white robe with a blue sash.']]],
'10008': [
 [['콩쥐는 옥색 저고리를 입고 검은 댕기를 길게 늘어뜨렸어요.','Kongjwi wears a jade-green jeogori, with a black braid ribbon hanging down.']],
 [['팥쥐는 홍색 저고리를 입고 노란 댕기를 달았어요.','Patjwi wears a crimson jeogori and a yellow braid ribbon.']],
 [['짙은 자주색 치마를 입고 머리는 단정하게 쪽을 졌어요.','She wears a deep purple skirt, with her hair neatly pinned in a bun.']],
 [['남색 관복을 입고 있어요.','He wears an indigo official robe.']],
 [['이마가 넓고 뿔은 뭉툭한, 커다란 검은 소 한 마리예요.','It is one big black ox with a broad forehead and blunt horns.']],
 [['손바닥보다 큰 초록 두꺼비로, 몸이 둥글고 등에 짙은 얼룩이 있어요.','It is a green toad bigger than a palm, with a round body and dark blotches on its back.']],
 [['작은 갈색 참새 다섯 마리인데, 배는 밝은 빛이고 부리는 짧아요.','They are five small brown sparrows with pale bellies and short beaks.']],
 [['연보라 치마에 은빛 겉옷을 입은 젊은 여인이에요.','She is a young woman in a pale purple skirt and a silvery coat.']],
 [['회색 저고리를 입은 중년 어른이에요.','He is a middle-aged adult in a gray jeogori.']],
 [['연노랑 저고리를 입은, 초등학생쯤 되어 보이는 아이예요.','He is a child who looks about elementary-school age, in a pale yellow jeogori.']]],
'10009': [
 [['흥부는 빛바랜 연회색 삼베옷을 입고 있어요.','Heungbu wears faded light gray hemp clothes.']],
 [['놀부는 녹갈색 비단 두루마기를 걸치고 있어요.','Nolbu wears an overcoat of greenish-brown silk.']],
 [['연청색 저고리를 입고 있어요.','She wears a light blue jeogori.']],
 [['색이 바랜 적갈색 옷을 입고 있어요.','They wear faded reddish-brown clothes.']],
 [['등은 검고 배는 하얘요.','Its back is black and its belly is white.']],
 [['진자주 치마에 갈색 저고리를 입은 어른이에요.','She is an adult in a deep purple skirt and a brown jeogori.']],
 [['베이지 저고리를 입고 푸른 띠를 두른 중년이에요.','He is a middle-aged man in a beige jeogori with a blue sash.']],
 [['덩치가 크고, 잿빛 피부에 짧은 뿔이 나 있어요.','It is huge, with ash-gray skin and short horns.']]],
'10010': [
 [['배는 하얗고 귀가 크며, 옥색 허리끈을 매고 있어요.','Its belly is white and its ears are big, and it wears a jade-green waist cord.']],
 [['갈색 등딱지를 지고 청록색 관모를 쓰고 있어요.','He carries a brown shell and wears a teal official hat.']],
 [['금빛 뿔이 나 있고 자주색 곤룡포를 입고 있어요.','He has golden horns and wears a purple royal robe.']],
 [['비늘 색이 청색, 금빛, 은회색인 신하 셋이 작은 관모를 쓰고 있어요.','Three officials with blue, golden, and silver-gray scales each wear a small official hat.']],
 [['남청색 비늘에 쇠빛 어깨 보호대를 찬 큰 물고기예요.','It is a big fish with dark blue scales and iron-colored shoulder guards.']],
 [['흰 수염을 기르고 연회색 관모를 쓴 노인이에요.','He is an old man with a white beard and a light gray official hat.']]],
'10011': [
 [['연분홍 저고리에 짙은 청색 치마를 입고 있어요.','She wears a light pink jeogori and a deep blue skirt.']],
 [['회색 바지를 입고 짚 지팡이를 짚고 있어요.','He wears gray trousers and leans on a straw cane.']],
 [['회갈색 승복을 입고 있어요.','He wears a grayish-brown monk\'s robe.']],
 [['남색, 갈색, 회색 두건을 하나씩 쓰고 거친 삼베옷을 입은 어른 셋이에요.','They are three adults in indigo, brown, and gray headcloths and coarse hemp clothes.']],
 [['붉은 곤룡포를 입고 있어요.','He wears a red royal robe.']],
 [['옥색 저고리를 입고 머리는 쪽을 쪘어요.','She wears a jade-green jeogori, with her hair in a bun.']],
 [['남색 두건을 쓰고 대나무 노를 쥔 중년 남자예요.','He is a middle-aged man in an indigo headcloth, holding a bamboo oar.']],
 [['갈색 조끼를 입고 자루 끈을 쥔 중년 남자예요.','He is a middle-aged man in a brown vest, holding a sack cord.']],
 [['하늘색 옷을 입고 머리에 진주 장식을 꽂은 젊은 여인이에요.','She is a young woman in sky-blue clothes with a pearl ornament in her hair.']]],
'10012': [
 [['짙은 남색 저고리를 입고 수수한 두건을 썼어요.','He wears a deep indigo jeogori and a plain headcloth.']],
 [['갈색 저고리를 입고 푸른 띠를 둘렀어요.','He wears a brown jeogori with a blue sash.']],
 [['크기도, 묶은 모양도 똑같은 볏단이에요.','They are rice bundles of the same size, tied the same way.']],
 [['옅은 회색 저고리에 갈색 치마를 입은 어른이에요.','She is an adult in a pale gray jeogori and a brown skirt.']]],
'10013': [
 [['남색 저고리를 입고 황토색 허리띠를 맸어요.','He wears an indigo jeogori with an ocher sash.']],
 [['연보라 저고리를 입고 머리를 길게 땋았어요.','She wears a pale purple jeogori, with her hair in a long braid.']],
 [['금관을 쓰고 흰 도포를 입고 있어요.','He wears a golden crown and a white robe.']],
 [['까마귀는 깃이 까맣고, 까치는 배가 하얗고 꼬리가 길고 검어요.','The crows have black feathers, and the magpies have white bellies and long black tails.'],['두 무리가 각각 서너 마리씩 있어요.','Each flock has three or four birds.']]],
'10014': [
 [['푸른 도포를 입고 검은 갓을 쓴 스무 살 청년이에요.','He is a twenty-year-old man in a blue robe and a black hat.']],
 [['검고 흰 깃에 꼬리가 길어요.','It has black and white feathers and a long tail.'],['새끼 세 마리는 회색 솜털로 덮여 있어요.','Its three chicks are covered in gray down.']],
 [['짙은 갈색 비늘에 금빛 눈을 가졌어요.','It has dark brown scales and golden eyes.'],['여인으로 변하면 검붉은 저고리를 입지만, 눈은 그대로 금빛이에요.','When it turns into a woman, she wears a dark red jeogori, but her eyes stay golden.']]],
'10015': [
 [['몸의 한쪽에만 팔과 다리가 하나씩 있는 스무 살 청년이에요.','He is a twenty-year-old man with just one arm and one leg, on one side of his body.'],['짙은 녹색 저고리를 입고 붉은 허리끈을 맸어요.','He wears a dark green jeogori with a red waist cord.']],
 [['머리를 쪽 지고 회갈색 치마를 입은 중년 여인이에요.','She is a middle-aged woman with her hair in a bun, in a grayish-brown skirt.']],
 [['큰형은 남색 조끼를, 둘째는 황토색 조끼를 입고 있어요.','The eldest brother wears an indigo vest, and the second wears an ocher one.']],
 [['회색 수염을 기르고 자주색 도포를 입고 있어요.','He has a gray beard and wears a purple robe.']],
 [['연노랑 저고리에 푸른 치마를 입은 젊은 여인이에요.','She is a young woman in a pale yellow jeogori and a blue skirt.']]],
'10016': [
 [['연갈색 저고리를 입고 초록색 행전을 찼어요.','He wears a light brown jeogori and green leg wraps.']],
 [['주황 조끼를 입고 가는 콧수염을 길렀어요.','He wears an orange vest and has a thin mustache.']],
 [['덩치가 크고 청록색 피부에 짧은 뿔이 났으며, 검정 조끼를 입고 있어요.','It is huge, with teal skin and short horns, and wears a black vest.']],
 [['회청색 피부에 얼룩무늬 조끼를 입고 있어요.','They have blue-gray skin and wear mottled vests.']],
 [['몸집이 작고 회청색 피부에 뿔이 비뚤어져 있으며, 얼룩무늬 조끼를 입었어요.','It is small, with blue-gray skin and crooked horns, and wears a mottled vest.']]],
'10017': [
 [['비단 남색 두루마기를 입고, 굵은 회색 눈썹을 가진 노인이에요.','He is an old man in a silk indigo overcoat, with thick gray eyebrows.']],
 [['흰 저고리에 연갈색 치마를 입은 젊은 여인이에요.','She is a young woman in a white jeogori and a light brown skirt.']],
 [['회색 장삼을 입고 나무 지팡이를 짚은 노인이에요.','He is an old man in a gray monk\'s robe, leaning on a wooden staff.']],
 [['베이지 두루마기를 입은 노인이에요.','He is an old man in a beige overcoat.']],
 [['노란 저고리를 입은 어린아이예요.','He is a small child in a yellow jeogori.']],
 [['회갈색 저고리를 입고 보퉁이를 멘 어른이에요.','He is an adult in a grayish-brown jeogori, carrying a bundle.']],
 [['연청색 두건을 쓰고 녹갈색 조끼를 입은 어른이에요.','He is an adult in a light blue headcloth and a greenish-brown vest.']]],
'10018': [
 [['검은 머리를 상투처럼 틀어 올리고 황토색 저고리를 입은 소년이에요.','He is a boy with his black hair pinned up like a topknot, in an ocher jeogori.'],['겨드랑이에는 작은 흰 날개가 달려 있어요.','Small white wings grow under his arms.']],
 [['검은 댕기를 드리우고 회색 저고리를 입고 있어요.','She wears a gray jeogori, with a black braid ribbon hanging down.']],
 [['짧은 수염을 기르고 적갈색 조끼를 입고 있어요.','He has a short beard and wears a reddish-brown vest.']],
 [['회청색 군복을 입고 긴 깃발을 들고 있어요.','They wear blue-gray uniforms and carry long banners.']],
 [['밤색 털에 이마가 하얘요.','It has chestnut fur and a white forehead.']],
 [['회청색 관복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in a blue-gray official robe and a black official hat.']],
 [['회갈색 저고리를 입은 어른이에요.','He is an adult in a grayish-brown jeogori.']],
 [['청록색 조끼를 입은 어른이에요.','He is an adult in a teal vest.']],
 [['흰 수염을 기르고 베이지 도포를 입은 노인이에요.','He is an old man with a white beard, in a beige robe.']],
 [['황토색 조끼를 입은 어린아이예요.','She is a small child in an ocher vest.']],
 [['붉은 갈색 앞치마를 두른 어른이에요.','He is an adult wearing a reddish-brown apron.']]],
'10019': [
 [['바리는 초록 저고리에 흰 치마를 입고 머리를 땋은 스무 살 공주예요.','Bari is a twenty-year-old princess in a green jeogori and a white skirt, with her hair in a braid.']],
 [['소박한 회색 한복과 베이지 한복을 입은 노부부예요.','They are an elderly couple in plain gray and beige hanbok.']],
 [['짙은 홍색 곤룡포를 입은 중년 남자예요.','He is a middle-aged man in a deep red royal robe.']],
 [['보랏빛 당의를 입은 중년 여인이에요.','She is a middle-aged woman in a purple ceremonial robe.']],
 [['덩치가 크고, 남색 두루마기를 입었으며 회색 수염을 길렀어요.','He is large, wears an indigo overcoat, and has a gray beard.']],
 [['회갈색 저고리에 삿갓을 쓰고 긴 노를 쥔 중년 남자예요.','He is a middle-aged man in a grayish-brown jeogori and a bamboo hat, holding a long oar.']],
 [['남색 관복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in an indigo official robe and a black official hat.']]],
'10020': [
 [['곤색 저고리를 입고 짚신을 신은 젊은 남자예요.','He is a young man in a navy jeogori and straw sandals.']],
 [['주홍 저고리에 옥색 치마를 입고 머리는 쪽을 졌어요.','She wears a vermilion jeogori and a jade-green skirt, with her hair in a bun.']],
 [['갈색 관복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in a brown official robe and a black official hat.']],
 [['회색 저고리를 입고 짚신을 신은 어른이에요.','He is an adult in a gray jeogori and straw sandals.']],
 [['노랑 저고리를 입고 갈색 띠를 둘렀어요.','She wears a yellow jeogori with a brown sash.']],
 [['연분홍 저고리에 쪽빛 바지를 입었어요.','He wears a light pink jeogori and indigo-blue trousers.']],
 [['베이지 겉옷을 입은 장년이에요.','He is a middle-aged man in a beige coat.']],
 [['자주색 관복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in a purple official robe and a black official hat.']]],
'10021': [
 [['온달은 갈색 삼베옷을 입고 검은 머리끈을 맨 젊은 남자예요.','Ondal is a young man in brown hemp clothes, with a black hair band.'],['군사가 된 뒤에는 청회색 갑옷을 입어요.','After he becomes a soldier, he wears blue-gray armor.']],
 [['자주 저고리에 연노랑 치마를 입은 젊은 공주예요.','She is a young princess in a plum-purple jeogori and a pale yellow skirt.']],
 [['흰 머리에 회색 겉옷을 입은 노인이에요.','She is an old woman with white hair, in a gray coat.']],
 [['붉은 왕복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in a red royal robe and a black hat.']],
 [['청회색 갑옷을 입고 어두운 두건을 쓴 청년이에요.','He is a young man in blue-gray armor and a dark headcloth.']],
 [['진녹색 관복을 입고 검은 관을 쓴 중년 남자예요.','He is a middle-aged man in a dark green official robe and a black official hat.']]],
'10022': [
 [['서동은 갈색 저고리를 입고 녹색 허리띠를 맸어요.','Seodong wears a brown jeogori with a green sash.'],['손에는 마가 든 소쿠리를 들고 있어요.','In his hand he carries a basket of yams.']],
 [['보라 저고리에 미색 치마를 입은 스무 살 공주예요.','She is a twenty-year-old princess in a purple jeogori and a cream-colored skirt.']],
 [['짙은 붉은 왕복을 입은 중년 남자예요.','He is a middle-aged man in a deep red royal robe.']],
 [['회색 저고리나 노랑 저고리를 입은 마을 아이들이에요.','They are village children in gray or yellow jeogori.']]],
'10023': [
 [['지은은 회청색 저고리에 갈색 치마를 입고, 검은 머리를 땋았어요.','Jieun wears a blue-gray jeogori and a brown skirt, with her black hair in a braid.']],
 [['흰 머리에 베이지 겉옷을 입은 노인이에요.','She is an old woman with white hair, in a beige coat.'],['앞을 보지 못해요.','She cannot see.']],
 [['진갈색 두루마기를 입은 중년 남자예요.','He is a middle-aged man in a dark brown overcoat.']],
 [['남색 도포를 입고 옥색 띠를 맨 젊은 화랑이에요.','He is a young hwarang in an indigo robe and a jade-green sash.']]]
};
// 10001~10003: 인물 줄 전체를 새로 쓴다(역할 + 외형 + 행동). 행 번호는 storySentences 기준 시작 행.
const A = {
'10001': { rows: [
 [['나무꾼 — 연못가에서 도끼를 잃어버린 사람.','Woodcutter — A man who loses his axe by the pond.'],['머리에 파란 머리띠를 두르고 베이지색 저고리를 입고 있어요.','He wears a blue headband and a beige jeogori jacket.']],
 [['산신령 — 연못에서 나타나는 신비한 어른.','Mountain Spirit — A mysterious elder who appears from the pond.'],['긴 흰 수염을 늘어뜨리고 옥색 도포를 입고 있어요.','He has a long white beard hanging down and wears a jade-green robe.']],
 [['김 서방 — 소문을 듣고 연못을 찾아가는 사람.','Mr. Kim — A man who hears the rumor and goes to the pond.'],['붉은 갈색 저고리에 회색 바지를 입고 있어요.','He wears a reddish-brown jeogori and gray trousers.']] ], span:[1,1,1] },
'10002': { appearanceRows:[
 [['두부는 짙은 회색 털에 초록 조끼를 걸치고 있어요.','Dubu has dark gray fur and wears a green vest.']],
 [['두모는 갈색 털에 자주색 꽃무늬 앞치마를 두르고 있어요.','Dumo has brown fur and wears a purple flower-patterned apron.']],
 [['두순은 갈색 털에 노란 꽃무늬 목도리를 두르고 있어요.','Dusun has brown fur and a yellow flower-patterned scarf around her neck.']],
 [['두석은 밝은 회색 털에 하늘색 조끼를 입고 있어요.','Duseok has light gray fur and wears a sky-blue vest.']] ] },
'10003': { rows:[
 [['어머니 — 오누이를 키우는 어른.','Mother — An adult raising a brother and sister.'],['베이지 저고리에 자주색 치마를 입고 머리는 쪽을 졌어요.','She wears a beige jeogori and a purple skirt, with her hair pinned in a bun.'],['떡 바구니를 들고 산길을 걸어요.','She walks along the mountain path carrying a basket of rice cakes.']],
 [['오빠 — 동생과 함께 도망치는 아이.','Older brother — A child who runs away with his younger sister.'],['짙은 청록색 저고리에 갈색 바지를 입고 머리띠를 둘렀어요.','He wears a dark teal jeogori and brown trousers, with a headband tied on.'],['동생의 손을 잡고 길을 찾아요.','He holds his sister\'s hand and looks for the way.']],
 [['누이 — 오빠와 함께 도망치는 아이.','Younger sister — A child who runs away with her older brother.'],['노란 저고리에 붉은 치마를 입고 머리를 길게 땋았어요.','She wears a yellow jeogori and a red skirt, with her hair in a long braid.'],['위기가 닥치면 오빠와 서로 도와요.','In times of danger, she and her brother help each other.']],
 [['호랑이 — 오누이를 쫓는 짐승.','Tiger — A beast that chases the brother and sister.'],['주황색 털에 검은 줄무늬가 있고 턱은 하얘요.','It has orange fur with black stripes and a white chin.'],['오누이를 뒤쫓아요.','It chases after the children.']] ], span:[1,1,1,1] }
};
module.exports={A,B};
