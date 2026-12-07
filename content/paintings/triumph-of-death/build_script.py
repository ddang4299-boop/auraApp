"""Kịch bản Socratic: Chiến thắng của Thần Chết (Pieter Bruegel the Elder). Chạy: python content/paintings/triumph-of-death/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Triumph of Death"
P = "Museo del Prado: El triunfo de la Muerte (P001393); Currie & Allart, Bruegel's Triumph of Death"
BRIEF = {
 "title_vi": "Chiến thắng của Thần Chết", "artist_vi": "Pieter Bruegel the Elder", "painting_type": "figure",
 "figure_terms": "nhà vua, cỗ xe đầu lâu, đám đông trước cái bẫy và đôi tình nhân",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Nhà vua và đồng hồ cát", "short": "Nhà vua",
   "keywords": ["nhà vua", "đồng hồ cát", "thùng tiền", "vàng bạc", "áo choàng đỏ", "của cải"]},
  {"id": "BRANCH_2B", "title": "Cỗ xe chở đầu lâu", "short": "Cỗ xe",
   "keywords": ["cỗ xe", "đầu lâu", "con ngựa gầy", "đàn quay", "con quạ", "bánh xe"]},
  {"id": "BRANCH_2C", "title": "Cái bẫy hình quan tài", "short": "Cái bẫy",
   "keywords": ["cái bẫy", "quan tài", "đám đông", "đội quân", "khiên", "chạy trốn"]},
  {"id": "BRANCH_2D", "title": "Bàn tiệc và đôi tình nhân", "short": "Đôi tình nhân",
   "keywords": ["đôi tình nhân", "bàn tiệc", "đàn luýt", "hát", "rút kiếm", "anh hề"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "nỗi sợ, sự bất lực và một lời nhắc lặng lẽ"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng bên ngoài, nhìn cả thế giới như từ một ngọn đồi"},
                 "BRANCH_3C": {"title": "Ai rồi cũng phải chết", "focus": "cái chết công bằng với mọi người, và điều đó đổi cách mình sống"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": P + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "bruegel", "prado", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Pieter Bruegel the Elder vẽ bức tranh bằng sơn dầu trên gỗ sồi, khoảng năm 1562–1563. Tranh cao khoảng 116 cm, rộng 162 cm. Tranh ở Bảo tàng Prado, Madrid, từ năm 1827, và được phục chế năm 2018. BBC đưa bức tranh vào danh sách '100 bức tranh vĩ đại'."},
  {"code": "C2", "topic": "Dịch hạch và đời sống thế kỷ 16", "source": W,
   "keywords": ["dịch hạch", "đời sống", "trang phục", "bài bạc", "đồng hồ cơ khí", "thế kỷ 16"],
   "trigger_condition": "Hỏi vì sao Bruegel vẽ cảnh này, bối cảnh thời ấy",
   "content": "Bức tranh vẽ vào giữa thế kỷ 16, khi nguy cơ dịch hạch rất lớn. Nó cũng ghi lại nhiều mặt đời sống thời ấy: trang phục, trò chơi bài và cờ thỏ cáo, nhạc cụ, một chiếc đồng hồ cơ khí đời đầu, một đám tang, và cả những hình phạt thời đó."},
  {"code": "C3", "topic": "Hai truyền thống gặp nhau", "source": W,
   "keywords": ["vũ điệu của cái chết", "tranh khắc gỗ", "bích họa", "palermo", "pisa", "truyền thống"],
   "trigger_condition": "Hỏi Bruegel lấy ý tưởng từ đâu",
   "content": "Bruegel kết hợp hai truyền thống hình ảnh: tranh khắc gỗ 'Vũ điệu của cái chết' quen thuộc ở phương Bắc, và kiểu tranh 'Chiến thắng của cái chết' của Ý, như các bích họa ở Palazzo Sclafani tại Palermo và Camposanto ở Pisa."},
  {"code": "C4", "topic": "Cái chết không chừa ai", "source": W,
   "keywords": ["mọi tầng lớp", "nông dân", "quý tộc", "hồng y", "không chừa ai", "bình đẳng"],
   "trigger_condition": "Hỏi cái chết bắt đi những ai, có ai thoát không",
   "content": "Bức tranh cho thấy người thuộc mọi tầng lớp, từ nông dân, binh lính đến quý tộc, cả một ông vua và một hồng y, đều bị cái chết bắt đi như nhau. Người sống hoặc chạy trốn trong kinh hoàng, hoặc chống cự vô ích. Ở giữa tranh có một cây thánh giá."},
  {"code": "C5", "topic": "Nhà vua và đồng hồ cát", "source": W,
   "keywords": ["nhà vua", "đồng hồ cát", "thùng vàng", "keo kiệt", "ăn năn", "hồng y"],
   "trigger_condition": "Hỏi nhà vua đang làm gì",
   "content": "Một ông vua sắp chết vẫn với tay về những thùng tiền vàng và bạc đang bị một bộ xương vơ vét, không hay rằng sau lưng ông, một bộ xương khác giơ chiếc đồng hồ cát cạn, báo rằng thời gian của ông đã hết. Suy nghĩ cuối cùng của ông vẫn là của cải vô ích, không nghĩ tới ăn năn. Gần đó, một hồng y bị một bộ xương đội mũ đỏ của ông dắt đi."},
  {"code": "C6", "topic": "Cỗ xe, đàn quay và ba nữ thần số mệnh", "source": W,
   "keywords": ["cỗ xe", "đàn quay", "sợi chỉ", "cái kéo", "con suốt", "số mệnh"],
   "trigger_condition": "Hỏi về cỗ xe chở đầu lâu",
   "content": "Các bộ xương kéo một cỗ xe đầy đầu lâu; một bộ xương chơi đàn quay như nhại niềm vui của con người, trong khi bánh xe lăn qua người dưới đất. Một người phụ nữ ngã trên đường xe chạy, tay cầm sợi chỉ mảnh sắp bị kéo cắt: Bruegel gợi tới nữ thần số mệnh Atropos. Người phụ nữ khác cầm con suốt và guồng sợi, biểu tượng cổ điển cho sự mong manh của đời người."},
  {"code": "C7", "topic": "Cái bẫy hình quan tài và những kỵ sĩ", "source": W,
   "keywords": ["cái bẫy", "quan tài", "thánh giá", "kỵ sĩ", "khải huyền", "lưỡi hái"],
   "trigger_condition": "Hỏi cái bẫy hình quan tài là gì",
   "content": "Đám đông bị dồn vào một cái bẫy hình quan tài có trang trí thánh giá, trong khi các bộ xương, có con cưỡi ngựa, cầm lưỡi hái tấn công. Những bộ xương cưỡi ngựa có lẽ ám chỉ Bốn Kỵ sĩ Khải Huyền. Ở góc trên bên trái, các bộ xương rung chuông báo giờ tận thế."},
  {"code": "C8", "topic": "Bàn tiệc và đôi tình nhân", "source": W,
   "keywords": ["bàn tiệc", "đôi tình nhân", "đàn luýt", "anh hề", "cờ thỏ cáo", "rút kiếm"],
   "trigger_condition": "Hỏi về bàn tiệc, đôi tình nhân",
   "content": "Ở góc dưới bên phải, một bữa tiệc bị phá tan: thực khách rút kiếm chống cự vô ích, anh hề chui xuống gầm bàn, bàn cờ và quân bài văng tung tóe. Ngay góc tranh, một chàng trai đàn luýt và cô gái cất tiếng hát, cả hai không hay biết rằng sau lưng họ, một bộ xương đang chơi đàn theo, biết rõ họ không thoát được."},
  {"code": "C9", "topic": "Những bản chép của con cháu", "source": W,
   "keywords": ["bản chép", "con trai", "brueghel the younger", "jan brueghel", "phác thảo"],
   "trigger_condition": "Hỏi bức tranh có bản sao không",
   "content": "Con cháu Bruegel đã chép lại bức tranh: hiện biết năm bản, một của Jan Brueghel the Elder, ba của Pieter Brueghel the Younger và một của Jan Brueghel the Younger. Các bản chép không vẽ từ bản gốc mà từ những bản phác thảo trong di sản của Bruegel, có lẽ trên hai tờ giấy; vì vậy chúng giữ cả những chi tiết Bruegel từng phác ra nhưng bỏ đi khi vẽ."},
  {"code": "C10", "topic": "Bức tranh trong văn hóa đại chúng", "source": W,
   "keywords": ["monty python", "sylvia plath", "black sabbath", "bìa album", "tiểu thuyết"],
   "trigger_condition": "Hỏi bức tranh xuất hiện ở đâu ngày nay",
   "content": "Bức tranh xuất hiện rất nhiều trong văn hóa đại chúng: làm nền cho một tiểu phẩm của nhóm hài Monty Python, được nhà thơ Sylvia Plath tả lại (nhất là đôi tình nhân ở góc phải) trong bài 'Two Views of a Cadaver Room', làm bìa album tuyển tập của ban nhạc Black Sabbath năm 1977, và xuất hiện trong nhiều tiểu thuyết như 'Underworld' của Don DeLillo."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao Bruegel vẽ cảnh này?",
                     "Nhà vua đang làm gì?", "Đôi tình nhân có biết gì không?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: vùng đất cháy sém, đội quân xương người, cỗ xe chở đầu lâu bên trái, đám đông trước một cái bẫy lớn bên phải, đôi tình nhân ở góc. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Sợ hãi", "Bạn cảm thấy sợ hãi.", q("Q1.1_A")),
   ("Hỗn loạn", "Bạn thấy một cảnh hỗn loạn.", q("Q1.1_B")),
   ("Tuyệt vọng", "Bạn thấy sự tuyệt vọng.", q("Q1.1_C")),
   ("Tò mò", "Bạn tò mò muốn nhìn từng góc.", q("Q1.1_D")),
   ("Nặng nề", "Bạn thấy nặng nề, u ám.", q("Q1.1_E")),
   ("Mỉa mai", "Bạn thấy có chút mỉa mai, châm biếm.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình. Bức tranh này nặng nề, bạn cứ đi chậm nhé.", max_options_exception=True),
 "Q1.1_A": Q("Nỗi sợ ấy đến từ đâu, theo bạn?", [
   ("Đội quân xương", "Bạn thấy nó từ đội quân xương người tràn tới.", b("BRANCH_2C")),
   ("Cỗ xe đầu lâu", "Bạn thấy nó từ cỗ xe chở đầy đầu lâu.", b("BRANCH_2B")),
   ("Trời tối và lửa", "Bạn thấy nó từ bầu trời tối và lửa cháy.", b("BRANCH_2E"), CL),
   ("Nhà vua ngã xuống", "Bạn thấy nó từ cảnh ngay cả nhà vua cũng ngã xuống.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn từng nguồn của nỗi sợ ấy nhé, chậm thôi.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự hỗn loạn ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Đám đông chen lấn", "Bạn thấy nó ở đám đông chen lấn bên phải.", b("BRANCH_2C")),
   ("Bàn tiệc đổ", "Bạn thấy nó ở bàn tiệc bị lật.", b("BRANCH_2D")),
   ("Khắp mặt đất", "Bạn thấy nó trải khắp mặt đất tới chân trời.", b("BRANCH_2E"), CL),
   ("Bánh xe lăn qua", "Bạn thấy nó ở bánh xe lăn qua người dưới đất.", b("BRANCH_2B")),
 ], fb="Mình cùng gỡ từng lớp của cảnh hỗn loạn ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự tuyệt vọng ấy hiện ra ở đâu, theo bạn?", [
   ("Người rút kiếm", "Bạn thấy nó ở những người rút kiếm chống cự vô ích.", b("BRANCH_2D")),
   ("Người bị dồn vào bẫy", "Bạn thấy nó ở những người bị dồn vào bẫy.", b("BRANCH_2C")),
   ("Nhà vua với tay", "Bạn thấy nó ở nhà vua vẫn với tay về thùng vàng.", b("BRANCH_2A")),
   ("Đất cháy trụi", "Bạn thấy nó ở vùng đất cháy trụi không còn sự sống.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần những người ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Bạn muốn nhìn góc nào trước?", [
   ("Đôi tình nhân", "Bạn muốn nhìn đôi tình nhân ở góc phải.", b("BRANCH_2D")),
   ("Nhà vua", "Bạn muốn nhìn nhà vua ở góc trái.", b("BRANCH_2A")),
   ("Cỗ xe", "Bạn muốn nhìn cỗ xe chở đầu lâu.", b("BRANCH_2B")),
   ("Phía xa", "Bạn muốn nhìn những cảnh nhỏ ở phía xa.", b("BRANCH_2E"), CL),
 ], fb="Bức tranh này có rất nhiều câu chuyện nhỏ, mình cùng bắt đầu nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác nặng nề ấy đến từ đâu, theo bạn?", [
   ("Màu nâu đen", "Bạn thấy nó từ màu nâu đen phủ khắp tranh.", b("BRANCH_2E"), CL),
   ("Cái bẫy quan tài", "Bạn thấy nó từ cái bẫy hình quan tài.", b("BRANCH_2C")),
   ("Những đầu lâu", "Bạn thấy nó từ những đầu lâu chất đầy.", b("BRANCH_2B")),
   ("Đồng hồ cát", "Bạn thấy nó từ chiếc đồng hồ cát sau lưng nhà vua.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm xem sức nặng ấy nằm ở đâu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự mỉa mai ấy hiện ra ở đâu, theo bạn?", [
   ("Bộ xương chơi đàn", "Bạn thấy nó ở bộ xương chơi đàn như nhại niềm vui.", b("BRANCH_2B")),
   ("Vua ôm vàng", "Bạn thấy nó ở nhà vua sắp chết vẫn ôm vàng.", b("BRANCH_2A")),
   ("Đôi tình nhân mải hát", "Bạn thấy nó ở đôi tình nhân vẫn mải hát.", b("BRANCH_2D")),
   ("Bẫy có thánh giá", "Bạn thấy nó ở cái bẫy trang trí thánh giá.", b("BRANCH_2C")),
 ], fb="Bruegel có giọng châm biếm rất riêng, mình cùng tìm nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Nhà vua", "Bạn chọn nhà vua ở góc trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Cỗ xe", "Bạn chọn cỗ xe chở đầu lâu, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Cái bẫy", "Bạn chọn đám đông trước cái bẫy, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Đôi tình nhân", "Bạn chọn bàn tiệc và đôi tình nhân, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Toàn cảnh và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả vùng đất và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn góc dưới bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Áo choàng đỏ", "Bạn để ý áo choàng đỏ viền lông của nhà vua.", q("Q2A.2_A")),
   ("Đồng hồ cát", "Bạn để ý chiếc đồng hồ cát giơ cao.", q("Q2A.2_A")),
   ("Thùng tiền vàng", "Bạn để ý những thùng tiền vàng.", q("Q2A.2_B")),
   ("Bộ xương mặc giáp", "Bạn để ý bộ xương mặc giáp đang vơ tiền.", q("Q2A.2_C")),
 ], fb="Người quyền lực nhất cũng ở trong tranh."),
 "Q2A.2_A": Q("Mình đã phóng to nhà vua rồi đó: nhà vua râu rậm, mặc giáp, áo choàng đỏ viền lông ngã sõng soài, tay vẫn với về phía thùng tiền; sau lưng ông, một bộ xương giơ cao chiếc đồng hồ cát. Bạn thấy ông thế nào?", [
   ("Đáng thương", "Bạn thấy ông đáng thương.", None),
   ("Tham lam đến cuối", "Bạn thấy ông tham lam đến phút cuối.", None),
   ("Bất lực", "Bạn thấy ông bất lực.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn bàn tay ông đang với về đâu nhé.", None),
 ], fb="Ông vẫn với về của cải, không hay đồng hồ cát đã cạn.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi nhà vua đang làm gì", "C5")),
 "Q2A.3_A": Q("Chiếc đồng hồ cát báo thời gian của ông đã hết. Bạn thấy hình ảnh ấy muốn nhắc người xem điều gì?", [
   ("Đời người ngắn", "Bạn thấy nó nhắc đời người ngắn ngủi.", None),
   ("Tiền không mua được thời gian", "Bạn thấy nó nhắc tiền không mua được thời gian.", None),
   ("Hãy sống tử tế", "Bạn thấy nó nhắc hãy sống tử tế khi còn kịp.", None),
 ], fb="Đồng hồ cát là một hình ảnh 'memento mori': hãy nhớ mình sẽ chết.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu nhà vua được nói một câu cuối cùng, bạn nghĩ ông sẽ nói gì?", [
   ("Vàng của ta", "Bạn nghe ông vẫn gọi vàng của mình.", None),
   ("Cho ta thêm thời gian", "Bạn nghe ông xin thêm thời gian.", None),
   ("Ta đã sai", "Bạn nghe ông nhận mình đã sai.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, bàn tay ông có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Những thùng gỗ đầy tiền vàng, tiền bạc lăn ra đất. Bạn thấy chúng còn giá trị gì lúc này?", [
   ("Không còn gì", "Bạn thấy chúng không còn giá trị gì.", None),
   ("Chỉ là kim loại", "Bạn thấy chúng chỉ còn là kim loại.", None),
   ("Vẫn bị tranh giành", "Bạn thấy chúng vẫn bị tranh giành.", None),
 ], fb="Của cải vô ích trước cái chết.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ngay cả một bộ xương cũng đang vơ tiền. Bạn thấy chi tiết ấy buồn cười hay đáng sợ?", [
   ("Buồn cười", "Bạn thấy buồn cười.", None),
   ("Đáng sợ", "Bạn thấy đáng sợ.", None),
   ("Cả hai", "Bạn thấy vừa buồn cười vừa đáng sợ.", None),
 ], fb="Bruegel dùng sự châm biếm để nói điều nghiêm trọng.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bộ xương mặc áo giáp như một người lính. Bạn thấy nó giả làm ai?", [
   ("Làm lính của vua", "Bạn thấy nó giả làm lính của vua.", None),
   ("Làm kẻ cướp", "Bạn thấy nó giả làm kẻ cướp.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bộ xương đang cúi xuống thùng tiền nhé.", None),
 ], fb="Các bộ xương mặc đồ của người sống như để nhại họ.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Gần đó, một hồng y cũng bị dắt đi bởi bộ xương đội mũ đỏ của chính ông. Bạn thấy họa sĩ muốn nói gì khi đặt vua và hồng y cạnh nhau?", [
   ("Quyền lực không cứu được", "Bạn thấy quyền lực đời hay đạo đều không cứu được.", None),
   ("Ai cũng như ai", "Bạn thấy ai cũng như ai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử tìm chiếc mũ đỏ gần nhà vua nhé.", None),
 ], fb="Cái chết bắt đi mọi tầng lớp như nhau.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cái chết bắt đi những ai", "C4")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn cỗ xe bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đầu lâu chất đầy", "Bạn để ý những đầu lâu chất đầy xe.", q("Q2B.2_A")),
   ("Con ngựa gầy", "Bạn để ý con ngựa gầy trơ xương.", q("Q2B.2_A")),
   ("Cây đàn quay", "Bạn để ý bộ xương ôm cây đàn quay.", q("Q2B.2_B")),
   ("Bánh xe lớn", "Bạn để ý bánh xe lớn lăn trên mặt đất.", q("Q2B.2_C")),
 ], fb="Cỗ xe là một đám rước của cái chết."),
 "Q2B.2_A": Q("Mình đã phóng to cỗ xe rồi đó: cỗ xe gỗ chất đầy đầu lâu; một bộ xương ngồi trên xe ôm cây đàn quay, một bộ xương khác cưỡi con ngựa gầy trơ xương, một con quạ đậu trên lưng ngựa. Bạn thấy cỗ xe ấy thế nào?", [
   ("Như đám tang", "Bạn thấy như một đám tang.", None),
   ("Như xe chở hàng", "Bạn thấy như một chiếc xe chở hàng bình thường.", None),
   ("Như đoàn diễu hành", "Bạn thấy như một đoàn diễu hành.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ai đang điều khiển xe nhé.", None),
 ], fb="Cỗ xe chở đầu lâu như chở một vụ mùa.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Cỗ xe giống những chiếc xe nông dân chở lúa ngày mùa. Bạn thấy sự giống nhau ấy gợi gì?", [
   ("Cái chết đi gặt", "Bạn thấy như cái chết đi gặt người.", None),
   ("Quen thuộc mà đáng sợ", "Bạn thấy thứ quen thuộc bỗng thành đáng sợ.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại bánh xe gỗ nhé.", None),
 ], fb="Những bộ xương cầm lưỡi hái như những người đi gặt.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn nghe được tiếng cây đàn quay trên cỗ xe, bạn nghĩ nó vang lên thế nào?", [
   ("Vui một cách lạ", "Bạn nghe nó vui một cách lạ lùng.", None),
   ("Rè rè, ai oán", "Bạn nghe nó rè rè, ai oán.", None),
   ("Đều đều như tiếng bánh xe", "Bạn nghe nó đều đều như tiếng bánh xe.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn, kể cả bức tranh buồn.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Một bộ xương ôm cây đàn quay, như đang chơi nhạc vui. Bạn thấy chi tiết ấy thế nào?", [
   ("Châm biếm", "Bạn thấy châm biếm.", None),
   ("Rợn người", "Bạn thấy rợn người.", None),
   ("Như một gánh xiếc", "Bạn thấy như một gánh xiếc.", None),
 ], fb="Bộ xương chơi đàn như nhại niềm vui của con người.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi về cỗ xe chở đầu lâu", "C6")),
 "Q2B.3_B": Q("Âm nhạc thường đi với niềm vui, ở đây lại đi với cái chết. Bạn thấy sự ghép đôi ấy làm gì cho bức tranh?", [
   ("Làm nó đáng sợ hơn", "Bạn thấy nó làm tranh đáng sợ hơn.", None),
   ("Làm nó bớt nặng", "Bạn thấy nó làm tranh bớt nặng nề.", None),
   ("Làm nó lạ", "Bạn thấy nó làm tranh lạ lùng.", None),
 ], fb="Nhạc cũng xuất hiện ở góc phải, nơi đôi tình nhân đàn hát.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Gần bánh xe có một người phụ nữ cầm sợi chỉ mảnh và chiếc kéo. Bạn đoán hình ảnh ấy có nghĩa gì?", [
   ("Sợi chỉ đời người", "Bạn đoán sợi chỉ là đời người.", None),
   ("Chỉ là đồ may vá", "Bạn đoán chỉ là đồ may vá.", None),
   ("Mình không nhìn thấy", "Không sao, chi tiết rất nhỏ, ngay trên đường cỗ xe chạy.", None),
 ], fb="Bruegel gợi tới nữ thần số mệnh cắt sợi chỉ đời người.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi về sợi chỉ và cái kéo", "C6")),
 "Q2B.3_C": Q("Sợi chỉ mảnh, con suốt, guồng sợi: những biểu tượng cổ về sự mong manh của đời người. Bạn thấy so sánh ấy thế nào?", [
   ("Rất đẹp", "Bạn thấy rất đẹp dù buồn.", None),
   ("Rất đúng", "Bạn thấy rất đúng.", None),
   ("Hơi khó hiểu", "Bạn thấy hơi khó hiểu.", None),
 ], fb="Một sợi chỉ có thể nói cả một kiếp người.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn đám đông bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đám đông chen lấn", "Bạn để ý đám đông chen lấn, ngã chồng lên nhau.", q("Q2C.2_A")),
   ("Cái hộp lớn", "Bạn để ý cái hộp lớn có hình thánh giá.", q("Q2C.2_A")),
   ("Hàng khiên", "Bạn để ý hàng hàng bộ xương cầm khiên.", q("Q2C.2_B")),
   ("Người cưỡi ngựa", "Bạn để ý bộ xương cưỡi ngựa cầm lưỡi hái.", q("Q2C.2_C")),
 ], fb="Đám đông là nơi cái chết đến với nhiều người nhất."),
 "Q2C.2_A": Q("Mình đã phóng to cái bẫy rồi đó: đám đông chen lấn, ngã chồng lên nhau, bị dồn về phía một cái hộp lớn mở cửa có hình thánh giá; phía sau là hàng hàng bộ xương cầm khiên chắn lối. Bạn thấy cảnh ấy thế nào?", [
   ("Không lối thoát", "Bạn thấy không có lối thoát.", None),
   ("Như bầy cừu", "Bạn thấy họ như bầy cừu bị lùa.", None),
   ("Hoảng loạn", "Bạn thấy sự hoảng loạn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm xem ai đang cố chạy ra nhé.", None),
 ], fb="Đám đông bị dồn vào một cái bẫy hình quan tài.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi cái bẫy hình quan tài là gì", "C7")),
 "Q2C.3_A": Q("Cái bẫy được trang trí bằng thánh giá, như một nơi thiêng liêng. Bạn thấy chi tiết ấy nói gì?", [
   ("Một sự lừa dối", "Bạn thấy như một sự lừa dối.", None),
   ("Cái chết và đức tin", "Bạn thấy cái chết gắn với đức tin.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là chỗ nhiều người đọc khác nhau.", None),
 ], fb="Ở giữa tranh còn có một cây thánh giá đứng giữa cảnh hỗn loạn.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn ở trong đám đông ấy, bạn sẽ làm gì?", [
   ("Tìm đường chạy", "Bạn sẽ tìm đường chạy.", None),
   ("Đứng lại cầu nguyện", "Bạn sẽ đứng lại cầu nguyện.", None),
   ("Nắm tay người bên cạnh", "Bạn sẽ nắm tay người bên cạnh.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu hỏi này khó.", None),
 ], fb="Đặt mình vào đám đông là cách hiểu nỗi sợ của họ.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Hàng hàng bộ xương đứng sau khiên, giống hệt nhau. Bạn thấy đội quân ấy thế nào?", [
   ("Vô tận", "Bạn thấy như vô tận.", None),
   ("Như máy móc", "Bạn thấy như máy móc.", None),
   ("Như quân đội thật", "Bạn thấy như một quân đội thật.", None),
 ], fb="Người chết nhiều hơn người sống, đông như một đạo quân.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Người sống thì đủ màu áo, đủ dáng vẻ; bộ xương thì giống hệt nhau. Bạn thấy sự khác biệt ấy nói gì?", [
   ("Cái chết xóa mọi khác biệt", "Bạn thấy cái chết xóa mọi khác biệt.", None),
   ("Người sống thật đa dạng", "Bạn thấy người sống thật đa dạng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử so một người áo màu với một bộ xương nhé.", None),
 ], fb="Trước cái chết, ai cũng như ai.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cái chết bắt đi những ai", "C4")),
 "Q2C.2_C": Q("Bộ xương cưỡi ngựa cầm lưỡi hái lớn. Bạn thấy hình ảnh ấy gợi gì?", [
   ("Người gặt", "Bạn thấy như người đi gặt.", None),
   ("Kỵ sĩ ngày tận thế", "Bạn thấy như một kỵ sĩ ngày tận thế.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn giữa tranh, chỗ có con ngựa nâu nhé.", None),
 ], fb="Bộ xương cưỡi ngựa có lẽ ám chỉ Bốn Kỵ sĩ Khải Huyền.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Ở góc trên bên trái, các bộ xương rung chuông báo giờ tận thế. Bạn thấy tiếng chuông ấy vang tới đâu?", [
   ("Khắp thế giới", "Bạn thấy nó vang khắp thế giới.", None),
   ("Tới tận người xem", "Bạn thấy nó vang tới tận mình.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc trên cùng bên trái nhé.", None),
 ], fb="Cả bức tranh như một ngày tận thế.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn góc dưới bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi tình nhân", "Bạn để ý đôi tình nhân ngồi dưới đất.", q("Q2D.2_A")),
   ("Cây đàn luýt", "Bạn để ý cây đàn luýt và bản nhạc.", q("Q2D.2_A")),
   ("Bàn tiệc bị lật", "Bạn để ý bàn tiệc bị lật, bài văng tung tóe.", q("Q2D.2_B")),
   ("Người rút kiếm", "Bạn để ý người áo hồng rút kiếm.", q("Q2D.2_C")),
 ], fb="Góc phải là nơi niềm vui của người sống bị cắt ngang."),
 "Q2D.2_A": Q("Mình đã phóng to đôi tình nhân rồi đó: chàng trai ôm đàn luýt ngồi dưới đất, cô gái áo xanh cầm bản nhạc cất tiếng hát; cả hai nhìn nhau say sưa, không để ý xung quanh. Bạn thấy họ thế nào?", [
   ("Hạnh phúc", "Bạn thấy họ hạnh phúc.", None),
   ("Ngây thơ", "Bạn thấy họ ngây thơ.", None),
   ("Đáng thương", "Bạn thấy họ đáng thương.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn sau lưng họ nhé.", None),
 ], fb="Sau lưng họ, một bộ xương đang chơi đàn theo.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi đôi tình nhân có biết gì không", "C8")),
 "Q2D.3_A": Q("Giữa cả thế giới đang sụp đổ, đôi tình nhân vẫn mải đàn hát. Bạn thấy điều đó đẹp hay đáng sợ?", [
   ("Đẹp", "Bạn thấy đẹp: tình yêu đến phút cuối.", None),
   ("Đáng sợ", "Bạn thấy đáng sợ: họ không biết gì.", None),
   ("Cả hai", "Bạn thấy vừa đẹp vừa đáng sợ.", None),
 ], fb="Nhà thơ Sylvia Plath từng viết về chính đôi tình nhân này.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu bạn có thể nói một câu với đôi tình nhân, bạn sẽ nói gì?", [
   ("Hãy nhìn quanh", "Bạn sẽ bảo họ hãy nhìn quanh.", None),
   ("Cứ hát tiếp đi", "Bạn sẽ bảo họ cứ hát tiếp.", None),
   ("Chạy đi", "Bạn sẽ bảo họ chạy đi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có những lúc im lặng là đủ.", None),
 ], fb="Câu bạn chọn cũng nói lên cách bạn nghĩ về cái chết.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bàn tiệc bị lật, bài và bàn cờ văng tung tóe, anh hề chui xuống gầm bàn. Bạn thấy cảnh ấy thế nào?", [
   ("Niềm vui bị cắt ngang", "Bạn thấy niềm vui bị cắt ngang.", None),
   ("Hơi buồn cười", "Bạn thấy hơi buồn cười.", None),
   ("Bất ngờ", "Bạn thấy cái chết đến thật bất ngờ.", None),
 ], fb="Bữa tiệc bị phá tan giữa chừng.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Chơi bài, đánh cờ, ăn uống: những thú vui thường ngày. Bạn nghĩ vì sao Bruegel đặt chúng cạnh cái chết?", [
   ("Để nhắc đời ngắn", "Bạn nghĩ để nhắc đời người ngắn.", None),
   ("Để phê phán sự phù phiếm", "Bạn nghĩ để phê phán thú vui phù phiếm.", None),
   ("Để ghi lại đời sống", "Bạn nghĩ để ghi lại đời sống thời ấy.", None),
 ], fb="Bức tranh ghi lại nhiều mặt đời sống thế kỷ 16.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về bối cảnh thời ấy", "C2")),
 "Q2D.2_C": Q("Một người áo hồng rút kiếm chống lại các bộ xương. Bạn thấy cuộc chống cự ấy thế nào?", [
   ("Dũng cảm", "Bạn thấy dũng cảm.", None),
   ("Vô ích", "Bạn thấy vô ích.", None),
   ("Rất người", "Bạn thấy rất con người.", None),
 ], fb="Thực khách rút kiếm chống cự, nhưng vô ích.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Người rút kiếm, anh hề trốn, đôi tình nhân hát: ba cách đối diện cái chết. Bạn thấy mình gần với cách nào?", [
   ("Chống lại", "Bạn thấy mình gần với người chống lại.", None),
   ("Lánh đi", "Bạn thấy mình gần với người lánh đi.", None),
   ("Sống trọn khoảnh khắc", "Bạn thấy mình gần với đôi tình nhân.", None),
 ], fb="Mỗi người phản ứng với nỗi sợ theo một cách riêng.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bức tranh nhé. Bạn thấy đội quân xương người tràn tới từ hướng nào?", [
   ("Từ khắp nơi", "Bạn thấy chúng tràn tới từ khắp nơi.", None),
   ("Từ trái sang phải", "Bạn thấy chúng đi từ trái sang phải.", None),
   ("Từ xa tới gần", "Bạn thấy chúng từ xa tràn tới gần.", None),
   ("Mình không chắc", "Không sao, bạn thử theo một đoàn xương người nhé.", None),
 ], fb="Đội quân xương người đến từ mọi phía, không chừa góc nào.", d=q("Q2E.2")),
 "Q2E.2": Q("Bức tranh nhìn từ trên cao, thấy cả vùng đất tới chân trời. Bạn thấy góc nhìn ấy làm cái chết trông thế nào?", [
   ("Ở khắp nơi", "Bạn thấy cái chết ở khắp nơi.", None),
   ("Như một trận chiến", "Bạn thấy như một trận chiến lớn.", None),
   ("Như cả thế giới tận cùng", "Bạn thấy như cả thế giới đến hồi kết.", None),
 ], fb="Bruegel kết hợp 'Vũ điệu của cái chết' phương Bắc và 'Chiến thắng của cái chết' của Ý.", d=q("Q2E.5"),
    **trig("Người dùng hỏi Bruegel lấy ý tưởng từ đâu", "C3")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bỏ hết các bộ xương, chỉ còn người sống. Bạn thấy bức tranh khác đi thế nào?", [
   ("Như một ngày bình thường", "Bạn thấy như một ngày bình thường.", None),
   ("Vẫn hỗn loạn", "Bạn thấy vẫn hỗn loạn.", None),
   ("Như chiến tranh", "Bạn thấy như cảnh chiến tranh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại đôi tình nhân nhé.", None),
 ], fb="Đời sống thường ngày và cái chết nằm sát cạnh nhau trong tranh.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Ngọn lửa", "Bạn thấy những ngọn lửa sáng nhất.", q("Q2E.3_A")),
   ("Khăn bàn trắng", "Bạn thấy khăn bàn trắng của bữa tiệc sáng nhất.", q("Q2E.3_C")),
   ("Bầu trời phía xa", "Bạn thấy bầu trời phía xa sáng nhất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ở đây đến từ lửa và từ bầu trời xám.", _light_entry=True),
 "Q2E.3_A": Q("Ngọn lửa cháy ở giữa và ở xa, làm trời đỏ lên. Bạn thấy lửa làm bức tranh thế nào?", [
   ("Nóng và khô", "Bạn thấy nóng và khô cháy.", None),
   ("Như địa ngục", "Bạn thấy như địa ngục.", None),
   ("Có chút ánh sáng", "Bạn thấy có chút ánh sáng giữa u tối.", None),
 ], fb="Lửa và khói phủ khắp vùng đất.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nâu, đen, đỏ cháy, vàng đất. Bạn thấy bảng màu ấy tạo cảm giác gì?", [
   ("Cháy sém", "Bạn thấy cháy sém.", None),
   ("Khô héo", "Bạn thấy khô héo.", None),
   ("Ngột ngạt", "Bạn thấy ngột ngạt.", None),
 ], fb="Đất cháy, cằn cỗi, không còn chút sự sống tới tận chân trời.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Khăn bàn trắng của bữa tiệc sáng lên ở góc phải. Bạn thấy nó kéo mắt mình đến đâu?", [
   ("Đến đôi tình nhân", "Bạn thấy nó kéo mắt đến đôi tình nhân.", None),
   ("Đến bữa tiệc vỡ", "Bạn thấy nó kéo mắt đến bữa tiệc vỡ.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm mảng trắng lớn nhất trong tranh nhé.", None),
 ], fb="Mảng trắng là nơi niềm vui cuối cùng còn sót lại.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to phía xa rồi đó: ở phía xa, khói lửa bốc lên trên bờ, mặt biển xám có những con tàu đắm nghiêng ngả, trời tối sầm. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Không nơi nào an toàn", "Bạn thấy không nơi nào an toàn, cả biển cũng vậy.", None),
   ("Thế giới rộng lớn", "Bạn thấy cái chết phủ cả thế giới rộng lớn.", None),
   ("Sự im lặng xa xôi", "Bạn thấy một sự im lặng xa xôi.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn dải biển phía trên cùng nhé.", None),
 ], fb="Biển đầy xác tàu đắm, đất cháy trụi tới tận chân trời.", d=b("BRANCH_3A")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Nhà vua ôm vàng ở góc trái, đôi tình nhân ôm đàn ở góc phải. Bạn thấy hai góc ấy nói gì khác nhau về điều người ta giữ đến phút cuối?",
   "Nếu nhà vua cũng đang đàn hát, bạn nghĩ bạn có thương ông hơn không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đồng hồ cát sau lưng vua và cỗ xe chở đầu lâu đều nói về thời gian. Bạn thấy chúng nối với nhau thế nào?",
   "Nếu không có đồng hồ cát, bạn có còn thấy thời gian trong bức tranh không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Bộ xương chơi đàn quay trên xe, bộ xương chơi đàn sau đôi tình nhân. Bạn thấy âm nhạc xuất hiện hai lần có ý gì?",
   "Nếu bức tranh hoàn toàn im lặng, không có nhạc cụ nào, bạn nghĩ nó có bớt rợn không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Đám đông hoảng loạn ở giữa, đôi tình nhân lặng lẽ ở góc. Bạn thấy hai cảnh ấy đặt cạnh nhau thế nào?",
   "Nếu đôi tình nhân cũng chạy trốn, bạn nghĩ bức tranh có mất đi điều gì không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Đội quân xương người trải tới tận chân trời. Bạn thấy bố cục làm cái chết lớn tới đâu?",
   "Nếu bức tranh chỉ có một bộ xương, bạn có còn thấy sức nặng như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Nhà vua và đám đông người thường cùng chung một số phận. Bạn thấy điều đó công bằng hay tàn nhẫn?",
   "Nếu nhà vua thoát được, bạn nghĩ bức tranh sẽ nói điều gì khác?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Sợ hãi", "Bạn thấy nỗi sợ.", q("Q3A.2_A")),
   ("Bất lực", "Bạn thấy sự bất lực.", q("Q3A.2_B")),
   ("Châm biếm", "Bạn thấy sự châm biếm.", q("Q3A.2_C")),
   ("Suy ngẫm", "Bạn thấy một lời nhắc để suy ngẫm.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy sợ hãi, châm biếm, suy ngẫm cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Nỗi sợ hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở đội quân xương", "Bạn thấy nó ở đội quân xương.", None),
   ("Ở cái bẫy", "Bạn thấy nó ở cái bẫy quan tài.", None),
   ("Ở đất cháy", "Bạn thấy nó ở vùng đất cháy trụi.", None),
 ], fb="Thời Bruegel, dịch hạch làm nỗi sợ ấy rất thật.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Cảm giác bất lực ấy làm bạn thấy thế nào?", [
   ("Buồn", "Bạn thấy buồn.", None),
   ("Lặng đi", "Bạn thấy lòng lặng đi.", None),
   ("Muốn làm gì đó", "Bạn muốn làm gì đó cho người trong tranh.", None),
 ], fb="Không tiền bạc, quyền lực hay vũ khí nào chống lại được.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bất lực rõ hơn. Đó là chi tiết nào?", [
   ("Người rút kiếm", "Bạn chọn người rút kiếm vô ích.", q("Q3A.4")),
   ("Vua với tay về vàng", "Bạn chọn nhà vua với tay về thùng vàng.", q("Q3A.4")),
   ("Ai cũng phải chết", "Bạn chọn ý nghĩ ai rồi cũng phải chết; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự châm biếm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở bộ xương đội mũ hồng y", "Bạn thấy nó ở bộ xương đội mũ đỏ của hồng y.", None),
   ("Ở bộ xương chơi đàn", "Bạn thấy nó ở bộ xương chơi đàn.", None),
   ("Ở bộ xương vơ tiền", "Bạn thấy nó ở bộ xương vơ tiền.", None),
 ], fb="Các bộ xương bắt chước người sống để nhại họ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Lời nhắc ấy dành cho ai, theo bạn?", [
   ("Cho người giàu", "Bạn thấy nó dành cho người giàu.", None),
   ("Cho mọi người", "Bạn thấy nó dành cho mọi người.", None),
   ("Cho chính mình", "Bạn thấy nó dành cho chính mình.", None),
 ], fb="'Memento mori': hãy nhớ mình sẽ chết, để sống cho tử tế.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc trái sang góc phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ của cải đến tình yêu", "Bạn thấy từ nhà vua ôm vàng đến đôi tình nhân.", None),
   ("Từ sợ hãi đến lặng lẽ", "Bạn thấy từ nỗi sợ đến sự lặng lẽ.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ góc trái sang góc phải nhé.", None),
 ], fb="Hai góc dưới là hai cách con người giữ lấy điều mình yêu.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại đôi tình nhân", "Bạn muốn nhìn lại đôi tình nhân, mình cùng quay về góc phải nhé.", b("BRANCH_2D")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Cái chết công bằng với mọi người", "Bạn chọn nghĩ về việc không ai thoát được.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bruegel vẽ cái chết không phải để dọa, mà có thể để nhắc người ta sống khác đi. Theo bạn, bức tranh muốn người xem làm gì?", [
   ("Sợ hãi", "Bạn thấy bức tranh muốn người xem sợ.", None),
   ("Sống tử tế hơn", "Bạn thấy bức tranh muốn người xem sống tử tế hơn.", None),
   ("Bớt tham lam", "Bạn thấy bức tranh muốn người xem bớt tham lam.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Nhà vua không ăn năn, vẫn với tay về của cải: một bài học rõ ràng.", d=q("Q3A.6"),
    **trig("Người dùng hỏi nhà vua đang làm gì", "C5")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy nỗi sợ.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng mất người thân sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý nhà vua, người để ý cỗ xe, người để ý đôi tình nhân.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn nhìn cả vùng đất từ trên cao, như đứng trên một ngọn đồi, bên ngoài mọi chuyện. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người được báo trước", "Bạn thấy mình như người được báo trước.", q("Q3B.2_A")),
   ("Như người may mắn", "Bạn thấy mình may mắn vì ở ngoài tranh.", q("Q3B.2_B")),
   ("Như người cũng ở trong đó", "Bạn thấy mình rồi cũng ở trong đó.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bức tranh là một lời báo trước, bạn sẽ làm gì khác đi sau khi xem?", [
   ("Trân trọng người thân", "Bạn sẽ trân trọng người thân hơn.", None),
   ("Bớt lo chuyện nhỏ", "Bạn sẽ bớt lo những chuyện nhỏ.", None),
   ("Chưa biết", "Bạn chưa biết, nhưng sẽ nghĩ về nó.", None),
 ], fb="Một bức tranh về cái chết có thể là một bức tranh về cách sống.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Người xem đứng ngoài, an toàn. Bạn thấy cảm giác an toàn ấy thật hay tạm thời?", [
   ("Thật", "Bạn thấy nó thật.", None),
   ("Tạm thời", "Bạn thấy nó chỉ tạm thời.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này đáng nghĩ.", None),
 ], fb="Bức tranh không để người xem quên rằng mình cũng là người.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn cũng ở trong tranh, bạn nghĩ mình sẽ là ai?", [
   ("Người chạy trốn", "Bạn nghĩ mình sẽ là người chạy trốn.", None),
   ("Đôi tình nhân", "Bạn nghĩ mình sẽ là đôi tình nhân.", None),
   ("Người rút kiếm", "Bạn nghĩ mình sẽ là người rút kiếm.", None),
 ], fb="Đặt mình vào tranh là cách nghĩ về chính mình.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con quạ đậu trên lưng ngựa quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ta thấy hết rồi", "Bạn nghe nó nói nó đã thấy hết.", None),
   ("Đừng sợ quá", "Bạn nghe nó bảo đừng sợ quá.", None),
   ("Mình không đoán được", "Một con quạ thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh từng làm bìa album nhạc rock, xuất hiện trong thơ và tiểu thuyết. Bạn nghĩ vì sao nó vẫn cuốn hút người hôm nay?", [
   ("Vì ai cũng sợ chết", "Bạn nghĩ vì ai cũng sợ chết.", None),
   ("Vì nó đầy chi tiết", "Bạn nghĩ vì nó đầy chi tiết để tìm.", None),
   ("Vì nó nói thật", "Bạn nghĩ vì nó nói thật về đời người.", None),
 ], fb="Một bức tranh thế kỷ 16 vẫn nói chuyện được với thời nay.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh xuất hiện ở đâu ngày nay", "C10")),
}

B3C = {
 "Q3C.1": Q("Trong tranh, cái chết bắt đi tất cả: vua, hồng y, lính, nông dân, đôi tình nhân. Bạn thấy sự 'công bằng' ấy thế nào?", [
   ("An ủi", "Bạn thấy nó an ủi: ai cũng như ai.", q("Q3C.2_A")),
   ("Đáng sợ", "Bạn thấy nó đáng sợ.", q("Q3C.2_B")),
   ("Một lời nhắc sống tốt", "Bạn thấy nó nhắc mình sống tốt.", q("Q3C.2_C")),
 ], fb="Trước cái chết, quyền lực và của cải đều vô ích.",
    **trig("Người dùng hỏi cái chết bắt đi những ai", "C4")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn nghĩ về sự ngắn ngủi của đời người. Bạn thấy cảm giác ấy có giống khi nhìn bức tranh này không?", [
   ("Có, rất giống", "Bạn nhận ra bức tranh chạm vào điều mình từng nghĩ.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn bốn trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nỗi sợ cái chết có thể làm người ta tham lam hơn, hoặc tử tế hơn. Bạn thấy nhà vua trong tranh chọn đường nào?", [
   ("Tham lam hơn", "Bạn thấy ông chọn tham lam.", None),
   ("Không kịp chọn", "Bạn thấy ông không kịp chọn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại bàn tay ông nhé.", None),
 ], fb="Nhà vua đến cuối vẫn với tay về của cải, không nghĩ tới ăn năn.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu ai rồi cũng phải chết, theo bạn điều gì đáng giữ nhất khi còn sống?", [
   ("Người mình yêu", "Bạn chọn người mình yêu.", None),
   ("Những việc tốt", "Bạn chọn những việc tốt.", None),
   ("Khoảnh khắc hiện tại", "Bạn chọn khoảnh khắc hiện tại.", None),
 ], fb="Đôi tình nhân giữ lấy âm nhạc, nhà vua giữ lấy vàng.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một lời nhắc rằng ai rồi cũng phải chết. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một lời nhắc rằng ai rồi cũng phải chết. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó bớt đáng sợ", "Bạn thấy bức tranh bớt đáng sợ, giống một lời nhắc hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại nhà vua", "Bạn muốn nhìn lại nhà vua, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Bruegel lấy ý từ đâu?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Ai bị bắt đi?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Cỗ xe và sợi chỉ?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Cái bẫy quan tài?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Bàn tiệc và đôi tình nhân?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Bản chép và văn hóa đại chúng?", "", q("Q3D.2_G"), {"context": ["C9", "C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Tranh vẽ khoảng năm 1562, khi dịch hạch là nỗi sợ thường trực; nó còn ghi lại trang phục, trò chơi, nhạc cụ thời ấy. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó thật hơn", "Bạn thấy bức tranh thật hơn.", S4),
   ("Có, thấy nó như tài liệu", "Bạn thấy bức tranh như một tài liệu về đời sống.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bối cảnh giúp mình hiểu nỗi sợ trong tranh."),
 "Q3D.2_B": Q("Bruegel gộp 'Vũ điệu của cái chết' của tranh khắc phương Bắc với 'Chiến thắng của cái chết' của bích họa Ý. Bạn có muốn lùi ra nhìn toàn cảnh không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng lùi ra nhìn cả bức tranh nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết nguồn gốc giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Vua, hồng y, lính, nông dân đều bị bắt đi; nhà vua sắp chết vẫn với về thùng vàng. Bạn có muốn nhìn lại nhà vua không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Không ai thoát, dù giàu hay nghèo."),
 "Q3D.2_D": Q("Bộ xương chơi đàn quay trên xe đầu lâu; người phụ nữ cầm sợi chỉ sắp bị kéo cắt, gợi nữ thần số mệnh. Bạn có muốn nhìn lại cỗ xe không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về cỗ xe nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một sợi chỉ mảnh là cả một đời người."),
 "Q3D.2_E": Q("Cái bẫy hình quan tài có thánh giá; bộ xương cưỡi ngựa có lẽ gợi Bốn Kỵ sĩ Khải Huyền; chuông báo tận thế vang ở góc trên. Bạn thấy hình ảnh nào ám ảnh nhất?", [
   ("Cái bẫy", "Bạn thấy cái bẫy ám ảnh nhất.", None),
   ("Kỵ sĩ", "Bạn thấy kỵ sĩ ám ảnh nhất.", None),
   ("Tiếng chuông", "Bạn thấy tiếng chuông ám ảnh nhất.", None),
 ], fb="Bức tranh gom nhiều hình ảnh tận thế vào một khung.", d=S4),
 "Q3D.2_F": Q("Bàn tiệc bị phá, anh hề trốn dưới bàn; đôi tình nhân vẫn hát, không biết bộ xương sau lưng chơi đàn theo. Bạn có muốn nhìn lại góc ấy không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc phải nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Góc nhỏ nhất lại là góc được nhớ nhiều nhất."),
 "Q3D.2_G": Q("Con cháu Bruegel chép lại năm bản từ phác thảo; bức tranh còn làm bìa album, vào thơ, vào tiểu thuyết. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Các bản chép", "Bạn thấy chuyện các bản chép đáng nhớ nhất.", S4),
   ("Bìa album nhạc", "Bạn thấy chuyện bìa album đáng nhớ nhất.", S4),
   ("Bài thơ", "Bạn thấy bài thơ về đôi tình nhân đáng nhớ nhất.", S4),
 ], fb="Bức tranh sống tiếp qua nhiều đời người xem."),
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
   ("Qua mắt nhà vua", "Bạn nhìn từ nhà vua: tất cả của cải không đổi được một hạt cát.", None),
   ("Qua mắt cô gái đang hát", "Bạn nhìn từ cô gái: chỉ thấy người mình yêu.", None),
   ("Qua mắt anh hề", "Bạn nhìn từ gầm bàn: trốn được lúc nào hay lúc ấy.", None),
   ("Qua mắt Bruegel", "Bạn nhìn từ họa sĩ: vẽ cái chết để nhắc người sống.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước đội quân xương ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn nhà vua ngã xuống, vẫn với về thùng vàng, sau lưng là chiếc đồng hồ cát.",
  "Bạn đã để ý cỗ xe chở đầu lâu, con ngựa gầy và bộ xương ôm cây đàn quay.",
  "Bạn nhớ đám đông bị dồn vào cái bẫy hình quan tài, hàng hàng bộ xương cầm khiên.",
  "Bạn đã nhìn đôi tình nhân vẫn mải đàn hát giữa bàn tiệc bị phá.",
  "Bạn nhớ vùng đất cháy sém, khói lửa và những con tàu đắm phía xa.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
