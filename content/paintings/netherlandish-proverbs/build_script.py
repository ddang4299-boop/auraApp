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
   ("Vui nhộn, buồn cười", "Bạn thấy sự vui nhộn: nhiều người đang làm những việc vô lý đến mức khó nhịn cười.", q("Q1.1_A")),
   ("Hỗn loạn, rối mắt", "Bạn để ý sự đông đúc: hàng chục người, mỗi người một việc, không ai giống ai.", q("Q1.1_B")),
   ("Kỳ lạ, như một giấc mơ", "Bạn thấy ngôi làng như một giấc mơ, nơi những việc làm không giống đời thường chút nào.", q("Q1.1_C")),
   ("Muốn đi tìm từng chi tiết", "Bạn muốn đi tìm, và bức tranh quả thật giống một trò chơi tìm kiếm khổng lồ.", q("Q1.1_D")),
   ("Hơi buồn, hơi chua chát", "Nhiều người cũng thấy vậy: đằng sau tiếng cười là những thói xấu của con người.", q("Q1.1_E")),
   ("Như một ngôi làng thật", "Bạn thấy một ngôi làng rất đời thường: nhà cửa, quán xá, con vật, người qua lại.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng góc nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự vui nhộn thường đến từ những việc làm vô lý. Bạn thấy việc làm nào buồn cười nhất?", [
   ("Ai đó húc đầu vào tường", "Bạn chọn người như đang lao đầu vào một bức tường, một việc làm rất khó hiểu.", b("BRANCH_2C")),
   ("Những chiếc bánh trên mái nhà", "Bạn chọn mái nhà được lợp bằng những chiếc bánh tròn, ai lại lợp nhà như vậy.", b("BRANCH_2B")),
   ("Người khoác áo cho người khác", "Bạn chọn người phụ nữ ở giữa đang khoác tấm áo xanh cho một ông lão.", b("BRANCH_2A")),
   ("Những người bên bờ nước", "Bạn chọn những người bên bờ nước: ở mép sông phía phải, mỗi người lại đang làm một việc rất lạ.", b("BRANCH_2D")),
 ], fb="Mình cùng đi tìm những trò cười trong ngôi làng nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Khi bức tranh quá đông, cách tốt nhất là chọn một chỗ để bắt đầu. Bạn muốn bắt đầu từ đâu?", [
   ("Từ chính giữa", "Bạn chọn bắt đầu từ chính giữa: tấm áo xanh khoác trên vai một ông lão nổi bật giữa sân làng.", b("BRANCH_2A")),
   ("Từ góc trên bên trái", "Bạn chọn góc trên bên trái: những mái nhà ở đó được lợp bằng một thứ rất lạ, không phải ngói.", b("BRANCH_2B")),
   ("Từ khoảng sân đông người", "Bạn chọn khoảng sân giữa làng, nơi có rất nhiều người, mỗi người một việc.", b("BRANCH_2C")),
   ("Từ phía xa bên phải", "Bạn chọn phía xa bên phải: dòng sông, những con thuyền buồm và vùng biển mở ra tới chân trời.", b("BRANCH_2D")),
 ], fb="Bắt đầu từ một chỗ giúp bức tranh đông người trở nên dễ đọc hơn.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác kỳ lạ đến từ những điều không giống đời thường. Bạn thấy điều gì kỳ lạ nhất?", [
   ("Bánh trên mái nhà", "Bạn thấy kỳ lạ nhất là những chiếc bánh trên mái nhà, xếp thành hàng như ngói.", b("BRANCH_2B")),
   ("Tấm áo xanh", "Bạn thấy tấm áo xanh kỳ lạ: một người phụ nữ khoác nó lên vai người đàn ông ngay giữa làng.", b("BRANCH_2A")),
   ("Những việc làm vô ích", "Bạn thấy những việc làm vô ích: ai cũng hì hục, mà chẳng việc nào mang lại kết quả gì.", b("BRANCH_2C")),
   ("Cách mọi thứ được sắp xếp", "Bạn thấy mọi thứ như chất chồng lên nhau, không theo luật xa gần quen thuộc.", b("BRANCH_2E"), CL),
 ], fb="Điều kỳ lạ là cánh cửa dẫn vào ý nghĩa của bức tranh này.", condition="Q1 == C"),
 "Q1.1_D": Q("Bức tranh như một trò chơi tìm kiếm. Bạn muốn bắt đầu tìm ở đâu?", [
   ("Ở chỗ nổi bật nhất", "Bạn muốn bắt đầu ở chỗ dễ thấy nhất: tấm áo xanh ngay giữa tranh, giữa bao mảng nâu và đỏ.", b("BRANCH_2A")),
   ("Ở trên các mái nhà", "Bạn muốn tìm trên các mái nhà: có người ngồi trên mái, có mái được lợp bằng thứ rất lạ.", b("BRANCH_2B")),
   ("Ở giữa đám đông", "Bạn muốn tìm giữa sân làng: chỗ dày đặc người nhất, mỗi góc nhỏ là một câu chuyện riêng.", b("BRANCH_2C")),
   ("Ở bên bờ nước", "Bạn muốn tìm bên bờ nước: có người dưới nước, có người trên thuyền, nhiều câu chuyện nhỏ.", b("BRANCH_2D")),
 ], fb="Mỗi góc của bức tranh đều giấu một vài bí mật.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác chua chát thường đến khi ta nhận ra điều không hay. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ở cặp vợ chồng giữa tranh", "Bạn thấy sự chua chát ở cặp vợ chồng giữa tranh, trông không hạnh phúc lắm.", b("BRANCH_2A")),
   ("Ở những gương mặt ngây ngô", "Bạn thấy sự chua chát ở những gương mặt: mắt mở to, miệng hé, như không biết mình đang làm gì.", b("BRANCH_2C")),
   ("Ở sự thừa thãi", "Bạn thấy sự chua chát ở sự thừa thãi: có người sống quá dư dả, có người làm việc vô ích.", b("BRANCH_2B")),
   ("Ở cả ngôi làng", "Bạn thấy sự chua chát ở cả ngôi làng: như một tấm gương lớn phản chiếu thói đời của con người.", b("BRANCH_2E")),
 ], fb="Đằng sau tiếng cười, bức tranh có những lời nhắc rất nghiêm túc.", condition="Q1 == E"),
 "Q1.1_F": Q("Một ngôi làng rất đời thường, mà người trong làng lại làm những việc lạ. Bạn muốn nhìn kỹ điều gì?", [
   ("Những ngôi nhà và mái nhà", "Bạn chọn những ngôi nhà, mình cùng nhìn các mái nhà phía trên bên trái nhé.", b("BRANCH_2B")),
   ("Người dân trong làng", "Bạn chọn người dân trong làng, mình cùng nhìn khoảng sân đông người nhé.", b("BRANCH_2C")),
   ("Phong cảnh xa", "Bạn chọn phong cảnh xa: mình cùng nhìn dòng sông, những con thuyền và vùng biển bên phải nhé.", b("BRANCH_2D")),
   ("Cách bố trí ngôi làng", "Bạn muốn xem cách bố trí: mình cùng lùi lại nhìn nhà cửa, sân làng và bờ sông xếp ra sao nhé.", b("BRANCH_2E")),
 ], fb="Một ngôi làng quen thuộc là sân khấu cho những điều không quen thuộc.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Tấm áo xanh ở giữa", "Bạn chọn tấm áo xanh: mình cùng nhìn gần cặp vợ chồng ngay chính giữa ngôi làng nhé.", b("BRANCH_2A")),
   ("Những mái nhà", "Bạn chọn những mái nhà: mình cùng nhìn gần mái nhà lạ ở góc trên bên trái nhé.", b("BRANCH_2B")),
   ("Khoảng sân đông người", "Bạn chọn khoảng sân đông người, mình cùng nhìn quảng trường giữa làng nhé.", b("BRANCH_2C")),
   ("Phía bờ nước", "Bạn chọn phía bờ nước: mình cùng nhìn gần dòng sông, thuyền buồm và vùng biển xa nhé.", b("BRANCH_2D")),
   ("Toàn cảnh", "Bạn muốn nhìn toàn cảnh: mình cùng lùi lại, xem cả ngôi làng được xếp thế nào trong khung nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn chỗ giữa tranh, nơi một người phụ nữ áo đỏ khoác tấm áo xanh cho một người đàn ông nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Màu xanh nổi bật", "Bạn để ý tấm áo xanh, mảng xanh sáng nhất giữa một ngôi làng toàn màu nâu.", q("Q2A.2_A")),
   ("Người đàn ông chống gậy", "Bạn để ý người đàn ông chống gậy, dáng lớn tuổi, đầu hơi cúi dưới tấm áo.", q("Q2A.2_B")),
   ("Người phụ nữ áo đỏ", "Bạn để ý người phụ nữ áo đỏ đang khoác áo cho chồng, nét mặt khó đoán.", q("Q2A.2_C")),
   ("Cử chỉ khoác áo", "Bạn để ý cử chỉ khoác áo: hai tay người vợ phủ tấm áo xanh lên vai chồng, vừa như chăm sóc vừa như che đậy.", q("Q2A.2_A")),
 ], fb="Tấm áo xanh là trung tâm và cũng là tên gốc của bức tranh."),
 "Q2A.2_A": Q("Bạn thử nghĩ: một người khoác áo cho người khác, thường là để làm gì?", [
   ("Để giữ ấm, chăm sóc", "Bạn nghĩ tới việc giữ ấm, chăm sóc, một cử chỉ quan tâm rất quen thuộc.", None),
   ("Để che đậy điều gì", "Bạn nghĩ tới việc che đậy, vì khoác áo lên người khác cũng có thể là che mắt họ.", None),
   ("Để tôn vinh", "Bạn nghĩ tới sự tôn vinh, như khoác áo choàng cho một người được kính trọng.", None),
 ], fb="Một cử chỉ quen thuộc có thể mang những nghĩa rất khác nhau.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Trong tranh này, mỗi hình ảnh là một câu nói theo nghĩa đen. Bạn đoán câu 'khoác áo xanh cho chồng' có thể mang nghĩa gì?", [
   ("Vợ chăm sóc chồng", "Bạn đọc ra cách hiểu dễ chịu nhất: người vợ ân cần khoác áo cho chồng, như sợ ông bị lạnh.", None),
   ("Vợ lừa dối chồng", "Bạn đọc ra một cách hiểu chua chát: tấm áo xanh phủ lên vai, như để che mắt người chồng.", None),
   ("Chồng được tôn vinh", "Bạn đọc tấm áo như một phần thưởng: màu xanh rực rỡ khoác lên vai người được tôn vinh.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, nghĩa của những câu nói cũ đôi khi rất xa với ngày nay.", None),
 ], fb="Đoán nghĩa một câu tục ngữ từ hình vẽ là trò chơi mà bức tranh mời bạn tham gia.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi tấm áo xanh có nghĩa gì", "C3")),
 "Q2A.4_A": Q("Tấm áo xanh được đặt ở chính giữa, dù cả bức tranh có rất nhiều câu khác. Bạn nghĩ vì sao?", [
   ("Vì đó là câu quan trọng nhất", "Bạn nghĩ đó là câu quan trọng nhất: đặt ngay chính giữa, như cái tên của cả bức tranh.", None),
   ("Vì màu xanh dễ nhìn", "Bạn thấy một mảng màu sáng ở giữa giúp mắt có chỗ dừng giữa một ngôi làng rối mắt.", None),
   ("Vì nó nói về sự lừa dối", "Bạn nghĩ có lẽ lừa dối là thói xấu được nhấn mạnh nhất, nên được đặt vào giữa.", None),
 ], fb="Chọn hình gì đặt ở giữa là chọn điều muốn người xem nhớ nhất.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi tên gốc của bức tranh", "C2")),
 "Q2A.2_B": Q("Bạn thử nhìn người đàn ông: chống gậy, đầu hơi cúi, để người khác khoác áo cho mình. Ông trông thế nào?", [
   ("Già yếu", "Bạn thấy ông già yếu: chiếc gậy chống và dáng lưng hơi cúi gợi một người đã lớn tuổi.", None),
   ("Không biết gì", "Bạn thấy ông như không biết gì, không nhận ra chuyện đang xảy ra quanh mình.", None),
   ("Cam chịu", "Bạn thấy ông cam chịu: đứng yên để người khác khoác áo cho, như đã quen để vợ quyết định thay.", None),
 ], fb="Dáng người là manh mối quan trọng để đọc vai trò nhân vật.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu ông là người bị lừa, bạn cảm thấy thế nào về ông?", [
   ("Thương ông", "Bạn thấy thương ông: một người già chống gậy, đứng giữa làng mà không hay biết gì.", None),
   ("Buồn cười", "Bạn thấy buồn cười, vì cả ngôi làng này dường như được vẽ ra để cười những người khờ.", None),
   ("Không chắc", "Bạn chưa muốn đánh giá: một tấm áo và một chiếc gậy chưa đủ manh mối để biết ông là người thế nào.", None),
 ], fb="Bruegel vừa để ta cười, vừa để ta thương những nhân vật của ông.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Quanh cặp vợ chồng, những người khác vẫn đang bận việc của mình. Bạn có thấy ai để ý tới chuyện của họ không?", [
   ("Không ai để ý", "Bạn thấy không ai để ý: mỗi người chìm trong việc của riêng mình, chẳng ai nhìn ai.", None),
   ("Có vài người liếc nhìn", "Bạn thấy có vài người liếc nhìn; bạn thử tìm xem ai đang hướng mắt về phía giữa nhé.", None),
   ("Mình chưa nhìn kỹ", "Chưa nhìn kỹ cũng không sao: bạn thử nhìn những người đứng sát quanh tấm áo xanh, xem họ quay về đâu nhé.", None),
 ], fb="Một ngôi làng đông người mà không ai thấy ai là một lời nhận xét rất sâu về con người.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Người phụ nữ áo đỏ đang khoác áo cho chồng. Bạn đọc thấy gì trên dáng của bà?", [
   ("Ân cần", "Bạn đọc thấy sự ân cần: hai tay người vợ nâng tấm áo nhẹ nhàng lên vai chồng.", None),
   ("Lén lút", "Bạn đọc thấy sự lén lút, như bà đang làm một việc không muốn ai thấy.", None),
   ("Dứt khoát", "Bạn đọc thấy sự dứt khoát: dáng bà vươn tới, tay đặt chắc, như bà mới là người quyết định mọi thứ.", None),
 ], fb="Cùng một dáng người có thể đọc thành nhiều thái độ khác nhau.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Mình đã phóng to góc ngay phía trên cặp vợ chồng trên màn hình rồi đó: có một người đang ôm một cái giỏ lớn đi ra ngoài trời. Bạn thử đoán người ấy đang làm gì?", [
   ("Mang ánh sáng đi chỗ khác", "Bạn đoán người ấy đang cố mang ánh sáng ban ngày đi trong một cái giỏ, một việc vô ích.", None),
   ("Đi chợ", "Bạn đoán người ấy đi chợ: ôm một cái giỏ lớn ra khỏi nhà, một việc rất bình thường giữa làng.", None),
   ("Mình không tìm thấy", "Không sao, bạn thử nhìn ngay phía trên người đàn ông khoác áo xanh nhé.", None),
 ], fb="Việc làm vô ích là một thói ngớ ngẩn mà bức tranh rất hay chế giễu.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người mang giỏ đang làm gì", "C6")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn lên góc trên bên trái nhé, nơi có những ngôi nhà và mái nhà rất lạ. Điều gì thu hút bạn đầu tiên?", [
   ("Những chiếc bánh trên mái", "Bạn để ý mái nhà được lợp bằng những chiếc bánh tròn vàng, xếp như ngói.", q("Q2B.2_A")),
   ("Những người trên mái nhà", "Bạn để ý những người trên mái nhà: có người ngồi, có người cúi, như đang làm gì đó ở chỗ không ai lên.", q("Q2B.2_B")),
   ("Những ô cửa sổ", "Bạn để ý những ô cửa sổ: qua mỗi ô cửa cũng có người đang làm một việc lạ của riêng mình.", q("Q2B.2_B")),
   ("Cách các ngôi nhà chồng lên nhau", "Bạn để ý cách các ngôi nhà chồng lên nhau: dựng sát, cao thấp lộn xộn, mái này đè lên mái kia.", q("Q2B.2_C")),
 ], fb="Góc trên bên trái giấu những hình ảnh rất bất ngờ."),
 "Q2B.2_A": Q("Mình đã phóng to mái nhà góc trên bên trái trên màn hình rồi đó. Bạn thử nhìn kỹ những chiếc bánh tròn trên mái. Một mái nhà lợp bằng bánh gợi cho bạn điều gì?", [
   ("Sự giàu có, thừa thãi", "Bạn đọc ra sự giàu có thừa thãi: dư dả tới mức lấy bánh lợp nhà thay cho ngói.", None),
   ("Sự lãng phí", "Bạn đọc ra sự lãng phí: những chiếc bánh để ăn lại bị đem lên lợp mái, phơi mưa phơi nắng.", None),
   ("Một giấc mơ", "Bạn thấy một giấc mơ: một xứ sở cổ tích nơi mái nhà cũng làm bằng bánh, ăn mãi không hết.", None),
 ], fb="Mái nhà lợp bánh là một hình ảnh vừa vui vừa có chút châm biếm.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi mái nhà lợp bánh nghĩa là gì", "C5")),
 "Q2B.3_A": Q("Tiếng Việt có câu nào gợi sự thừa thãi giống như mái nhà lợp bánh không, theo bạn?", [
   ("Có, mình nghĩ ra một câu", "Bạn nghĩ ra một câu, và quả thật ngôn ngữ nào cũng có những câu nói về sự dư dả.", None),
   ("Không nghĩ ra", "Không nghĩ ra cũng không sao, mỗi nền văn hóa có những hình ảnh rất riêng.", None),
   ("Mình thấy giống 'tiền nhiều như nước'", "Bạn nghĩ tới \"tiền nhiều như nước\": một hình ảnh khác hẳn, mà cùng nói về sự dư thừa.", None),
 ], fb="So sánh tục ngữ giữa các ngôn ngữ là cách thấy con người ở đâu cũng nghĩ giống nhau.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử tìm những người đang ở trên mái nhà hay bên cửa sổ. Họ đang làm gì, theo bạn?", [
   ("Những việc rất vô lý", "Bạn thấy họ làm những việc rất vô lý, ở trên cao mà làm việc chẳng ai làm.", None),
   ("Rình xem người khác", "Bạn thấy có người rình xem: một gương mặt ló ra ở ô cửa, nhìn trộm xuống những người bên dưới.", None),
   ("Mình không tìm thấy", "Không sao, những hình người trên mái khá nhỏ; bạn thử phóng to góc trên bên trái nhé.", None),
 ], fb="Các ngôi nhà như những sân khấu nhỏ, mỗi ô cửa một vở kịch.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Nếu mỗi ô cửa sổ là một câu tục ngữ, bạn nghĩ cả ngôi nhà giống như gì?", [
   ("Một cuốn sách", "Bạn thấy ngôi nhà như một cuốn sách: mỗi ô cửa là một trang, mỗi trang một câu chuyện.", None),
   ("Một câu đố", "Bạn thấy ngôi nhà như một câu đố, mỗi ô cửa là một câu hỏi cho người xem.", None),
   ("Một xã hội thu nhỏ", "Bạn thấy một xã hội thu nhỏ: trong một ngôi nhà, mỗi người ở mỗi ô cửa làm một việc riêng.", None),
 ], fb="Bức tranh như một cuốn từ điển hình ảnh của cả một thời đại.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Những ngôi nhà dựng sát nhau, mái này chồng mái kia. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Chật chội", "Bạn thấy sự chật chội: nhà dựng sát nhau, mái chồng lên mái, ngôi làng không còn một chỗ trống.", None),
   ("Nhộn nhịp", "Bạn thấy sự nhộn nhịp: nhà cửa san sát, người ở khắp nơi, một ngôi làng đông đúc đầy sức sống.", None),
   ("Lộn xộn", "Bạn thấy sự lộn xộn, không theo trật tự nào, như chính những việc làm trong tranh.", None),
 ], fb="Cách xây dựng không gian cũng góp phần vào câu chuyện.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Mình đã phóng to những ô cửa của ngôi nhà góc trái trên màn hình rồi đó. Bạn thấy những người ở cửa sổ đang làm gì?", [
   ("Thò người ra ngoài", "Bạn để ý một người chồm hẳn ra khỏi khung cửa, như sắp rơi xuống sân.", None),
   ("Làm một việc vô lý", "Bạn thấy họ đang loay hoay với những đồ vật lạ, như mỗi ô cửa là một trò đùa riêng.", None),
   ("Nhìn xuống người bên dưới", "Bạn đọc họ như những người hàng xóm tò mò, đứng trên cao nhìn xuống cả ngôi làng.", None),
   ("Mình không chắc", "Không sao, những ô cửa khá nhỏ: bạn thử nhìn từng ô một, từ trên xuống dưới nhé.", None),
 ], fb="Mỗi ô cửa trong ngôi làng có thể giấu một câu chuyện nhỏ của riêng nó.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn khoảng sân giữa làng, nơi đông người nhất nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người húc đầu vào tường", "Bạn để ý người ở góc dưới bên trái như đang lao đầu vào một bức tường.", q("Q2C.2_A")),
   ("Người xén lông con vật", "Bạn để ý người xén lông: một người xén lông cừu, ngay cạnh đó một người khác xén lông một con lợn.", q("Q2C.2_B")),
   ("Những gương mặt ngây ngô", "Bạn để ý những gương mặt: mắt mở to, miệng hé, nhiều người như không biết mình đang làm gì.", q("Q2C.2_C")),
   ("Người mặc giáp", "Bạn để ý người mặc áo giáp: tay cầm vũ khí, đứng giữa sân làng như sẵn sàng đánh nhau.", q("Q2C.2_A")),
 ], fb="Khoảng sân giữa làng là nơi tập trung nhiều câu tục ngữ nhất."),
 "Q2C.2_A": Q("Mình đã phóng to góc dưới bên trái trên màn hình rồi đó. Bạn thử tìm người đang húc đầu vào cột. Hình ảnh ấy gợi cho bạn câu nói nào?", [
   ("Cố làm điều không thể", "Bạn thấy một việc làm không thể: lao đầu vào tường, càng cố càng đau mà chẳng đi tới đâu.", None),
   ("Cứng đầu", "Bạn thấy sự cứng đầu: một người cúi đầu húc mãi vào cột, không chịu nghe ai, không chịu dừng.", None),
   ("Mình không tìm thấy", "Không sao, hình khá nhỏ: bạn thử nhìn góc dưới bên trái, gần mép tranh, tìm một người cúi đầu nhé.", None),
 ], fb="Có những câu tục ngữ của bức tranh vẫn còn được dùng tới hôm nay.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi có câu nào còn dùng", "C4")),
 "Q2C.3_A": Q("Tiếng Việt cũng có những câu gần nghĩa với 'húc đầu vào tường'. Bạn nghĩ ra câu nào không?", [
   ("Có, mình nghĩ ra", "Bạn nghĩ ra một câu, và quả thật ở đâu cũng có những câu chê sự cố chấp.", None),
   ("Không nghĩ ra", "Không nghĩ ra cũng không sao: mỗi ngôn ngữ có cách nói riêng, có khi chỉ cần hiểu hình ảnh là đủ.", None),
   ("'Châu chấu đá xe'", "Bạn nghĩ tới \"châu chấu đá xe\": cũng như húc đầu vào tường, nói về việc làm vượt quá sức mình.", None),
 ], fb="Tục ngữ của các dân tộc thường gặp nhau ở những bài học chung.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Mình đã phóng to hai người ngồi cạnh nhau trên màn hình rồi đó: một người xén lông cừu, một người xén lông lợn. Bạn thấy ai được lợi hơn?", [
   ("Người xén lông cừu", "Bạn thấy người xén lông cừu được lợi, vì lông cừu có ích còn lông lợn gần như chẳng được gì.", None),
   ("Người xén lông lợn", "Bạn thấy người xén lông lợn làm việc vô ích: lông lợn ngắn và cứng, xén mãi cũng chẳng được gì.", None),
   ("Không ai cả", "Bạn thấy không ai lợi hơn: hai người ngồi cạnh nhau, mỗi người cặm cụi với con vật của mình.", None),
 ], fb="Một hình ảnh nhỏ có thể chứa cả một bài học về sự bất công.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về người xén lông cừu", "C7")),
 "Q2C.3_B": Q("Có người cho rằng một hình ảnh trong tranh có thể ứng với hai câu tục ngữ khác nhau. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Bạn thấy một hình hai nghĩa làm bức tranh càng giống câu đố, càng nhìn càng có thêm lời giải.", None),
   ("Hơi rối", "Bạn thấy hơi rối: một hình mang một nghĩa thì dễ hiểu, hai nghĩa thì không biết chọn cái nào.", None),
   ("Có lẽ là tình cờ", "Bạn nghĩ đó có thể là tình cờ: một hình gợi hai câu nói mà người vẽ không hề cố ý như vậy.", None),
 ], fb="Những hình ảnh nhiều nghĩa là niềm vui của người thích giải đố.", d=b("BRANCH_3B")),
 "Q2C.2_C": Q("Nhiều người trong làng có gương mặt ngây ra, mắt mở to, miệng hé. Bạn nghĩ họa sĩ muốn nói gì qua những gương mặt ấy?", [
   ("Họ đang làm việc ngớ ngẩn", "Bạn thấy gương mặt hợp với việc làm: mắt ngây ra, miệng hé, đúng dáng của người làm điều vô lý.", None),
   ("Họ không biết mình sai", "Bạn thấy họ không biết mình sai: những gương mặt bình thản, chẳng ai nhận ra mình đang dại dột.", None),
   ("Họ là những người bình thường", "Bạn thấy họ là những người bình thường, ai cũng có lúc ngớ ngẩn như vậy.", None),
 ], fb="Những gương mặt ngây ra là cách Bruegel vẽ những người khờ dại.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về những gương mặt ngây ngô", "C2")),
 "Q2C.3_C": Q("Nếu nhìn lâu, bạn có thấy mình trong một nhân vật nào giữa sân làng không?", [
   ("Có, mình cũng từng như vậy", "Bạn thừa nhận mình cũng từng như vậy, và đó là lúc bức tranh chạm tới mình.", None),
   ("Không, mình chỉ đứng xem", "Bạn đứng ngoài để xem và cười, một cách nhiều người vẫn xem bức tranh này.", None),
   ("Có lẽ ai cũng có lúc như vậy", "Bạn thấy bức tranh như tấm gương: ai cũng có lúc như một người trong làng.", None),
 ], fb="Bức tranh cười người, nhưng cũng là để người xem tự soi lại mình.", d=q("Q2C.4_C")),
 "Q2C.4_C": Q("Nếu được chọn một việc làm ngớ ngẩn trong sân làng để khuyên người ấy dừng lại, bạn chọn việc nào?", [
   ("Húc đầu vào tường", "Bạn chọn người húc đầu vào tường, và lời khuyên cho người ấy là hãy tìm một cánh cửa.", None),
   ("Xén lông con lợn", "Bạn chọn người xén lông lợn, và lời khuyên là hãy chọn một việc có ích hơn.", None),
   ("Tất cả mọi người", "Bạn chọn khuyên tất cả: cả sân làng đều đang làm việc lạ, có lẽ ai cũng cần dừng lại nhìn mình.", None),
   ("Không ai cả", "Bạn không khuyên ai: có khi để mỗi người tự nhận ra việc mình làm lại hay hơn lời khuyên.", None),
 ], fb="Muốn khuyên ai đó là dấu hiệu bạn đã đứng vào trong câu chuyện của bức tranh.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn sang bên phải, phía dòng sông, những con thuyền và biển xa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người trong dòng nước", "Bạn để ý người dưới nước: chỉ ló đầu và tay lên khỏi mặt sông, như đang bơi giữa dòng.", q("Q2D.2_A")),
   ("Những con thuyền", "Bạn để ý những con thuyền: cánh buồm căng trên sông, có chiếc đã ra tận vùng biển xa.", q("Q2D.2_B")),
   ("Mặt trời và biển xa", "Bạn để ý chân trời: phía xa có mặt trời và một vùng biển rộng, sáng hơn hẳn ngôi làng.", q("Q2D.2_B")),
   ("Những người bên bờ", "Bạn để ý những người bên bờ: ngồi, đứng sát mép nước, mỗi người làm một việc lạ.", q("Q2D.2_C")),
 ], fb="Phía bờ nước mở ra một khoảng thoáng sau ngôi làng đông đúc."),
 "Q2D.2_A": Q("Bạn thử tìm người đang ở dưới nước. Nếu người ấy đang bơi ngược dòng, câu ấy gợi bạn điều gì?", [
   ("Làm việc khó, trái số đông", "Bạn đọc ra việc làm trái số đông: bơi ngược dòng là chọn con đường khó, đi ngược lại mọi người.", None),
   ("Cố chấp", "Bạn đọc ra sự cố chấp: dòng nước chảy một hướng mà người ấy nhất định bơi hướng kia.", None),
   ("Dũng cảm", "Bạn đọc ra sự dũng cảm: dám bơi ngược dòng là dám làm điều khác hẳn số đông.", None),
 ], fb="Có những câu tục ngữ ngày nay mang nghĩa tốt hơn ngày xưa.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về câu bơi ngược dòng", "C4")),
 "Q2D.3_A": Q("Ngày nay 'bơi ngược dòng' thường được hiểu là dám khác biệt. Bạn nghĩ người xem cách đây gần năm trăm năm có hiểu như vậy không?", [
   ("Có lẽ không", "Bạn nghĩ có lẽ không: trong một ngôi làng đầy việc ngớ ngẩn, đó có thể là một lời chê.", None),
   ("Có lẽ có", "Bạn nghĩ có lẽ có: ý nghĩa dám khác biệt có thể đã nằm trong câu nói ấy từ rất xưa.", None),
   ("Mình không chắc", "Bạn chưa chắc: nghĩa của một câu nói có thể đổi theo thời gian, xưa chê thì nay lại khen.", None),
 ], fb="Nghĩa của tục ngữ có thể thay đổi theo thời gian.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Phía xa là biển rộng, thuyền buồm và mặt trời. Khoảng xa ấy khác gì so với ngôi làng phía trước?", [
   ("Yên tĩnh hơn", "Bạn thấy phía xa yên tĩnh hơn, không có việc ngớ ngẩn nào, chỉ có trời và nước.", None),
   ("Rộng lớn hơn", "Bạn thấy sự rộng lớn: biển mở ra tới chân trời, thế giới ngoài làng rộng hơn rất nhiều.", None),
   ("Không khác mấy", "Bạn thấy không khác mấy: những con thuyền và người bên bờ ở xa cũng đang kể những câu chuyện riêng.", None),
 ], fb="Khoảng xa là nơi mắt người xem được nghỉ ngơi.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ngôi làng đông đúc ở gần, biển rộng ở xa. Bạn nghĩ sự đối lập ấy nói gì?", [
   ("Thế giới rộng, con người thì nhỏ nhen", "Bạn thấy những thói xấu nhỏ bé: cả ngôi làng chen chúc trở nên nhỏ nhen trước một vùng biển bao la.", None),
   ("Có một lối thoát", "Bạn thấy một lối thoát: biển xa và cánh buồm như con đường ra khỏi sự ồn ào của ngôi làng.", None),
   ("Chỉ là phong cảnh", "Bạn thấy chiều sâu: từ sân làng gần, qua dòng sông, ra tới biển xa, bức tranh có lớp lớp không gian.", None),
 ], fb="Phong cảnh xa có thể là một lời bình luận thầm lặng về cảnh gần.", d=q("Q2D.4_B")),
 "Q2D.4_B": Q("Nếu bạn là người trên một con thuyền ngoài khơi, nhìn ngược vào ngôi làng, bạn sẽ thấy nó thế nào?", [
   ("Một ngôi làng nhỏ bé", "Bạn thấy ngôi làng nhỏ bé: từ ngoài khơi nhìn vào, mọi sự ồn ào đều thu lại rất nhỏ.", None),
   ("Một nơi buồn cười", "Bạn thấy một nơi buồn cười: đứng xa nhìn vào, những việc làm ngớ ngẩn càng hiện ra rõ hơn.", None),
   ("Một nơi muốn quay về", "Bạn thấy một nơi muốn quay về: dù lộn xộn, đó vẫn là nhà, nơi người ngoài khơi mong cập bến.", None),
 ], fb="Đổi chỗ đứng là cách thấy ngôi làng bằng con mắt khác.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bên bờ nước có những người đang làm những việc lạ. Bạn thử tìm một việc và đoán nghĩa của nó?", [
   ("Mình tìm thấy một việc vô lý", "Bạn tìm thấy một việc vô lý, và bên bờ nước còn không ít việc như vậy.", None),
   ("Mình thấy người ngồi câu cá", "Bạn thấy người ngồi câu cá, và câu cá cũng có thể là một câu nói, tùy cách câu.", None),
   ("Mình không tìm thấy", "Không sao, phần này khá nhỏ; bạn thử phóng to phía bờ sông bên phải nhé.", None),
 ], fb="Mỗi góc nhỏ của bức tranh đều là một câu đố nhỏ.", d=q("Q2D.3_C"),
    **cond("Người dùng muốn biết thêm các câu tục ngữ", b("BRANCH_3D"))),
 "Q2D.3_C": Q("Mình đã phóng to cả vùng bờ sông bên phải trên màn hình rồi đó. Nhìn gần, nơi ấy có còn yên bình như lúc nhìn từ xa không?", [
   ("Không, cũng đầy việc lạ", "Bạn thấy bên bờ nước cũng chen chúc những người làm việc lạ, chẳng kém gì giữa làng.", None),
   ("Vẫn yên hơn giữa làng", "Bạn để ý cây xanh và mặt nước làm góc này thoáng hơn, dù vẫn có người qua lại.", None),
   ("Có một đám cháy", "Bạn để ý ngọn lửa bốc lên ở một mái nhà, một chi tiết dữ dội giữa cảnh tưởng yên ả.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn từ mép nước lên tới những mái nhà phía trên nhé.", None),
 ], fb="Nhìn gần một góc tưởng yên bình đôi khi lại thấy cả một câu chuyện khác.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn toàn cảnh ngôi làng nhé. Bạn thấy ngôi làng được vẽ từ góc nhìn nào?", [
   ("Từ trên cao nhìn xuống", "Bạn thấy ngôi làng được nhìn từ trên cao, như người xem đứng trên một ngọn đồi.", None),
   ("Ngang tầm mắt", "Bạn thấy ngôi làng như được nhìn ngang tầm mắt, như đang đứng giữa làng.", None),
   ("Lẫn lộn nhiều góc", "Bạn để ý nhiều góc nhìn lẫn lộn: có phần như nhìn từ trên cao, có phần như đứng ngang tầm người.", None),
 ], fb="Góc nhìn từ trên cao giúp thấy được rất nhiều câu chuyện cùng lúc.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Nâu đất của nhà cửa", "Bạn để ý màu nâu đất: nhà cửa, mái, tường gỗ phủ gần hết bức tranh bằng một tông ấm.", None),
   ("Đỏ của quần áo", "Bạn để ý những đốm đỏ: áo đỏ, mũ đỏ rải rác khắp ngôi làng, kéo mắt đi từ góc này sang góc khác.", None),
   ("Xanh của tấm áo và biển", "Bạn để ý màu xanh: tấm áo ở giữa làng và vùng biển phía xa, hai mảng xanh nối hai đầu bức tranh.", None),
   ("Xanh lá của cây cỏ", "Bạn để ý xanh lá: cây cỏ ở rìa làng và dọc bờ sông, làm dịu đi màu nâu của nhà cửa.", None),
 ], fb="Những đốm màu rải đều giúp mắt người xem đi khắp bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che cả ngôi làng, chỉ để lại góc biển và bầu trời phía trên bên phải trên màn hình. Khi chỉ còn góc ấy, bạn còn thấy sự ồn ào không?", [
   ("Yên hẳn lại", "Bạn thấy chỉ còn trời, nước và con thuyền, cả tiếng ồn của ngôi làng như tắt đi.", None),
   ("Vẫn có chuyện xảy ra", "Bạn để ý ngay cả ở góc xa vẫn có người, có lửa, có những việc làm nhỏ.", None),
   ("Như một bức tranh khác", "Bạn thấy góc biển ấy tách riêng ra như một bức phong cảnh, khác hẳn phần còn lại.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn con thuyền rồi nhìn những mái nhà gần mép, so cảm giác nhé.", None),
 ], fb="Che phần đông đúc đi giúp mình thấy góc xa đang làm gì cho cả bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời và biển xa", "Bạn tìm thấy bầu trời và biển: mảng sáng nhất nằm ở góc trên bên phải, phía chân trời.", q("Q2E.3_A")),
   ("Tấm áo xanh ở giữa", "Bạn tìm thấy tấm áo xanh: một mảng màu sáng nổi bật giữa sân làng nâu và đỏ.", q("Q2E.3_B")),
   ("Sân làng", "Bạn tìm thấy sân làng: khoảng đất giữa nhà cửa được chiếu sáng đều, mọi người hiện ra rõ.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn các mái nhà và bầu trời nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu đều lên cả ngôi làng, gần như không có bóng tối sâu. Điều đó làm bức tranh trông thế nào?", [
   ("Rõ ràng, dễ nhìn", "Bạn thấy mọi chi tiết rõ ràng: không chỗ nào chìm trong bóng tối, câu chuyện nào cũng dễ nhìn.", None),
   ("Như ban ngày đời thường", "Bạn thấy một ngày bình thường: ánh sáng như ban ngày ở một ngôi làng có thật, chẳng có gì kịch tính.", None),
   ("Không có gì được giấu", "Bạn thấy không có gì được giấu: mọi thói xấu đều phơi ra dưới ánh sáng.", None),
 ], fb="Ánh sáng đều giúp người xem đọc được từng câu chuyện nhỏ.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Tấm áo xanh là màu sáng nổi bật giữa ngôi làng màu nâu. Bạn thấy nó làm gì cho bức tranh?", [
   ("Tạo một tâm điểm", "Bạn thấy tấm áo xanh tạo một tâm điểm, chỗ để mắt người xem bắt đầu.", None),
   ("Như một dấu hiệu", "Bạn thấy tấm áo như một dấu hiệu nhắc về điều quan trọng của bức tranh.", None),
   ("Cân bằng màu sắc", "Bạn thấy một mảng xanh giữa bức tranh nhiều màu nâu đỏ giúp cân bằng màu sắc.", None),
 ], fb="Một mảng màu nổi bật là cách họa sĩ chỉ chỗ cho người xem.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn các mái nhà: một số nghiêng, một số như sắp đổ. Bạn thấy ngôi làng có vững chãi không?", [
   ("Không, mọi thứ như xiêu vẹo", "Bạn thấy mọi thứ xiêu vẹo: những mái nhà nghiêng như cũng đang lộn xộn theo người trong làng.", None),
   ("Có, vẫn là một ngôi làng bình thường", "Bạn thấy ngôi làng vẫn vững: nhà cửa đứng chắc, như một ngôi làng bình thường dù người trong đó làm việc lạ.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao: bạn thử nhìn các mái nhà phía trên bên trái, xem cái nào đang nghiêng nhé.", None),
 ], fb="Một ngôi làng xiêu vẹo có thể là hình ảnh của một thế giới lộn xộn.", d=q("Q2E.4")),
 "Q2E.4": Q("Hàng chục câu chuyện xảy ra cùng lúc trong một khung tranh. Bạn thấy họa sĩ có giữ được trật tự không?", [
   ("Có, mọi thứ vẫn rõ ràng", "Bạn thấy trật tự vẫn còn: dù đông đúc, mỗi câu chuyện vẫn có một chỗ riêng không lẫn vào nhau.", None),
   ("Không, rất hỗn loạn", "Bạn thấy sự hỗn loạn: hàng chục việc lạ cùng lúc, như chính một thế giới đang lộn xộn.", None),
   ("Hỗn loạn mà vẫn có trật tự", "Bạn thấy hỗn loạn mà có trật tự: người đông đúc nhưng mỗi nhóm đứng gọn trong một khoảng riêng.", None),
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
   ("Buồn cười", "Bạn thấy buồn cười: những việc như lợp nhà bằng bánh, húc đầu vào cột vô lý tới mức khó nhịn.", q("Q3A.2_A")),
   ("Chua chát", "Bạn thấy chua chát: đằng sau tiếng cười là những thói xấu thật của con người.", q("Q3A.2_B")),
   ("Thương cảm", "Bạn thấy thương cảm: những gương mặt ngây ngô, cặm cụi làm việc vô ích mà không hay biết.", q("Q3A.2_C")),
   ("Tò mò", "Bạn thấy tò mò: mỗi hình là một câu nói, bạn muốn biết thêm từng câu mang nghĩa gì.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy vừa cười vừa suy nghĩ: việc làm thì buồn cười, mà ý nghĩa phía sau lại không vui chút nào.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, một bức tranh đông đúc như vậy cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Tiếng cười trước bức tranh này là tiếng cười chế giễu hay tiếng cười thông cảm, theo bạn?", [
   ("Chế giễu", "Bạn thấy tiếng cười chế giễu: người xem đứng ngoài, cười những người ngớ ngẩn trong làng.", None),
   ("Thông cảm", "Bạn thấy tiếng cười thông cảm: mình cũng có lúc làm việc vô ích như những người trong tranh.", None),
   ("Cả hai", "Bạn thấy tiếng cười vừa chê vừa thương: cười việc họ làm, mà vẫn thấy mình trong đó.", None),
 ], fb="Tiếng cười trong tranh Bruegel thường có nhiều lớp.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự chua chát hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở chuyện vợ chồng", "Bạn thấy sự chua chát ở chuyện vợ chồng: một tấm áo xanh che mắt người chồng ngay giữa làng.", None),
   ("Ở những việc vô ích", "Bạn thấy sự chua chát ở những việc vô ích: xén lông lợn, húc đầu vào cột, chẳng việc nào tới đâu.", None),
   ("Ở sự lãng phí", "Bạn thấy sự chua chát ở sự lãng phí: bánh để ăn lại bị đem lợp nhà.", None),
 ], fb="Sự chua chát là mặt kia của tiếng cười.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự thương cảm hướng về ai, theo bạn?", [
   ("Người đàn ông bị lừa", "Bạn thương người đàn ông bị lừa: một ông lão chống gậy, khoác tấm áo xanh mà không hay biết.", None),
   ("Những người làm việc vô ích", "Bạn thương những người làm việc vô ích: cố gắng hết sức mà chẳng được gì.", None),
   ("Cả ngôi làng", "Bạn thương cả ngôi làng, mọi người đều đang sống trong sự ngớ ngẩn của mình.", None),
 ], fb="Thương cảm là một cách nhìn tranh rất nhân hậu.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự thương cảm ấy rõ hơn. Đó là chi tiết nào?", [
   ("Cây gậy của ông lão", "Bạn chọn cây gậy của ông lão, thứ làm ông trông yếu đuối, dễ bị lừa.", q("Q3A.4")),
   ("Những gương mặt ngây ra", "Bạn chọn những gương mặt ngây ra, không biết mình đang làm điều dại dột.", q("Q3A.4")),
   ("Cả ngôi làng xiêu vẹo", "Bạn chọn cả ngôi làng xiêu vẹo, một thế giới lộn xộn mà không ai sửa; mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự tò mò của bạn hướng về điều gì nhất?", [
   ("Ý nghĩa của từng hình", "Bạn tò mò ý nghĩa của từng hình: mỗi hình là câu nói nào, và người thời ấy dùng nó ra sao.", None),
   ("Lý do họa sĩ vẽ tranh này", "Bạn tò mò lý do: vì sao người vẽ lại gom cả trăm câu nói vào một bức tranh duy nhất.", None),
   ("Những câu giống tiếng Việt", "Bạn muốn so với tục ngữ của mình, một cách rất hay để đến gần bức tranh.", None),
 ], fb="Sự tò mò là cách bức tranh này giữ người xem lại lâu nhất.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Vừa cười vừa suy nghĩ, bạn thấy cảm xúc nào mạnh hơn?", [
   ("Tiếng cười", "Bạn thấy tiếng cười mạnh hơn: trước hết, đây là một bức tranh vui, đầy những việc làm buồn cười.", None),
   ("Sự suy nghĩ", "Bạn thấy sự suy nghĩ mạnh hơn, cười xong mới thấy những điều đáng ngẫm.", None),
   ("Ngang nhau", "Bạn thấy cả hai ngang nhau: tiếng cười và suy nghĩ đi cùng nhau, không bên nào lấn át.", None),
 ], fb="Một bức tranh vừa làm cười vừa làm nghĩ là một bức tranh khéo.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại tấm áo xanh", "Bạn muốn nhìn lại tấm áo xanh: mình cùng quay về cặp vợ chồng ở chính giữa làng nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Tự đi giải đố", "Bạn chọn tự đi giải đố: mình cùng thử đoán thêm vài câu tục ngữ trong làng nhé.", b("BRANCH_3B")),
   ("Thế giới lộn ngược", "Bạn chọn thế giới lộn ngược: mình cùng nghĩ xem ngôi làng này đảo ngược ở những chỗ nào nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một kho tri thức. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Ngôn ngữ của một thời", "Bạn thấy bức tranh giữ lại ngôn ngữ của một thời, cả trăm câu nói được lưu bằng hình.", None),
   ("Những thói xấu muôn đời", "Bạn thấy bức tranh giữ lại những thói xấu muôn đời mà con người vẫn làm tới hôm nay.", None),
   ("Một ngôi làng sống động", "Bạn thấy bức tranh giữ lại một ngôi làng sống động của rất lâu về trước.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì tiếng cười trước sự vô lý là điều ai cũng có.", None),
   ("Có lẽ khác", "Bạn nghĩ mỗi người sẽ tìm ra những câu nói khác nhau trong cùng một ngôi làng.", None),
   ("Người nói tiếng Hà Lan sẽ thấy nhiều hơn", "Bạn để ý ngôn ngữ mở ra nhiều tầng nghĩa, người nói tiếng của bức tranh sẽ thấy nhiều hơn.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh không ghi chữ nào, người xem phải tự đoán từng câu tục ngữ. Bạn cảm thấy mình đang ở vai trò nào?", [
   ("Một người giải đố", "Bạn thấy mình là người giải đố, mỗi hình là một câu đố chờ lời giải.", q("Q3B.2_A")),
   ("Một người khách lạ", "Bạn thấy mình như một người khách lạ ở ngôi làng, không biết ngôn ngữ của nó.", q("Q3B.2_B")),
   ("Một người đứng xem cười", "Bạn thấy mình là người đứng xem cười: đứng ngoài ngôi làng, nhìn những việc lạ và bật cười.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Bức tranh này biến người xem thành người chơi.", **trig("Người dùng hỏi vì sao tranh không ghi chữ", "C9")),
 "Q3B.2_A": Q("Là người giải đố, bạn thích nhất câu đố nào đã gặp trong tranh?", [
   ("Tấm áo xanh", "Bạn thích câu đố tấm áo xanh: câu đố ở trung tâm, có cả cách hiểu dịu dàng lẫn chua chát.", None),
   ("Mái nhà lợp bánh", "Bạn thích câu đố mái nhà lợp bánh: vui nhất, dễ nhớ nhất, nhìn một lần là không quên.", None),
   ("Người xén lông", "Bạn thích câu đố người xén lông: hai người ngồi cạnh nhau, một hình mà có hai lời giải.", None),
   ("Người húc đầu vào tường", "Bạn thích câu đố người húc đầu vào tường, một câu vẫn còn dùng tới hôm nay.", None),
 ], fb="Câu đố mình thích nói lên mình thích kiểu suy nghĩ nào.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là người không biết tiếng Hà Lan, bạn vẫn đoán được câu nào không?", [
   ("Có, một vài câu", "Bạn đoán được vài câu: nhiều câu dùng hình ảnh mà ai cũng hiểu, như húc đầu vào tường.", None),
   ("Không, khó quá", "Không đoán được cũng không sao, nhiều câu ngay cả người nói tiếng ấy ngày nay cũng thấy khó.", None),
   ("Mình đoán theo tiếng Việt", "Bạn đoán theo tiếng Việt, một cách rất hay để tìm câu tương tự trong tiếng mình.", None),
 ], fb="Hình ảnh có thể vượt qua rào cản ngôn ngữ, nhưng không phải lúc nào cũng vậy.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu chỉ đứng xem cười, bạn nghĩ mình có bỏ lỡ điều gì không?", [
   ("Có, bỏ lỡ ý nghĩa", "Bạn nghĩ mình có thể bỏ lỡ ý nghĩa, vì đằng sau tiếng cười là những bài học.", None),
   ("Không, cười là đủ", "Bạn thấy cười là đủ: niềm vui khi nhìn ngôi làng cũng là một giá trị của bức tranh.", None),
   ("Có lẽ cả hai đều được", "Bạn thấy cả hai đều được: có người cười, có người giải đố, mỗi người xem theo cách mình muốn.", None),
 ], fb="Bức tranh này có thể đọc ở nhiều tầng, và tầng nào cũng có giá trị.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một người dân trong làng có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Bạn đoán được tôi là câu nào không?", "Bạn nghe người dân hỏi “bạn đoán được tôi là câu nào không?”, một lời thách đố rất hợp.", None),
   ("Bạn cũng giống tôi thôi", "Bạn nghe người dân nói “bạn cũng giống tôi thôi”, một lời nhắc rằng ai cũng có lúc ngớ ngẩn.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mỗi người dân trong làng là một bí ẩn nhỏ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng mỗi hình trong tranh đều có một dòng chữ ghi tên câu tục ngữ. Trải nghiệm xem tranh của bạn sẽ thay đổi thế nào?", [
   ("Dễ hiểu hơn nhưng kém thú vị", "Bạn thấy dễ hiểu hơn nhưng kém thú vị, không còn niềm vui tự tìm ra.", None),
   ("Học được nhiều hơn", "Bạn thấy sẽ học được nhiều hơn: mỗi hình có chữ ghi rõ, không cần đoán mà vẫn biết câu nói.", None),
   ("Bức tranh sẽ rối mắt", "Bạn thấy sẽ rối mắt: hàng trăm dòng chữ chen giữa nhà cửa và người sẽ làm hỏng hình ảnh.", None),
 ], fb="Tưởng tượng một cách trình bày khác giúp thấy lựa chọn của họa sĩ.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh còn được gọi là 'Thế giới lộn ngược'. Bạn thấy ngôi làng này đảo ngược ở những điểm nào?", [
   ("Việc làm trái lẽ thường", "Bạn thấy việc làm trái lẽ thường: lợp nhà bằng bánh, xén lông lợn, ai cũng làm ngược với điều nên làm.", q("Q3C.2_A")),
   ("Đồ vật dùng sai chỗ", "Bạn thấy đồ vật bị dùng sai chỗ: bánh để lợp nhà, giỏ để đựng ánh sáng.", q("Q3C.2_B")),
   ("Người khôn hóa dại", "Bạn thấy người khôn hóa dại, ai trong làng cũng trông như người khờ.", q("Q3C.2_C")),
 ], fb="Một thế giới lộn ngược là tấm gương phóng đại của thế giới thật."),
 "Q3C.2_A": Q("Bạn có thấy thế giới hôm nay cũng có những việc làm trái lẽ thường như trong tranh không?", [
   ("Có, rất nhiều", "Bạn thấy những thói xấu ấy vẫn còn: lãng phí, cố chấp, che mắt nhau, hôm nay vẫn gặp rất nhiều.", None),
   ("Có, nhưng kiểu khác", "Bạn thấy có, nhưng kiểu khác: mỗi thời có những sự ngớ ngẩn riêng, chỉ là hình ảnh đổi đi.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Đồ vật bị dùng sai chỗ khiến bạn nghĩ tới điều gì trong đời sống?", [
   ("Sự lãng phí", "Bạn nghĩ tới sự lãng phí: dùng sai đồ vật là phí chúng, như bánh đem đi lợp mái.", None),
   ("Sự vô lý", "Bạn nghĩ tới sự vô lý: làm mà không nghĩ tới mục đích, cứ làm cho có.", None),
   ("Sự sáng tạo", "Bạn nghĩ tới sự sáng tạo: có khi dùng một thứ sai chỗ lại thành ra một ý tưởng mới lạ.", None),
 ], fb="Một đồ vật dùng sai chỗ có thể là bài học, cũng có thể là trò đùa.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu mọi người trong làng đều trông như người khờ, bạn nghĩ ai là người khôn?", [
   ("Người họa sĩ", "Bạn nghĩ người khôn là người vẽ: đứng ngoài ngôi làng, nhìn thấy và ghi lại tất cả.", None),
   ("Người xem tranh", "Bạn nghĩ người khôn là người xem tranh, người nhìn thấy sự ngớ ngẩn của người khác.", None),
   ("Không ai cả", "Bạn nghĩ không ai khôn cả: có lẽ ai cũng có lúc khờ dại, kể cả người đứng xem.", None),
 ], fb="Câu hỏi ai khôn ai dại có thể quay lại hỏi chính người xem.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về ý nghĩa thói điên rồ", "C2")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về ngôi làng như một thế giới lộn ngược. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Bạn thấy bức tranh sâu sắc hơn: một ngôi làng buồn cười giờ có thêm lớp nghĩa về thói đời.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Bạn thấy bức tranh gần gũi hơn, vì những thói xấu trong tranh cũng có quanh mình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại sân làng", "Bạn muốn nhìn lại sân làng: mình cùng quay về khoảng sân đông đúc giữa ngôi làng nhé.", b("BRANCH_2C")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Khoảng một trăm hai mươi sáu câu tục ngữ trong một bức tranh. Bạn đã tìm thấy bao nhiêu câu trong hành trình này?", [
   ("Vài câu", "Bạn tìm được vài câu, và vài câu đã đủ để thấy sự phong phú của bức tranh.", S4),
   ("Khá nhiều", "Bạn tìm được khá nhiều: tấm áo xanh, mái nhà lợp bánh, người xén lông, mỗi câu là một lần giải đố.", S4),
   ("Mình muốn tìm thêm", "Bạn muốn tìm thêm: mình cùng quay về sân làng, nơi còn nhiều câu tục ngữ chưa nhìn tới nhé.", b("BRANCH_2C")),
 ], fb="Không ai tìm hết được mọi câu chỉ trong một lần xem."),
 "Q3D.2_B": Q("Biết tên gốc là 'Tấm áo choàng xanh' hay 'Sự điên rồ của thế gian', bạn thấy tên nào hợp hơn?", [
   ("Tấm áo choàng xanh", "Bạn thích tên \"Tấm áo choàng xanh\": ngắn, gợi tò mò, và chỉ thẳng vào hình ở giữa tranh.", S4),
   ("Sự điên rồ của thế gian", "Bạn thích tên “Sự điên rồ của thế gian”, nói rõ ý nghĩa của cả bức tranh.", S4),
   ("Mình muốn nhìn lại tấm áo xanh", "Bạn muốn nhìn lại tấm áo xanh: mình cùng quay về cặp vợ chồng giữa làng nhé.", b("BRANCH_2A")),
 ], fb="Tên gọi của một bức tranh là cánh cửa đầu tiên dẫn vào ý nghĩa của nó."),
 "Q3D.2_C": Q("Một số câu vẫn còn dùng sau gần năm trăm năm. Bạn nghĩ vì sao có những câu sống lâu như vậy?", [
   ("Vì hình ảnh dễ nhớ", "Bạn nghĩ vì hình ảnh dễ nhớ, một hình ảnh rõ ràng thì truyền đời dễ hơn.", None),
   ("Vì con người không thay đổi nhiều", "Bạn nghĩ vì con người không thay đổi nhiều, thói xấu xưa và nay vẫn giống nhau.", None),
   ("Vì chúng đúng", "Bạn nghĩ vì chúng đúng: những bài học về con người không đổi thì câu nói cũng sống lâu.", None),
 ], fb="Những câu tục ngữ sống lâu là những câu chạm tới điều chung của con người.", d=S4),
 "Q3D.2_D": Q("Lấp ao khi bê đã chết, mang ánh sáng trong giỏ. Tiếng Việt có câu nào gần nghĩa không, theo bạn?", [
   ("'Mất bò mới lo làm chuồng'", "Bạn nghĩ tới “mất bò mới lo làm chuồng”, một câu rất gần với chuyện lấp ao sau khi bê chết.", S4),
   ("'Dã tràng xe cát'", "Bạn nghĩ tới \"dã tràng xe cát\": cũng nói về việc làm vất vả mà chẳng đi tới đâu.", S4),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, mình cùng nhìn lại sân làng để tìm thêm gợi ý nhé.", b("BRANCH_2C")),
 ], fb="Tục ngữ của các dân tộc thường gặp nhau ở những bài học chung."),
 "Q3D.2_E": Q("Thời ấy, tục ngữ được in thành sách, khắc thành tranh. Bạn thấy ngày nay chúng ta lưu giữ tục ngữ bằng cách nào?", [
   ("Sách giáo khoa", "Bạn thấy tục ngữ vẫn sống trong sách giáo khoa: được học, được thuộc, như được in thành sách ngày xưa.", S4),
   ("Mạng xã hội", "Bạn thấy những câu nói mới trên mạng xã hội cũng lan truyền như tục ngữ.", S4),
   ("Lời ông bà", "Bạn thấy tục ngữ sống nhiều nhất trong lời ông bà, trong lời nói hằng ngày.", S4),
 ], fb="Mỗi thời đại có cách lưu giữ lời ăn tiếng nói riêng."),
 "Q3D.2_F": Q("Con trai họa sĩ đã chép bức tranh ít nhất mười sáu lần. Bạn nghĩ vì sao nó được chép nhiều như vậy?", [
   ("Vì người ta rất thích", "Bạn nghĩ vì người ta rất thích: một bức tranh vui và thông minh thì ai cũng muốn có.", S4),
   ("Vì có thể bán được", "Bạn nghĩ vì bán được: tranh được nhiều người muốn có, nên chép tranh cũng thành một nghề.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một bức tranh được chép nhiều là một bức tranh được yêu thích."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một góc khác của ngôi làng để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại ngôi làng qua mắt ai?", [
   ("Qua mắt ông lão khoác áo xanh", "Bạn nhìn từ ông lão khoác áo xanh: ngôi làng là nơi mình không biết ai đang lừa mình.", None),
   ("Qua mắt người húc đầu vào tường", "Bạn nhìn từ người húc đầu vào tường: bức tường là thứ duy nhất mình thấy.", None),
   ("Qua mắt một người ngồi trên mái", "Bạn nhìn từ một người ngồi trên mái: cả ngôi làng là một vở hài kịch.", None),
   ("Qua mắt người họa sĩ", "Bạn nhìn qua mắt người vẽ: mọi người là những câu chuyện cần ghi lại.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn ngôi làng qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một ngôi làng khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Tục ngữ tiếng Việt mình biết", "Bạn dựa vào tục ngữ tiếng Việt mình biết, một chìa khóa rất riêng để mở bức tranh.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, ngôn ngữ, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn nhớ tấm áo xanh: người vợ khoác nó lên vai người chồng chống gậy, ngay giữa ngôi làng.",
  "Bạn nhớ mái nhà lợp bánh: những chiếc bánh tròn xếp kín mái ở góc trên bên trái.",
  "Bạn đã kiên nhẫn đi tìm giữa sân làng, nơi dày đặc những việc làm lạ.",
  "Bạn nhớ dòng sông và biển xa: thuyền buồm, người bơi dưới nước, chân trời sáng ở góc phải.",
  "Bạn nhớ cách cả trăm câu chuyện được sắp xếp trong một khung, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
