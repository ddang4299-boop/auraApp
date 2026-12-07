"""Kịch bản Socratic: Tháp Babel (Pieter Bruegel the Elder). Chạy: python content/paintings/tower-of-babel/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Tower of Babel (Bruegel)"
K = "Kunsthistorisches Museum Wien: Der Turmbau zu Babel (GG 1026)"
BRIEF = {
 "title_vi": "Tháp Babel", "artist_vi": "Pieter Bruegel the Elder", "painting_type": "landscape",
 "figure_terms": "nhà vua và thợ đá, đỉnh tháp xây dở, bến cảng và thành phố",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Nhà vua và thợ đá", "short": "Nhà vua",
   "keywords": ["nhà vua", "nimrod", "thợ đá", "quỳ rạp", "vương miện", "đoàn tùy tùng"]},
  {"id": "BRANCH_2B", "title": "Đỉnh tháp xây dở", "short": "Đỉnh tháp",
   "keywords": ["đỉnh tháp", "gạch đỏ", "giàn giáo", "đám mây", "tầng trên", "xây dở"]},
  {"id": "BRANCH_2C", "title": "Bến cảng", "short": "Bến cảng",
   "keywords": ["bến cảng", "thuyền buồm", "bè gỗ", "vật liệu", "mặt nước", "con tàu"]},
  {"id": "BRANCH_2D", "title": "Thành phố dưới chân tháp", "short": "Thành phố",
   "keywords": ["thành phố", "mái nhà", "đồng ruộng", "tường thành", "chân trời", "làng mạc"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự choáng ngợp, tham vọng và cảm giác chênh vênh"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem nhìn từ trên cao như một con chim, thấy cả công trường"},
                 "BRANCH_3C": {"title": "Tham vọng và giới hạn", "focus": "con người muốn chạm tới trời, và công trình tự sụp khi còn xây"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": K + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "bruegel", "vienna", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Pieter Bruegel the Elder vẽ bức tranh bằng sơn dầu trên gỗ sồi năm 1563; tên và năm được khắc trên một khối đá ngay trước mặt nhà vua: 'BRVEGEL. FE. M.CCCCC.LXIII'. Tranh cao 114,4 cm, rộng 155,5 cm, nay ở Bảo tàng Lịch sử Nghệ thuật (Kunsthistorisches Museum) tại Vienna. Bruegel còn một bức tháp Babel nhỏ hơn ở Rotterdam, và một bức vẽ trên ngà đã mất."},
  {"code": "C2", "topic": "Câu chuyện tháp Babel", "source": W,
   "keywords": ["sáng thế", "kinh thánh", "một thứ tiếng", "rối loạn tiếng nói", "kiêu ngạo", "câu chuyện"],
   "trigger_condition": "Hỏi câu chuyện tháp Babel là gì",
   "content": "Theo sách Sáng Thế trong Kinh Thánh, loài người khi ấy cùng nói một thứ tiếng đã rủ nhau: 'Nào, ta hãy xây một thành phố và một ngọn tháp có đỉnh chạm tới trời, để làm rạng danh mình, kẻo bị phân tán khắp mặt đất'. Chúa phạt sự kiêu ngạo ấy bằng cách làm rối loạn tiếng nói của họ thành nhiều thứ tiếng, để họ không còn hiểu nhau. Bruegel không vẽ cả câu chuyện mà tập trung vào việc xây tháp."},
  {"code": "C3", "topic": "Nhà vua Nimrod", "source": W,
   "keywords": ["nimrod", "nhà vua", "ra lệnh xây", "thợ đá quỳ", "tùy tùng"],
   "trigger_condition": "Hỏi ông vua ở góc trái là ai",
   "content": "Bản ở Vienna có một nhóm người ở tiền cảnh; nhân vật chính có lẽ là vua Nimrod, người mà một số truyền thống Kitô giáo tin đã ra lệnh xây tháp. Ông đến thăm công trường cùng đoàn tùy tùng, các thợ đá quỳ rạp trước ông. Bản nhỏ ở Rotterdam không có nhóm người này."},
  {"code": "C4", "topic": "Tháp như đấu trường Colosseum", "source": W,
   "keywords": ["colosseum", "rome", "vòm cuốn", "la mã", "hieronymus cock", "bản khắc"],
   "trigger_condition": "Hỏi vì sao tháp giống Colosseum",
   "content": "Kiến trúc ngọn tháp với vô số vòm cuốn và kỹ thuật xây dựng La Mã cố ý gợi tới đấu trường Colosseum, nơi người Kitô giáo thời ấy coi là biểu tượng của kiêu ngạo và bách hại. Bruegel đến Rome năm 1552–1553; về Antwerp, ông có thể đã xem lại các bản khắc phong cảnh Rome do Hieronymus Cock, người xuất bản tranh in của ông, phát hành. Tháp được xây kiểu La Mã: mặt ốp đá trên khung gạch lớn."},
  {"code": "C5", "topic": "Ngọn tháp đang tự sụp", "source": W,
   "keywords": ["xoắn ốc", "không nằm ngang", "sụp đổ", "nền nghiêng", "móng chưa xong"],
   "trigger_condition": "Hỏi tháp có sắp đổ không, có gì sai",
   "content": "Thoạt nhìn ngọn tháp như những vòng tròn chồng lên nhau, nhưng nhìn kỹ thì không tầng nào nằm ngang thật: tháp được xây như một đường xoắn ốc đi lên. Thợ xây các vòm vuông góc với nền nghiêng nên chúng không vững, vài vòm đã bắt đầu sụp. Móng và các tầng dưới còn chưa xong thì tầng trên đã được xây."},
  {"code": "C6", "topic": "Rome và Babylon, tiếng La-tinh và nhiều thứ tiếng", "source": W,
   "keywords": ["rome", "babylon", "phù du", "công giáo", "tin lành", "kinh thánh sáu thứ tiếng"],
   "trigger_condition": "Hỏi bức tranh còn ý nghĩa gì với thời Bruegel",
   "content": "Với người cùng thời Bruegel, Rome là 'Thành phố vĩnh cửu' mà các hoàng đế muốn tồn tại mãi, nên sự đổ nát của nó tượng trưng cho tính phù du của mọi nỗ lực trần thế. Ngọn tháp cũng gợi tới cuộc xung đột tôn giáo giữa Giáo hội Công giáo, khi ấy làm lễ bằng tiếng La-tinh, và đạo Tin Lành dùng nhiều thứ tiếng đang lan rộng ở Hà Lan. Năm 1566, cuốn Kinh Thánh sáu thứ tiếng nổi tiếng được in ở Antwerp."},
  {"code": "C7", "topic": "Hai bài học: kiêu ngạo và phí công", "source": W,
   "keywords": ["bài học", "kiêu ngạo bị phạt", "vô ích", "con thuyền của những kẻ ngốc", "sebastian brant"],
   "trigger_condition": "Hỏi bức tranh muốn nói điều gì",
   "content": "Câu chuyện tháp Babel được hiểu là ví dụ về kiêu ngạo bị trừng phạt, và đó hẳn là điều Bruegel muốn minh họa. Sự tất bật của kỹ sư, thợ đá, phu xây còn gợi bài học thứ hai: nhiều nỗ lực của con người là vô ích. Cuốn 'Con thuyền của những kẻ ngốc' của Sebastian Brant cũng dùng ngọn tháp của Nimrod để nói điều này."},
  {"code": "C8", "topic": "Bruegel hiểu nghề xây dựng", "source": W,
   "keywords": ["cần cẩu", "bánh xe", "kỹ thuật xây", "giàn giáo", "kênh đào", "bách khoa"],
   "trigger_condition": "Hỏi về cần cẩu, cách xây trong tranh",
   "content": "Bruegel hiểu biết đáng kể và chính xác về quy trình, kỹ thuật xây dựng; tranh đầy những chi tiết tỉ mỉ 'như bách khoa toàn thư': giàn giáo, thang, cần cẩu chạy bằng bánh xe người đi bên trong. Đơn đặt hàng cuối cùng của ông, dang dở khi ông mất, là một loạt tranh ghi lại việc đào con kênh nối Brussels với Antwerp."},
  {"code": "C9", "topic": "Ngọn núi trong lòng tháp và phong cảnh thế giới", "source": W,
   "keywords": ["ngọn núi", "tảng đá", "phong cảnh thế giới", "nhìn từ trên cao", "bến cảng"],
   "trigger_condition": "Hỏi về phong cảnh, tảng đá giữa tháp",
   "content": "Ngọn tháp ở Vienna được xây quanh một ngọn núi nhỏ rất dốc, đá núi còn lộ ra ở giữa gần mặt đất và ở bên phải cao hơn. Trừ việc thiếu núi non, bức tranh có đủ thành phần của kiểu 'phong cảnh thế giới' mà Bruegel hay dùng: nhìn từ trên cao, bao quát thành phố, sông biển, bến cảng tới tận chân trời."},
  {"code": "C10", "topic": "Ai đặt vẽ", "source": W + "; " + K,
   "keywords": ["ai đặt vẽ", "jonghelinck", "antwerp", "16 bức", "rudolf ii", "sưu tầm"],
   "trigger_condition": "Hỏi ai đặt vẽ, bức tranh đến Vienna thế nào",
   "content": "Bức tranh được vẽ cho Nicolaes Jonghelinck, chủ ngân hàng ở Antwerp, một trong những người bảo trợ quan trọng nhất của Bruegel, sở hữu không dưới 16 bức tranh của ông. Về sau tranh thuộc bộ sưu tập của hoàng đế Rudolf II, rồi của đại công tước Leopold Wilhelm, và nay ở Vienna."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Câu chuyện tháp Babel là gì?",
                     "Ông vua ở góc trái là ai?", "Tháp có sắp đổ không?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: ngọn tháp khổng lồ chọc tới mây, giàn giáo và người thợ bé như kiến, bến cảng bên phải, thành phố bên trái, một ông vua ở góc dưới. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Choáng ngợp", "Bạn thấy choáng ngợp trước ngọn tháp.", q("Q1.1_A")),
   ("Tất bật", "Bạn thấy một công trường tất bật.", q("Q1.1_B")),
   ("Tham vọng", "Bạn thấy một tham vọng rất lớn.", q("Q1.1_C")),
   ("Chênh vênh", "Bạn thấy ngọn tháp chênh vênh, không vững.", q("Q1.1_D")),
   ("Tò mò", "Bạn tò mò muốn nhìn từng chi tiết nhỏ.", q("Q1.1_E")),
   ("Nhỏ bé", "Bạn thấy con người thật nhỏ bé.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác choáng ngợp ấy đến từ đâu, theo bạn?", [
   ("Đỉnh tháp chạm mây", "Bạn thấy nó ở đỉnh tháp chạm tới mây.", b("BRANCH_2B")),
   ("Tháp to hơn thành phố", "Bạn thấy nó vì tháp to hơn cả thành phố.", b("BRANCH_2D")),
   ("Thuyền nhỏ xíu", "Bạn thấy nó vì những con thuyền lớn trông nhỏ xíu cạnh tháp.", b("BRANCH_2C")),
   ("Tháp chiếm cả tranh", "Bạn thấy nó vì tháp chiếm gần hết khung tranh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự choáng ngợp ấy được dựng lên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tất bật ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Giàn giáo trên đỉnh", "Bạn thấy nó ở giàn giáo quanh đỉnh tháp.", b("BRANCH_2B")),
   ("Bè gỗ chở đồ", "Bạn thấy nó ở bè gỗ chở vật liệu vào bờ.", b("BRANCH_2C")),
   ("Thợ đá đẽo đá", "Bạn thấy nó ở những thợ đá đẽo đá ở góc trái.", b("BRANCH_2A")),
   ("Cần cẩu quay", "Bạn thấy nó ở những cần cẩu đang kéo đá.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần công trường ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Tham vọng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ông vua", "Bạn thấy nó ở ông vua đến thăm công trường.", b("BRANCH_2A")),
   ("Tầng tháp cao nhất", "Bạn thấy nó ở tầng tháp cao nhất.", b("BRANCH_2B")),
   ("Thành phố khổng lồ", "Bạn thấy nó ở thành phố khổng lồ dưới chân tháp.", b("BRANCH_2D")),
   ("Tầng tầng vòm cuốn", "Bạn thấy nó ở tầng tầng lớp lớp vòm cuốn.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem tham vọng ấy nằm ở đâu nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự chênh vênh ấy hiện ra ở đâu, theo bạn?", [
   ("Các tầng nghiêng", "Bạn thấy các tầng tháp như nghiêng.", b("BRANCH_2E"), CL),
   ("Đỉnh tháp trơ khung", "Bạn thấy đỉnh tháp còn trơ khung.", b("BRANCH_2B")),
   ("Tảng đá lộ ra", "Bạn thấy tảng đá núi lộ ra giữa tháp.", b("BRANCH_2E"), CL),
   ("Thuyền sát chân tháp", "Bạn thấy thuyền neo sát chân tháp.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem ngọn tháp có vững không nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Bạn muốn nhìn chi tiết nào trước?", [
   ("Người thợ nhỏ xíu", "Bạn muốn tìm những người thợ nhỏ xíu trên giàn giáo.", b("BRANCH_2B")),
   ("Mái nhà thành phố", "Bạn muốn nhìn những mái nhà trong thành phố.", b("BRANCH_2D")),
   ("Những con tàu", "Bạn muốn nhìn những con tàu.", b("BRANCH_2C")),
   ("Nhà vua và thợ", "Bạn muốn nhìn nhà vua và những người thợ.", b("BRANCH_2A")),
 ], fb="Bức tranh này đầy chi tiết để tìm, mình cùng bắt đầu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Con người trông nhỏ bé nhất ở đâu, theo bạn?", [
   ("Trên giàn giáo", "Bạn thấy họ nhỏ nhất trên giàn giáo cao.", b("BRANCH_2B")),
   ("Trong thành phố", "Bạn thấy họ biến mất giữa thành phố.", b("BRANCH_2D")),
   ("Trên bến cảng", "Bạn thấy họ nhỏ bé trên bến cảng.", b("BRANCH_2C")),
   ("Ngay cả nhà vua", "Bạn thấy ngay cả nhà vua cũng nhỏ trước ngọn tháp.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn con người giữa công trình khổng lồ nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Nhà vua", "Bạn chọn nhà vua và thợ đá ở góc trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Đỉnh tháp", "Bạn chọn đỉnh tháp xây dở, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Bến cảng", "Bạn chọn bến cảng bên phải, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Thành phố", "Bạn chọn thành phố bên trái, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và công trường", "Bạn chọn lùi lại, mình cùng nhìn cả ngọn tháp và cách nó được xây nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn góc dưới bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ông vua đội vương miện", "Bạn để ý ông vua đội vương miện, áo choàng trắng.", q("Q2A.2_A")),
   ("Thợ đá quỳ", "Bạn để ý mấy người thợ đá quỳ rạp.", q("Q2A.2_A")),
   ("Đoàn tùy tùng", "Bạn để ý đoàn tùy tùng cầm giáo.", q("Q2A.2_B")),
   ("Khối đá đẽo dở", "Bạn để ý những khối đá đẽo dở.", q("Q2A.2_C")),
 ], fb="Góc trái là nơi duy nhất con người được vẽ to rõ."),
 "Q2A.2_A": Q("Mình đã phóng to góc trái rồi đó: nhà vua râu rậm đội vương miện, áo choàng trắng dài, đứng giữa đám tùy tùng cầm giáo; trước mặt ông, mấy người thợ đá quỳ rạp, dụng cụ vứt trên khối đá. Bạn thấy cảnh ấy thế nào?", [
   ("Uy nghi", "Bạn thấy nhà vua uy nghi.", None),
   ("Sợ hãi", "Bạn thấy những người thợ sợ hãi.", None),
   ("Phô trương", "Bạn thấy một màn phô trương.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt những người quỳ nhé.", None),
 ], fb="Nhà vua có lẽ là Nimrod, người được cho là đã ra lệnh xây tháp.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi ông vua là ai", "C3")),
 "Q2A.3_A": Q("Thợ đá phải bỏ việc để quỳ rạp khi vua đến. Bạn thấy điều đó nói gì về ngọn tháp?", [
   ("Tháp là của vua", "Bạn thấy tháp là công trình của vua.", None),
   ("Người thợ chỉ là công cụ", "Bạn thấy người thợ chỉ là công cụ.", None),
   ("Quyền lực đè nặng", "Bạn thấy quyền lực đè nặng lên người làm.", None),
 ], fb="Ngọn tháp là tham vọng của một người, nhưng là sức lao động của rất nhiều người.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu một người thợ đá được nói thật một câu với nhà vua, bạn nghĩ anh sẽ nói gì?", [
   ("Tháp không vững đâu", "Bạn nghe anh cảnh báo tháp không vững.", None),
   ("Chúng tôi mệt lắm", "Bạn nghe anh than mệt.", None),
   ("Bao giờ mới xong", "Bạn nghe anh hỏi bao giờ mới xong.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, dáng quỳ của anh có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Đoàn tùy tùng cầm giáo, mặc áo nhiều màu, đứng sát sau lưng vua. Bạn thấy họ đến để làm gì?", [
   ("Bảo vệ vua", "Bạn thấy họ đến để bảo vệ vua.", None),
   ("Khoe uy quyền", "Bạn thấy họ đến để khoe uy quyền.", None),
   ("Xem công trình", "Bạn thấy họ đến để xem công trình.", None),
 ], fb="Đoàn tùy tùng làm cuộc thăm công trường thành một nghi lễ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ngay trước mặt nhà vua là một khối đá có khắc tên của chính họa sĩ. Bạn thấy họa sĩ ký tên ở đó có ý gì không?", [
   ("Như một trò đùa", "Bạn thấy như một trò đùa nhỏ.", None),
   ("Như công nhận thợ", "Bạn thấy họa sĩ tự coi mình như một người thợ.", None),
   ("Mình không nhìn thấy", "Không sao, chữ ký rất nhỏ trên khối đá trước mặt vua.", None),
 ], fb="Họa sĩ khắc tên mình lên một khối đá của công trường.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi ai vẽ, vẽ khi nào", "C1")),
 "Q2A.2_C": Q("Quanh chân vua là những khối đá vuông đẽo dở, búa đục vứt bên cạnh. Bạn thấy những khối đá ấy nói gì?", [
   ("Công việc nặng nhọc", "Bạn thấy công việc nặng nhọc.", None),
   ("Việc dang dở", "Bạn thấy việc bị bỏ dở vì vua đến.", None),
   ("Từng viên một", "Bạn thấy ngọn tháp được xây từ từng viên đá một.", None),
 ], fb="Mỗi khối đá là bao giờ công của một người thợ.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Từ khối đá dưới chân vua tới đỉnh tháp trên mây là một quãng rất xa. Bạn thấy quãng đường ấy thế nào?", [
   ("Không bao giờ hết", "Bạn thấy như không bao giờ đi hết.", None),
   ("Đáng nể", "Bạn thấy đáng nể.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn từ góc trái lên đỉnh tháp nhé.", None),
 ], fb="Bruegel cho người xem thấy cả điểm đầu lẫn điểm cuối của công việc.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn lên đỉnh tháp nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gạch đỏ", "Bạn để ý những tầng trên bằng gạch đỏ.", q("Q2B.2_A")),
   ("Giàn giáo gỗ", "Bạn để ý giàn giáo gỗ quanh đỉnh.", q("Q2B.2_A")),
   ("Đám mây ngang lưng", "Bạn để ý đám mây trôi ngang lưng tháp.", q("Q2B.2_B")),
   ("Hai màu khác nhau", "Bạn để ý tháp nửa trắng nửa đỏ.", q("Q2B.2_C")),
 ], fb="Đỉnh tháp là nơi tham vọng chạm tới trời."),
 "Q2B.2_A": Q("Mình đã phóng to đỉnh tháp rồi đó: những tầng trên cùng bằng gạch đỏ còn trơ vòm, giàn giáo gỗ dựng quanh đỉnh, một đám mây trắng trôi ngang qua lưng tháp. Bạn thấy đỉnh tháp thế nào?", [
   ("Chưa xong", "Bạn thấy nó còn rất lâu mới xong.", None),
   ("Như bộ xương", "Bạn thấy nó như một bộ xương.", None),
   ("Kiêu hãnh", "Bạn thấy nó kiêu hãnh vươn lên.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm những người thợ nhỏ trên giàn giáo nhé.", None),
 ], fb="Tháp được xây kiểu La Mã: khung gạch đỏ, sau đó ốp đá bên ngoài.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Những tầng trên đang được xây trong khi tầng dưới còn chưa xong. Bạn thấy cách xây ấy thế nào?", [
   ("Vội vàng", "Bạn thấy vội vàng.", None),
   ("Liều lĩnh", "Bạn thấy liều lĩnh.", None),
   ("Bình thường", "Bạn thấy bình thường với một công trình lớn.", None),
 ], fb="Móng và tầng dưới chưa xong đã xây tầng trên.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi tháp có sắp đổ không", "C5")),
 "Q2B.4_A": Q("Nếu bạn đứng trên đỉnh tháp lúc này, bạn nghĩ mình sẽ cảm thấy gì?", [
   ("Chóng mặt", "Bạn sẽ thấy chóng mặt.", None),
   ("Như chạm trời", "Bạn sẽ thấy như chạm tới trời.", None),
   ("Sợ tháp đổ", "Bạn sẽ sợ tháp đổ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng gió trên đó là đủ.", None),
 ], fb="Đặt mình lên đỉnh tháp là cách cảm được tham vọng ấy.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Một đám mây trôi ngang qua, thấp hơn đỉnh tháp. Bạn thấy chi tiết ấy nói gì?", [
   ("Tháp cao hơn mây", "Bạn thấy tháp đã cao hơn cả mây.", None),
   ("Như chạm trời", "Bạn thấy tháp như sắp chạm trời.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía bên trái đỉnh tháp nhé.", None),
 ], fb="Trong Kinh Thánh, người ta muốn xây tháp có đỉnh chạm tới trời.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi câu chuyện tháp Babel", "C2")),
 "Q2B.3_B": Q("Con người muốn xây tháp chạm trời để làm rạng danh mình. Bạn thấy ước muốn ấy thế nào?", [
   ("Đáng phục", "Bạn thấy đáng phục.", None),
   ("Kiêu ngạo", "Bạn thấy kiêu ngạo.", None),
   ("Rất người", "Bạn thấy rất con người.", None),
 ], fb="Câu chuyện kể Chúa phạt sự kiêu ngạo ấy bằng cách làm rối loạn tiếng nói.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Phần dưới tháp trắng sáng như đá, phần trên đỏ như gạch. Bạn đoán vì sao có hai màu?", [
   ("Hai vật liệu", "Bạn đoán là hai vật liệu khác nhau.", None),
   ("Phần trên chưa ốp đá", "Bạn đoán phần trên chưa được ốp đá.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình kể thêm nhé.", None),
 ], fb="Tháp xây khung gạch trước, rồi ốp đá bên ngoài, như Colosseum.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi vì sao tháp giống Colosseum", "C4")),
 "Q2B.3_C": Q("Nửa trắng đã xong, nửa đỏ đang xây, như hai thời điểm trong cùng một bức tranh. Bạn thấy điều đó thế nào?", [
   ("Như kể thời gian", "Bạn thấy như bức tranh kể thời gian.", None),
   ("Như vết thương", "Bạn thấy phần đỏ như một vết thương hở.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nheo mắt nhìn cả ngọn tháp nhé.", None),
 ], fb="Ngọn tháp vừa đang lớn lên vừa đang hỏng đi.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bến cảng bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Thuyền buồm lớn", "Bạn để ý những chiếc thuyền buồm lớn.", q("Q2C.2_A")),
   ("Vật liệu trên bến", "Bạn để ý vật liệu chất đống trên bến.", q("Q2C.2_A")),
   ("Bè gỗ", "Bạn để ý chiếc bè gỗ trôi trên nước.", q("Q2C.2_B")),
   ("Nước xanh", "Bạn để ý mặt nước xanh lục.", q("Q2C.2_C")),
 ], fb="Bến cảng là nơi vật liệu đổ về công trường."),
 "Q2C.2_A": Q("Mình đã phóng to bến cảng rồi đó: hai chiếc thuyền buồm lớn neo sát bờ, thuyền nhỏ và bè gỗ đi lại; trên bến, vật liệu chất đống chờ chuyển lên tháp. Bạn thấy cảnh ấy thế nào?", [
   ("Nhộn nhịp", "Bạn thấy nhộn nhịp.", None),
   ("Như một thành phố cảng thật", "Bạn thấy như một thành phố cảng thật.", None),
   ("Nhỏ bé", "Bạn thấy những con tàu lớn mà vẫn nhỏ bé cạnh tháp.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so con tàu với ngọn tháp nhé.", None),
 ], fb="Bến cảng giống những thành phố cảng như Antwerp, nơi Bruegel sống.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Tàu thuyền mang vật liệu đến từ nơi xa. Bạn thấy ngọn tháp cần bao nhiêu thứ từ thế giới bên ngoài?", [
   ("Rất nhiều", "Bạn thấy nó cần rất nhiều.", None),
   ("Cả một nền kinh tế", "Bạn thấy nó cần cả một nền kinh tế.", None),
   ("Không đếm được", "Bạn thấy không đếm được.", None),
 ], fb="Một công trình như vậy cần cả một thành phố làm việc cho nó.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn là thủy thủ trên một con tàu vừa cập bến, điều đầu tiên bạn làm là gì?", [
   ("Ngước nhìn tháp", "Bạn sẽ ngước nhìn ngọn tháp.", None),
   ("Dỡ hàng", "Bạn sẽ dỡ hàng ngay.", None),
   ("Hỏi đường", "Bạn sẽ hỏi đường vào thành phố.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình lên con tàu là cách bước vào thế giới của bức tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Một chiếc bè gỗ dài trôi trên mặt nước, có người chống sào. Bạn nghĩ nó chở gì?", [
   ("Gỗ làm giàn giáo", "Bạn nghĩ nó chở gỗ làm giàn giáo.", None),
   ("Đá", "Bạn nghĩ nó chở đá.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn mặt nước ở góc dưới bên phải nhé.", None),
 ], fb="Gỗ làm giàn giáo, cần cẩu đều phải chở đến bằng đường nước.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bruegel vẽ từng chiếc bè, từng cuộn dây trên bến. Bạn thấy sự tỉ mỉ ấy cho biết gì về ông?", [
   ("Rất quan sát", "Bạn thấy ông rất chịu quan sát.", None),
   ("Hiểu nghề", "Bạn thấy ông hiểu nghề xây dựng.", None),
   ("Kiên nhẫn", "Bạn thấy ông rất kiên nhẫn.", None),
 ], fb="Tranh của Bruegel được gọi là 'như bách khoa toàn thư' vì chi tiết.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về chi tiết xây dựng", "C8")),
 "Q2C.2_C": Q("Mặt nước xanh lục phẳng lặng, trái với công trường ồn ào. Bạn thấy nó làm gì cho bức tranh?", [
   ("Cho mắt nghỉ", "Bạn thấy nó cho mắt nghỉ.", None),
   ("Mở ra xa", "Bạn thấy nó mở bức tranh ra phía xa.", None),
   ("Làm tháp nổi bật", "Bạn thấy nó làm ngọn tháp nổi bật.", None),
 ], fb="Nước và chân trời là một phần của 'phong cảnh thế giới'.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Ngọn tháp đứng ngay bên bờ nước, móng sát mặt biển. Bạn thấy vị trí ấy thế nào?", [
   ("Thuận tiện", "Bạn thấy thuận tiện để chở vật liệu.", None),
   ("Nguy hiểm", "Bạn thấy nguy hiểm cho móng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn chân tháp bên phải nhé.", None),
 ], fb="Chân tháp bên phải xây trên đá núi ngay sát bờ nước.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về phong cảnh, tảng đá", "C9")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn thành phố bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mái nhà đỏ", "Bạn để ý hàng nghìn mái nhà đỏ.", q("Q2D.2_A")),
   ("Tường thành", "Bạn để ý bức tường thành chạy ngang.", q("Q2D.2_A")),
   ("Đồng ruộng xa", "Bạn để ý đồng ruộng xa tít.", q("Q2D.2_B")),
   ("Nhà nhỏ dưới tháp", "Bạn để ý những ngôi nhà nhỏ sát chân tháp.", q("Q2D.2_C")),
 ], fb="Thành phố trải rộng dưới chân ngọn tháp."),
 "Q2D.2_A": Q("Mình đã phóng to thành phố rồi đó: hàng nghìn mái nhà nhỏ đỏ và xám trải dài, xen đồng ruộng, một bức tường thành chạy ngang, xa xa là chân trời xanh. Bạn thấy thành phố ấy thế nào?", [
   ("Rộng lớn", "Bạn thấy rộng lớn.", None),
   ("Bình thường", "Bạn thấy như một thành phố bình thường.", None),
   ("Lép vế", "Bạn thấy nó lép vế trước ngọn tháp.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so một ngôi nhà với một tầng tháp nhé.", None),
 ], fb="Cả thành phố còn nhỏ hơn ngọn tháp.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Thành phố trông như một thành phố Flanders thời Bruegel hơn là Babylon cổ. Bạn thấy điều đó thế nào?", [
   ("Gần gũi", "Bạn thấy gần gũi hơn với người xem thời ấy.", None),
   ("Lạ", "Bạn thấy lạ cho một câu chuyện cổ.", None),
   ("Như nói chuyện hôm nay", "Bạn thấy như họa sĩ nói chuyện thời mình.", None),
 ], fb="Bruegel đặt câu chuyện cổ vào khung cảnh quen thuộc với người cùng thời.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi bức tranh còn ý nghĩa gì với thời Bruegel", "C6")),
 "Q2D.4_A": Q("Nếu bạn sống trong một ngôi nhà nhỏ trong thành phố ấy, mỗi sáng mở cửa ra thấy ngọn tháp, bạn sẽ nghĩ gì?", [
   ("Tự hào", "Bạn sẽ thấy tự hào.", None),
   ("Lo lắng", "Bạn sẽ thấy lo lắng.", None),
   ("Quen rồi", "Bạn sẽ thấy quen rồi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào thành phố là cách nhìn ngọn tháp từ dưới lên.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Xa xa là đồng ruộng, sông và chân trời xanh. Bạn thấy họa sĩ cho mình nhìn xa tới đâu?", [
   ("Tới tận chân trời", "Bạn thấy nhìn tới tận chân trời.", None),
   ("Như cả thế giới", "Bạn thấy như cả thế giới.", None),
   ("Không xa lắm", "Bạn thấy không xa lắm.", None),
 ], fb="Đây là kiểu 'phong cảnh thế giới' Bruegel hay dùng.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về phong cảnh", "C9")),
 "Q2D.3_B": Q("Bạn nhìn thành phố và đồng ruộng từ trên cao như một con chim. Bạn thấy góc nhìn ấy thế nào?", [
   ("Như thần linh", "Bạn thấy như thần linh nhìn xuống.", None),
   ("Như bản đồ", "Bạn thấy như xem bản đồ.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử tìm xem mình đang đứng ở đâu nhé.", None),
 ], fb="Người xem được đặt ở một chỗ cao hơn cả mọi người trong tranh.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Sát chân tháp có những ngôi nhà nhỏ, lán trại của thợ. Bạn thấy họ sống thế nào?", [
   ("Chật vật", "Bạn thấy họ sống chật vật.", None),
   ("Gắn với công trình", "Bạn thấy cuộc sống họ gắn với công trình.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn chân tháp bên trái nhé.", None),
 ], fb="Công trình lớn kéo theo cả một khu người sống quanh nó.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu ngọn tháp sụp, bạn nghĩ những ngôi nhà nhỏ ấy sẽ ra sao?", [
   ("Bị vùi lấp", "Bạn nghĩ chúng sẽ bị vùi lấp.", None),
   ("Người dân bỏ đi", "Bạn nghĩ người dân sẽ bỏ đi.", None),
   ("Mình không muốn nghĩ", "Không muốn nghĩ cũng không sao, câu hỏi này hơi buồn.", None),
 ], fb="Tham vọng của người cai trị đặt rủi ro lên người dân.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả ngọn tháp được xây nhé. Các tầng tháp có nằm ngang thật không?", [
   ("Nằm ngang", "Bạn thấy chúng nằm ngang.", None),
   ("Xoắn lên", "Bạn thấy chúng xoắn ốc đi lên.", None),
   ("Hơi nghiêng", "Bạn thấy chúng hơi nghiêng.", None),
   ("Mình không chắc", "Không sao, bạn thử lần theo một tầng từ trái sang phải nhé.", None),
 ], fb="Không tầng nào nằm ngang thật: tháp xây như một đường xoắn ốc.", d=q("Q2E.2"),
    **trig("Người dùng hỏi tháp có sắp đổ không", "C5")),
 "Q2E.2": Q("Các vòm được xây vuông góc với nền nghiêng, nên có vòm đã sụp. Bạn thấy điều đó nói gì về những người xây?", [
   ("Họ vội vàng", "Bạn thấy họ vội vàng.", None),
   ("Họ không hiểu nhau", "Bạn thấy họ như không hiểu nhau.", None),
   ("Họ quá tự tin", "Bạn thấy họ quá tự tin.", None),
 ], fb="Ngọn tháp đang tự sụp ngay khi còn xây.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bỏ hết giàn giáo, cần cẩu và người thợ, chỉ còn ngọn tháp trơn. Bạn thấy bức tranh khác đi thế nào?", [
   ("Như phế tích", "Bạn thấy như một phế tích.", None),
   ("Mất sự sống", "Bạn thấy mất đi sự sống.", None),
   ("Trang nghiêm hơn", "Bạn thấy trang nghiêm hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại một tầng tháp đầy người nhé.", None),
 ], fb="Bruegel quan tâm đến việc xây hơn là đến câu chuyện trừng phạt.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C7")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Mặt đá trắng", "Bạn thấy mặt đá trắng phía trái tháp sáng nhất.", q("Q2E.3_A")),
   ("Bầu trời", "Bạn thấy bầu trời sáng nhất.", q("Q2E.3_C")),
   ("Mặt nước", "Bạn thấy mặt nước sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng chiếu từ bên trái, làm một nửa tháp sáng trắng.", _light_entry=True),
 "Q2E.3_A": Q("Nửa trái ngọn tháp sáng trắng, nửa phải chìm trong bóng. Bạn thấy ánh sáng làm ngọn tháp trông thế nào?", [
   ("Tròn và nặng", "Bạn thấy tháp tròn và nặng.", None),
   ("Như tượng", "Bạn thấy như một pho tượng khổng lồ.", None),
   ("Như đang xoay", "Bạn thấy như đang xoay.", None),
 ], fb="Ánh sáng từ một phía làm khối tháp nổi lên.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Trắng, đỏ, xanh lục, xanh lam. Bạn thấy màu sắc chia bức tranh thế nào?", [
   ("Tháp và thiên nhiên", "Bạn thấy tháp sáng giữa thiên nhiên xanh.", None),
   ("Cũ và mới", "Bạn thấy trắng là cũ, đỏ là mới.", None),
   ("Hài hòa", "Bạn thấy hài hòa.", None),
 ], fb="Màu sắc giúp mắt nhận ra phần đã xong và phần đang xây.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bầu trời và mặt nước sáng nhạt bao quanh ngọn tháp. Bạn thấy chúng làm tháp trông thế nào?", [
   ("Cô độc", "Bạn thấy tháp cô độc.", None),
   ("Khổng lồ hơn", "Bạn thấy tháp khổng lồ hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn đường viền tháp trên nền trời nhé.", None),
 ], fb="Khoảng trời trống làm ngọn tháp nổi lên rõ ràng.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to một góc công trường rồi đó: trên vách đá có một cần cẩu gỗ với bánh xe lớn; người đi bên trong bánh xe làm nó quay, kéo dây nâng đá lên. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Sự thông minh của con người", "Bạn thấy sự thông minh của con người.", None),
   ("Sự nặng nhọc", "Bạn thấy sự nặng nhọc.", None),
   ("Hiểu biết của họa sĩ", "Bạn thấy họa sĩ hiểu nghề xây dựng.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn vách đá giữa bên phải, tầng thấp nhé.", None),
 ], fb="Bruegel hiểu biết đáng kể và chính xác về kỹ thuật xây dựng.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về cần cẩu, cách xây", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Nhà vua đứng dưới đất, đỉnh tháp ở trên mây. Bạn thấy khoảng cách giữa người ra lệnh và công trình thế nào?",
   "Nếu nhà vua đứng trên đỉnh tháp, bạn nghĩ bức tranh sẽ kể chuyện gì khác?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Vật liệu từ bến cảng phải đi lên tới tận đỉnh tháp. Bạn thấy quãng đường ấy nói gì về công sức?",
   "Nếu bến cảng không có thuyền nào, bạn có còn thấy ngọn tháp đang được xây không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Thành phố bên trái, bến cảng bên phải, ngọn tháp ở giữa. Bạn thấy cả thế giới xoay quanh ngọn tháp thế nào?",
   "Nếu không có thành phố và bến cảng, bạn nghĩ ngọn tháp có còn đáng sợ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Nhà vua ở tiền cảnh, thành phố trải tới chân trời. Bạn thấy quyền lực của ông lớn tới đâu?",
   "Nếu nhà vua đi lẫn trong thành phố, bạn có nhận ra ông không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Đỉnh tháp đang xây trong khi các tầng dưới đã sụp. Bạn thấy ngọn tháp đang lớn lên hay đang hỏng đi?",
   "Nếu các tầng tháp nằm ngang thật, bạn nghĩ ngọn tháp có xây xong được không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Thợ đá quỳ trước vua, còn tháp thì tự sụp. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?",
   "Nếu thợ đá được tự quyết cách xây, bạn nghĩ ngọn tháp có vững hơn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Choáng ngợp", "Bạn thấy sự choáng ngợp.", q("Q3A.2_A")),
   ("Chênh vênh", "Bạn thấy sự chênh vênh.", q("Q3A.2_B")),
   ("Ngưỡng mộ", "Bạn thấy sự ngưỡng mộ sức con người.", q("Q3A.2_C")),
   ("Mỉa mai", "Bạn thấy một chút mỉa mai.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy choáng ngợp, ngưỡng mộ, chênh vênh cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự choáng ngợp hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở kích thước tháp", "Bạn thấy nó ở kích thước ngọn tháp.", None),
   ("Ở số người", "Bạn thấy nó ở số người làm việc.", None),
   ("Ở chi tiết", "Bạn thấy nó ở vô số chi tiết.", None),
 ], fb="Bruegel làm người xem choáng bằng cả cái lớn lẫn cái nhỏ.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Cảm giác chênh vênh ấy làm bạn thấy thế nào?", [
   ("Lo lắng", "Bạn thấy lo lắng.", None),
   ("Tò mò", "Bạn tò mò chuyện gì sẽ xảy ra.", None),
   ("Buồn", "Bạn thấy buồn cho những người xây.", None),
 ], fb="Ngọn tháp đang tự sụp khi còn xây.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác chênh vênh rõ hơn. Đó là chi tiết nào?", [
   ("Vòm đã sụp", "Bạn chọn những vòm đã sụp.", q("Q3A.4")),
   ("Tầng xoắn ốc", "Bạn chọn những tầng xoắn ốc không nằm ngang.", q("Q3A.4")),
   ("Tham vọng chạm trời", "Bạn chọn chính tham vọng chạm trời; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự ngưỡng mộ hướng về điều gì, theo bạn?", [
   ("Sức lao động", "Bạn ngưỡng mộ sức lao động.", None),
   ("Kỹ thuật", "Bạn ngưỡng mộ kỹ thuật xây dựng.", None),
   ("Tài vẽ", "Bạn ngưỡng mộ tài vẽ của Bruegel.", None),
 ], fb="Bruegel vẽ công việc xây dựng chính xác như một kỹ sư.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự mỉa mai ấy đến từ đâu, theo bạn?", [
   ("Từ nhà vua kiêu hãnh", "Bạn thấy nó từ nhà vua kiêu hãnh.", None),
   ("Từ tháp tự sụp", "Bạn thấy nó từ ngọn tháp tự sụp.", None),
   ("Từ sự tất bật vô ích", "Bạn thấy nó từ sự tất bật vô ích.", None),
 ], fb="Bức tranh gợi hai bài học: kiêu ngạo bị phạt và nỗ lực vô ích.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc dưới trái lên đỉnh tháp, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ quyền lực đến hư không", "Bạn thấy từ quyền lực của vua đến đỉnh tháp trống rỗng.", None),
   ("Từ nặng đến nhẹ", "Bạn thấy từ đá nặng đến mây nhẹ.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ góc trái lên đỉnh một lần nữa nhé.", None),
 ], fb="Mắt đi theo ngọn tháp cũng là đi theo tham vọng.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại đỉnh tháp", "Bạn muốn nhìn lại đỉnh tháp, mình cùng ngẩng lên nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Tham vọng và giới hạn", "Bạn chọn nghĩ về tham vọng của con người.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bức tranh kể một câu chuyện Kinh Thánh, nhưng vẽ như một công trường thời Bruegel. Theo bạn, ông muốn kể chuyện xưa hay nói về thời mình?", [
   ("Kể chuyện xưa", "Bạn thấy ông kể lại câu chuyện xưa.", None),
   ("Nói về thời mình", "Bạn thấy ông nói về thời của mình.", None),
   ("Cả hai", "Bạn thấy ông làm cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Với người thời ấy, tháp Babel gợi cả Rome lẫn cuộc tranh cãi về ngôn ngữ trong tôn giáo.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì với thời Bruegel", "C6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy choáng ngợp.", None),
   ("Có lẽ khác", "Bạn nghĩ một kỹ sư xây dựng sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý nhà vua, người để ý con tàu, người để ý cần cẩu.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn nhìn ngọn tháp từ trên cao, cao hơn cả nhà vua và người thợ, như một con chim. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người quan sát", "Bạn thấy mình như người quan sát mọi thứ.", q("Q3B.2_A")),
   ("Như kiến trúc sư", "Bạn thấy mình như kiến trúc sư xem công trình.", q("Q3B.2_B")),
   ("Như người phán xét", "Bạn thấy mình như người phán xét từ trên cao.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Từ trên cao, bạn thấy được điều mà người trong tranh không thấy. Đó là điều gì?", [
   ("Tháp đang sụp", "Bạn thấy tháp đang sụp.", None),
   ("Cả thế giới", "Bạn thấy cả thế giới quanh tháp.", None),
   ("Sự vô ích", "Bạn thấy sự vô ích của công việc.", None),
 ], fb="Người xem biết nhiều hơn những người đang xây.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu là kiến trúc sư, bạn sẽ sửa điều gì đầu tiên?", [
   ("Làm móng cho xong", "Bạn sẽ làm móng cho xong trước.", None),
   ("Xây tầng cho ngang", "Bạn sẽ xây các tầng cho ngang.", None),
   ("Dừng lại", "Bạn sẽ dừng công trình lại.", None),
 ], fb="Bruegel vẽ những lỗi xây dựng có thật.", d=q("Q3B.5"),
    **trig("Người dùng hỏi tháp có gì sai", "C5")),
 "Q3B.2_C": Q("Nhìn từ trên cao như Chúa nhìn xuống, bạn sẽ phán xét những người xây tháp thế nào?", [
   ("Nghiêm khắc", "Bạn sẽ nghiêm khắc.", None),
   ("Thông cảm", "Bạn sẽ thông cảm.", None),
   ("Để họ tự nhận ra", "Bạn sẽ để họ tự nhận ra.", None),
 ], fb="Câu chuyện Kinh Thánh kể Chúa phạt họ bằng cách làm rối loạn tiếng nói.", d=q("Q3B.5"),
    **trig("Người dùng hỏi câu chuyện tháp Babel", "C2")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một người thợ nhỏ xíu trên giàn giáo ngẩng lên nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Gió to quá", "Bạn nghe anh than gió to.", None),
   ("Xuống giúp một tay", "Bạn nghe anh rủ xuống giúp.", None),
   ("Mình không đoán được", "Một người nhỏ như vậy thì khó nghe, có lẽ anh để bạn tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh được vẽ cho một chủ ngân hàng giàu có ở Antwerp, người sưu tầm 16 bức của Bruegel. Bạn nghĩ ông ấy treo tranh để ngắm hay để tự nhắc mình?", [
   ("Để ngắm", "Bạn nghĩ để ngắm.", None),
   ("Để tự nhắc", "Bạn nghĩ để tự nhắc mình đừng kiêu ngạo.", None),
   ("Để khoe", "Bạn nghĩ để khoe với khách.", None),
 ], fb="Người giàu treo một bức tranh về tham vọng bị phạt là điều thú vị.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi ai đặt vẽ", "C10")),
}

B3C = {
 "Q3C.1": Q("Con người muốn xây tháp chạm trời, và ngọn tháp tự sụp khi còn xây. Bạn thấy tham vọng và giới hạn gặp nhau ở đây thế nào?", [
   ("Tham vọng là đáng quý", "Bạn thấy tham vọng là đáng quý dù thất bại.", q("Q3C.2_A")),
   ("Kiêu ngạo sẽ sụp", "Bạn thấy kiêu ngạo nào rồi cũng sụp.", q("Q3C.2_B")),
   ("Vấn đề là không hiểu nhau", "Bạn thấy vấn đề là người ta không hiểu nhau.", q("Q3C.2_C")),
 ], fb="Câu chuyện tháp Babel được hiểu là ví dụ về kiêu ngạo bị trừng phạt.",
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C7")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn đặt mục tiêu quá lớn. Bạn thấy cảm giác ấy có giống những người xây tháp không?", [
   ("Có, rất giống", "Bạn nhận ra mình cũng từng muốn chạm trời.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn bốn trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay con người vẫn xây những tòa nhà chọc trời. Bạn thấy chúng có giống tháp Babel không?", [
   ("Giống", "Bạn thấy giống.", None),
   ("Khác vì vững hơn", "Bạn thấy khác vì chúng vững hơn.", None),
   ("Giống ở tham vọng", "Bạn thấy giống ở tham vọng, khác ở kết quả.", None),
 ], fb="Câu hỏi về giới hạn của tham vọng vẫn còn nguyên.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Trong câu chuyện, người ta không xây tiếp được vì không còn hiểu tiếng nhau. Bạn thấy điều đó có đúng với đời sống không?", [
   ("Rất đúng", "Bạn thấy rất đúng: không hiểu nhau thì không làm được gì lớn.", None),
   ("Không hẳn", "Bạn thấy không hẳn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này rất lớn.", None),
 ], fb="Thời Bruegel, chuyện ngôn ngữ trong tôn giáo đang gây tranh cãi lớn.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về ngôn ngữ và tôn giáo thời Bruegel", "C6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về tham vọng và giới hạn. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về tham vọng và giới hạn. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với thời mình hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại nhà vua", "Bạn muốn nhìn lại nhà vua, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
   ("Câu chuyện tháp Babel?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Nhà vua là ai?", "", q("Q3D.2_C"), {"context": ["C3"]}),
   ("Vì sao giống Colosseum?", "", q("Q3D.2_D"), {"context": ["C4", "C6"]}),
   ("Tháp có vững không?", "", q("Q3D.2_E"), {"context": ["C5", "C8"]}),
   ("Bức tranh muốn nói gì?", "", q("Q3D.2_F"), {"context": ["C7"]}),
   ("Phong cảnh và tảng đá?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Tranh vẽ năm 1563 cho chủ ngân hàng Jonghelinck ở Antwerp, rồi thuộc hoàng đế Rudolf II. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó quý hơn", "Bạn thấy bức tranh quý hơn.", S4),
   ("Có, thấy nó như lời nhắc người giàu", "Bạn thấy bức tranh như lời nhắc người giàu.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết người sở hữu giúp mình đoán ý bức tranh."),
 "Q3D.2_B": Q("Loài người cùng một thứ tiếng muốn xây tháp chạm trời; Chúa làm rối loạn tiếng nói của họ. Bạn có muốn nhìn lại đỉnh tháp không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ngẩng lên đỉnh tháp nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Nhà vua có lẽ là Nimrod, người được cho là đã ra lệnh xây tháp; thợ đá quỳ rạp trước ông. Bạn có muốn nhìn lại góc ấy không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một nhân vật nhỏ ở góc tranh có thể là người đứng sau tất cả."),
 "Q3D.2_D": Q("Tháp dựng theo dáng Colosseum; Rome 'vĩnh cửu' mà đổ nát là biểu tượng của sự phù du. Bạn thấy so sánh ấy thế nào?", [
   ("Sâu sắc", "Bạn thấy sâu sắc.", S4),
   ("Bất ngờ", "Bạn thấy bất ngờ.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một cách đọc của thời ấy.", S4),
 ], fb="Một ngọn tháp có thể gợi cả hai thành phố."),
 "Q3D.2_E": Q("Tầng tháp xoắn ốc, vòm vuông góc với nền nghiêng, móng chưa xong đã xây tầng trên; cần cẩu bánh xe vẽ rất chính xác. Bạn có muốn nhìn lại cách tháp được xây không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng lùi ra nhìn cả ngọn tháp nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Họa sĩ vẽ cả lỗi xây dựng lẫn kỹ thuật đúng."),
 "Q3D.2_F": Q("Hai bài học: kiêu ngạo bị phạt, và nhiều nỗ lực của con người là vô ích. Bạn thấy bài học nào rõ hơn trong tranh?", [
   ("Kiêu ngạo bị phạt", "Bạn thấy bài học kiêu ngạo rõ hơn.", None),
   ("Nỗ lực vô ích", "Bạn thấy bài học nỗ lực vô ích rõ hơn.", None),
   ("Cả hai", "Bạn thấy cả hai rõ như nhau.", None),
 ], fb="Bức tranh có thể dạy nhiều bài học cùng lúc.", d=S4),
 "Q3D.2_G": Q("Ngọn tháp xây quanh một ngọn núi nhỏ, đá núi còn lộ ra; bức tranh là một 'phong cảnh thế giới' nhìn từ trên cao. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Tảng đá lộ ra", "Bạn thấy tảng đá lộ ra đáng nhớ nhất.", S4),
   ("Góc nhìn từ trên cao", "Bạn thấy góc nhìn từ trên cao đáng nhớ nhất.", S4),
   ("Thế giới quanh tháp", "Bạn thấy thế giới quanh tháp đáng nhớ nhất.", S4),
 ], fb="Phong cảnh làm ngọn tháp thành trung tâm của cả thế giới."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt nhà vua", "Bạn nhìn từ nhà vua: công trình vĩ đại mang tên mình.", None),
   ("Qua mắt thợ đá", "Bạn nhìn từ người thợ quỳ: thêm một ngày đẽo đá.", None),
   ("Qua mắt thủy thủ", "Bạn nhìn từ con tàu: một ngọn tháp lạ giữa bến cảng.", None),
   ("Qua mắt người dân", "Bạn nhìn từ một mái nhà trong thành phố: cái bóng khổng lồ mỗi sáng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước ngọn tháp ấy cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã nhìn nhà vua áo choàng trắng và những người thợ đá quỳ rạp trước ông.",
  "Bạn đã để ý đỉnh tháp gạch đỏ còn trơ khung, đám mây trôi ngang lưng tháp.",
  "Bạn nhớ bến cảng với thuyền buồm lớn và bè gỗ chở vật liệu.",
  "Bạn đã nhìn thành phố mái đỏ trải dài tới chân trời dưới chân tháp.",
  "Bạn nhớ những tầng tháp xoắn ốc không nằm ngang và chiếc cần cẩu bánh xe.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
