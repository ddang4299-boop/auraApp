"""Kịch bản Socratic: Tục ngữ Hà Lan (Pieter Bruegel cha). Chạy: python content/paintings/netherlandish-proverbs/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Netherlandish Proverbs"
BRIEF = {
 "title_vi": "Tục ngữ Hà Lan", "artist_vi": "Pieter Bruegel cha", "painting_type": "genre",
 "figure_terms": "dân làng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Tấm áo choàng xanh", "short": "Tấm áo choàng xanh",
   "keywords": ["áo choàng xanh", "áo xanh", "người phụ nữ áo đỏ", "ông lão", "khoác áo"]},
  {"id": "BRANCH_2B", "title": "Mái nhà lợp bánh", "short": "Mái nhà lợp bánh",
   "keywords": ["mái nhà", "bánh", "ngôi nhà", "góc trên", "nóc nhà"]},
  {"id": "BRANCH_2C", "title": "Quảng trường giữa làng", "short": "Quảng trường giữa làng",
   "keywords": ["quảng trường", "đám đông", "húc đầu", "bức tường", "xén lông", "con cừu", "con lợn"]},
  {"id": "BRANCH_2D", "title": "Dòng sông và biển xa", "short": "Dòng sông và biển xa",
   "keywords": ["dòng sông", "biển", "con thuyền", "bơi", "mặt trời", "bờ nước"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Cười hay buồn", "focus": "cảm xúc trước những việc làm ngớ ngẩn của con người"},
                 "BRANCH_3B": {"title": "Người xem đi giải đố", "focus": "người xem tự đoán từng câu tục ngữ"},
                 "BRANCH_3C": {"title": "Thế giới lộn ngược", "focus": "một ngôi làng nơi mọi thứ đều đảo ngược"}},
 "facts": [
  {"code": "C1", "topic": "Một bức tranh đầy tục ngữ", "source": W, "keywords": ["vẽ gì", "tục ngữ", "thành ngữ", "vẽ khi nào", "bao nhiêu"],
   "trigger_condition": "Hỏi bức tranh vẽ gì",
   "content": "Pieter Bruegel cha vẽ bức tranh năm 1559, sơn dầu trên gỗ sồi. Con người, đôi khi cả con vật và đồ vật, diễn lại theo nghĩa đen những câu tục ngữ, thành ngữ tiếng Hà Lan. Người ta nhận ra khoảng 126 câu; có thể còn nhiều câu khác mà ngày nay không nhận ra được vì ngôn ngữ đã thay đổi."},
  {"code": "C2", "topic": "Tên gốc: Tấm áo choàng xanh", "source": W, "keywords": ["tên gốc", "áo choàng xanh", "thói đời", "sự điên rồ"],
   "trigger_condition": "Hỏi tên gốc của bức tranh",
   "content": "Tên gốc của tranh là 'Tấm áo choàng xanh' hoặc 'Sự điên rồ của thế gian'. Cái tên cho thấy Bruegel không chỉ minh họa tục ngữ mà muốn liệt kê những thói ngớ ngẩn của con người. Nhiều nhân vật có gương mặt ngây ra, kiểu mặt Bruegel hay dùng để vẽ người khờ."},
  {"code": "C3", "topic": "Tấm áo choàng xanh ở giữa tranh", "source": W, "keywords": ["áo choàng xanh", "người vợ", "người chồng", "phản bội", "khoác áo"],
   "trigger_condition": "Hỏi về người phụ nữ khoác áo xanh cho người đàn ông",
   "content": "Ở giữa tranh, một người vợ khoác tấm áo choàng xanh lên người chồng. Câu thành ngữ ấy có nghĩa là người vợ đang lừa dối chồng mình."},
  {"code": "C4", "topic": "Những câu vẫn còn dùng", "source": W, "keywords": ["còn dùng", "húc đầu vào tường", "bơi ngược dòng", "vũ trang tận răng"],
   "trigger_condition": "Hỏi có câu tục ngữ nào ngày nay còn dùng",
   "content": "Một số câu vẫn được dùng tới hôm nay, chẳng hạn 'bơi ngược dòng', 'húc đầu vào tường gạch' hay 'vũ trang tới tận răng'. Nhiều câu khác đã không còn ai dùng, khiến việc đọc tranh khó hơn."},
  {"code": "C5", "topic": "Mái nhà lợp bánh", "source": W, "keywords": ["mái nhà", "lợp bánh", "dư thừa", "giàu có"],
   "trigger_condition": "Hỏi về mái nhà lợp bánh",
   "content": "'Có mái nhà lợp bằng bánh tart' nghĩa là có thừa thãi mọi thứ. Bruegel về sau còn dùng lại hình ảnh này trong bức tranh về xứ thần tiên 'Xứ Cockaigne' (1567)."},
  {"code": "C6", "topic": "Những việc làm ngớ ngẩn", "source": W, "keywords": ["ngớ ngẩn", "lấp ao", "mang ánh sáng", "cái giỏ", "con bê"],
   "trigger_condition": "Hỏi về những việc làm vô lý trong tranh",
   "content": "Có người lấp cái ao sau khi con bê đã chết đuối, tức là chỉ lo phòng ngừa khi chuyện đã rồi. Ngay phía trên người đàn ông khoác áo xanh, một người đang mang ánh sáng ban ngày đi trong một cái giỏ: làm việc vô ích."},
  {"code": "C7", "topic": "Một hình, nhiều câu", "source": W, "certainty": "contested", "keywords": ["xén lông cừu", "xén lông lợn", "nhiều nghĩa", "hai câu"],
   "trigger_condition": "Hỏi về người xén lông cừu",
   "content": "Có những hình có thể ứng với nhiều câu. Người xén lông cừu ngồi cạnh người xén lông lợn gợi câu 'Người xén cừu, kẻ xén lợn', nghĩa là một bên được lợi hơn bên kia; nhưng cũng có thể gợi lời khuyên 'Xén lông, đừng lột da'. Không rõ Bruegel có cố ý như vậy không."},
  {"code": "C8", "topic": "Thời của tục ngữ", "source": W, "keywords": ["vì sao vẽ tục ngữ", "erasmus", "thời đó", "phổ biến"],
   "trigger_condition": "Hỏi vì sao lại vẽ tục ngữ",
   "content": "Tục ngữ rất được ưa chuộng thời Bruegel. Nhà nhân văn Erasmus xuất bản cả một tuyển tập tục ngữ, và nhà văn Pháp Rabelais đưa rất nhiều tục ngữ vào tiểu thuyết của mình. Khoảng năm 1558, họa sĩ Frans Hogenberg cũng làm một bản khắc minh họa 43 câu tục ngữ với bố cục rất giống tranh Bruegel."},
  {"code": "C9", "topic": "Tranh không ghi chữ", "source": W, "keywords": ["không có chữ", "đoán", "câu đố", "bản khắc"],
   "trigger_condition": "Hỏi làm sao biết hình nào là câu nào",
   "content": "Các bản khắc trước đó thường ghi chú thích bằng tiếng Flemish, còn tranh của Bruegel không ghi chữ nào: người xem phải tự đoán từng câu tục ngữ. Bản khắc của Hogenberg ghi rằng tranh thường được gọi là 'Tấm áo choàng xanh', nhưng đúng hơn nên gọi là 'Những thói điên rồ của thế gian'."},
  {"code": "C10", "topic": "Bản gốc và các bản chép", "source": W, "keywords": ["ở đâu", "berlin", "bản sao", "con trai", "bảo tàng"],
   "trigger_condition": "Hỏi bức tranh ở đâu, có bản sao không",
   "content": "Bản gốc ở Phòng tranh Gemäldegalerie, Berlin. Con trai ông, Pieter Brueghel con, chuyên chép tranh của cha và đã vẽ ít nhất 16 bản; các bản không giống hệt nhau về số tục ngữ và chi tiết nhỏ."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Bức tranh vẽ những gì vậy?",
                     "Có câu tục ngữ nào giống tiếng Việt không?", "Tấm áo choàng xanh có nghĩa gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: ngôi làng, những mái nhà, dòng sông, và rất nhiều người đang làm đủ thứ việc. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Vui nhộn, buồn cười", "Cảm giác ấy có cơ sở: nhiều người đang làm những việc vô lý đến mức khó nhịn cười.", q("Q1.1_A")),
   ("Hỗn loạn, rối mắt", "Bạn để ý đúng: hàng chục người, mỗi người một việc, không ai giống ai.", q("Q1.1_B")),
   ("Kỳ lạ, như một giấc mơ", "Những việc làm trong tranh không giống đời thường chút nào.", q("Q1.1_C")),
   ("Muốn đi tìm từng chi tiết", "Bức tranh này đúng là như một trò chơi tìm kiếm khổng lồ.", q("Q1.1_D")),
   ("Hơi buồn, hơi chua chát", "Nhiều người cũng thấy vậy: đằng sau tiếng cười là những thói xấu của con người.", q("Q1.1_E")),
   ("Như một ngôi làng thật", "Nhà cửa, quán xá, con vật, người qua lại: một ngôi làng rất đời thường.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng góc nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự vui nhộn thường đến từ những việc làm vô lý. Bạn thấy việc làm nào buồn cười nhất?", [
   ("Ai đó húc đầu vào tường", "Một người như đang lao đầu vào một bức tường, rất khó hiểu.", b("BRANCH_2C")),
   ("Những chiếc bánh trên mái nhà", "Có một mái nhà được lợp bằng những chiếc bánh tròn.", b("BRANCH_2B")),
   ("Người khoác áo cho người khác", "Ở giữa có một người phụ nữ đang khoác áo xanh cho một ông lão.", b("BRANCH_2A")),
   ("Những người bên bờ nước", "Bên bờ sông có những người đang làm những việc rất lạ.", b("BRANCH_2D")),
 ], fb="Mình cùng đi tìm những trò cười trong ngôi làng nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Khi bức tranh quá đông, cách tốt nhất là chọn một chỗ để bắt đầu. Bạn muốn bắt đầu từ đâu?", [
   ("Từ chính giữa", "Ở giữa có một tấm áo xanh rất nổi bật.", b("BRANCH_2A")),
   ("Từ góc trên bên trái", "Góc trên bên trái có những mái nhà rất lạ.", b("BRANCH_2B")),
   ("Từ khoảng sân đông người", "Giữa làng có rất nhiều người, mỗi người một việc.", b("BRANCH_2C")),
   ("Từ phía xa bên phải", "Phía xa có dòng sông, thuyền và biển.", b("BRANCH_2D")),
 ], fb="Bắt đầu từ một chỗ giúp bức tranh đông người trở nên dễ đọc hơn.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác kỳ lạ đến từ những điều không giống đời thường. Bạn thấy điều gì kỳ lạ nhất?", [
   ("Bánh trên mái nhà", "Ai lại lợp mái nhà bằng bánh?", b("BRANCH_2B")),
   ("Tấm áo xanh", "Một tấm áo được khoác như một nghi lễ ở giữa làng.", b("BRANCH_2A")),
   ("Những việc làm vô ích", "Có người làm những việc chẳng mang lại kết quả gì.", b("BRANCH_2C")),
   ("Cách mọi thứ được sắp xếp", "Mọi thứ như chất chồng lên nhau, không theo luật xa gần thông thường.", b("BRANCH_2E"), CL),
 ], fb="Điều kỳ lạ là cánh cửa dẫn vào ý nghĩa của bức tranh này.", condition="Q1 == C"),
 "Q1.1_D": Q("Bức tranh như một trò chơi tìm kiếm. Bạn muốn bắt đầu tìm ở đâu?", [
   ("Ở chỗ nổi bật nhất", "Tấm áo xanh ở giữa là chỗ dễ thấy nhất.", b("BRANCH_2A")),
   ("Ở trên các mái nhà", "Trên mái nhà cũng có những chi tiết bất ngờ.", b("BRANCH_2B")),
   ("Ở giữa đám đông", "Giữa sân làng là nơi nhiều chi tiết nhất.", b("BRANCH_2C")),
   ("Ở bên bờ nước", "Phía bờ sông cũng có nhiều câu chuyện nhỏ.", b("BRANCH_2D")),
 ], fb="Mỗi góc của bức tranh đều giấu một vài bí mật.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác chua chát thường đến khi ta nhận ra điều không hay. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ở cặp vợ chồng giữa tranh", "Cặp vợ chồng ở giữa có vẻ không hạnh phúc lắm.", b("BRANCH_2A")),
   ("Ở những gương mặt ngây ngô", "Nhiều gương mặt trông ngây ra, như không biết mình đang làm gì.", b("BRANCH_2C")),
   ("Ở sự thừa thãi", "Có người sống trong thừa thãi, có người làm việc vô ích.", b("BRANCH_2B")),
   ("Ở cả ngôi làng", "Cả ngôi làng như một tấm gương phản chiếu thói đời.", b("BRANCH_2E")),
 ], fb="Đằng sau tiếng cười, bức tranh có những lời nhắc rất nghiêm túc.", condition="Q1 == E"),
 "Q1.1_F": Q("Một ngôi làng rất đời thường, mà người trong làng lại làm những việc lạ. Bạn muốn nhìn kỹ điều gì?", [
   ("Những ngôi nhà và mái nhà", "Mình cùng nhìn những ngôi nhà phía trên bên trái nhé.", b("BRANCH_2B")),
   ("Người dân trong làng", "Mình cùng nhìn khoảng sân đông người nhé.", b("BRANCH_2C")),
   ("Phong cảnh xa", "Mình cùng nhìn dòng sông và biển nhé.", b("BRANCH_2D")),
   ("Cách bố trí ngôi làng", "Mình cùng lùi lại nhìn bố cục nhé.", b("BRANCH_2E")),
 ], fb="Một ngôi làng quen thuộc là sân khấu cho những điều không quen thuộc.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Tấm áo xanh ở giữa", "Mình cùng nhìn cặp vợ chồng và tấm áo xanh nhé.", b("BRANCH_2A")),
   ("Những mái nhà", "Mình cùng nhìn mái nhà lợp bánh nhé.", b("BRANCH_2B")),
   ("Khoảng sân đông người", "Mình cùng nhìn quảng trường giữa làng nhé.", b("BRANCH_2C")),
   ("Phía bờ nước", "Mình cùng nhìn dòng sông và biển xa nhé.", b("BRANCH_2D")),
   ("Toàn cảnh", "Mình cùng lùi lại nhìn cả ngôi làng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn chỗ giữa tranh, nơi một người phụ nữ áo đỏ khoác tấm áo xanh cho một người đàn ông nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Màu xanh nổi bật", "Tấm áo xanh là mảng xanh sáng nhất giữa ngôi làng màu nâu.", q("Q2A.2_A")),
   ("Người đàn ông chống gậy", "Người đàn ông có vẻ lớn tuổi, chống gậy, đầu hơi cúi.", q("Q2A.2_B")),
   ("Người phụ nữ áo đỏ", "Người phụ nữ khoác áo cho chồng, nét mặt khó đoán.", q("Q2A.2_C")),
   ("Cử chỉ khoác áo", "Một cử chỉ như chăm sóc mà cũng như che đậy.", q("Q2A.2_A")),
 ], fb="Tấm áo xanh là trung tâm và cũng là tên gốc của bức tranh."),
 "Q2A.2_A": Q("Bạn thử nghĩ: một người khoác áo cho người khác, thường là để làm gì?", [
   ("Để giữ ấm, chăm sóc", "Một cử chỉ quan tâm quen thuộc.", None),
   ("Để che đậy điều gì", "Khoác áo cũng có thể là che giấu.", None),
   ("Để tôn vinh", "Như khoác áo choàng cho một người được kính trọng.", None),
 ], fb="Một cử chỉ quen thuộc có thể mang những nghĩa rất khác nhau.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Trong tranh này, mỗi hình ảnh là một câu nói theo nghĩa đen. Bạn đoán câu 'khoác áo xanh cho chồng' có thể mang nghĩa gì?", [
   ("Vợ chăm sóc chồng", "Một cách đọc dễ chịu nhất.", None),
   ("Vợ lừa dối chồng", "Một cách đọc chua chát hơn, che mắt người chồng.", None),
   ("Chồng được tôn vinh", "Áo khoác như một phần thưởng.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, ngôn ngữ đã thay đổi nhiều qua năm thế kỷ.", None),
 ], fb="Đoán nghĩa một câu tục ngữ từ hình vẽ là trò chơi mà bức tranh mời bạn tham gia.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi tấm áo xanh có nghĩa gì", "C3")),
 "Q2A.4_A": Q("Tấm áo xanh được đặt ở chính giữa, dù cả bức tranh có rất nhiều câu khác. Bạn nghĩ vì sao?", [
   ("Vì đó là câu quan trọng nhất", "Câu tục ngữ trung tâm như tên của cả bức tranh.", None),
   ("Vì màu xanh dễ nhìn", "Một mảng màu sáng ở giữa giúp mắt có chỗ dừng.", None),
   ("Vì nó nói về sự lừa dối", "Có lẽ lừa dối là thói xấu được nhấn mạnh nhất.", None),
 ], fb="Chọn hình gì đặt ở giữa là chọn điều muốn người xem nhớ nhất.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi tên gốc của bức tranh", "C2")),
 "Q2A.2_B": Q("Bạn thử nhìn người đàn ông: chống gậy, đầu hơi cúi, để người khác khoác áo cho mình. Ông trông thế nào?", [
   ("Già yếu", "Gậy chống và dáng cúi gợi một người lớn tuổi.", None),
   ("Không biết gì", "Như ông không nhận ra chuyện gì đang xảy ra.", None),
   ("Cam chịu", "Như đã quen với việc bị người khác quyết định thay.", None),
 ], fb="Dáng người là manh mối quan trọng để đọc vai trò nhân vật.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu ông là người bị lừa, bạn cảm thấy thế nào về ông?", [
   ("Thương ông", "Một người già không hay biết, thật đáng thương.", None),
   ("Buồn cười", "Bức tranh vốn để cười những người khờ.", None),
   ("Không chắc", "Mình chưa đủ manh mối để đánh giá.", None),
 ], fb="Bruegel vừa để ta cười, vừa để ta thương những nhân vật của ông.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Quanh cặp vợ chồng, những người khác vẫn đang bận việc của mình. Bạn có thấy ai để ý tới chuyện của họ không?", [
   ("Không ai để ý", "Mỗi người chìm trong sự ngớ ngẩn của riêng mình, chẳng ai nhìn ai.", None),
   ("Có vài người liếc nhìn", "Tinh mắt đấy, thử tìm xem ai đang hướng về phía giữa.", None),
   ("Mình chưa nhìn kỹ", "Thử nhìn những người đứng sát quanh tấm áo xanh nhé.", None),
 ], fb="Một ngôi làng đông người mà không ai thấy ai là một lời nhận xét rất sâu về con người.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Người phụ nữ áo đỏ đang khoác áo cho chồng. Bạn đọc thấy gì trên dáng của bà?", [
   ("Ân cần", "Một cử chỉ chăm sóc của người vợ.", None),
   ("Lén lút", "Như đang làm một việc không muốn ai thấy.", None),
   ("Dứt khoát", "Như bà mới là người quyết định mọi thứ.", None),
 ], fb="Cùng một dáng người có thể đọc thành nhiều thái độ khác nhau.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Ngay phía trên cặp vợ chồng, có một người đang mang một cái giỏ đi ra ngoài trời. Bạn thử đoán người ấy đang làm gì?", [
   ("Mang ánh sáng đi chỗ khác", "Như đang cố mang ánh sáng ban ngày trong một cái giỏ.", None),
   ("Đi chợ", "Một việc rất bình thường, như đi chợ.", None),
   ("Mình không tìm thấy", "Thử nhìn ngay phía trên người đàn ông khoác áo xanh nhé.", None),
 ], fb="Việc làm vô ích là một thói ngớ ngẩn mà bức tranh rất hay chế giễu.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người mang giỏ đang làm gì", "C6")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn lên góc trên bên trái nhé, nơi có những ngôi nhà và mái nhà rất lạ. Điều gì thu hút bạn đầu tiên?", [
   ("Những chiếc bánh trên mái", "Một mái nhà được lợp bằng những chiếc bánh tròn vàng.", q("Q2B.2_A")),
   ("Những người trên mái nhà", "Có người đang ngồi hay làm gì đó trên mái nhà.", q("Q2B.2_B")),
   ("Những ô cửa sổ", "Qua các ô cửa sổ cũng có người đang làm những việc lạ.", q("Q2B.2_B")),
   ("Cách các ngôi nhà chồng lên nhau", "Những ngôi nhà như dựng sát vào nhau, cao thấp lộn xộn.", q("Q2B.2_C")),
 ], fb="Góc trên bên trái giấu những hình ảnh rất bất ngờ."),
 "Q2B.2_A": Q("Bạn thử nhìn kỹ những chiếc bánh tròn trên mái. Một mái nhà lợp bằng bánh gợi cho bạn điều gì?", [
   ("Sự giàu có, thừa thãi", "Giàu tới mức dùng bánh để lợp nhà.", None),
   ("Sự lãng phí", "Đồ ăn được dùng vào việc chẳng cần thiết.", None),
   ("Một giấc mơ", "Như trong truyện cổ tích về xứ sở đầy bánh kẹo.", None),
 ], fb="Mái nhà lợp bánh là một hình ảnh vừa vui vừa có chút châm biếm.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi mái nhà lợp bánh nghĩa là gì", "C5")),
 "Q2B.3_A": Q("Tiếng Việt có câu nào gợi sự thừa thãi giống như mái nhà lợp bánh không, theo bạn?", [
   ("Có, mình nghĩ ra một câu", "Mỗi ngôn ngữ đều có những câu nói về sự dư dả.", None),
   ("Không nghĩ ra", "Không sao, mỗi nền văn hóa có những hình ảnh rất riêng.", None),
   ("Mình thấy giống 'tiền nhiều như nước'", "Một liên tưởng hay: hình ảnh khác nhưng ý nghĩa gần nhau.", None),
 ], fb="So sánh tục ngữ giữa các ngôn ngữ là cách thấy con người ở đâu cũng nghĩ giống nhau.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử tìm những người đang ở trên mái nhà hay bên cửa sổ. Họ đang làm gì, theo bạn?", [
   ("Những việc rất vô lý", "Trên cao mà làm những việc chẳng ai làm.", None),
   ("Rình xem người khác", "Có người như đang nhìn trộm xuống dưới.", None),
   ("Mình không tìm thấy", "Những hình người trên mái khá nhỏ, thử phóng to góc trên nhé.", None),
 ], fb="Các ngôi nhà như những sân khấu nhỏ, mỗi ô cửa một vở kịch.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Nếu mỗi ô cửa sổ là một câu tục ngữ, bạn nghĩ cả ngôi nhà giống như gì?", [
   ("Một cuốn sách", "Mỗi ô cửa như một trang sách.", None),
   ("Một câu đố", "Mỗi ô cửa là một câu hỏi cho người xem.", None),
   ("Một xã hội thu nhỏ", "Mỗi người một việc, như một cộng đồng nhỏ.", None),
 ], fb="Bức tranh như một cuốn từ điển hình ảnh của cả một thời đại.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Những ngôi nhà dựng sát nhau, mái này chồng mái kia. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Chật chội", "Ngôi làng như không còn chỗ trống.", None),
   ("Nhộn nhịp", "Một ngôi làng đông đúc, sống động.", None),
   ("Lộn xộn", "Không theo trật tự nào, như chính những việc làm trong tranh.", None),
 ], fb="Cách xây dựng không gian cũng góp phần vào câu chuyện.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn khoảng sân giữa làng, nơi đông người nhất nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người húc đầu vào tường", "Ở góc dưới bên trái có một người như đang lao đầu vào một bức tường.", q("Q2C.2_A")),
   ("Người xén lông con vật", "Có người đang xén lông một con cừu, cạnh đó có người xén lông một con lợn.", q("Q2C.2_B")),
   ("Những gương mặt ngây ngô", "Nhiều người có gương mặt ngây ra, như không biết mình đang làm gì.", q("Q2C.2_C")),
   ("Người mặc giáp", "Có người mặc áo giáp, cầm vũ khí, như sẵn sàng đánh nhau.", q("Q2C.2_A")),
 ], fb="Khoảng sân giữa làng là nơi tập trung nhiều câu tục ngữ nhất."),
 "Q2C.2_A": Q("Bạn thử tìm người đang húc đầu vào tường. Hình ảnh ấy gợi cho bạn câu nói nào?", [
   ("Cố làm điều không thể", "Lao đầu vào tường là làm một việc chắc chắn thất bại.", None),
   ("Cứng đầu", "Một người cố chấp, không chịu nghe ai.", None),
   ("Mình không tìm thấy", "Thử nhìn góc dưới bên trái nhé.", None),
 ], fb="Có những câu tục ngữ của bức tranh vẫn còn được dùng tới hôm nay.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi có câu nào còn dùng", "C4")),
 "Q2C.3_A": Q("Tiếng Việt cũng có những câu gần nghĩa với 'húc đầu vào tường'. Bạn nghĩ ra câu nào không?", [
   ("Có, mình nghĩ ra", "Con người ở đâu cũng có những câu chê sự cố chấp.", None),
   ("Không nghĩ ra", "Không sao, mỗi ngôn ngữ có cách nói riêng.", None),
   ("'Châu chấu đá xe'", "Một liên tưởng rất hay: cùng nói về việc làm vượt sức mình.", None),
 ], fb="Tục ngữ của các dân tộc thường gặp nhau ở những bài học chung.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Bạn thử nhìn hai người ngồi cạnh nhau: một người xén lông cừu, một người xén lông lợn. Bạn thấy ai được lợi hơn?", [
   ("Người xén lông cừu", "Lông cừu thì có ích, lông lợn thì gần như chẳng được gì.", None),
   ("Người xén lông lợn", "Có lẽ ông ta đang làm một việc vô ích.", None),
   ("Không ai cả", "Với bạn, cả hai chỉ đang làm việc của mình.", None),
 ], fb="Một hình ảnh nhỏ có thể chứa cả một bài học về sự bất công.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về người xén lông cừu", "C7")),
 "Q2C.3_B": Q("Có người cho rằng một hình ảnh trong tranh có thể ứng với hai câu tục ngữ khác nhau. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Một hình hai nghĩa làm bức tranh càng giống câu đố.", None),
   ("Hơi rối", "Một hình một nghĩa thì dễ hiểu hơn.", None),
   ("Có lẽ là tình cờ", "Có thể họa sĩ không cố ý như vậy.", None),
 ], fb="Những hình ảnh nhiều nghĩa là niềm vui của người thích giải đố.", d=b("BRANCH_3B")),
 "Q2C.2_C": Q("Nhiều người trong làng có gương mặt ngây ra, mắt mở to, miệng hé. Bạn nghĩ họa sĩ muốn nói gì qua những gương mặt ấy?", [
   ("Họ đang làm việc ngớ ngẩn", "Gương mặt ngây ngô hợp với những việc làm vô lý.", None),
   ("Họ không biết mình sai", "Như những người làm điều dại dột mà không hay biết.", None),
   ("Họ là những người bình thường", "Ai cũng có lúc ngớ ngẩn như vậy.", None),
 ], fb="Những gương mặt ngây ra là cách Bruegel vẽ những người khờ dại.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về những gương mặt ngây ngô", "C2")),
 "Q2C.3_C": Q("Nếu nhìn lâu, bạn có thấy mình trong một nhân vật nào giữa sân làng không?", [
   ("Có, mình cũng từng như vậy", "Thừa nhận điều ấy cũng là một cách bức tranh chạm tới mình.", None),
   ("Không, mình chỉ đứng xem", "Đứng ngoài để cười cũng là cách nhiều người xem tranh này.", None),
   ("Có lẽ ai cũng có lúc như vậy", "Bức tranh như tấm gương cho mọi người.", None),
 ], fb="Bức tranh cười người, nhưng cũng là để người xem tự soi lại mình.", d=q("Q2C.4_C")),
 "Q2C.4_C": Q("Nếu được chọn một việc làm ngớ ngẩn trong sân làng để khuyên người ấy dừng lại, bạn chọn việc nào?", [
   ("Húc đầu vào tường", "Lời khuyên dành cho người cố chấp: hãy tìm một cánh cửa.", None),
   ("Xén lông con lợn", "Lời khuyên dành cho người làm việc vô ích: hãy chọn việc có ích.", None),
   ("Tất cả mọi người", "Có lẽ cả làng cần dừng lại để nhìn mình.", None),
   ("Không ai cả", "Có khi để mọi người tự nhận ra lại hay hơn.", None),
 ], fb="Muốn khuyên ai đó là dấu hiệu bạn đã đứng vào trong câu chuyện của bức tranh.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn sang bên phải, phía dòng sông, những con thuyền và biển xa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người trong dòng nước", "Có người đang ở dưới nước, như đang bơi.", q("Q2D.2_A")),
   ("Những con thuyền", "Thuyền buồm trên sông và ra tới biển xa.", q("Q2D.2_B")),
   ("Mặt trời và biển xa", "Phía chân trời có mặt trời và một vùng biển rộng.", q("Q2D.2_B")),
   ("Những người bên bờ", "Bên bờ nước có những người làm những việc lạ.", q("Q2D.2_C")),
 ], fb="Phía bờ nước mở ra một khoảng thoáng sau ngôi làng đông đúc."),
 "Q2D.2_A": Q("Bạn thử tìm người đang ở dưới nước. Nếu người ấy đang bơi ngược dòng, câu ấy gợi bạn điều gì?", [
   ("Làm việc khó, trái số đông", "Bơi ngược dòng là đi ngược lại với mọi người.", None),
   ("Cố chấp", "Không chịu thuận theo hoàn cảnh.", None),
   ("Dũng cảm", "Dám làm điều khác số đông cũng là một sự can đảm.", None),
 ], fb="Có những câu tục ngữ ngày nay mang nghĩa tốt hơn ngày xưa.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về câu bơi ngược dòng", "C4")),
 "Q2D.3_A": Q("Ngày nay 'bơi ngược dòng' thường được hiểu là dám khác biệt. Bạn nghĩ người thời Bruegel có hiểu như vậy không?", [
   ("Có lẽ không", "Trong một bức tranh về thói ngớ ngẩn, có lẽ đó là lời chê.", None),
   ("Có lẽ có", "Có thể ý nghĩa ấy đã có từ xưa.", None),
   ("Mình không chắc", "Nghĩa của tục ngữ thay đổi theo thời gian, khó biết chắc.", None),
 ], fb="Nghĩa của tục ngữ có thể thay đổi theo thời gian.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Phía xa là biển rộng, thuyền buồm và mặt trời. Khoảng xa ấy khác gì so với ngôi làng phía trước?", [
   ("Yên tĩnh hơn", "Không có những việc làm ngớ ngẩn, chỉ có trời và nước.", None),
   ("Rộng lớn hơn", "Thế giới ngoài làng rộng hơn rất nhiều.", None),
   ("Không khác mấy", "Với bạn, những con thuyền cũng có thể đang kể chuyện.", None),
 ], fb="Khoảng xa là nơi mắt người xem được nghỉ ngơi.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ngôi làng đông đúc ở gần, biển rộng ở xa. Bạn nghĩ sự đối lập ấy nói gì?", [
   ("Thế giới rộng, con người thì nhỏ nhen", "Những thói xấu nhỏ bé trước một thế giới bao la.", None),
   ("Có một lối thoát", "Biển xa như một nơi để thoát khỏi sự ồn ào.", None),
   ("Chỉ là phong cảnh", "Với bạn, đó là cách để bức tranh có chiều sâu.", None),
 ], fb="Phong cảnh xa có thể là một lời bình luận thầm lặng về cảnh gần.", d=q("Q2D.4_B")),
 "Q2D.4_B": Q("Nếu bạn là người trên một con thuyền ngoài khơi, nhìn ngược vào ngôi làng, bạn sẽ thấy nó thế nào?", [
   ("Một ngôi làng nhỏ bé", "Từ xa, mọi sự ồn ào đều thu lại rất nhỏ.", None),
   ("Một nơi buồn cười", "Từ xa, những việc làm ngớ ngẩn càng thấy rõ.", None),
   ("Một nơi muốn quay về", "Dù lộn xộn, đó vẫn là quê nhà của ai đó.", None),
 ], fb="Đổi chỗ đứng là cách thấy ngôi làng bằng con mắt khác.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bên bờ nước có những người đang làm những việc lạ. Bạn thử tìm một việc và đoán nghĩa của nó?", [
   ("Mình tìm thấy một việc vô lý", "Bên bờ nước có không ít việc làm ngớ ngẩn.", None),
   ("Mình thấy người ngồi câu cá", "Câu cá cũng có thể là một câu tục ngữ, tùy cách câu.", None),
   ("Mình không tìm thấy", "Phần này khá nhỏ, thử phóng to phía bờ sông nhé.", None),
 ], fb="Mỗi góc nhỏ của bức tranh đều là một câu đố nhỏ.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết thêm các câu tục ngữ", b("BRANCH_3D"))),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn toàn cảnh ngôi làng nhé. Bạn thấy ngôi làng được vẽ từ góc nhìn nào?", [
   ("Từ trên cao nhìn xuống", "Như người xem đứng trên một ngọn đồi hay một tòa tháp.", None),
   ("Ngang tầm mắt", "Như đứng giữa làng mà nhìn.", None),
   ("Lẫn lộn nhiều góc", "Mỗi phần như được nhìn từ một góc khác.", None),
 ], fb="Góc nhìn từ trên cao giúp thấy được rất nhiều câu chuyện cùng lúc.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Nâu đất của nhà cửa", "Màu nâu chiếm phần lớn bức tranh.", None),
   ("Đỏ của quần áo", "Những đốm đỏ rải rác khắp ngôi làng.", None),
   ("Xanh của tấm áo và biển", "Màu xanh xuất hiện ở giữa và ở phía xa.", None),
   ("Xanh lá của cây cỏ", "Màu xanh lá ở rìa làng và bờ sông.", None),
 ], fb="Những đốm màu rải đều giúp mắt người xem đi khắp bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời và biển xa", "Phía xa là mảng sáng nhất bức tranh.", q("Q2E.3_A")),
   ("Tấm áo xanh ở giữa", "Tấm áo xanh nổi bật giữa ngôi làng.", q("Q2E.3_B")),
   ("Sân làng", "Khoảng sân giữa làng được chiếu sáng đều.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn các mái nhà nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu đều lên cả ngôi làng, gần như không có bóng tối sâu. Điều đó làm bức tranh trông thế nào?", [
   ("Rõ ràng, dễ nhìn", "Mọi chi tiết đều được thấy rõ.", None),
   ("Như ban ngày đời thường", "Một ngày bình thường ở một ngôi làng bình thường.", None),
   ("Không có gì được giấu", "Mọi thói xấu đều phơi ra dưới ánh sáng.", None),
 ], fb="Ánh sáng đều giúp người xem đọc được từng câu chuyện nhỏ.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Tấm áo xanh là màu sáng nổi bật giữa ngôi làng màu nâu. Bạn thấy nó làm gì cho bức tranh?", [
   ("Tạo một tâm điểm", "Một chỗ để mắt người xem bắt đầu.", None),
   ("Như một dấu hiệu", "Một dấu hiệu nhắc về tên của bức tranh.", None),
   ("Cân bằng màu sắc", "Một mảng xanh giữa bức tranh nhiều màu nâu đỏ.", None),
 ], fb="Một mảng màu nổi bật là cách họa sĩ chỉ chỗ cho người xem.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn các mái nhà: một số nghiêng, một số như sắp đổ. Bạn thấy ngôi làng có vững chãi không?", [
   ("Không, mọi thứ như xiêu vẹo", "Những mái nhà nghiêng như cũng đang lộn xộn.", None),
   ("Có, vẫn là một ngôi làng bình thường", "Với bạn, ngôi làng vẫn đứng vững.", None),
   ("Mình chưa để ý", "Thử nhìn các mái nhà phía trên nhé.", None),
 ], fb="Một ngôi làng xiêu vẹo có thể là hình ảnh của một thế giới lộn xộn.", d=q("Q2E.4")),
 "Q2E.4": Q("Hàng chục câu chuyện xảy ra cùng lúc trong một khung tranh. Bạn thấy họa sĩ có giữ được trật tự không?", [
   ("Có, mọi thứ vẫn rõ ràng", "Dù đông đúc, mỗi câu chuyện vẫn có chỗ riêng.", None),
   ("Không, rất hỗn loạn", "Như chính một thế giới đang lộn xộn.", None),
   ("Hỗn loạn mà vẫn có trật tự", "Một sự hỗn loạn được sắp đặt rất khéo.", None),
 ], fb="Sắp xếp được một trăm câu chuyện trong một khung tranh là một kỳ công bố cục.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Tấm áo xanh ở giữa và những người ngớ ngẩn trên sân làng. Bạn thấy họ cùng kể chuyện gì về con người?",
   "Nếu tấm áo xanh được đặt ở góc tranh, bạn nghĩ mắt mình sẽ bắt đầu nhìn từ đâu?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Trên mái nhà là sự thừa thãi, dưới sân là những việc vô ích. Bạn thấy hai tầng ấy nói với nhau điều gì?",
   "Nếu mái nhà được lợp ngói bình thường, bạn nghĩ có ai nhận ra một câu tục ngữ ở đó không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Sân làng đông đúc, biển xa yên tĩnh. Bạn muốn ở chỗ nào hơn, và vì sao?",
   "Nếu cả bức tranh chỉ có ngôi làng mà không có biển xa, bạn nghĩ nó có trở nên ngột ngạt không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Tấm áo xanh nói về sự lừa dối, mái nhà lợp bánh nói về sự thừa thãi. Bạn thấy thói xấu nào đáng chê hơn?",
   "Nếu bạn được thêm một câu tục ngữ tiếng Việt vào ngôi làng, bạn sẽ vẽ câu nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Ánh sáng chiếu đều lên cả sân làng. Bạn thấy ánh sáng ấy giúp gì cho việc tìm tục ngữ?",
   "Nếu bức tranh tối và nhiều bóng, bạn nghĩ người xem còn tìm được bao nhiêu câu?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Biển xa sáng nhất, ngôi làng đông nhất. Bạn thấy mắt mình đi từ đâu tới đâu khi xem tranh?",
   "Nếu ngôi làng được vẽ từ ngang tầm mắt, bạn nghĩ mình còn thấy được biển xa không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Khi nhìn những việc làm trong ngôi làng, bạn cảm thấy thế nào?", [
   ("Buồn cười", "Nhiều việc làm vô lý đến mức khó nhịn cười.", q("Q3A.2_A")),
   ("Chua chát", "Đằng sau tiếng cười là những thói xấu thật của con người.", q("Q3A.2_B")),
   ("Thương cảm", "Những gương mặt ngây ngô cũng làm mình thấy thương.", q("Q3A.2_C")),
   ("Tò mò", "Mình muốn biết thêm ý nghĩa của từng hình.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Vừa cười vừa suy nghĩ.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Tiếng cười trước bức tranh này là tiếng cười chế giễu hay tiếng cười thông cảm, theo bạn?", [
   ("Chế giễu", "Cười những người ngớ ngẩn trong làng.", None),
   ("Thông cảm", "Cười vì thấy mình cũng có lúc như vậy.", None),
   ("Cả hai", "Tiếng cười có thể vừa chê vừa thương.", None),
 ], fb="Tiếng cười trong tranh Bruegel thường có nhiều lớp.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự chua chát hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở chuyện vợ chồng", "Sự lừa dối ngay giữa làng.", None),
   ("Ở những việc vô ích", "Con người làm bao nhiêu việc chẳng đi tới đâu.", None),
   ("Ở sự lãng phí", "Có người thừa thãi tới mức lợp nhà bằng bánh.", None),
 ], fb="Sự chua chát là mặt kia của tiếng cười.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự thương cảm hướng về ai, theo bạn?", [
   ("Người đàn ông bị lừa", "Một người già không hay biết.", None),
   ("Những người làm việc vô ích", "Họ cố gắng mà chẳng được gì.", None),
   ("Cả ngôi làng", "Mọi người đều đang sống trong sự ngớ ngẩn của mình.", None),
 ], fb="Thương cảm là một cách nhìn tranh rất nhân hậu.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự thương cảm ấy rõ hơn. Đó là chi tiết nào?", [
   ("Cây gậy của ông lão", "Cây gậy làm ông trông yếu đuối, dễ bị lừa.", q("Q3A.4")),
   ("Những gương mặt ngây ra", "Họ không biết mình đang làm điều dại dột.", q("Q3A.4")),
   ("Cả ngôi làng xiêu vẹo", "Một thế giới lộn xộn mà không ai sửa, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự tò mò của bạn hướng về điều gì nhất?", [
   ("Ý nghĩa của từng hình", "Muốn biết mỗi hình là câu tục ngữ nào.", None),
   ("Lý do họa sĩ vẽ tranh này", "Muốn biết vì sao lại vẽ cả trăm câu tục ngữ.", None),
   ("Những câu giống tiếng Việt", "Muốn so sánh với tục ngữ của mình.", None),
 ], fb="Sự tò mò là cách bức tranh này giữ người xem lại lâu nhất.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Vừa cười vừa suy nghĩ, bạn thấy cảm xúc nào mạnh hơn?", [
   ("Tiếng cười", "Bức tranh trước hết là vui.", None),
   ("Sự suy nghĩ", "Cười xong mới thấy những điều đáng suy ngẫm.", None),
   ("Ngang nhau", "Cả hai cùng có mặt, không bên nào lấn át.", None),
 ], fb="Một bức tranh vừa làm cười vừa làm nghĩ là một bức tranh khéo.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại tấm áo xanh", "Mình cùng quay lại tấm áo xanh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Tự đi giải đố", "Mình cùng thử đoán tục ngữ nhé.", b("BRANCH_3B")),
   ("Thế giới lộn ngược", "Mình cùng nghĩ về ngôi làng đảo ngược nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một kho tri thức. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Ngôn ngữ của một thời", "Cả trăm câu tục ngữ được lưu giữ bằng hình.", None),
   ("Những thói xấu muôn đời", "Những điều con người vẫn làm tới hôm nay.", None),
   ("Một ngôi làng sống động", "Đời sống thôn quê của năm trăm năm trước.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Tiếng cười trước sự vô lý là điều nhiều người chia sẻ.", None),
   ("Có lẽ khác", "Mỗi người sẽ tìm ra những câu tục ngữ khác nhau.", None),
   ("Người nói tiếng Hà Lan sẽ thấy nhiều hơn", "Một nhận xét tinh: ngôn ngữ mở ra nhiều tầng nghĩa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh không ghi chữ nào, người xem phải tự đoán từng câu tục ngữ. Bạn cảm thấy mình đang ở vai trò nào?", [
   ("Một người giải đố", "Mỗi hình là một câu đố, mình là người tìm lời giải.", q("Q3B.2_A")),
   ("Một người khách lạ", "Không biết tiếng Hà Lan, mình như người lạ ở ngôi làng.", q("Q3B.2_B")),
   ("Một người đứng xem cười", "Chỉ đứng xem và cười những việc lạ.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Bức tranh này biến người xem thành người chơi.", **trig("Người dùng hỏi vì sao tranh không ghi chữ", "C9")),
 "Q3B.2_A": Q("Là người giải đố, bạn thích nhất câu đố nào đã gặp trong tranh?", [
   ("Tấm áo xanh", "Câu đố trung tâm của bức tranh.", None),
   ("Mái nhà lợp bánh", "Câu đố vui nhất, dễ nhớ nhất.", None),
   ("Người xén lông", "Câu đố có hai lời giải.", None),
   ("Người húc đầu vào tường", "Câu đố còn dùng tới hôm nay.", None),
 ], fb="Câu đố mình thích nói lên mình thích kiểu suy nghĩ nào.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là người không biết tiếng Hà Lan, bạn vẫn đoán được câu nào không?", [
   ("Có, một vài câu", "Nhiều câu dùng hình ảnh mà ai cũng hiểu.", None),
   ("Không, khó quá", "Không sao, nhiều câu ngay cả người Hà Lan ngày nay cũng khó hiểu.", None),
   ("Mình đoán theo tiếng Việt", "Một cách rất hay: tìm câu tương tự trong tiếng mình.", None),
 ], fb="Hình ảnh có thể vượt qua rào cản ngôn ngữ, nhưng không phải lúc nào cũng vậy.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu chỉ đứng xem cười, bạn nghĩ mình có bỏ lỡ điều gì không?", [
   ("Có, bỏ lỡ ý nghĩa", "Đằng sau tiếng cười là những bài học.", None),
   ("Không, cười là đủ", "Với bạn, niềm vui là giá trị của bức tranh.", None),
   ("Có lẽ cả hai đều được", "Mỗi người xem tranh theo cách mình muốn.", None),
 ], fb="Bức tranh này có thể đọc ở nhiều tầng, và tầng nào cũng có giá trị.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một người dân trong làng có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Bạn đoán được tôi là câu nào không?", "Một lời thách đố rất hợp với bức tranh.", None),
   ("Bạn cũng giống tôi thôi", "Một lời nhắc rằng ai cũng có lúc ngớ ngẩn.", None),
   ("Mình không đoán được", "Không sao, mỗi người dân trong làng là một bí ẩn nhỏ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng mỗi hình trong tranh đều có một dòng chữ ghi tên câu tục ngữ. Trải nghiệm xem tranh của bạn sẽ thay đổi thế nào?", [
   ("Dễ hiểu hơn nhưng kém thú vị", "Không còn gì để đoán, không còn niềm vui tìm ra.", None),
   ("Học được nhiều hơn", "Có chữ ghi rõ thì biết thêm nhiều câu.", None),
   ("Bức tranh sẽ rối mắt", "Hàng trăm dòng chữ sẽ làm hỏng hình ảnh.", None),
 ], fb="Tưởng tượng một cách trình bày khác giúp thấy lựa chọn của họa sĩ.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh còn được gọi là 'Thế giới lộn ngược'. Bạn thấy ngôi làng này đảo ngược ở những điểm nào?", [
   ("Việc làm trái lẽ thường", "Ai cũng làm những việc ngược với lẽ thường.", q("Q3C.2_A")),
   ("Đồ vật dùng sai chỗ", "Bánh để lợp nhà, giỏ để đựng ánh sáng.", q("Q3C.2_B")),
   ("Người khôn hóa dại", "Mọi người đều trông như những người khờ.", q("Q3C.2_C")),
 ], fb="Một thế giới lộn ngược là tấm gương phóng đại của thế giới thật."),
 "Q3C.2_A": Q("Bạn có thấy thế giới hôm nay cũng có những việc làm trái lẽ thường như trong tranh không?", [
   ("Có, rất nhiều", "Những thói xấu trong tranh vẫn còn tới hôm nay.", None),
   ("Có, nhưng kiểu khác", "Mỗi thời có những sự ngớ ngẩn riêng.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Đồ vật bị dùng sai chỗ khiến bạn nghĩ tới điều gì trong đời sống?", [
   ("Sự lãng phí", "Dùng sai đồ vật là lãng phí chúng.", None),
   ("Sự vô lý", "Làm mà không nghĩ tới mục đích.", None),
   ("Sự sáng tạo", "Có khi dùng sai chỗ lại thành ra mới lạ.", None),
 ], fb="Một đồ vật dùng sai chỗ có thể là bài học, cũng có thể là trò đùa.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu mọi người trong làng đều trông như người khờ, bạn nghĩ ai là người khôn?", [
   ("Người họa sĩ", "Người đứng ngoài vẽ lại tất cả.", None),
   ("Người xem tranh", "Người nhìn thấy sự ngớ ngẩn của người khác.", None),
   ("Không ai cả", "Có lẽ ai cũng có lúc khờ dại.", None),
 ], fb="Câu hỏi ai khôn ai dại có thể quay lại hỏi chính người xem.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về ý nghĩa thói điên rồ", "C2")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về ngôi làng như một thế giới lộn ngược. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Một bức tranh vui giờ có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Những thói xấu trong tranh cũng có ở quanh mình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại sân làng", "Mình cùng quay lại quảng trường giữa làng nhé.", b("BRANCH_2C")),
 ], fb="Nhìn một bức tranh vui bằng con mắt nghiêm túc thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh có bao nhiêu câu tục ngữ?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Tên gốc của bức tranh là gì?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Những câu nào ngày nay còn dùng?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Những việc làm ngớ ngẩn có nghĩa gì?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Vì sao thời ấy vẽ tục ngữ?", "", q("Q3D.2_E"), {"context": ["C8", "C9"]}),
   ("Bức tranh ở đâu, có bản sao không?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Khoảng một trăm hai mươi sáu câu tục ngữ trong một bức tranh. Bạn đã tìm thấy bao nhiêu câu trong hành trình này?", [
   ("Vài câu", "Vài câu đã đủ để thấy sự phong phú của bức tranh.", S4),
   ("Khá nhiều", "Bạn đã là một người giải đố rất chăm chỉ.", S4),
   ("Mình muốn tìm thêm", "Mình cùng quay lại sân làng nhé.", b("BRANCH_2C")),
 ], fb="Không ai tìm hết được mọi câu chỉ trong một lần xem."),
 "Q3D.2_B": Q("Biết tên gốc là 'Tấm áo choàng xanh' hay 'Sự điên rồ của thế gian', bạn thấy tên nào hợp hơn?", [
   ("Tấm áo choàng xanh", "Một tên gọi ngắn, gợi tò mò.", S4),
   ("Sự điên rồ của thế gian", "Một tên gọi nói rõ ý nghĩa của cả bức tranh.", S4),
   ("Mình muốn nhìn lại tấm áo xanh", "Mình cùng quay lại tấm áo xanh nhé.", b("BRANCH_2A")),
 ], fb="Tên gọi của một bức tranh là cánh cửa đầu tiên dẫn vào ý nghĩa của nó."),
 "Q3D.2_C": Q("Một số câu vẫn còn dùng sau gần năm trăm năm. Bạn nghĩ vì sao có những câu sống lâu như vậy?", [
   ("Vì hình ảnh dễ nhớ", "Một hình ảnh rõ ràng thì truyền đời dễ hơn.", None),
   ("Vì con người không thay đổi nhiều", "Thói xấu xưa và nay vẫn giống nhau.", None),
   ("Vì chúng đúng", "Những bài học đúng thì sống lâu.", None),
 ], fb="Những câu tục ngữ sống lâu là những câu chạm tới điều chung của con người.", d=S4),
 "Q3D.2_D": Q("Lấp ao khi bê đã chết, mang ánh sáng trong giỏ. Tiếng Việt có câu nào gần nghĩa không, theo bạn?", [
   ("'Mất bò mới lo làm chuồng'", "Một câu rất gần với chuyện lấp ao sau khi bê chết.", S4),
   ("'Dã tràng xe cát'", "Một câu gần với việc làm vô ích.", S4),
   ("Mình chưa nghĩ ra", "Không sao, mình cùng nhìn lại sân làng nhé.", b("BRANCH_2C")),
 ], fb="Tục ngữ của các dân tộc thường gặp nhau ở những bài học chung."),
 "Q3D.2_E": Q("Thời ấy, tục ngữ được in thành sách, khắc thành tranh. Bạn thấy ngày nay chúng ta lưu giữ tục ngữ bằng cách nào?", [
   ("Sách giáo khoa", "Tục ngữ vẫn được học trong trường.", S4),
   ("Mạng xã hội", "Những câu nói mới cũng lan truyền như tục ngữ.", S4),
   ("Lời ông bà", "Tục ngữ sống nhiều nhất trong lời nói hằng ngày.", S4),
 ], fb="Mỗi thời đại có cách lưu giữ lời ăn tiếng nói riêng."),
 "Q3D.2_F": Q("Con trai họa sĩ đã chép bức tranh ít nhất mười sáu lần. Bạn nghĩ vì sao nó được chép nhiều như vậy?", [
   ("Vì người ta rất thích", "Một bức tranh vui và thông minh thì ai cũng muốn có.", S4),
   ("Vì có thể bán được", "Chép tranh nổi tiếng cũng là một nghề.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Một bức tranh được chép nhiều là một bức tranh được yêu thích."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại ngôi làng qua mắt ai?", [
   ("Qua mắt ông lão khoác áo xanh", "Nhìn từ đó, ngôi làng là nơi mình không biết ai đang lừa mình.", None),
   ("Qua mắt người húc đầu vào tường", "Nhìn từ đó, bức tường là thứ duy nhất mình thấy.", None),
   ("Qua mắt một người ngồi trên mái", "Nhìn từ đó, cả ngôi làng là một vở hài kịch.", None),
   ("Qua mắt người họa sĩ", "Nhìn từ đó, mọi người là những câu chuyện cần ghi lại.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn ngôi làng qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một ngôi làng khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Tục ngữ tiếng Việt mình biết", "Hiểu biết về ngôn ngữ của mình là một chìa khóa tốt.", None),
   ("Thông tin mình đã đọc", "Thông tin giúp mình nhìn rõ hơn những gì có trên tranh.", None),
   ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Tấm áo xanh là câu đố trung tâm, và bạn đã dừng lại đúng chỗ ấy.",
  "Mái nhà lợp bánh là hình ảnh vui nhất, bạn có con mắt tinh nghịch.",
  "Sân làng là nơi dày đặc tục ngữ nhất, bạn đã kiên nhẫn đi tìm.",
  "Dòng sông và biển xa là chỗ nhiều người lướt qua.",
  "Bạn nhớ cách cả trăm câu chuyện được sắp xếp, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
