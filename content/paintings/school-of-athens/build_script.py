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
   ("Sôi nổi, nhiều người trò chuyện", "Bạn nghe thấy sự sôi nổi: gần như ai cũng đang nói, nghe, viết hay tranh luận với một người khác.", q("Q1.1_B")),
   ("Trật tự, cân đối", "Bạn cảm được trật tự: hai bên gần như đối xứng, mọi đường sàn và vòm cung đều hướng về điểm giữa.", q("Q1.1_C")),
   ("Trí tuệ, học thuật", "Bạn thấy không khí học thuật: sách, bảng, compa, quả cầu rải khắp nơi như trong một ngôi trường lớn.", q("Q1.1_D")),
   ("Đông quá, khó biết nhìn đâu", "Cảm giác ấy rất thật: rất nhiều người, mỗi người một việc, mỗi nhóm một câu chuyện.", q("Q1.1_E")),
   ("Yên bình, trong sáng", "Bạn cảm được sự thanh thản: ánh sáng trải đều và khoảng trời xanh nhạt mở ra qua những vòm cung.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa gọi được cảm xúc cũng không sao, mình cùng nhìn chậm từng nhóm người, rồi cảm nhận sẽ tự đến.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác hoành tráng thường đến từ không gian. Bạn thấy điều gì tạo ra nó rõ nhất?", [
   ("Những vòm cung nối tiếp", "Các vòm cung lặp lại, nhỏ dần về phía xa, như một hành lang không có điểm dừng.", b("BRANCH_2E"), CL),
   ("Hai bức tượng lớn hai bên", "Bạn để ý hai bức tượng đứng cao trong hốc tường hai bên, to hơn hẳn người thật, như canh giữ ngôi trường.", b("BRANCH_2E")),
   ("Hai người đứng giữa bậc thềm", "Bạn thấy hai người đứng trên bậc cao nhất, ngay giữa khung vòm cung, như hai chủ nhân của cả không gian.", b("BRANCH_2A")),
   ("Đám đông hai bên", "Rất nhiều người mà vẫn còn rộng chỗ: điều đó cho thấy không gian lớn thế nào.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem sự hoành tráng ấy được dựng lên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Không khí sôi nổi đến từ những cuộc trò chuyện. Bạn thấy cuộc trò chuyện nào sôi nổi nhất?", [
   ("Giữa hai người ở trung tâm", "Bạn chọn hai người ở giữa: họ vừa bước vừa trao đổi, mỗi người một cử chỉ tay rất khác nhau.", b("BRANCH_2A")),
   ("Nhóm cúi xuống bên trái", "Bạn để ý nhóm bên trái: mấy người chụm đầu sát nhau, mắt dõi theo một người đang ghi chép vào sách.", b("BRANCH_2C")),
   ("Nhóm cúi xuống bên phải", "Bạn để ý nhóm bên phải: mấy người trẻ cúi sát quanh một người đang cầm compa vẽ hình trên tấm bảng.", b("BRANCH_2D")),
   ("Người ngồi một mình", "Bạn để ý điều ngược lại: giữa bao cuộc trò chuyện, có một người ngồi im lặng một mình ở phía trước.", b("BRANCH_2B")),
 ], fb="Mình cùng nghe ngóng từng cuộc trò chuyện nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Trật tự thường được dựng bằng những đường thẳng và sự cân bằng. Bạn thấy trật tự rõ nhất ở đâu?", [
   ("Mọi đường dẫn về giữa", "Bạn dò theo những đường thẳng: mép sàn, vòm cung, gờ tường đều chạy về chỗ hai người đứng giữa.", b("BRANCH_2E"), CL),
   ("Hai nửa tranh cân nhau", "Bạn thấy hai nửa tranh cân nhau: một nhóm đông bên trái, một nhóm đông bên phải, như hai cánh chim.", b("BRANCH_2E")),
   ("Hai người đứng ngay chính giữa", "Bạn thấy hai người ở giữa như một cái trục: mọi thứ khác xếp quanh họ như quanh tâm một vòng tròn.", b("BRANCH_2A")),
   ("Các bậc thềm", "Bạn để ý những bậc thềm: chúng chia người thành hai tầng, tầng trên đứng trò chuyện, tầng dưới ngồi làm việc.", b("BRANCH_2E")),
 ], fb="Mình cùng xem trật tự ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Không khí học thuật thường hiện qua đồ vật và cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Những cuốn sách", "Bạn để ý những cuốn sách: có cuốn kẹp trong tay, có cuốn mở trên đùi, có cuốn nằm trên bậc thềm.", b("BRANCH_2C")),
   ("Compa và bảng vẽ", "Bạn để ý chiếc compa: một người cúi hẳn xuống vẽ hình lên tấm bảng, như đang giải một bài toán.", b("BRANCH_2D")),
   ("Hai người đang tranh luận", "Bạn thấy trí tuệ trong cuộc trao đổi: hai người ở giữa như đang bàn một vấn đề rất lớn khi bước đi.", b("BRANCH_2A")),
   ("Người ngồi trầm tư", "Bạn thấy trí tuệ trong sự im lặng: một người ngồi tì tay suy nghĩ cũng là một hình ảnh của học vấn.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm những dấu vết của tri thức trong tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Khi tranh quá đông, cách tốt nhất là chọn một điểm để bắt đầu. Bạn muốn bắt đầu từ đâu?", [
   ("Từ chính giữa", "Bạn chọn bắt đầu từ chính giữa: hai người đứng dưới vòm cung cuối, nơi mọi đường thẳng đều dẫn tới.", b("BRANCH_2A")),
   ("Từ người nổi bật nhất phía trước", "Bạn chọn người ngồi tì tay ở phía trước: một mảng áo tím sẫm rất dễ thấy, ngồi tách khỏi mọi nhóm.", b("BRANCH_2B")),
   ("Từ góc dưới bên trái", "Bạn chọn góc dưới bên trái: nhóm người đang chụm quanh một cuốn sách mở, có người ghi chép chăm chú.", b("BRANCH_2C")),
   ("Từ góc dưới bên phải", "Bạn chọn góc dưới bên phải: nhóm người cúi quanh một tấm bảng, có người đang cầm compa vẽ hình.", b("BRANCH_2D")),
 ], fb="Bắt đầu từ một điểm giúp bức tranh đông người trở nên dễ đọc hơn.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác yên bình có thể đến từ ánh sáng hay không gian. Với bạn, nó đến từ đâu?", [
   ("Khoảng trời xanh cuối hành lang", "Bạn để ý khoảng trời xanh nhạt cuối hành lang: không có bức tường nào chặn, không gian như thở ra ngoài.", b("BRANCH_2E"), CL),
   ("Màu sắc dịu nhẹ", "Bạn để ý màu sắc: áo đỏ, xanh, vàng đất bên cạnh nền đá trắng ngà, không mảng nào chói gắt.", b("BRANCH_2E")),
   ("Cách mọi người trò chuyện", "Bạn thấy sự yên bình trong cách họ trò chuyện: tranh luận mà không ai giận dữ, như những người bạn.", b("BRANCH_2C")),
   ("Hai người bước đi thong thả", "Bạn để ý bước chân của hai người ở giữa: thong thả, chậm rãi, như vừa đi dạo vừa trò chuyện.", b("BRANCH_2A")),
 ], fb="Mình cùng lần theo cảm giác yên bình ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Hai người đứng giữa", "Bạn chọn hai người ở giữa: mình cùng nhìn gần cử chỉ tay, gương mặt và cuốn sách của mỗi người nhé.", b("BRANCH_2A")),
   ("Người ngồi một mình phía trước", "Bạn chọn người ngồi tì tay: mình cùng nhìn gần dáng ngồi, tấm áo tím sẫm và trang giấy trên khối đá nhé.", b("BRANCH_2B")),
   ("Góc trái phía dưới", "Bạn chọn góc trái phía dưới: mình cùng nhìn gần người đang ghi chép và những người chen nhau ghé xem nhé.", b("BRANCH_2C")),
   ("Góc phải phía dưới", "Bạn chọn góc phải phía dưới: mình cùng nhìn gần người cầm compa và những người trẻ quanh tấm bảng nhé.", b("BRANCH_2D")),
   ("Kiến trúc và ánh sáng", "Bạn chọn lùi lại: mình cùng nhìn những vòm cung, hai bức tượng lớn và ánh sáng cuối hành lang nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần hai người đang bước đi ở chính giữa nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Hai cử chỉ tay khác nhau", "Một người chỉ thẳng lên trời, một người đưa bàn tay úp ngang về phía trước.", q("Q2A.2_A")),
   ("Hai người khác tuổi", "Bạn để ý tuổi tác: một ông lão râu tóc bạc trắng bên cạnh một người đàn ông râu nâu đang tuổi trung niên.", q("Q2A.2_B")),
   ("Những cuốn sách trong tay", "Bạn để ý những cuốn sách: mỗi người kẹp một cuốn lớn bên tay trái, nhưng cầm theo hai cách khác nhau.", q("Q2A.2_C")),
   ("Họ đứng ngay dưới vòm cung", "Bạn để ý vị trí: vòm cung cuối cùng ôm trọn hai người như một khung cửa lớn mở ra bầu trời.", q("Q2A.2_D")),
 ], fb="Hai người ở giữa là trái tim của cả ngôi trường."),
 "Q2A.2_A": Q("Mình đã phóng to hai bàn tay trên màn hình rồi đó: một ngón trỏ chỉ thẳng lên, một bàn tay úp xuống ngang tầm ngực. Hai cử chỉ ấy gợi cho bạn điều gì?", [
   ("Trời và đất", "Bạn đọc thấy trời và đất: một ngón tay chỉ thẳng lên cao, một bàn tay úp xuống hướng về mặt đất phía trước.", None),
   ("Lý tưởng và thực tế", "Bạn đọc thấy lý tưởng và thực tế: một người hướng về điều cao xa, một người hướng về điều ngay trước mắt.", None),
   ("Hai ý kiến trái ngược", "Bạn đọc thấy hai ý kiến: hai bàn tay chỉ hai hướng khác nhau, như hai lập trường đang đối thoại.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý: hai cử chỉ ấy rất rõ nhưng không có lời, nên có thể hiểu theo nhiều cách.", None),
 ], fb="Hai cử chỉ ấy là một trong những hình ảnh nổi tiếng nhất về tranh luận triết học.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao hai người chỉ tay", "C2")),
 "Q2A.3_A": Q("Hai người khác hướng tay nhưng vẫn bước đi cạnh nhau. Bạn thấy mối quan hệ giữa họ thế nào?", [
   ("Thầy và trò", "Bạn thấy thầy và trò: một người già hơn đi bên một người trẻ hơn, như người học đã đủ lớn để tranh luận.", None),
   ("Hai người bạn tranh luận", "Bạn thấy hai người bạn: khác hướng tay mà vẫn bước cạnh nhau, vẫn nghiêng người về phía nhau.", None),
   ("Hai đối thủ", "Bạn thấy hai đối thủ: hai bàn tay chỉ hai hướng, như hai trường phái chẳng ai chịu nhường ai.", None),
 ], fb="Khác biệt mà vẫn sánh bước là một hình ảnh đẹp về tranh luận.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải chọn đứng về phía một trong hai người, bạn sẽ chọn ai?", [
   ("Người chỉ lên trời", "Bạn đứng về phía ngón tay chỉ lên: hướng về những điều cao xa, vượt ra ngoài những gì mắt thấy.", None),
   ("Người úp tay xuống", "Bạn đứng về phía bàn tay úp xuống: hướng về thế giới trước mặt, những gì có thể chạm và quan sát.", None),
   ("Mình muốn ở giữa", "Bạn muốn đứng ở giữa: như chính hai người ấy, khác hướng tay nhưng vẫn cùng bước trên một bậc thềm.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử so hai gương mặt: một ông lão râu tóc bạc, một người đàn ông râu nâu. Bạn đọc thấy gì ở mỗi người?", [
   ("Ông lão thông thái, người kia nhiệt huyết", "Bạn đọc thấy sự thông thái ở mái tóc bạc và nhiệt huyết ở người trẻ hơn, mỗi bên một thế mạnh riêng.", None),
   ("Ông lão điềm tĩnh, người kia quyết đoán", "Bạn đọc thấy ông lão bình thản chỉ lên, còn người kia dứt khoát đưa bàn tay ra phía trước.", None),
   ("Cả hai đều nghiêm trang", "Bạn thấy cả hai gương mặt cùng nghiêm trang: không ai cười, cả hai như đang theo đuổi một ý nghĩ.", None),
 ], fb="Gương mặt và tuổi tác là cách họa sĩ giới thiệu tính cách nhân vật.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Mình đã phóng to đôi chân hai người trên màn hình rồi đó: ông lão đi chân trần, người kia đi dép và mặc áo viền vàng. Bạn nghĩ chi tiết ấy nói gì?", [
   ("Ông lão giản dị", "Bạn thấy sự giản dị: đôi chân trần của ông lão gợi một người chẳng màng tới của cải hay vẻ ngoài.", None),
   ("Người kia gần đời sống hơn", "Bạn thấy người kia gần đời sống hơn: đôi dép và viền vàng trên áo gợi một người gắn với thế giới thực.", None),
   ("Mình chưa để ý", "Chưa để ý cũng dễ hiểu, chi tiết rất nhỏ: bạn thử nhìn xuống chân hai người, một người có dép, một người không.", None),
 ], fb="Những chi tiết nhỏ như đôi chân cũng được chọn có chủ ý.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi ông lão là ai", "C4")),
 "Q2A.2_C": Q("Mình đã phóng to hai cuốn sách trên màn hình rồi đó: ông lão kẹp sách dựng đứng, người kia đỡ sách nằm ngang. Bạn nghĩ những cuốn sách ấy nói gì?", [
   ("Mỗi người có học thuyết riêng", "Bạn thấy mỗi cuốn sách như một thẻ tên: mỗi người mang theo học thuyết của chính mình trong tay.", None),
   ("Cách cầm giống cử chỉ tay", "Bạn nối hai chi tiết lại: sách dựng đứng như ngón tay chỉ lên, sách nằm ngang như bàn tay úp xuống.", None),
   ("Chỉ là đồ vật", "Với bạn, cuốn sách chỉ là đồ vật: nó cho biết họ là người có học, còn ý nghĩa nằm ở cử chỉ tay.", None),
 ], fb="Đồ vật trong tay nhân vật thường là lời giới thiệu thầm lặng.", d=q("Q2A.3_C"),
    **cond("Người dùng muốn biết hai cuốn sách là gì", b("BRANCH_3D"))),
 "Q2A.3_C": Q("Mình đã phóng to những người đứng hai bên hai người ở giữa trên màn hình rồi đó. Bạn thấy họ đang làm gì?", [
   ("Lắng nghe hai người ở giữa", "Bạn để ý nhiều người hơi nghiêng đầu về phía giữa, như không muốn bỏ lỡ một lời nào.", None),
   ("Trò chuyện với nhau", "Bạn thấy vài người quay sang nhau, giơ tay, như đang bàn tiếp điều vừa nghe được.", None),
   ("Như một hàng rào người", "Bạn thấy họ đứng thành hai hàng hai bên, như một hàng rào mở lối cho hai người bước ra.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn hướng mặt của từng người, xem họ quay về phía ai nhé.", None),
 ], fb="Những người đứng quanh cho biết hai nhân vật ở giữa được lắng nghe thế nào.", d=b("BRANCH_3C")),
 "Q2A.2_D": Q("Hai người đứng ngay dưới vòm cung cuối, trên nền trời sáng. Vị trí ấy làm họ trông thế nào?", [
   ("Như được đóng khung", "Bạn thấy họ được đóng khung: vòm cung cuối tạo thành một khung tranh nhỏ ngay giữa khung tranh lớn.", None),
   ("Như có hào quang", "Bạn thấy như có hào quang: khoảng trời sáng ngay sau lưng làm hai người như được ánh sáng bao quanh.", None),
   ("Như đang bước ra từ xa", "Bạn thấy họ như đang bước tới: từ cuối hành lang sâu hút, họ tiến dần về phía người xem.", None),
 ], fb="Đặt nhân vật trước nền sáng là cách làm họ nổi bật mà không cần thêm gì.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Mọi đường thẳng của kiến trúc đều chạy về đúng chỗ hai người đứng. Bạn nghĩ họa sĩ muốn nói gì?", [
   ("Họ là trung tâm của tri thức", "Bạn đọc thấy một trung tâm: cả ngôi trường với bao nhóm người như đang xoay quanh hai người này.", b("BRANCH_3A")),
   ("Mắt người xem phải tìm đến họ", "Bạn để ý cách mắt mình di chuyển: nhìn ở góc nào rồi cuối cùng mắt cũng được dẫn về giữa.", b("BRANCH_3B")),
   ("Mình muốn nhìn lại kiến trúc", "Bạn muốn lùi lại nhìn kiến trúc: mình cùng dò theo những đường sàn và vòm cung dẫn về giữa nhé.", b("BRANCH_2E")),
 ], fb="Phối cảnh thời Phục Hưng không chỉ để giống thật mà còn để dẫn ánh nhìn."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người ngồi ở phía trước, tì khuỷu tay lên khối đá nhé. Điều gì ở người ấy thu hút bạn đầu tiên?", [
   ("Tách khỏi đám đông", "Giữa bao nhóm người trò chuyện, người này ngồi tách riêng, không nói với ai.", q("Q2B.2_A")),
   ("Dáng tì tay suy nghĩ", "Bạn để ý dáng tì tay: tay chống đầu, mắt nhìn xuống, một dáng suy tư mà ai nhìn cũng nhận ra.", q("Q2B.2_B")),
   ("Trang phục khác mọi người", "Bạn để ý trang phục: áo tím sẫm và đôi ủng, khác hẳn những tấm áo choàng dài thả chân quanh đó.", q("Q2B.2_C")),
   ("Đang viết gì đó", "Bạn để ý cây bút: một tay cầm bút trên trang giấy, như đang ghi lại một ý nghĩ vừa chợt đến.", q("Q2B.2_B")),
 ], fb="Người ngồi một mình là một trong những nhân vật bí ẩn nhất của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nghĩ: giữa một ngôi trường đầy người trò chuyện, vì sao có người lại chọn ngồi một mình?", [
   ("Vì đang suy nghĩ rất sâu", "Bạn nghĩ người ấy đang suy nghĩ rất sâu: có những ý nghĩ chỉ đến khi mình tách khỏi tiếng ồn xung quanh.", None),
   ("Vì tính cách cô độc", "Bạn đọc thấy một tính cách: có người thích một mình hơn đám đông, ngay cả giữa một ngôi trường đông vui.", None),
   ("Vì không đồng ý với ai", "Bạn đọc thấy sự bất đồng: ngồi tách ra, quay lưng với các nhóm, cũng là một cách nói \"tôi nghĩ khác\".", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: gương mặt cúi xuống giữ kín suy nghĩ, mình cùng nhìn tiếp nhé.", None),
 ], fb="Sự cô độc giữa đám đông luôn thu hút ánh nhìn.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Mình thử tưởng tượng xóa người ngồi này đi. Phần phía trước bức tranh sẽ trông thế nào?", [
   ("Trống trải", "Bạn thấy bậc thềm sẽ trống trải: một khoảng đá trắng lớn ngay giữa phía trước, không có gì giữ mắt lại.", None),
   ("Mất một điểm nhấn", "Bạn thấy người ấy là một điểm nghỉ: giữa hai nhóm đông người hai bên, mắt cần một chỗ dừng ở giữa.", None),
   ("Không khác mấy", "Với bạn, các nhóm hai bên đã đủ làm phía trước trọn vẹn, người ngồi chỉ là một chi tiết thêm vào.", None),
 ], fb="Thử bỏ đi một nhân vật là cách thấy nhân vật ấy đang làm gì cho bức tranh.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi người ngồi có phải được vẽ thêm không", "C5")),
 "Q2B.4_A": Q("Nếu phải đặt cho người ngồi một từ, bạn chọn từ nào?", [
   ("Trầm tư", "Bạn chọn \"trầm tư\": một người chìm trong suy nghĩ của mình, không để ý những gì quanh đó.", None),
   ("Cô đơn", "Bạn chọn \"cô đơn\": một người ngồi lẻ loi trên bậc thềm, giữa một ngôi trường đông đúc.", None),
   ("U sầu", "Bạn chọn \"u sầu\": gương mặt cúi xuống, tay đỡ đầu, có một vẻ nặng nề khó gọi thành lời.", None),
   ("Tập trung", "Bạn chọn \"tập trung\": bút trong tay, mắt nhìn trang giấy, như dồn hết tâm trí vào việc viết.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ dáng ngồi: khuỷu tay tì lên khối đá, đầu tựa vào tay, mắt nhìn xuống. Dáng ngồi ấy gợi cho bạn cảm giác gì?", [
   ("Nặng nề suy nghĩ", "Bạn cảm thấy sức nặng: một suy nghĩ nặng tới mức phải lấy cả bàn tay đỡ lấy đầu.", None),
   ("Mệt mỏi", "Bạn đọc thấy sự mệt mỏi: một dáng ngồi của người đã làm việc rất lâu, lưng hơi chùng xuống.", None),
   ("Bình thản", "Bạn thấy sự bình thản: một dáng nghỉ thoải mái, khuỷu tay tựa lên đá, như giữa hai giờ học.", None),
 ], fb="Dáng tì tay suy nghĩ là một trong những dáng người được vẽ lại nhiều nhất trong nghệ thuật.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người này ngồi gần như ngay trước hai người ở giữa, nhưng không nhìn họ. Bạn thấy điều đó có ý nghĩa gì?", [
   ("Đi con đường riêng", "Bạn thấy một con đường riêng: ngồi ngay trước hai người ở giữa mà không ngẩng lên nhìn họ.", None),
   ("Không quan tâm tới tranh luận", "Bạn thấy người ấy đứng ngoài cuộc tranh luận: suy nghĩ không cần ai nghe, không cần ai đồng ý.", None),
   ("Chỉ là tình cờ", "Với bạn, đó chỉ là chỗ ngồi: người ấy ngồi đó vì bậc thềm còn trống, không mang thêm ý nghĩa gì.", None),
 ], fb="Hướng nhìn của nhân vật nói lên mối quan hệ của họ với những người xung quanh.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Người ngồi mặc áo tím sẫm và đi ủng, khác với áo choàng cổ điển của nhiều người khác. Bạn nghĩ sự khác biệt ấy nói gì?", [
   ("Người này thuộc thời khác", "Bạn thấy người ấy như thuộc một thời khác: áo và ủng gần với người thời họa sĩ hơn là người cổ đại.", None),
   ("Một người lao động", "Bạn thấy dáng một người lao động: đôi ủng và tấm áo gọn gợi người thợ hơn là một học giả.", None),
   ("Chỉ để tạo màu khác", "Bạn nhìn bằng màu: một mảng tím sẫm giữa bậc thềm sáng làm phía trước bức tranh có điểm nhấn.", None),
 ], fb="Trang phục lạc kiểu thường là một manh mối, không phải sự tình cờ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Có người cho rằng người ngồi này mang dáng dấp của một nghệ sĩ cùng thời với họa sĩ. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Bạn thích ý tưởng ấy: một người cùng thời được đặt vào giữa ngôi trường xưa, như một lời chào kín đáo.", None),
   ("Khó tin", "Bạn giữ sự thận trọng: dáng ngồi có thể gợi một người, nhưng trên tranh không có gì ghi lại tên.", None),
   ("Mình muốn biết là ai", "Bạn muốn biết người ấy là ai: mình cùng giữ câu hỏi đó, phần câu chuyện phía sau sẽ quay lại nhé.", None),
 ], fb="Đặt người đương thời vào tranh cổ là một trò chơi nghệ sĩ thời Phục Hưng rất thích.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết người ngồi là ai", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn nhóm người ở góc dưới bên trái nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Người đang viết vào sách", "Bạn để ý người ghi chép: ngồi xổm, cuốn sách lớn mở trên đùi, mắt không rời trang giấy.", q("Q2C.2_A")),
   ("Những người chen nhau ghé xem", "Bạn để ý những người chen nhau ghé xem: đầu người chồng lên nhau, như sợ bỏ lỡ một dòng chữ.", q("Q2C.2_B")),
   ("Người mặc áo trắng", "Bạn để ý người áo trắng: đứng hơi tách ra, không cúi xuống như những người khác, mà nhìn ra ngoài.", q("Q2C.2_C")),
   ("Đứa trẻ và tấm bảng nhỏ", "Bạn để ý cậu bé: đỡ một tấm bảng nhỏ có những hình vẽ và con số, như phụ việc cho người ghi chép.", q("Q2C.2_A")),
 ], fb="Nhóm bên trái là nơi tri thức đang được ghi lại."),
 "Q2C.2_A": Q("Bạn thử nhìn người đang ghi chép: ngồi xổm, cuốn sách trên đùi, mắt nhìn trang giấy. Người ấy đang làm gì, theo bạn?", [
   ("Giảng giải cho người khác", "Bạn thấy một người thầy: viết để những người xung quanh cùng đọc, họ đang chen nhau nhìn vào trang sách.", None),
   ("Ghi lại một khám phá", "Bạn thấy một khám phá: người ấy cúi sát vào sách, như vừa tìm ra điều gì và phải ghi lại ngay.", None),
   ("Tính toán", "Bạn nối với tấm bảng nhỏ bên cạnh: những hình và con số trên đó gợi một phép tính đang được giải.", None),
 ], fb="Người ghi chép là trung tâm nhỏ của nhóm bên trái.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người viết sách là ai", "C3")),
 "Q2C.3_A": Q("Những người xung quanh chen nhau nhìn vào cuốn sách. Bạn đọc thấy gì trên gương mặt họ?", [
   ("Tò mò", "Bạn đọc thấy sự tò mò: những cái cổ rướn tới, những đôi mắt cố nhìn vào điều đang được viết ra.", None),
   ("Ngưỡng mộ", "Bạn đọc thấy sự ngưỡng mộ: họ lặng yên nhìn, như đang chứng kiến một người tài giỏi làm việc.", None),
   ("Nghi ngờ", "Bạn đọc thấy sự nghi ngờ: có người nhíu mắt nhìn trang sách, như đang kiểm tra lại từng dòng.", None),
 ], fb="Phản ứng của những người xung quanh cho thấy tầm quan trọng của người ở giữa nhóm.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Mình đã phóng to tấm bảng nhỏ đen dựng cạnh người ghi chép trên màn hình rồi đó. Bạn thấy gì trên tấm bảng?", [
   ("Những hình vẽ và đường kẻ", "Bạn để ý những đường kẻ và hình nhỏ màu trắng trên nền đen, như một sơ đồ.", None),
   ("Những con số và chữ", "Bạn thấy những ký hiệu nhỏ xếp thành hàng, như một bài tính được viết sẵn.", None),
   ("Giống một bài học", "Bạn thấy tấm bảng như được dựng lên để người ghi chép nhìn vào mà chép lại.", None),
   ("Mình không chắc", "Không sao, các ký hiệu rất nhỏ: bạn thử nhìn những đường ngang trên tấm bảng nhé.", None),
 ], fb="Một tấm bảng nhỏ có thể là chìa khóa cho điều cả nhóm đang chăm chú.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bạn thử đếm những người cúi xuống trong nhóm này. Họ tạo thành hình gì?", [
   ("Một vòng tròn", "Bạn thấy một vòng tròn: những người cúi xuống vây quanh người ghi chép, khép kín như một nhóm học.", None),
   ("Một làn sóng", "Bạn thấy một làn sóng: các đầu người lên xuống nối nhau, từ người đứng tới người ngồi xổm.", None),
   ("Một chùm", "Bạn thấy một chùm: họ chụm sát vào nhau thành một khối, như chùm nho treo ở góc tranh.", None),
 ], fb="Cách nhân vật tụ lại tạo nên những hình khối ẩn trong bố cục.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nhóm bên trái chụm sát, còn hai người ở giữa đứng thoáng. Bạn thấy sự khác biệt ấy có tác dụng gì?", [
   ("Làm hai người ở giữa nổi bật", "Bạn thấy khoảng thoáng làm nổi bật: hai người ở giữa đứng giữa bậc thềm trống, tách hẳn khỏi đám đông.", None),
   ("Cho thấy hai kiểu học", "Bạn thấy hai kiểu học: một bên chụm lại học theo nhóm, một bên đứng thoáng tranh luận tay đôi.", None),
   ("Tạo nhịp cho bức tranh", "Bạn thấy một nhịp: chỗ đông, chỗ thưa nối nhau từ trái sang phải như những nhịp trong một bản nhạc.", None),
 ], fb="Sự đan xen giữa đông và thưa là một bí quyết bố cục của bức tranh đông người.", d=b("BRANCH_3B")),
 "Q2C.2_C": Q("Mình đã phóng to người mặc áo trắng trên màn hình rồi đó. Đây là một trong rất ít nhân vật nhìn thẳng ra ngoài. Bạn cảm thấy thế nào khi gặp ánh mắt ấy?", [
   ("Như được mời vào", "Bạn cảm thấy được mời vào: ánh mắt ấy nhìn thẳng ra, như gọi người xem bước lên bậc thềm.", None),
   ("Như bị quan sát", "Bạn cảm thấy bị nhìn lại: giữa bao người mải trò chuyện, chỉ có một người quay ra nhìn mình.", None),
   ("Tò mò người ấy là ai", "Bạn tò mò người ấy là ai: tấm áo trắng và ánh nhìn trực diện làm người ấy khác hẳn cả nhóm.", None),
 ], fb="Một ánh mắt nhìn ra ngoài là sợi dây nối người xem với bức tranh.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi người áo trắng là ai", "C6")),
 "Q2C.3_C": Q("Người áo trắng đứng giữa đám đông nhưng lại có vẻ tách biệt, yên lặng. Bạn nghĩ đó là kiểu người thế nào?", [
   ("Một người quan sát", "Bạn thấy một người quan sát: đứng giữa nhóm mà không cúi xuống sách, chỉ lặng lẽ nhìn mọi thứ.", None),
   ("Một người đặc biệt", "Bạn thấy một người đặc biệt: áo trắng sáng và ánh nhìn ra ngoài làm người ấy tách khỏi cả nhóm.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: tranh không cho người áo trắng một đồ vật hay cử chỉ nào để gợi ý.", None),
 ], fb="Những nhân vật bí ẩn là lời mời người xem tiếp tục nhìn và hỏi.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn nhóm người ở góc dưới bên phải nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Người cầm compa vẽ hình", "Bạn để ý người cầm compa: cúi hẳn người xuống, chiếc compa đặt lên tấm bảng nằm dưới sàn.", q("Q2D.2_A")),
   ("Những người trẻ chăm chú", "Bạn để ý những người trẻ: quỳ, cúi quanh tấm bảng, mỗi người một dáng nhưng mắt cùng dán vào hình vẽ.", q("Q2D.2_B")),
   ("Hai người cầm quả cầu", "Bạn để ý hai quả cầu: hai người đứng phía sau, mỗi người nâng một quả cầu, một sáng một tối.", q("Q2D.2_C")),
   ("Người nhìn ra ở mép phải", "Bạn để ý gương mặt trẻ sát mép phải: một trong rất ít người trong tranh đang nhìn thẳng ra ngoài.", q("Q2D.2_C")),
 ], fb="Nhóm bên phải là nơi toán học và thiên văn được giảng dạy."),
 "Q2D.2_A": Q("Bạn thử nhìn người đang cúi xuống vẽ: lưng cong, tay cầm compa đặt lên tấm bảng. Người ấy trông như thế nào?", [
   ("Một người thầy tận tâm", "Bạn thấy một người thầy tận tâm: cúi xuống ngang tầm học trò, để họ nhìn rõ từng nét compa.", None),
   ("Một người say mê công việc", "Bạn thấy sự say mê: lưng cong, mắt dán vào tấm bảng, như quên hết những gì đang diễn ra quanh mình.", None),
   ("Một người khiêm tốn", "Bạn thấy sự khiêm tốn: một người thầy không đứng cao giảng giải mà cúi thấp xuống sàn cùng học trò.", None),
 ], fb="Người cầm compa là hình ảnh của việc dạy và học bằng hình học.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi người cầm compa là ai", "C3")),
 "Q2D.3_A": Q("Nhóm bên trái ghi chép, nhóm bên phải vẽ hình. Bạn thấy hai nhóm khác nhau thế nào?", [
   ("Một bên chữ, một bên hình", "Bạn thấy chữ và hình: bên trái tri thức đi qua trang sách, bên phải nó hiện ra thành nét vẽ trên bảng.", None),
   ("Một bên số, một bên hình học", "Bạn thấy số và hình học: bảng nhỏ bên trái có con số, bảng bên phải có những đường thẳng và góc.", None),
   ("Giống nhau nhiều hơn khác", "Bạn thấy hai nhóm giống nhau: ở cả hai góc, những người học đều vây quanh một người đang làm mẫu.", None),
 ], fb="So hai nhóm đối xứng giúp thấy bức tranh được dựng như một bản đối thoại.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Bạn thử nhìn những người trẻ quanh tấm bảng. Mỗi người có một dáng khác nhau. Bạn để ý ai?", [
   ("Người đang chỉ tay vào hình", "Bạn để ý người chỉ tay vào hình: như vừa hiểu ra điều gì, quay sang muốn nói ngay cho bạn mình.", None),
   ("Người cúi sát nhất", "Bạn để ý người cúi sát nhất: gần chạm vào tấm bảng, như không muốn bỏ lỡ một nét compa nào.", None),
   ("Người ngước lên nhìn người khác", "Bạn để ý người ngước lên: không nhìn hình mà nhìn người bên cạnh, như hỏi \"bạn hiểu chưa?\".", None),
 ], fb="Mỗi người học có một cách hiểu khác nhau, và họa sĩ vẽ ra từng cách.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Những người trẻ đang trải qua khoảnh khắc 'à, ra là vậy'. Bạn đã từng có khoảnh khắc ấy khi học điều gì chưa?", [
   ("Có, rất vui", "Bạn nhớ cái vui ấy: như những người trẻ quanh tấm bảng, khoảnh khắc hiểu ra làm cả gương mặt sáng lên.", None),
   ("Có, nhưng hiếm", "Bạn thấy nó hiếm: chính vì hiếm nên cả nhóm mới cúi sát như thế, chờ đợi khoảnh khắc ấy.", None),
   ("Mình không nhớ", "Không nhớ cũng không sao, có lẽ hôm nay khi nhìn tranh bạn cũng có một lần.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Mình đã phóng to góc phải phía sau nhóm cầm compa trên màn hình rồi đó: hai người nâng hai quả cầu, cạnh đó là một gương mặt trẻ nhìn ra. Bạn thấy phần này thế nào?", [
   ("Như một nhóm khác đang trò chuyện", "Bạn thấy một nhóm khác: hai người nâng quả cầu như đang bàn chuyện bầu trời và mặt đất với nhau.", None),
   ("Gương mặt nhìn ra rất đáng chú ý", "Bạn để ý gương mặt nhìn ra: giữa bao người quay vào trong, ánh mắt ấy hướng thẳng về phía người xem.", None),
   ("Mình chưa để ý phần này", "Phần này nằm sát mép phải nên rất dễ bị bỏ qua: bạn thử tìm hai quả cầu rồi nhìn sang bên phải nhé.", None),
 ], fb="Những góc khuất ở mép tranh thường giấu những bất ngờ.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Gương mặt trẻ nhìn ra ở mép phải được cho là chính họa sĩ tự vẽ mình. Bạn nghĩ vì sao họa sĩ lại đặt mình ở góc ấy?", [
   ("Để khiêm tốn", "Bạn thấy sự khiêm tốn: họa sĩ đứng ở rìa, nửa người khuất sau người khác, không giành chỗ ở giữa.", None),
   ("Để ký tên bằng gương mặt", "Bạn thấy một chữ ký bằng gương mặt: không cần viết tên, chỉ cần ánh mắt nhìn ra là đủ nhận ra.", None),
   ("Để nhìn người xem", "Bạn thấy một lời chào: từ góc ấy, gương mặt nhìn thẳng ra như đón người xem bước vào ngôi trường.", None),
 ], fb="Một bức tự họa giấu trong tranh là lời nhắn của họa sĩ gửi người xem.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi họa sĩ có trong tranh không", "C4")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn khung kiến trúc nhé. Bạn thấy không gian được dựng thế nào?", [
   ("Những vòm cung nối tiếp", "Bạn để ý những vòm cung: lớn nhỏ dần về phía xa, nối nhau thành một hành lang sâu hút.", None),
   ("Như một nhà thờ lớn", "Bạn thấy một thánh đường: trần vòm cao, cột lớn, hốc tượng, không gian rộng như một nhà thờ.", None),
   ("Không có tường đóng kín", "Bạn để ý không có bức tường nào đóng lại: cuối hành lang chỉ có trời xanh, không gian như mở ra mãi.", None),
   ("Rất cân đối", "Bạn thấy sự cân đối: tượng, cột, vòm hai bên gần như soi gương nhau qua đường giữa bức tranh.", None),
 ], fb="Kiến trúc là sân khấu nâng tầm cho mọi nhân vật trong tranh.", d=q("Q2E.2")),
 "Q2E.2": Q("Mình đã phóng to phần trên của bức tranh rồi đó: hai bên tường có hai bức tượng lớn đứng trong hốc. Bạn thử đoán họ là ai qua những gì họ cầm?", [
   ("Bên trái cầm đàn, như một vị thần âm nhạc", "Bạn nhận ra cây đàn: bức tượng bên trái cầm một cây đàn lia, đồ vật quen thuộc của thần âm nhạc.", None),
   ("Bên phải cầm khiên, như một nữ thần chiến binh", "Bạn nhận ra tấm khiên: bức tượng bên phải đội mũ giáp, cầm khiên, dáng của một nữ thần chiến binh.", None),
   ("Mình không nhìn rõ", "Hai bức tượng ở trên cao trong bóng tối của hốc tường: bạn thử phóng to và nhìn vào tay mỗi tượng nhé.", None),
 ], fb="Hai bức tượng như hai vị thần bảo trợ cho ngôi trường.", d=q("Q2E.5"),
    **trig("Người dùng hỏi hai bức tượng là ai", "C7")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết vòm cung và tường, chỉ để lại dải người ở giữa trên màn hình. Khi mất khung kiến trúc, bạn thấy đám đông thế nào?", [
   ("Như một đám đông bình thường", "Bạn thấy không còn vòm cung, họ chỉ còn là một nhóm người đứng nói chuyện trên bậc thềm.", None),
   ("Rối hơn", "Bạn để ý không còn đường thẳng dẫn về giữa, mắt không biết dừng ở nhóm nào trước.", None),
   ("Vẫn sống động như cũ", "Bạn thấy cử chỉ và màu áo vẫn đủ làm đám đông sôi nổi, dù không có khung phía sau.", None),
   ("Mình không chắc", "Không sao, bạn thử tìm hai người ở giữa xem họ còn nổi bật như trước không nhé.", None),
 ], fb="Bỏ khung kiến trúc đi giúp mình thấy vòm cung đã làm gì cho đám đông.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời cuối hành lang", "Bạn tìm thấy khoảng trời: mảng sáng nhất nằm ở cuối hành lang, ngay sau lưng hai người ở giữa.", q("Q2E.3_A")),
   ("Hai người ở giữa", "Bạn thấy hai người ở giữa sáng lên: áo đỏ và xanh nổi rõ trên nền trời và vòm đá sáng sau lưng.", q("Q2E.3_B")),
   ("Bậc thềm phía trước", "Bạn để ý bậc thềm: một dải đá sáng trải ngang phía trước, như một sân khấu được chiếu đèn.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, ánh sáng ở đây trải khá đều: mình thử nhìn màu áo các nhân vật nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Bầu trời sáng ở cuối hành lang khiến bạn cảm thấy thế nào về không gian?", [
   ("Rộng mở", "Bạn cảm thấy sự rộng mở: không có bức tường cuối, không gian như kéo dài mãi ra phía sau.", None),
   ("Thoáng đãng", "Bạn cảm thấy sự thoáng đãng: ánh trời tràn vào làm một không gian đông người mà không ngột ngạt.", None),
   ("Như một lối ra", "Bạn thấy một lối ra: ánh sáng ở cuối hành lang như một con đường dẫn tới nơi nào đó xa hơn.", None),
 ], fb="Một ô sáng ở cuối không gian là cách mở bức tranh ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai người ở giữa đứng đúng trước khoảng trời sáng. Ánh sáng ấy làm gì cho họ?", [
   ("Làm họ nổi rõ", "Bạn thấy họ nổi rõ: hai bóng người hiện lên trên nền trời sáng như được cắt ra khỏi nền.", None),
   ("Như một vầng hào quang", "Bạn thấy như một vầng hào quang: ánh sáng sau lưng bao quanh hai người như tôn vinh họ.", None),
   ("Không thay đổi nhiều", "Với bạn, vị trí ở giữa đã đủ làm họ nổi bật, ánh sáng phía sau chỉ là thêm vào.", None),
 ], fb="Ánh sáng sau lưng là cách tôn vinh nhân vật mà không cần vẽ hào quang.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nheo mắt nhìn màu áo của các nhân vật. Bạn thấy những màu nào lặp lại?", [
   ("Đỏ và xanh", "Bạn để ý đỏ và xanh: hai màu lặp lại ở nhiều nhóm, và cũng là hai màu áo của hai người ở giữa.", None),
   ("Màu đất, vàng nhạt", "Bạn để ý những màu ấm nhạt: vàng đất, nâu, hồng nhạt tạo một nền chung hài hòa với đá sáng.", None),
   ("Trắng", "Bạn để ý màu trắng: vài tấm áo trắng như những đốm sáng giúp mắt nghỉ giữa đám đông.", None),
 ], fb="Màu sắc lặp lại là sợi chỉ nối những nhóm người riêng lẻ thành một khối.", d=q("Q2E.4")),
 "Q2E.4": Q("Mọi đường thẳng của sàn nhà và vòm cung đều chạy về một điểm. Bạn thử dò theo: điểm ấy nằm ở đâu?", [
   ("Giữa hai người ở trung tâm", "Bạn dò thấy điểm tụ nằm giữa hai người, ngay chỗ hai bàn tay họ, nơi mọi đường thẳng gặp nhau.", None),
   ("Ở bầu trời cuối hành lang", "Bạn dò về khoảng trời cuối hành lang: các đường gặp nhau ngay trước khoảng trời ấy, sau lưng hai người.", None),
   ("Mình không dò được", "Không sao, bạn thử đặt ngón tay lên mép một ô sàn phía trước rồi kéo dọc theo nó về phía giữa nhé.", None),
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
   ("Tranh luận sôi nổi", "Bạn thấy tranh luận sôi nổi: hai người ở giữa đối đáp, các nhóm hai bên cũng mỗi người một ý.", q("Q3A.2_A")),
   ("Học hỏi say mê", "Bạn thấy sự say mê học hỏi: những người trẻ cúi quanh tấm bảng là hình ảnh còn đọng lại rõ nhất.", q("Q3A.2_B")),
   ("Suy tư sâu lắng", "Bạn thấy sự suy tư: người ngồi tì tay một mình như một nốt lặng giữa ngôi trường ồn ào.", q("Q3A.2_C")),
   ("Hài hòa", "Bạn thấy sự hài hòa: mỗi người một ý mà vẫn chung một không gian, chung một ánh sáng.", q("Q3A.2_D")),
   ("Nhiều không khí cùng lúc", "Bạn thấy nhiều không khí cùng lúc: bên trái ghi chép, giữa tranh luận, bên phải giảng giải, phía trước im lặng.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật: ngôi trường có quá nhiều nhóm cho một từ duy nhất.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Tranh luận trong tranh là tranh cãi gay gắt hay trao đổi cởi mở, theo bạn?", [
   ("Trao đổi cởi mở", "Bạn thấy sự cởi mở: không ai giận dữ, người nói và người nghe vẫn đứng gần, nghiêng về phía nhau.", None),
   ("Có lúc gay gắt", "Bạn thấy có lúc gay gắt: những bàn tay giơ mạnh, những ngón tay chỉ thẳng cho thấy ý kiến rất khác nhau.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý: ta chỉ thấy cử chỉ mà không nghe được lời, nên giọng điệu vẫn là ẩn số.", None),
 ], fb="Tranh luận mà vẫn tôn trọng nhau là một lý tưởng của tri thức.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự say mê học hỏi hiện ra rõ nhất ở ai?", [
   ("Những người trẻ quanh tấm bảng", "Bạn chọn những người trẻ quanh tấm bảng: họ quỳ, cúi, chỉ tay, như không muốn bỏ lỡ một nét vẽ.", None),
   ("Người ghi chép bên trái", "Bạn chọn người ghi chép bên trái: chìm hẳn vào trang sách, không ngẩng lên dù bao người chen quanh.", None),
   ("Những người cúi xuống bên trái", "Bạn chọn những người cúi xuống bên trái: họ chen nhau, rướn cổ để nhìn rõ trang sách đang mở.", None),
 ], fb="Sự say mê có thể đọc được qua dáng người, không cần nhìn gương mặt.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự suy tư sâu lắng hiện ra ở đâu?", [
   ("Ở người ngồi tì tay", "Bạn chọn người ngồi tì tay: một mình, tay đỡ đầu, là hình ảnh suy tư rõ nhất trong ngôi trường.", None),
   ("Ở ông lão chỉ tay lên", "Bạn chọn ông lão chỉ tay lên: ánh mắt ông như đang nhìn về một điều rất xa, vượt khỏi vòm cung.", None),
   ("Ở những người đứng lặng", "Bạn để ý những người đứng lặng: vài người không nói gì, chỉ lắng nghe, như đang ngẫm điều vừa nghe.", None),
 ], fb="Sự im lặng giữa một nơi sôi nổi là điểm lắng của bức tranh.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự suy tư ấy rõ hơn. Đó là chi tiết nào?", [
   ("Bàn tay đỡ đầu", "Bạn chọn bàn tay đỡ đầu: một cử chỉ quen thuộc của người đang nghĩ, ai nhìn cũng nhận ra ngay.", q("Q3A.4")),
   ("Ánh mắt nhìn xuống", "Bạn chọn ánh mắt nhìn xuống: không nhìn ai, không nhìn gì xung quanh, như đang nhìn vào bên trong mình.", q("Q3A.4")),
   ("Khoảng trống quanh người ngồi", "Khoảng trống làm người ấy như ở một thế giới riêng, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự hài hòa giữa những người khác ý đến từ đâu, theo bạn?", [
   ("Từ không gian chung", "Bạn thấy sự hài hòa đến từ không gian: một mái vòm chung, một ánh sáng chung ôm lấy tất cả mọi người.", None),
   ("Từ mục đích chung", "Bạn thấy một mục đích chung: dù theo đường nào, ai trong ngôi trường cũng đang tìm hiểu thế giới.", None),
   ("Từ cách họa sĩ sắp xếp", "Bạn thấy bàn tay họa sĩ: hai nửa cân đối, mọi đường dẫn về giữa, nên khác ý mà không hỗn loạn.", None),
 ], fb="Hài hòa không có nghĩa là giống nhau, mà là cùng tồn tại.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái qua giữa sang phải, bạn thấy không khí thay đổi thế nào?", [
   ("Từ ghi chép tới tranh luận tới giảng dạy", "Bạn thấy ba cách học: ghi chép bên trái, tranh luận ở giữa, giảng giải bằng hình bên phải.", None),
   ("Đông ở hai bên, thoáng ở giữa", "Bạn thấy nhịp đông thưa: hai bên chen chúc, ở giữa lại thoáng rộng quanh hai người đứng.", None),
   ("Mình chưa thấy quy luật", "Chưa thấy quy luật cũng không sao, bạn thử đi chậm từ góc trái, qua giữa, sang góc phải một lần nữa nhé.", None),
 ], fb="Đọc không khí theo chiều ngang là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên không khí cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai người ở giữa", "Bạn muốn quay lại hai người ở giữa: hai bàn tay ấy vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn giữ nhiều khả năng: một ngôi trường đông như vậy vốn không cần chỉ một cách hiểu.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng: mình cùng nhìn bức tranh từ một góc khác, có khi sẽ thấy điều mới nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Bước vào ngôi trường", "Bạn chọn bước vào ngôi trường: mình cùng nghĩ xem người xem đang đứng ở đâu so với bậc thềm nhé.", b("BRANCH_3B")),
   ("Quá khứ và hiện tại", "Bạn chọn quá khứ và hiện tại: mình cùng nghĩ về những gương mặt người thời Phục Hưng trong tranh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một lý tưởng. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một lý tưởng về tri thức", "Bạn thấy một lý tưởng: một ngôi trường nơi mọi tư tưởng lớn cùng có mặt dưới một mái vòm.", None),
   ("Niềm tự hào về quá khứ", "Bạn thấy niềm tự hào về quá khứ: các bậc hiền triết cổ đại được dựng lại trong một không gian lộng lẫy.", None),
   ("Một khoảnh khắc trò chuyện", "Bạn thấy một khoảnh khắc: một buổi học sôi nổi được giữ lại, ai cũng đang dở một câu nói.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao: bức tranh vừa như một buổi học thật, vừa như một giấc mơ về tri thức.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ người khác cũng thấy giống: không khí học thuật ở đây hiện ra đủ rõ qua sách, bảng, cử chỉ.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: mỗi nhân vật là một lối vào, mỗi người xem sẽ dừng ở một chỗ.", None),
   ("Mỗi người sẽ tìm thấy mình ở một nhóm", "Bạn thấy mỗi người sẽ tìm ra mình: người ghi chép, người tranh luận, người lặng im, ai cũng có một hình bóng.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình: nó đã dựa vào những chi tiết bạn tự thấy, như cử chỉ tay và các nhóm người.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử hướng khác: mình cùng nhìn lại ngôi trường từ một góc chưa đi qua nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bậc thềm phía trước như trải ra tới tận chỗ người xem đứng. Bạn cảm thấy mình đang ở vị trí nào so với ngôi trường?", [
   ("Ở ngưỡng cửa, sắp bước vào", "Bạn thấy mình ở ngưỡng cửa: bậc thềm trải ra tới mép tranh như mời người xem bước lên.", q("Q3B.2_A")),
   ("Một học trò mới", "Bạn thấy mình là học trò mới: vừa tới nơi, đứng dưới bậc thềm, chưa biết nên đến nhóm nào.", q("Q3B.2_B")),
   ("Một người đứng xem từ xa", "Bạn thấy mình đứng xem từ xa: bên ngoài khung vòm, nhìn vào một thế giới không thuộc về mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một vị trí: người xem đứng ngoài, nhìn ngôi trường như một bức tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này mời người xem bước vào."),
 "Q3B.2_A": Q("Nếu bước vào ngôi trường này, bạn sẽ đi về nhóm nào đầu tiên?", [
   ("Tới hai người ở giữa", "Bạn đi thẳng tới hai người ở giữa: muốn nghe xem ngón tay chỉ lên và bàn tay úp xuống đang nói gì.", None),
   ("Tới nhóm ghi chép", "Bạn tới nhóm ghi chép: muốn ghé mắt cùng những người đang chen nhau đọc trang sách mở.", None),
   ("Tới nhóm vẽ hình", "Bạn tới nhóm vẽ hình: muốn cúi xuống cạnh tấm bảng, xem chiếc compa đang vẽ ra điều gì.", None),
   ("Ngồi cạnh người ở một mình", "Bạn ngồi cạnh người ở một mình: muốn hỏi người ấy đang nghĩ gì mà tách khỏi cả ngôi trường.", None),
 ], fb="Chọn nơi mình muốn đến cũng là chọn cách mình muốn học.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là một học trò mới giữa các bậc thầy, bạn cảm thấy thế nào?", [
   ("Choáng ngợp", "Bạn thấy choáng ngợp: quá nhiều người giỏi giang dưới mái vòm cao, mình bỗng thấy nhỏ bé.", None),
   ("Hào hứng", "Bạn thấy hào hứng: mỗi nhóm là một điều để học, mỗi người là một câu hỏi để đặt ra.", None),
   ("Rụt rè", "Bạn thấy rụt rè: muốn lại gần nhóm nào đó, nhưng chưa dám chen vào những cái đầu đang chụm lại.", None),
 ], fb="Cảm giác của người mới là cảm giác của mọi người khi bắt đầu học một điều.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Đứng từ xa, bạn thấy cả ngôi trường như một khối. Nhìn từ xa giúp bạn thấy điều gì mà nhìn gần không thấy?", [
   ("Sự cân đối của hai bên", "Bạn thấy sự cân đối: từ xa mới thấy hai nhóm hai bên cân nhau như hai đĩa của một cái cân.", None),
   ("Mọi đường dẫn về giữa", "Bạn thấy các đường hội tụ: từ xa, mép sàn và vòm cung cùng chụm về chỗ hai người đứng giữa.", None),
   ("Nhịp đông thưa của các nhóm", "Bạn thấy nhịp người: từ xa, các nhóm đông thưa nối nhau như những nhịp trong một bản nhạc.", None),
 ], fb="Khoảng cách nhìn cũng là một lựa chọn, mỗi khoảng cách cho một bức tranh khác.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một nhân vật trong tranh có thể hỏi bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Bạn đang tìm hiểu điều gì?", "Bạn nghe câu \"bạn đang tìm hiểu điều gì?\": một lời mời bước vào và chọn cho mình một nhóm.", None),
   ("Bạn đứng về phía ai?", "Bạn nghe câu \"bạn đứng về phía ai?\": như hai bàn tay ở giữa đang chờ người xem chọn hướng.", None),
   ("Mình không đoán được", "Không sao, mỗi người xem sẽ nghe một câu hỏi khác, tùy nhân vật nào giữ mắt mình lâu nhất.", None),
 ], fb="Để nhân vật đặt câu hỏi cho mình là cách bước vào cuộc đối thoại của bức tranh.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh không có bậc thềm, các nhân vật đứng sát mép dưới khung tranh. Cảm giác bước vào có còn không?", [
   ("Không còn", "Bạn thấy cảm giác bước vào sẽ mất: bậc thềm chính là cây cầu nối chỗ mình đứng với ngôi trường.", None),
   ("Gần gũi hơn", "Bạn thấy sẽ gần gũi hơn: các nhân vật sát mép tranh sẽ như đứng ngay trước mặt người xem.", None),
   ("Ngột ngạt hơn", "Bạn thấy sẽ ngột ngạt hơn: mất khoảng đá trống phía trước, cả đám đông sẽ dồn sát vào mắt mình.", None),
 ], fb="Tưởng tượng một không gian khác giúp thấy không gian hiện tại được tính toán thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh vẽ các nhà hiền triết cổ đại, nhưng nhiều gương mặt được cho là của những người cùng thời với họa sĩ. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Hiện tại ngang hàng với quá khứ", "Bạn thấy hiện tại ngang hàng quá khứ: người thời Phục Hưng tự đặt mình đứng cạnh các bậc thầy cổ đại.", q("Q3C.2_A")),
   ("Một lời tôn vinh đồng nghiệp", "Bạn thấy một lời tôn vinh: Raphael dành chỗ trong ngôi trường lớn cho những người ông ngưỡng mộ.", q("Q3C.2_B")),
   ("Quá khứ sống lại trong hiện tại", "Bạn thấy quá khứ sống lại: tri thức xưa mang những gương mặt mới, như được tái sinh qua họ.", q("Q3C.2_C")),
 ], fb="Trộn quá khứ và hiện tại là một trò chơi thú vị của nghệ sĩ thời Phục Hưng.",
    **trig("Người dùng hỏi gương mặt của ai trong tranh", "C4")),
 "Q3C.2_A": Q("Nếu hôm nay vẽ một 'trường học' của những người bạn ngưỡng mộ, bạn sẽ đặt ai vào đó?", [
   ("Những nhà khoa học", "Bạn chọn các nhà khoa học: những người đã giúp ta hiểu thế giới, như nhóm compa và quả cầu bên phải.", None),
   ("Những nghệ sĩ", "Bạn chọn các nghệ sĩ: những người làm thế giới đẹp hơn, như chính người họa sĩ ở mép phải.", None),
   ("Những người thầy của mình", "Bạn chọn những người thầy của mình: như người cúi xuống tấm bảng, họ đã dạy mình trực tiếp.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Họa sĩ đặt cả mình vào tranh, đứng cạnh các bậc thầy. Bạn thấy đó là khiêm tốn hay tự tin?", [
   ("Tự tin", "Bạn thấy sự tự tin: dám đặt gương mặt mình vào cùng ngôi trường với các bậc thầy là một lời khẳng định.", None),
   ("Khiêm tốn", "Bạn thấy sự khiêm tốn: đứng ở mép phải, nửa người khuất sau người khác, không giành chỗ ở giữa.", None),
   ("Cả hai", "Bạn thấy cả hai: có mặt trong tranh nhưng ở rìa, một sự cân bằng rất khéo giữa tự tin và khiêm tốn.", None),
 ], fb="Cách họa sĩ đặt mình vào tranh nói lên cách họ nhìn vị trí của mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Thời Phục Hưng có nghĩa là 'sự tái sinh'. Bạn thấy bức tranh này 'tái sinh' điều gì?", [
   ("Triết học cổ đại", "Bạn thấy triết học cổ đại được tái sinh: các hiền triết Hy Lạp lại bước đi, tranh luận dưới vòm cung.", None),
   ("Kiến trúc cổ điển", "Bạn thấy kiến trúc cổ điển được tái sinh: vòm cung, tượng thần, cột lớn đều lấy cảm hứng từ cổ đại.", None),
   ("Niềm tin vào con người", "Bạn thấy niềm tin vào con người: cả bức tranh tôn vinh trí tuệ con người, tinh thần của thời Phục Hưng.", None),
 ], fb="Một bức tranh có thể là tuyên ngôn của cả một thời đại.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như nơi quá khứ và hiện tại gặp nhau. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Bạn thấy bức tranh ý nghĩa hơn: khi hai thời đại nối vào nhau, mỗi gương mặt có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Bạn thấy nó gần gũi hơn: những người cùng thời làm ngôi trường cổ đại bớt xa xôi với người xem.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững: những gì bạn thấy bằng mắt không cần đổi khi biết thêm.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người ngồi một mình", "Bạn muốn quay lại người ngồi tì tay: mình cùng nhìn lại dáng ngồi ấy với những gì vừa nghĩ nhé.", b("BRANCH_2B")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh về triết học trong căn phòng có cả thần học, thơ ca và công lý. Điều đó khiến bạn nghĩ gì?", [
   ("Mọi tri thức đều quan trọng", "Bạn thấy mọi tri thức đều quan trọng: căn phòng đặt triết học, thần học, thơ ca, công lý cạnh nhau.", S4),
   ("Triết học là một phần của bức tranh lớn", "Bạn thấy triết học là một mảnh ghép: nó đứng cạnh các lĩnh vực khác, không thay thế chúng.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Biết bức tranh nằm ở đâu giúp hiểu nó đang 'trò chuyện' với những gì."),
 "Q3D.2_B": Q("Biết hai người là thầy trò với hai hướng triết học, bạn nhìn lại hai cử chỉ tay có thấy khác không?", [
   ("Cử chỉ giờ rõ nghĩa hơn", "Bạn thấy cử chỉ rõ nghĩa hơn: ngón tay chỉ lên và bàn tay úp xuống giờ mang theo hai cách nhìn thế giới.", S4),
   ("Mình muốn nhìn lại họ", "Bạn muốn nhìn lại họ: mình cùng quay về hai người ở giữa với những gì vừa biết nhé.", b("BRANCH_2A")),
   ("Cảm nhận vẫn như trước", "Cảm nhận của bạn vẫn như trước: những gì bạn tự thấy ở hai bàn tay đã đủ để hiểu họ.", S4),
 ], fb="Tên tuổi giúp ta hiểu, còn cử chỉ giúp ta nhớ."),
 "Q3D.2_C": Q("Ngoài hai người ở giữa, danh tính các nhân vật khác chỉ là suy đoán. Bạn thấy điều đó thú vị hay khó chịu?", [
   ("Thú vị", "Bạn thấy thú vị: một bức tranh như câu đố, mỗi lần nhìn lại có thể đoán ra một gương mặt mới.", S4),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu: muốn biết chắc mà không thể biết, một cảm giác rất thật trước bức tranh này.", S4),
   ("Không quan trọng", "Với bạn, dáng điệu và cảm xúc quan trọng hơn tên gọi: người ngồi tì tay vẫn trầm tư dù tên là gì.", S4),
 ], fb="Có những câu hỏi về nghệ thuật sẽ không bao giờ có câu trả lời chắc chắn."),
 "Q3D.2_D": Q("Người ngồi một mình không có trong bản vẽ mẫu, nghĩa là được thêm vào sau. Bạn có muốn nhìn lại người ấy không?", [
   ("Có", "Bạn muốn nhìn lại: mình cùng quay về người ngồi tì tay, người được thêm vào sau cùng nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một nhân vật được thêm vào sau luôn có lý do để được thêm vào."),
 "Q3D.2_E": Q("Hai vị thần bảo trợ: thần âm nhạc và nữ thần trí tuệ. Bạn thấy họ hợp với ngôi trường này không?", [
   ("Rất hợp", "Bạn thấy rất hợp: thần âm nhạc và nữ thần trí tuệ như hai người gác cổng cho ngôi trường học vấn.", S4),
   ("Hơi lạ", "Bạn thấy hơi lạ: các vị thần cổ đại trong căn phòng của Giáo hoàng là một sự kết hợp đáng chú ý.", S4),
   ("Mình muốn nhìn lại kiến trúc", "Bạn muốn nhìn lại kiến trúc: mình cùng lùi lại nhìn vòm cung và hai bức tượng nhé.", b("BRANCH_2E")),
 ], fb="Hai bức tượng là chìa khóa để hiểu không khí của ngôi trường."),
 "Q3D.2_F": Q("Có người đọc bức tranh như mật thư triết học, có người cho rằng chỉ cần cảm nhận dáng điệu. Bạn nghiêng về cách nào?", [
   ("Giải mã ý nghĩa", "Bạn thích giải mã: mỗi cử chỉ, mỗi cuốn sách với bạn là một tầng nghĩa đang chờ được đọc.", None),
   ("Cảm nhận dáng điệu", "Bạn tin vào cảm nhận: dáng ngồi, ánh mắt, bước chân tự nói lên điều họa sĩ muốn nói.", None),
   ("Cả hai", "Bạn chọn cả hai: một bức tranh hay cho phép vừa cảm bằng mắt vừa đọc bằng hiểu biết.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Raphael đã vẽ phác nhiều lần trước khi vẽ lên tường. Bạn thấy điều đó nói gì về một kiệt tác?", [
   ("Kiệt tác cần chuẩn bị kỹ", "Bạn thấy sự chuẩn bị: đằng sau một bức tường hoàn chỉnh là rất nhiều bản vẽ nháp trên giấy.", S4),
   ("Họa sĩ thay đổi trong quá trình vẽ", "Bạn thấy ý tưởng lớn dần: bản vẽ mẫu khác bản cuối, như người ngồi tì tay chỉ được thêm vào sau.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Biết quá trình tạo ra một tác phẩm giúp mình trân trọng nó hơn."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong tranh để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại: nó đã dựa vào những chi tiết bạn tự tìm thấy trên bức tranh.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra lại: mình cùng xem cách hiểu ấy dựa vào những chi tiết nào trên tranh nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại ngôi trường qua mắt ai?", [
   ("Qua mắt người ngồi một mình", "Bạn nhìn qua mắt người ngồi một mình: ngôi trường thành tiếng ồn quanh một ý nghĩ cần im lặng.", None),
   ("Qua mắt một người học trò trẻ", "Bạn nhìn qua mắt người học trò trẻ: ai đứng trên bậc thềm cũng là một người thầy đáng học.", None),
   ("Qua mắt họa sĩ ở mép phải", "Bạn nhìn qua mắt họa sĩ ở mép phải: cả ngôi trường là tác phẩm mà mình vừa dựng nên.", None),
   ("Qua mắt bức tượng trên cao", "Bạn nhìn qua mắt bức tượng trên cao: mọi cuộc tranh luận bên dưới trông thật nhỏ và thoáng qua.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy khác hẳn: chỉ cần đổi người kể, cả ngôi trường đã mang một câu chuyện khác.", None),
   ("Có, một chút", "Bạn thấy khác một chút: một thay đổi nhỏ cũng cho thấy bạn đã thật sự nhìn lại bức tranh.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác: nó đã có những chi tiết trên tranh làm điểm tựa.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh: cử chỉ tay, các nhóm người, ánh sáng là điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi đứng trước ngôi trường ấy cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào thông tin đã đọc: những câu chuyện phía sau giúp bạn nhìn rõ hơn những gì có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả: mắt thấy, lòng cảm và điều đã biết cùng dựng nên một cách hiểu vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có chi tiết khiến mình nghĩ khác: mình cùng thử nhìn lại bức tranh từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua câu hỏi này: chưa có chi tiết nào trên tranh khiến bạn phải đổi ý.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn nhớ hai người ở giữa: hai bàn tay chỉ hai hướng là trái tim của cả ngôi trường.",
  "Bạn nhớ người ngồi một mình: tay đỡ đầu, áo tím sẫm, một nốt lặng giữa bao cuộc trò chuyện.",
  "Bạn nhớ nhóm ghi chép bên trái: những cái đầu chen nhau quanh một trang sách đang được viết.",
  "Bạn nhớ nhóm vẽ hình bên phải: chiếc compa trên tấm bảng, và gương mặt họa sĩ nhìn ra ở mép tranh.",
  "Bạn nhớ cách ngôi trường được dựng: vòm cung nối nhau, mọi đường dẫn về giữa, trời xanh ở cuối.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
