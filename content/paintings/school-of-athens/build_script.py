"""Kịch bản Socratic: Trường học Athens (Raphael). Chạy: python content/paintings/school-of-athens/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The School of Athens"
BRIEF = {
 "title_vi": "Trường học Athens", "artist_vi": "Raphael", "painting_type": "group",
 "figure_terms": "các nhà hiền triết",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Hai người ở giữa", "short": "Hai người ở giữa",
   "keywords": ["hai người ở giữa", "plato", "aristotle", "chỉ lên", "úp tay", "ở giữa"]},
  {"id": "BRANCH_2B", "title": "Người ngồi tì tay", "short": "Người ngồi tì tay",
   "keywords": ["người ngồi", "tì tay", "một mình", "khối đá", "heraclitus", "trầm tư"]},
  {"id": "BRANCH_2C", "title": "Nhóm bên trái", "short": "Nhóm bên trái",
   "keywords": ["bên trái", "người viết", "cuốn sách", "pythagoras", "áo trắng"]},
  {"id": "BRANCH_2D", "title": "Nhóm bên phải", "short": "Nhóm bên phải",
   "keywords": ["bên phải", "compa", "cái bảng", "cúi xuống", "euclid", "quả cầu"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Không khí của trường học", "focus": "không khí tranh luận, suy tư, học hỏi"},
                 "BRANCH_3B": {"title": "Bước vào trường học", "focus": "người xem như bước tiếp vào không gian của bức tranh"},
                 "BRANCH_3C": {"title": "Quá khứ và hiện tại", "focus": "các triết gia cổ đại mang gương mặt người thời Phục Hưng"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh vẽ gì, cho ai", "source": W, "keywords": ["vẽ gì", "vẽ khi nào", "ai đặt", "vatican", "căn phòng", "julius"],
   "trigger_condition": "Hỏi bức tranh vẽ gì, vẽ khi nào, ở đâu",
   "content": "Raphael vẽ bức bích họa này trong những năm 1509–1511, theo lệnh Giáo hoàng Julius II, trên tường phòng Stanza della Segnatura trong Cung điện Tông tòa ở Vatican. Tranh vẽ một cuộc hội tụ của các nhà toán học, triết gia, nhà khoa học cổ đại. Cái tên 'Trường học Athens' không phải do Raphael đặt; đề tài thật của tranh là triết học."},
  {"code": "C2", "topic": "Plato và Aristotle", "source": W, "keywords": ["plato", "aristotle", "chỉ lên", "chỉ xuống", "cuốn sách", "hai người ở giữa"],
   "trigger_condition": "Hỏi hai người ở giữa là ai, vì sao chỉ tay",
   "content": "Hai người ở giữa là Plato (bên trái) và học trò của ông là Aristotle (bên phải). Plato già, tóc bạc, đi chân trần, cầm cuốn 'Timaeus' và chỉ tay lên trời; Aristotle ở tuổi trung niên, áo viền vàng, cầm cuốn 'Đạo đức học' và đưa bàn tay ngang về phía trước. Nhiều người hiểu hai cử chỉ ấy là hai hướng triết học: Plato hướng về thế giới ý niệm, Aristotle hướng về thế giới thực."},
  {"code": "C3", "topic": "Những nhân vật khác", "source": W, "certainty": "contested", "keywords": ["là ai", "nhân vật", "socrates", "pythagoras", "euclid", "triết gia"],
   "trigger_condition": "Hỏi các nhân vật khác là ai",
   "content": "Những người thường được nhận ra gồm Socrates, Pythagoras, Archimedes, Heraclitus, Ibn Rushd (Averroes), Euclid và Zarathustra. Nhưng ngoài Plato và Aristotle, việc xác định đều là suy đoán, vì Raphael không ghi tên ai và không có tài liệu cùng thời giải thích bức tranh."},
  {"code": "C4", "topic": "Gương mặt người thời Phục Hưng", "source": W, "certainty": "contested", "keywords": ["leonardo", "michelangelo", "tự họa", "raphael ở đâu", "gương mặt ai"],
   "trigger_condition": "Hỏi có họa sĩ nào trong tranh không",
   "content": "Người ta tin rằng Plato mang gương mặt của Leonardo da Vinci, còn Heraclitus mang dáng của Michelangelo. Raphael cũng tự vẽ mình đứng cạnh Ptolemy ở góc phải, một trong số rất ít nhân vật nhìn ra phía người xem."},
  {"code": "C5", "topic": "Người ngồi được thêm vào sau", "source": W, "keywords": ["vẽ thêm", "bản vẽ mẫu", "heraclitus", "thêm vào sau", "ambrosiana"],
   "trigger_condition": "Hỏi về người ngồi tì tay một mình",
   "content": "Bản vẽ mẫu khổ lớn của bức tranh, nay ở thư viện Pinacoteca Ambrosiana ở Milan, không có phần kiến trúc phía sau, cũng không có Heraclitus, Raphael và Protogenes. Nghĩa là người ngồi tì tay một mình được thêm vào sau. Một giáo sư phẫu thuật mạch máu còn nhận ra người này có chân bị giãn tĩnh mạch."},
  {"code": "C6", "topic": "Người áo trắng nhìn ra ngoài", "source": W, "certainty": "contested", "keywords": ["áo trắng", "nhìn ra", "hypatia", "người phụ nữ", "nhìn người xem"],
   "trigger_condition": "Hỏi người mặc áo trắng bên trái là ai",
   "content": "Người mặc áo trắng ở bên trái là nhân vật duy nhất nhìn thẳng ra phía người xem. Danh tính vẫn chưa rõ: thường được cho là nhà toán học nữ Hypatia, hoặc Francesco Maria I della Rovere, cháu của Giáo hoàng Julius II."},
  {"code": "C7", "topic": "Kiến trúc và hai bức tượng", "source": W, "keywords": ["kiến trúc", "vòm", "tượng", "apollo", "athena", "minerva"],
   "trigger_condition": "Hỏi về kiến trúc, hai bức tượng",
   "content": "Kiến trúc trong tranh giống nhà thờ Thánh Phêrô mới đang được xây khi ấy. Bức tượng bên trái là thần Apollo, thần ánh sáng, cung tên và âm nhạc, tay cầm đàn lia; bức tượng bên phải là nữ thần trí tuệ Athena trong dáng La Mã là Minerva."},
  {"code": "C8", "topic": "Phối cảnh", "source": W, "keywords": ["phối cảnh", "điểm tụ", "chiều sâu", "học từ ai"],
   "trigger_condition": "Hỏi về phối cảnh, chiều sâu",
   "content": "Bức tranh nổi tiếng với phép phối cảnh chính xác, một đặc trưng của nghệ thuật Phục Hưng mà Raphael học từ Leonardo. Plato và Aristotle đứng đúng ở điểm tụ của kiến trúc, nơi mọi đường thẳng gặp nhau."},
  {"code": "C9", "topic": "Bốn bức tranh trong một căn phòng", "source": W, "keywords": ["căn phòng", "bốn bức", "thần học", "thơ ca", "công lý"],
   "trigger_condition": "Hỏi bức tranh nằm trong căn phòng thế nào",
   "content": "Căn phòng có bốn bức bích họa lớn, mỗi bức cho một lĩnh vực tri thức: triết học, thơ ca, thần học và công lý. Phía trên bức này có dòng chữ 'Hãy tìm hiểu nguyên nhân'. Trường học Athens được cho là bức thứ ba hoàn thành trong phòng."},
  {"code": "C10", "topic": "Các cách diễn giải", "source": W, "certainty": "contested", "keywords": ["ý nghĩa", "diễn giải", "tân platon", "biểu tượng"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì sâu xa",
   "content": "Bức tranh thường được hiểu như lời khích lệ theo đuổi triết học, gắn với tư tưởng Tân Platon thời ấy. Nhưng nhà sử học nghệ thuật Heinrich Wölfflin cho rằng đọc tranh như một mật thư là sai: điều quan trọng là cách Raphael diễn tả trạng thái tâm hồn qua dáng điệu, còn tên người không quá quan trọng."},
  {"code": "C11", "topic": "Những bản vẽ phác còn lại", "source": W, "keywords": ["bản vẽ", "phác thảo", "chuẩn bị", "nghiên cứu"],
   "trigger_condition": "Hỏi Raphael chuẩn bị bức tranh thế nào",
   "content": "Nhiều bản vẽ phác của Raphael cho bức tranh vẫn còn: một nghiên cứu cho nhân vật Diogenes ở bảo tàng Städel (Frankfurt), một nghiên cứu cho nhóm quanh Pythagoras ở bảo tàng Albertina (Vienna). Nhóm triết gia phía trước bên trái gợi nhớ các nhân vật trong tranh 'Sự tôn thờ của các nhà thông thái' của Leonardo."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Hai người ở giữa là ai?",
                     "Có họa sĩ nào được vẽ trong tranh không?", "Vì sao gọi là Trường học Athens?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: những vòm cung cao, hai người đi giữa, và rất nhiều người tụm lại hai bên. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Rộng lớn, hoành tráng", "Những vòm cung nối nhau sâu hút làm không gian như một thánh đường khổng lồ.", q("Q1.1_A")),
   ("Sôi nổi, nhiều người trò chuyện", "Gần như ai cũng đang nói, nghe, viết hay tranh luận với ai đó.", q("Q1.1_B")),
   ("Trật tự, cân đối", "Hai bên gần như đối xứng, mọi thứ hướng về điểm giữa: một trật tự rất rõ.", q("Q1.1_C")),
   ("Trí tuệ, học thuật", "Sách, bảng, compa, quả cầu: bức tranh như một ngôi trường của tri thức.", q("Q1.1_D")),
   ("Đông quá, khó biết nhìn đâu", "Cảm giác ấy rất thật: rất nhiều người, mỗi người một việc, mỗi nhóm một câu chuyện.", q("Q1.1_E")),
   ("Yên bình, trong sáng", "Ánh sáng đều, trời xanh qua vòm cung: không khí rất thanh thản.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng nhóm nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác hoành tráng thường đến từ không gian. Bạn thấy điều gì tạo ra nó rõ nhất?", [
   ("Những vòm cung nối tiếp", "Các vòm cung lặp lại, nhỏ dần về phía xa, như một hành lang không có điểm dừng.", b("BRANCH_2E"), CL),
   ("Hai bức tượng lớn hai bên", "Hai bức tượng đứng cao trong hốc tường như canh giữ cả ngôi trường.", b("BRANCH_2E")),
   ("Hai người đứng giữa bậc thềm", "Hai người đứng trên bậc cao nhất, như chủ nhân của không gian.", b("BRANCH_2A")),
   ("Đám đông hai bên", "Rất nhiều người mà vẫn còn rộng chỗ: điều đó cho thấy không gian lớn thế nào.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem sự hoành tráng ấy được dựng lên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Không khí sôi nổi đến từ những cuộc trò chuyện. Bạn thấy cuộc trò chuyện nào sôi nổi nhất?", [
   ("Giữa hai người ở trung tâm", "Hai người vừa đi vừa trao đổi, mỗi người một cử chỉ tay.", b("BRANCH_2A")),
   ("Nhóm cúi xuống bên trái", "Một nhóm chụm đầu nhìn một người đang ghi chép vào sách.", b("BRANCH_2C")),
   ("Nhóm cúi xuống bên phải", "Những người trẻ chăm chú nhìn một người cầm compa vẽ trên bảng.", b("BRANCH_2D")),
   ("Người ngồi một mình", "Giữa bao cuộc trò chuyện, có một người ngồi im lặng một mình.", b("BRANCH_2B")),
 ], fb="Mình cùng nghe ngóng từng cuộc trò chuyện nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Trật tự thường được dựng bằng những đường thẳng và sự cân bằng. Bạn thấy trật tự rõ nhất ở đâu?", [
   ("Mọi đường dẫn về giữa", "Sàn nhà, vòm cung, mép tường: tất cả đều hướng vào hai người ở giữa.", b("BRANCH_2E"), CL),
   ("Hai nửa tranh cân nhau", "Bên trái một nhóm, bên phải một nhóm, như hai cánh của một con chim.", b("BRANCH_2E")),
   ("Hai người đứng ngay chính giữa", "Hai người là trục của mọi thứ, như tâm của một vòng tròn.", b("BRANCH_2A")),
   ("Các bậc thềm", "Những bậc thềm chia người thành hai tầng: tầng trên đứng, tầng dưới ngồi.", b("BRANCH_2E")),
 ], fb="Mình cùng xem trật tự ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Không khí học thuật thường hiện qua đồ vật và cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Những cuốn sách", "Sách xuất hiện ở nhiều nơi: trong tay, trên đùi, trên bậc thềm.", b("BRANCH_2C")),
   ("Compa và bảng vẽ", "Một người cúi xuống vẽ hình học trên bảng: toán học hiện lên rõ ràng.", b("BRANCH_2D")),
   ("Hai người đang tranh luận", "Hai người ở giữa như đang trao đổi một vấn đề lớn.", b("BRANCH_2A")),
   ("Người ngồi trầm tư", "Một người ngồi suy nghĩ một mình cũng là hình ảnh của trí tuệ.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm những dấu vết của tri thức trong tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Khi tranh quá đông, cách tốt nhất là chọn một điểm để bắt đầu. Bạn muốn bắt đầu từ đâu?", [
   ("Từ chính giữa", "Mình bắt đầu từ hai người đứng giữa, nơi mọi đường đều dẫn tới.", b("BRANCH_2A")),
   ("Từ người nổi bật nhất phía trước", "Người ngồi tì tay ở phía trước là một điểm bắt đầu rất dễ thấy.", b("BRANCH_2B")),
   ("Từ góc dưới bên trái", "Mình bắt đầu từ nhóm đang ghi chép bên trái.", b("BRANCH_2C")),
   ("Từ góc dưới bên phải", "Mình bắt đầu từ nhóm quanh tấm bảng bên phải.", b("BRANCH_2D")),
 ], fb="Bắt đầu từ một điểm giúp bức tranh đông người trở nên dễ đọc hơn.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác yên bình có thể đến từ ánh sáng hay không gian. Với bạn, nó đến từ đâu?", [
   ("Khoảng trời xanh cuối hành lang", "Khoảng trời xanh nhạt ở cuối hành lang mở ra một cảm giác thoáng đãng.", b("BRANCH_2E"), CL),
   ("Màu sắc dịu nhẹ", "Màu áo và màu đá đều nhẹ nhàng, hài hòa.", b("BRANCH_2E")),
   ("Cách mọi người trò chuyện", "Họ tranh luận mà không gay gắt, như những người bạn.", b("BRANCH_2C")),
   ("Hai người bước đi thong thả", "Hai người ở giữa bước đi chậm rãi, như đang dạo bước.", b("BRANCH_2A")),
 ], fb="Mình cùng lần theo cảm giác yên bình ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Hai người đứng giữa", "Mình cùng nhìn gần hai người ở trung tâm nhé.", b("BRANCH_2A")),
   ("Người ngồi một mình phía trước", "Mình cùng nhìn người ngồi tì tay trên khối đá nhé.", b("BRANCH_2B")),
   ("Góc trái phía dưới", "Mình cùng nhìn nhóm đang ghi chép nhé.", b("BRANCH_2C")),
   ("Góc phải phía dưới", "Mình cùng nhìn nhóm quanh tấm bảng nhé.", b("BRANCH_2D")),
   ("Kiến trúc và ánh sáng", "Mình cùng lùi lại nhìn vòm cung và hai bức tượng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần hai người đang bước đi ở chính giữa nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Hai cử chỉ tay khác nhau", "Một người chỉ thẳng lên trời, một người đưa bàn tay úp ngang về phía trước.", q("Q2A.2_A")),
   ("Hai người khác tuổi", "Một ông lão râu tóc bạc và một người đàn ông trung niên.", q("Q2A.2_B")),
   ("Những cuốn sách trong tay", "Mỗi người kẹp một cuốn sách lớn bên tay trái.", q("Q2A.2_C")),
   ("Họ đứng ngay dưới vòm cung", "Vòm cung cuối cùng như một khung cửa lớn ôm lấy hai người.", q("Q2A.2_D")),
 ], fb="Hai người ở giữa là trái tim của cả ngôi trường."),
 "Q2A.2_A": Q("Bạn thử nhìn kỹ hai bàn tay: một ngón trỏ chỉ lên, một bàn tay úp xuống ngang tầm ngực. Hai cử chỉ ấy gợi cho bạn điều gì?", [
   ("Trời và đất", "Một người hướng lên cao, một người hướng về mặt đất phía trước.", None),
   ("Lý tưởng và thực tế", "Một người nói về điều cao xa, một người nói về điều trước mắt.", None),
   ("Hai ý kiến trái ngược", "Như hai người đang tranh luận, mỗi người một lập trường.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý, hai cử chỉ được hiểu theo nhiều cách.", None),
 ], fb="Hai cử chỉ ấy là một trong những hình ảnh nổi tiếng nhất về tranh luận triết học.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao hai người chỉ tay", "C2")),
 "Q2A.3_A": Q("Hai người khác hướng tay nhưng vẫn bước đi cạnh nhau. Bạn thấy mối quan hệ giữa họ thế nào?", [
   ("Thầy và trò", "Một người già hơn, một người trẻ hơn: rất có thể là thầy và trò.", None),
   ("Hai người bạn tranh luận", "Khác ý mà vẫn đi cùng nhau, như hai người bạn biết lắng nghe.", None),
   ("Hai đối thủ", "Mỗi người một hướng, như hai trường phái đối đầu.", None),
 ], fb="Khác biệt mà vẫn sánh bước là một hình ảnh đẹp về tranh luận.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải chọn đứng về phía một trong hai người, bạn sẽ chọn ai?", [
   ("Người chỉ lên trời", "Bạn nghiêng về những điều lý tưởng, cao xa.", None),
   ("Người úp tay xuống", "Bạn nghiêng về những điều thực tế, trước mắt.", None),
   ("Mình muốn ở giữa", "Có lẽ cả hai đều cần thiết, như hai người cùng bước đi.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử so hai gương mặt: một ông lão râu tóc bạc, một người đàn ông râu nâu. Bạn đọc thấy gì ở mỗi người?", [
   ("Ông lão thông thái, người kia nhiệt huyết", "Tuổi tác và sức trẻ, mỗi bên một thế mạnh.", None),
   ("Ông lão điềm tĩnh, người kia quyết đoán", "Một người bình thản chỉ lên, một người dứt khoát đưa tay ra.", None),
   ("Cả hai đều nghiêm trang", "Hai gương mặt cùng toát lên vẻ suy tư nghiêm túc.", None),
 ], fb="Gương mặt và tuổi tác là cách họa sĩ giới thiệu tính cách nhân vật.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ông lão đi chân trần, người kia đi dép và mặc áo viền vàng. Bạn nghĩ chi tiết ấy nói gì?", [
   ("Ông lão giản dị", "Chân trần gợi một người không màng vật chất.", None),
   ("Người kia gần đời sống hơn", "Áo viền vàng và dép cho thấy một người gắn với thế giới thực.", None),
   ("Mình chưa để ý", "Thử nhìn xuống chân hai người nhé, chi tiết này rất nhỏ.", None),
 ], fb="Những chi tiết nhỏ như đôi chân cũng được chọn có chủ ý.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi ông lão là ai", "C4")),
 "Q2A.2_C": Q("Mỗi người cầm một cuốn sách lớn: ông lão kẹp sách dựng đứng, người kia đỡ sách nằm ngang. Bạn nghĩ những cuốn sách ấy nói gì?", [
   ("Mỗi người có học thuyết riêng", "Cuốn sách như tác phẩm của chính họ, như thẻ tên của mỗi người.", None),
   ("Cách cầm giống cử chỉ tay", "Tinh mắt đấy: sách dựng đứng như ngón tay chỉ lên, sách nằm ngang như bàn tay úp.", None),
   ("Chỉ là đồ vật", "Với bạn, sách chỉ cho thấy họ là người có học.", None),
 ], fb="Đồ vật trong tay nhân vật thường là lời giới thiệu thầm lặng.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết hai cuốn sách là gì", b("BRANCH_3D"))),
 "Q2A.2_D": Q("Hai người đứng ngay dưới vòm cung cuối, trên nền trời sáng. Vị trí ấy làm họ trông thế nào?", [
   ("Như được đóng khung", "Vòm cung làm một khung tranh trong khung tranh cho hai người.", None),
   ("Như có hào quang", "Nền trời sáng sau lưng như vầng sáng tôn vinh họ.", None),
   ("Như đang bước ra từ xa", "Họ như vừa từ cuối hành lang đi tới phía người xem.", None),
 ], fb="Đặt nhân vật trước nền sáng là cách làm họ nổi bật mà không cần thêm gì.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Mọi đường thẳng của kiến trúc đều chạy về đúng chỗ hai người đứng. Bạn nghĩ họa sĩ muốn nói gì?", [
   ("Họ là trung tâm của tri thức", "Cả ngôi trường như xoay quanh hai người này.", b("BRANCH_3A")),
   ("Mắt người xem phải tìm đến họ", "Dù nhìn ở đâu, cuối cùng ta cũng được dẫn về giữa.", b("BRANCH_3B")),
   ("Mình muốn nhìn lại kiến trúc", "Mình cùng lùi lại nhìn vòm cung và các đường thẳng nhé.", b("BRANCH_2E")),
 ], fb="Phối cảnh thời Phục Hưng không chỉ để giống thật mà còn để dẫn ánh nhìn."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người ngồi ở phía trước, tì khuỷu tay lên khối đá nhé. Điều gì ở người ấy thu hút bạn đầu tiên?", [
   ("Tách khỏi đám đông", "Giữa bao nhóm người trò chuyện, người này ngồi tách riêng, không nói với ai.", q("Q2B.2_A")),
   ("Dáng tì tay suy nghĩ", "Tay chống đầu, mắt nhìn xuống: một dáng suy tư rất quen thuộc.", q("Q2B.2_B")),
   ("Trang phục khác mọi người", "Áo màu tím sẫm và đôi ủng, khác hẳn những tấm áo choàng cổ điển quanh đó.", q("Q2B.2_C")),
   ("Đang viết gì đó", "Một tay cầm bút, như đang ghi lại một ý nghĩ.", q("Q2B.2_B")),
 ], fb="Người ngồi một mình là một trong những nhân vật bí ẩn nhất của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nghĩ: giữa một ngôi trường đầy người trò chuyện, vì sao có người lại chọn ngồi một mình?", [
   ("Vì đang suy nghĩ rất sâu", "Có những ý nghĩ cần im lặng mới tìm ra.", None),
   ("Vì tính cách cô độc", "Có người thích một mình hơn là đám đông.", None),
   ("Vì không đồng ý với ai", "Ngồi tách ra cũng có thể là một cách bất đồng.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình nhìn tiếp nhé.", None),
 ], fb="Sự cô độc giữa đám đông luôn thu hút ánh nhìn.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Mình thử tưởng tượng xóa người ngồi này đi. Phần phía trước bức tranh sẽ trông thế nào?", [
   ("Trống trải", "Bậc thềm phía trước sẽ có một khoảng trống lớn ở giữa.", None),
   ("Mất một điểm nhấn", "Người này là điểm nghỉ của mắt giữa các nhóm đông người.", None),
   ("Không khác mấy", "Với bạn, các nhóm khác đã đủ làm bức tranh trọn vẹn.", None),
 ], fb="Thử bỏ đi một nhân vật là cách thấy nhân vật ấy đang làm gì cho bức tranh.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi người ngồi có phải được vẽ thêm không", "C5")),
 "Q2B.4_A": Q("Nếu phải đặt cho người ngồi một từ, bạn chọn từ nào?", [
   ("Trầm tư", "Một người chìm trong suy nghĩ của chính mình.", None),
   ("Cô đơn", "Một người lẻ loi giữa đám đông.", None),
   ("U sầu", "Gương mặt cúi xuống có một vẻ buồn khó tả.", None),
   ("Tập trung", "Một người dồn hết tâm trí vào trang viết.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ dáng ngồi: khuỷu tay tì lên khối đá, đầu tựa vào tay, mắt nhìn xuống. Dáng ngồi ấy gợi cho bạn cảm giác gì?", [
   ("Nặng nề suy nghĩ", "Như mang một suy nghĩ nặng tới mức phải lấy tay đỡ đầu.", None),
   ("Mệt mỏi", "Một dáng ngồi của người đã làm việc rất lâu.", None),
   ("Bình thản", "Một dáng nghỉ ngơi thoải mái giữa giờ học.", None),
 ], fb="Dáng tì tay suy nghĩ là một trong những dáng người được vẽ lại nhiều nhất trong nghệ thuật.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người này ngồi gần như ngay trước hai người ở giữa, nhưng không nhìn họ. Bạn thấy điều đó có ý nghĩa gì?", [
   ("Đi con đường riêng", "Không theo ai, người này có hướng suy nghĩ của riêng mình.", None),
   ("Không quan tâm tới tranh luận", "Có những người không cần tham gia tranh luận để suy nghĩ.", None),
   ("Chỉ là tình cờ", "Với bạn, đó chỉ là vị trí ngồi.", None),
 ], fb="Hướng nhìn của nhân vật nói lên mối quan hệ của họ với những người xung quanh.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Người ngồi mặc áo tím sẫm và đi ủng, khác với áo choàng cổ điển của nhiều người khác. Bạn nghĩ sự khác biệt ấy nói gì?", [
   ("Người này thuộc thời khác", "Trang phục như của người thời Phục Hưng hơn là người cổ đại.", None),
   ("Một người lao động", "Đôi ủng và áo làm việc gợi một người thợ hơn là học giả.", None),
   ("Chỉ để tạo màu khác", "Một mảng màu đậm giúp phía trước bức tranh có điểm nhấn.", None),
 ], fb="Trang phục lạc kiểu thường là một manh mối, không phải sự tình cờ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Có người cho rằng người ngồi này mang dáng dấp của một nghệ sĩ cùng thời với họa sĩ. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Một lời chào gửi tới một người cùng thời là ý tưởng rất hay.", None),
   ("Khó tin", "Không có gì ghi lại, nên đó vẫn chỉ là suy đoán.", None),
   ("Mình muốn biết là ai", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", None),
 ], fb="Đặt người đương thời vào tranh cổ là một trò chơi nghệ sĩ thời Phục Hưng rất thích.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết người ngồi là ai", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn nhóm người ở góc dưới bên trái nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Người đang viết vào sách", "Một người ngồi xổm, chăm chú ghi chép vào một cuốn sách lớn.", q("Q2C.2_A")),
   ("Những người chen nhau ghé xem", "Nhiều người chen nhau cúi xuống, như sợ bỏ lỡ điều gì.", q("Q2C.2_B")),
   ("Người mặc áo trắng", "Một người mặc áo trắng đứng hơi tách ra, nhìn thẳng ra phía ngoài.", q("Q2C.2_C")),
   ("Đứa trẻ và tấm bảng nhỏ", "Một cậu bé đang đỡ một tấm bảng nhỏ có vẽ hình.", q("Q2C.2_A")),
 ], fb="Nhóm bên trái là nơi tri thức đang được ghi lại."),
 "Q2C.2_A": Q("Bạn thử nhìn người đang ghi chép: ngồi xổm, cuốn sách trên đùi, mắt nhìn trang giấy. Người ấy đang làm gì, theo bạn?", [
   ("Giảng giải cho người khác", "Viết để người xung quanh cùng đọc, như một người thầy.", None),
   ("Ghi lại một khám phá", "Như vừa tìm ra điều gì, phải ghi lại ngay.", None),
   ("Tính toán", "Tấm bảng nhỏ bên cạnh có những hình và con số, như một phép tính.", None),
 ], fb="Người ghi chép là trung tâm nhỏ của nhóm bên trái.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người viết sách là ai", "C3")),
 "Q2C.3_A": Q("Những người xung quanh chen nhau nhìn vào cuốn sách. Bạn đọc thấy gì trên gương mặt họ?", [
   ("Tò mò", "Như muốn biết điều gì đang được viết ra.", None),
   ("Ngưỡng mộ", "Như đang chứng kiến một người tài giỏi làm việc.", None),
   ("Nghi ngờ", "Có người như đang kiểm tra lại điều vừa viết.", None),
 ], fb="Phản ứng của những người xung quanh cho thấy tầm quan trọng của người ở giữa nhóm.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bạn thử đếm những người cúi xuống trong nhóm này. Họ tạo thành hình gì?", [
   ("Một vòng tròn", "Họ vây quanh người ghi chép như một vòng tròn khép kín.", None),
   ("Một làn sóng", "Các đầu người lên xuống như làn sóng.", None),
   ("Một chùm", "Họ chụm lại thành một khối như chùm nho.", None),
 ], fb="Cách nhân vật tụ lại tạo nên những hình khối ẩn trong bố cục.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nhóm bên trái chụm sát, còn hai người ở giữa đứng thoáng. Bạn thấy sự khác biệt ấy có tác dụng gì?", [
   ("Làm hai người ở giữa nổi bật", "Khoảng thoáng quanh họ tách họ khỏi đám đông.", None),
   ("Cho thấy hai kiểu học", "Học theo nhóm và tranh luận tay đôi, hai cách học khác nhau.", None),
   ("Tạo nhịp cho bức tranh", "Đông và thưa xen nhau như nhịp nhạc.", None),
 ], fb="Sự đan xen giữa đông và thưa là một bí quyết bố cục của bức tranh đông người.", d=b("BRANCH_3B")),
 "Q2C.2_C": Q("Người mặc áo trắng là một trong rất ít nhân vật nhìn thẳng ra ngoài. Bạn cảm thấy thế nào khi gặp ánh mắt ấy?", [
   ("Như được mời vào", "Ánh mắt ấy như mời người xem bước vào ngôi trường.", None),
   ("Như bị quan sát", "Như có người trong tranh đang nhìn lại mình.", None),
   ("Tò mò người ấy là ai", "Một ánh nhìn trực diện luôn khiến ta muốn biết đó là ai.", None),
 ], fb="Một ánh mắt nhìn ra ngoài là sợi dây nối người xem với bức tranh.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi người áo trắng là ai", "C6")),
 "Q2C.3_C": Q("Người áo trắng đứng giữa đám đông nhưng lại có vẻ tách biệt, yên lặng. Bạn nghĩ đó là kiểu người thế nào?", [
   ("Một người quan sát", "Không tham gia, chỉ lặng lẽ nhìn mọi thứ.", None),
   ("Một người đặc biệt", "Áo trắng và ánh nhìn làm người ấy khác hẳn những người khác.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, chính các học giả cũng chưa chắc.", None),
 ], fb="Những nhân vật bí ẩn là lời mời người xem tiếp tục nhìn và hỏi.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn nhóm người ở góc dưới bên phải nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Người cầm compa vẽ hình", "Một người cúi hẳn xuống, cầm compa vẽ hình trên một tấm bảng.", q("Q2D.2_A")),
   ("Những người trẻ chăm chú", "Mấy người trẻ quỳ, cúi quanh tấm bảng, mắt dán vào hình vẽ.", q("Q2D.2_B")),
   ("Hai người cầm quả cầu", "Phía sau có hai người, mỗi người cầm một quả cầu.", q("Q2D.2_C")),
   ("Người nhìn ra ở mép phải", "Ở sát mép phải có một gương mặt trẻ đang nhìn ra phía người xem.", q("Q2D.2_C")),
 ], fb="Nhóm bên phải là nơi toán học và thiên văn được giảng dạy."),
 "Q2D.2_A": Q("Bạn thử nhìn người đang cúi xuống vẽ: lưng cong, tay cầm compa đặt lên tấm bảng. Người ấy trông như thế nào?", [
   ("Một người thầy tận tâm", "Cúi xuống ngang tầm học trò để giảng giải.", None),
   ("Một người say mê công việc", "Như quên hết xung quanh, chỉ còn hình vẽ trước mặt.", None),
   ("Một người khiêm tốn", "Một người thầy không đứng cao mà cúi thấp xuống.", None),
 ], fb="Người cầm compa là hình ảnh của việc dạy và học bằng hình học.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi người cầm compa là ai", "C3")),
 "Q2D.3_A": Q("Nhóm bên trái ghi chép, nhóm bên phải vẽ hình. Bạn thấy hai nhóm khác nhau thế nào?", [
   ("Một bên chữ, một bên hình", "Hai cách nắm bắt tri thức: bằng chữ viết và bằng hình vẽ.", None),
   ("Một bên số, một bên hình học", "Có thể bên trái là số học, bên phải là hình học.", None),
   ("Giống nhau nhiều hơn khác", "Cả hai đều là cảnh người học vây quanh người dạy.", None),
 ], fb="So hai nhóm đối xứng giúp thấy bức tranh được dựng như một bản đối thoại.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Bạn thử nhìn những người trẻ quanh tấm bảng. Mỗi người có một dáng khác nhau. Bạn để ý ai?", [
   ("Người đang chỉ tay vào hình", "Như vừa hiểu ra, muốn nói ngay cho người bên cạnh.", None),
   ("Người cúi sát nhất", "Như sợ bỏ lỡ một nét vẽ nào.", None),
   ("Người ngước lên nhìn người khác", "Như đang hỏi bạn mình có hiểu không.", None),
 ], fb="Mỗi người học có một cách hiểu khác nhau, và họa sĩ vẽ ra từng cách.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Những người trẻ đang trải qua khoảnh khắc 'à, ra là vậy'. Bạn đã từng có khoảnh khắc ấy khi học điều gì chưa?", [
   ("Có, rất vui", "Khoảnh khắc hiểu ra là niềm vui lớn của việc học.", None),
   ("Có, nhưng hiếm", "Những khoảnh khắc ấy quý chính vì nó hiếm.", None),
   ("Mình không nhớ", "Không nhớ cũng không sao, có lẽ hôm nay khi nhìn tranh bạn cũng có một lần.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Phía sau nhóm cầm compa có hai người cầm quả cầu, và cạnh đó là một gương mặt trẻ nhìn ra. Bạn thấy phần này thế nào?", [
   ("Như một nhóm khác đang trò chuyện", "Hai người cầm quả cầu như đang bàn về trời và đất.", None),
   ("Gương mặt nhìn ra rất đáng chú ý", "Ánh mắt hướng ra ngoài làm gương mặt ấy nổi bật giữa nhóm.", None),
   ("Mình chưa để ý phần này", "Phần này nằm sát mép phải nên dễ bị bỏ qua.", None),
 ], fb="Những góc khuất ở mép tranh thường giấu những bất ngờ.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Gương mặt trẻ nhìn ra ở mép phải được cho là chính họa sĩ tự vẽ mình. Bạn nghĩ vì sao họa sĩ lại đặt mình ở góc ấy?", [
   ("Để khiêm tốn", "Đứng ở rìa, không giành chỗ của các bậc hiền triết.", None),
   ("Để ký tên bằng gương mặt", "Một cách ký tên không cần chữ.", None),
   ("Để nhìn người xem", "Từ góc ấy, họa sĩ như chào người xem bước vào.", None),
 ], fb="Một bức tự họa giấu trong tranh là lời nhắn của họa sĩ gửi người xem.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi họa sĩ có trong tranh không", "C4")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn khung kiến trúc nhé. Bạn thấy không gian được dựng thế nào?", [
   ("Những vòm cung nối tiếp", "Ba vòm cung lớn nhỏ dần về phía xa, tạo một hành lang sâu.", None),
   ("Như một nhà thờ lớn", "Trần vòm, cột lớn, hốc tượng: không gian như một thánh đường.", None),
   ("Không có tường đóng kín", "Cuối hành lang là trời xanh, không có tường đóng kín.", None),
   ("Rất cân đối", "Hai bên gần như đối xứng hoàn hảo.", None),
 ], fb="Kiến trúc là sân khấu nâng tầm cho mọi nhân vật trong tranh.", d=q("Q2E.2")),
 "Q2E.2": Q("Hai bên tường có hai bức tượng lớn trong hốc. Bạn thử đoán họ là ai qua những gì họ cầm?", [
   ("Bên trái cầm đàn, như một vị thần âm nhạc", "Bức tượng bên trái cầm một cây đàn lia.", None),
   ("Bên phải cầm khiên, như một nữ thần chiến binh", "Bức tượng bên phải có khiên và mũ giáp.", None),
   ("Mình không nhìn rõ", "Hai bức tượng ở trên cao trong bóng, thử phóng to nhé.", None),
 ], fb="Hai bức tượng như hai vị thần bảo trợ cho ngôi trường.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi hai bức tượng là ai", "C7")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời cuối hành lang", "Khoảng trời sáng ở cuối vòm cung là mảng sáng nhất tranh.", q("Q2E.3_A")),
   ("Hai người ở giữa", "Hai người nổi lên trên nền trời sáng.", q("Q2E.3_B")),
   ("Bậc thềm phía trước", "Bậc thềm đá sáng trải dài ở phía trước.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn màu áo nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Bầu trời sáng ở cuối hành lang khiến bạn cảm thấy thế nào về không gian?", [
   ("Rộng mở", "Không có điểm kết thúc, không gian như mở ra vô tận.", None),
   ("Thoáng đãng", "Ánh sáng tự nhiên làm không gian không bị ngột ngạt.", None),
   ("Như một lối ra", "Cuối hành lang là ánh sáng, như một con đường dẫn tới đâu đó.", None),
 ], fb="Một ô sáng ở cuối không gian là cách mở bức tranh ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai người ở giữa đứng đúng trước khoảng trời sáng. Ánh sáng ấy làm gì cho họ?", [
   ("Làm họ nổi rõ", "Hai bóng người tối hơn trên nền sáng hiện lên rất rõ.", None),
   ("Như một vầng hào quang", "Ánh sáng sau lưng như tôn vinh hai người.", None),
   ("Không thay đổi nhiều", "Với bạn, vị trí ở giữa đã đủ làm họ nổi bật.", None),
 ], fb="Ánh sáng sau lưng là cách tôn vinh nhân vật mà không cần vẽ hào quang.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nheo mắt nhìn màu áo của các nhân vật. Bạn thấy những màu nào lặp lại?", [
   ("Đỏ và xanh", "Đỏ và xanh xuất hiện nhiều nơi, kể cả ở hai người ở giữa.", None),
   ("Màu đất, vàng nhạt", "Những màu ấm nhạt tạo nên sự hài hòa chung.", None),
   ("Trắng", "Vài tấm áo trắng là những điểm sáng giữa đám đông.", None),
 ], fb="Màu sắc lặp lại là sợi chỉ nối những nhóm người riêng lẻ thành một khối.", d=q("Q2E.4")),
 "Q2E.4": Q("Mọi đường thẳng của sàn nhà và vòm cung đều chạy về một điểm. Bạn thử dò theo: điểm ấy nằm ở đâu?", [
   ("Giữa hai người ở trung tâm", "Điểm tụ nằm ngay giữa hai người, gần tay họ.", None),
   ("Ở bầu trời cuối hành lang", "Gần đúng: điểm tụ nằm trước khoảng trời, sau lưng hai người.", None),
   ("Mình không dò được", "Thử dò theo mép các ô sàn ở phía trước nhé.", None),
 ], fb="Đặt nhân vật chính ở điểm tụ là bí quyết làm họ thành trung tâm tự nhiên.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về phối cảnh", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Hai người ở giữa đang tranh luận, còn người ngồi phía trước thì im lặng một mình. Bạn thấy đó là hai cách suy nghĩ khác nhau thế nào?",
   "Nếu người ngồi đứng dậy bước vào cuộc tranh luận, bạn nghĩ anh ta sẽ đứng về phía ai?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Nhóm bên trái ghi chép, nhóm bên phải vẽ hình. Bạn thấy hai nhóm như đang đối thoại với nhau không?",
   "Nếu hai nhóm đổi chỗ cho nhau, bạn nghĩ bức tranh có còn cân bằng không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Kiến trúc dẫn mọi ánh nhìn về hai người ở giữa. Bạn thấy họ được tôn vinh bằng những cách nào?",
   "Nếu hai người đứng ở góc tranh thay vì ở giữa, bạn nghĩ mình có còn nhận ra họ là nhân vật chính không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Hai người ở giữa tranh luận bằng lời, nhóm bên trái thì học bằng sách. Bạn thích cách học nào hơn?",
   "Nếu cả trường học chỉ còn tranh luận mà không có ai ghi chép, bạn nghĩ điều gì sẽ mất đi?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Người ngồi một mình và người thầy cúi xuống dạy học trò. Bạn thấy hai hình ảnh ấy nói gì về việc học?",
   "Nếu người ngồi một mình có học trò vây quanh, bạn nghĩ anh ta có còn bí ẩn không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Họa sĩ tự vẽ mình ở mép phải, ngay dưới vòm cung lớn. Bạn thấy vị trí ấy nói gì về cách họa sĩ nhìn mình?",
   "Nếu họa sĩ tự vẽ mình đứng ở giữa, bạn nghĩ bức tranh sẽ thay đổi ý nghĩa thế nào?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, không khí chung của ngôi trường này là gì?", [
   ("Tranh luận sôi nổi", "Nhiều nhóm đang trao đổi, mỗi người một ý.", q("Q3A.2_A")),
   ("Học hỏi say mê", "Những người trẻ chăm chú quanh người thầy là hình ảnh nổi bật.", q("Q3A.2_B")),
   ("Suy tư sâu lắng", "Có những người im lặng suy nghĩ giữa đám đông.", q("Q3A.2_C")),
   ("Hài hòa", "Mọi người khác ý mà vẫn ở chung một không gian yên bình.", q("Q3A.2_D")),
   ("Nhiều không khí cùng lúc", "Mỗi góc tranh một không khí khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Tranh luận trong tranh là tranh cãi gay gắt hay trao đổi cởi mở, theo bạn?", [
   ("Trao đổi cởi mở", "Không ai giận dữ, mọi người như đang lắng nghe nhau.", None),
   ("Có lúc gay gắt", "Những cử chỉ tay mạnh cho thấy có những ý kiến rất khác nhau.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý, vì ta không nghe được họ nói gì.", None),
 ], fb="Tranh luận mà vẫn tôn trọng nhau là một lý tưởng của tri thức.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự say mê học hỏi hiện ra rõ nhất ở ai?", [
   ("Những người trẻ quanh tấm bảng", "Họ cúi sát như không muốn bỏ lỡ điều gì.", None),
   ("Người ghi chép bên trái", "Người ấy chìm hẳn vào trang sách.", None),
   ("Những người cúi xuống bên trái", "Họ chen nhau để nhìn rõ hơn.", None),
 ], fb="Sự say mê có thể đọc được qua dáng người, không cần nhìn gương mặt.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự suy tư sâu lắng hiện ra ở đâu?", [
   ("Ở người ngồi tì tay", "Người ngồi một mình là hình ảnh rõ nhất của sự suy tư.", None),
   ("Ở ông lão chỉ tay lên", "Ánh mắt ông như đang nghĩ về điều gì rất xa.", None),
   ("Ở những người đứng lặng", "Có vài người đứng yên lắng nghe, như đang ngẫm nghĩ.", None),
 ], fb="Sự im lặng giữa một nơi sôi nổi là điểm lắng của bức tranh.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự suy tư ấy rõ hơn. Đó là chi tiết nào?", [
   ("Bàn tay đỡ đầu", "Bàn tay tì vào đầu là dấu hiệu quen thuộc của suy nghĩ.", q("Q3A.4")),
   ("Ánh mắt nhìn xuống", "Mắt nhìn xuống như nhìn vào bên trong mình.", q("Q3A.4")),
   ("Khoảng trống quanh người ngồi", "Khoảng trống làm người ấy như ở một thế giới riêng, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự hài hòa giữa những người khác ý đến từ đâu, theo bạn?", [
   ("Từ không gian chung", "Một mái vòm chung ôm tất cả mọi người.", None),
   ("Từ mục đích chung", "Ai cũng đang tìm kiếm tri thức, dù theo đường khác nhau.", None),
   ("Từ cách họa sĩ sắp xếp", "Bố cục cân đối làm mọi thứ hài hòa.", None),
 ], fb="Hài hòa không có nghĩa là giống nhau, mà là cùng tồn tại.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái qua giữa sang phải, bạn thấy không khí thay đổi thế nào?", [
   ("Từ ghi chép tới tranh luận tới giảng dạy", "Ba cách học khác nhau trải dọc bức tranh.", None),
   ("Đông ở hai bên, thoáng ở giữa", "Hai bên chen chúc, giữa thì rộng rãi.", None),
   ("Mình chưa thấy quy luật", "Thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Đọc không khí theo chiều ngang là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên không khí cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai người ở giữa", "Mình cùng quay lại hai người ở trung tâm nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Bước vào ngôi trường", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Quá khứ và hiện tại", "Mình cùng nghĩ về những gương mặt người thời Phục Hưng nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một lý tưởng. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một lý tưởng về tri thức", "Một ngôi trường nơi mọi tư tưởng lớn cùng hội tụ.", None),
   ("Niềm tự hào về quá khứ", "Thời Phục Hưng tôn vinh các bậc hiền triết cổ đại.", None),
   ("Một khoảnh khắc trò chuyện", "Đơn giản là một buổi học sôi nổi được giữ lại mãi mãi.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Không khí trí tuệ đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Mỗi nhân vật là một lối vào khác nhau để bước vào bức tranh.", None),
   ("Mỗi người sẽ tìm thấy mình ở một nhóm", "Ai cũng có thể thấy mình trong một kiểu người học.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bậc thềm phía trước như trải ra tới tận chỗ người xem đứng. Bạn cảm thấy mình đang ở vị trí nào so với ngôi trường?", [
   ("Ở ngưỡng cửa, sắp bước vào", "Bậc thềm như mời người xem bước lên.", q("Q3B.2_A")),
   ("Một học trò mới", "Như mình là người mới tới, chưa biết nên đến nhóm nào.", q("Q3B.2_B")),
   ("Một người đứng xem từ xa", "Như đứng bên ngoài nhìn vào một thế giới khác.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này mời người xem bước vào."),
 "Q3B.2_A": Q("Nếu bước vào ngôi trường này, bạn sẽ đi về nhóm nào đầu tiên?", [
   ("Tới hai người ở giữa", "Bạn muốn nghe cuộc tranh luận lớn nhất.", None),
   ("Tới nhóm ghi chép", "Bạn muốn đọc những gì đang được viết.", None),
   ("Tới nhóm vẽ hình", "Bạn muốn xem lời giải của bài toán.", None),
   ("Ngồi cạnh người ở một mình", "Bạn muốn hỏi người ấy đang nghĩ gì.", None),
 ], fb="Chọn nơi mình muốn đến cũng là chọn cách mình muốn học.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là một học trò mới giữa các bậc thầy, bạn cảm thấy thế nào?", [
   ("Choáng ngợp", "Quá nhiều người giỏi giang làm mình thấy nhỏ bé.", None),
   ("Hào hứng", "Có biết bao điều để học, bao người để hỏi.", None),
   ("Rụt rè", "Muốn lại gần nhưng chưa dám bắt chuyện.", None),
 ], fb="Cảm giác của người mới là cảm giác của mọi người khi bắt đầu học một điều.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Đứng từ xa, bạn thấy cả ngôi trường như một khối. Nhìn từ xa giúp bạn thấy điều gì mà nhìn gần không thấy?", [
   ("Sự cân đối của hai bên", "Từ xa mới thấy hai nửa tranh cân nhau thế nào.", None),
   ("Mọi đường dẫn về giữa", "Từ xa thấy rõ các đường thẳng hội tụ.", None),
   ("Nhịp đông thưa của các nhóm", "Từ xa thấy nhịp người như một bản nhạc.", None),
 ], fb="Khoảng cách nhìn cũng là một lựa chọn, mỗi khoảng cách cho một bức tranh khác.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một nhân vật trong tranh có thể hỏi bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Bạn đang tìm hiểu điều gì?", "Một câu hỏi mời bạn tham gia vào ngôi trường.", None),
   ("Bạn đứng về phía ai?", "Một câu hỏi về lựa chọn giữa các hướng suy nghĩ.", None),
   ("Mình không đoán được", "Không sao, mỗi người xem sẽ nghe một câu hỏi khác.", None),
 ], fb="Để nhân vật đặt câu hỏi cho mình là cách bước vào cuộc đối thoại của bức tranh.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh không có bậc thềm, các nhân vật đứng sát mép dưới khung tranh. Cảm giác bước vào có còn không?", [
   ("Không còn", "Bậc thềm là cầu nối giữa không gian của mình và không gian của tranh.", None),
   ("Gần gũi hơn", "Nhân vật sát mép sẽ như đứng ngay trước mặt mình.", None),
   ("Ngột ngạt hơn", "Mất khoảng trống phía trước, bức tranh sẽ chật hơn.", None),
 ], fb="Tưởng tượng một không gian khác giúp thấy không gian hiện tại được tính toán thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh vẽ các nhà hiền triết cổ đại, nhưng nhiều gương mặt được cho là của những người cùng thời với họa sĩ. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Hiện tại ngang hàng với quá khứ", "Người thời Phục Hưng tự đặt mình bên cạnh các bậc thầy cổ đại.", q("Q3C.2_A")),
   ("Một lời tôn vinh đồng nghiệp", "Họa sĩ dành chỗ trong ngôi trường lớn cho những người mình ngưỡng mộ.", q("Q3C.2_B")),
   ("Quá khứ sống lại trong hiện tại", "Tri thức xưa được tái sinh qua những con người mới.", q("Q3C.2_C")),
 ], fb="Trộn quá khứ và hiện tại là một trò chơi thú vị của nghệ sĩ thời Phục Hưng.",
    **trig("Người dùng hỏi gương mặt của ai trong tranh", "C4")),
 "Q3C.2_A": Q("Nếu hôm nay vẽ một 'trường học' của những người bạn ngưỡng mộ, bạn sẽ đặt ai vào đó?", [
   ("Những nhà khoa học", "Những người đã giúp ta hiểu thế giới.", None),
   ("Những nghệ sĩ", "Những người đã làm thế giới đẹp hơn.", None),
   ("Những người thầy của mình", "Những người đã dạy mình trực tiếp.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Họa sĩ đặt cả mình vào tranh, đứng cạnh các bậc thầy. Bạn thấy đó là khiêm tốn hay tự tin?", [
   ("Tự tin", "Dám đứng cùng các bậc thầy là một lời khẳng định.", None),
   ("Khiêm tốn", "Đứng ở mép tranh, không giành chỗ của ai.", None),
   ("Cả hai", "Có mặt nhưng ở rìa: một sự cân bằng tinh tế.", None),
 ], fb="Cách họa sĩ đặt mình vào tranh nói lên cách họ nhìn vị trí của mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Thời Phục Hưng có nghĩa là 'sự tái sinh'. Bạn thấy bức tranh này 'tái sinh' điều gì?", [
   ("Triết học cổ đại", "Tư tưởng của các hiền triết Hy Lạp được đưa trở lại.", None),
   ("Kiến trúc cổ điển", "Vòm cung, tượng thần, cột lớn đều lấy cảm hứng từ cổ đại.", None),
   ("Niềm tin vào con người", "Tôn vinh trí tuệ con người là tinh thần của thời đại.", None),
 ], fb="Một bức tranh có thể là tuyên ngôn của cả một thời đại.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như nơi quá khứ và hiện tại gặp nhau. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Khi các thời đại nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Những gương mặt quen thuộc làm ngôi trường cổ đại gần với mình hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người ngồi một mình", "Mình cùng quay lại người ngồi tì tay nhé.", b("BRANCH_2B")),
 ], fb="Nhìn một bức tranh qua nhiều thời đại thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh vẽ gì, cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C9"]}),
   ("Hai người ở giữa là ai?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Những nhân vật khác là ai?", "", q("Q3D.2_C"), {"context": ["C3", "C6"]}),
   ("Có họa sĩ nào trong tranh không?", "", q("Q3D.2_D"), {"context": ["C4", "C5"]}),
   ("Kiến trúc và tượng có ý nghĩa gì?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Bức tranh có ý nghĩa gì sâu xa?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Raphael đã chuẩn bị thế nào?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh về triết học trong căn phòng có cả thần học, thơ ca và công lý. Điều đó khiến bạn nghĩ gì?", [
   ("Mọi tri thức đều quan trọng", "Một căn phòng tôn vinh mọi lĩnh vực của trí tuệ.", S4),
   ("Triết học là một phần của bức tranh lớn", "Triết học đứng cạnh, không thay thế những lĩnh vực khác.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết bức tranh nằm ở đâu giúp hiểu nó đang 'trò chuyện' với những gì."),
 "Q3D.2_B": Q("Biết hai người là thầy trò với hai hướng triết học, bạn nhìn lại hai cử chỉ tay có thấy khác không?", [
   ("Cử chỉ giờ rõ nghĩa hơn", "Hai bàn tay giờ đã mang theo hai cách nhìn thế giới.", S4),
   ("Mình muốn nhìn lại họ", "Mình cùng quay lại hai người ở giữa nhé.", b("BRANCH_2A")),
   ("Cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để cảm nhận họ.", S4),
 ], fb="Tên tuổi giúp ta hiểu, còn cử chỉ giúp ta nhớ."),
 "Q3D.2_C": Q("Ngoài hai người ở giữa, danh tính các nhân vật khác chỉ là suy đoán. Bạn thấy điều đó thú vị hay khó chịu?", [
   ("Thú vị", "Một bức tranh như câu đố khiến người xem muốn tìm hiểu mãi.", S4),
   ("Hơi khó chịu", "Muốn biết chắc mà không thể biết là cảm giác rất thật.", S4),
   ("Không quan trọng", "Với bạn, dáng điệu và cảm xúc quan trọng hơn tên gọi.", S4),
 ], fb="Có những câu hỏi về nghệ thuật sẽ không bao giờ có câu trả lời chắc chắn."),
 "Q3D.2_D": Q("Người ngồi một mình không có trong bản vẽ mẫu, nghĩa là được thêm vào sau. Bạn có muốn nhìn lại người ấy không?", [
   ("Có", "Mình cùng quay lại người ngồi tì tay nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Một nhân vật được thêm vào sau luôn có lý do để được thêm vào."),
 "Q3D.2_E": Q("Hai vị thần bảo trợ: thần âm nhạc và nữ thần trí tuệ. Bạn thấy họ hợp với ngôi trường này không?", [
   ("Rất hợp", "Ánh sáng, âm nhạc và trí tuệ là nền tảng của học vấn.", S4),
   ("Hơi lạ", "Thần thoại cổ trong một căn phòng của Giáo hoàng là sự kết hợp đáng chú ý.", S4),
   ("Mình muốn nhìn lại kiến trúc", "Mình cùng lùi lại nhìn vòm cung và tượng nhé.", b("BRANCH_2E")),
 ], fb="Hai bức tượng là chìa khóa để hiểu không khí của ngôi trường."),
 "Q3D.2_F": Q("Có người đọc bức tranh như mật thư triết học, có người cho rằng chỉ cần cảm nhận dáng điệu. Bạn nghiêng về cách nào?", [
   ("Giải mã ý nghĩa", "Bạn thích tìm những tầng nghĩa ẩn sau hình ảnh.", None),
   ("Cảm nhận dáng điệu", "Bạn tin vào những gì mắt thấy và lòng cảm.", None),
   ("Cả hai", "Có lẽ một bức tranh hay cho phép cả hai cách đọc.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Raphael đã vẽ phác nhiều lần trước khi vẽ lên tường. Bạn thấy điều đó nói gì về một kiệt tác?", [
   ("Kiệt tác cần chuẩn bị kỹ", "Đằng sau sự hoàn hảo là rất nhiều bản nháp.", S4),
   ("Họa sĩ thay đổi trong quá trình vẽ", "Bản vẽ mẫu khác bản cuối, nghĩa là ý tưởng vẫn lớn dần.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết quá trình tạo ra một tác phẩm giúp mình trân trọng nó hơn."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại ngôi trường qua mắt ai?", [
   ("Qua mắt người ngồi một mình", "Nhìn từ đó, ngôi trường là tiếng ồn quanh một ý nghĩ.", None),
   ("Qua mắt một người học trò trẻ", "Nhìn từ đó, ai cũng là người thầy đáng học.", None),
   ("Qua mắt họa sĩ ở mép phải", "Nhìn từ đó, cả ngôi trường là tác phẩm của mình.", None),
   ("Qua mắt bức tượng trên cao", "Nhìn từ đó, mọi cuộc tranh luận đều nhỏ bé và thoáng qua.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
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
  "Hai người ở giữa là trái tim của ngôi trường, và bạn đã dừng lại đúng chỗ ấy.",
  "Người ngồi một mình là nhân vật bí ẩn nhất, bạn có con mắt tinh tường.",
  "Nhóm ghi chép bên trái là nơi tri thức được lưu lại, bạn đã để ý.",
  "Nhóm vẽ hình bên phải giấu cả gương mặt của họa sĩ, ít người thấy như bạn.",
  "Bạn nhớ cách ngôi trường được dựng lên, như cách nhìn của người họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
