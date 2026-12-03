"""Kịch bản Socratic: Mùa xuân (Primavera, Botticelli). Chạy: python content/paintings/primavera/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Primavera (Botticelli)"
BRIEF = {
 "title_vi": "Mùa xuân (Primavera)", "artist_vi": "Sandro Botticelli", "painting_type": "mythological",
 "figure_terms": "các nhân vật trong vườn",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người phụ nữ áo đỏ", "short": "Người phụ nữ áo đỏ",
   "keywords": ["người phụ nữ áo đỏ", "ở giữa", "venus", "em bé có cánh", "mũi tên", "bịt mắt"]},
  {"id": "BRANCH_2B", "title": "Ba thiếu nữ múa", "short": "Ba thiếu nữ múa",
   "keywords": ["ba thiếu nữ", "múa", "nắm tay", "áo trắng", "vải mỏng"]},
  {"id": "BRANCH_2C", "title": "Gió, thiếu nữ và váy hoa", "short": "Gió và váy hoa",
   "keywords": ["bên phải", "gió", "xanh lam", "váy hoa", "hoa rơi", "đuổi theo"]},
  {"id": "BRANCH_2D", "title": "Chàng trai bên trái", "short": "Chàng trai bên trái",
   "keywords": ["chàng trai", "bên trái", "cây gậy", "thanh kiếm", "đám mây", "mercury"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "không khí và cảm xúc của khu vườn mùa xuân"},
                 "BRANCH_3B": {"title": "Ánh mắt nhìn ra", "focus": "những nhân vật nhìn ra phía người xem"},
                 "BRANCH_3C": {"title": "Dòng chảy của mùa xuân", "focus": "đọc tranh từ phải sang trái như một mùa đang trôi"}},
 "facts": [
  {"code": "C1", "topic": "Một bức tranh không có cốt truyện", "source": W, "keywords": ["kể gì", "câu chuyện", "vẽ gì", "vẽ khi nào", "tên tranh"],
   "trigger_condition": "Hỏi bức tranh kể chuyện gì, vẽ khi nào",
   "content": "Sandro Botticelli vẽ bức tranh khổ lớn này bằng màu tempera trên gỗ vào cuối những năm 1470 hoặc đầu những năm 1480. Tranh vẽ các nhân vật thần thoại cổ điển trong một khu vườn, nhưng chưa ai tìm được câu chuyện nào gom họ lại với nhau. Tên 'Primavera' (Mùa xuân) do Giorgio Vasari đặt khi thấy tranh ở biệt thự Castello gần Florence, trước năm 1550."},
  {"code": "C2", "topic": "Các nhân vật, từ phải sang trái", "source": W, "keywords": ["là ai", "nhân vật", "zephyr", "chloris", "flora", "mercury", "venus"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Tranh nên đọc từ phải sang trái. Ngoài cùng bên phải là Zephyrus, cơn gió tháng Ba, đang bắt nữ thần Chloris; kế đó là Flora, nữ thần mùa xuân, rải hoa. Ở giữa, hơi lùi lại, là Venus mặc áo đỏ, phía trên là thần Cupid bịt mắt. Bên trái là Ba Nữ thần Duyên dáng đang múa, và ngoài cùng là thần Mercury giơ gậy lên những đám mây."},
  {"code": "C3", "topic": "Chloris biến thành Flora", "source": W, "keywords": ["biến đổi", "hoa trong miệng", "chloris", "flora", "váy hoa"],
   "trigger_condition": "Hỏi về thiếu nữ có hoa trong miệng, cô gái váy hoa",
   "content": "Theo cách hiểu phổ biến, Zephyrus bắt nàng tiên Chloris, sau cưới nàng và biến nàng thành nữ thần mùa xuân. Sự biến đổi được vẽ bằng những bông hoa tuôn ra từ miệng Chloris. Có thể Chloris và Flora (cô gái váy hoa) là cùng một người được vẽ hai lần, hoặc là hai người khác nhau. Nụ cười của Flora là điều rất hiếm trong tranh thời ấy."},
  {"code": "C4", "topic": "Venus ở giữa khu vườn", "source": W, "keywords": ["venus", "người phụ nữ áo đỏ", "khăn che tóc", "cây sim", "vòm cây"],
   "trigger_condition": "Hỏi người phụ nữ áo đỏ ở giữa là ai",
   "content": "Venus đứng ở giữa, hơi lùi về phía sau: chân bà cao hơn chân các nhân vật khác. Hàng cây sau lưng bà tạo thành một vòm khuyết để kéo mắt người xem. Ở đây bà là nữ thần của hôn nhân, mặc áo kín và che tóc như phụ nữ có chồng khi ra ngoài. Phía sau bà là bụi cây sim, loài cây được coi là thiêng với bà. Venus là nhân vật nhìn thẳng lại người xem."},
  {"code": "C5", "topic": "Ba Nữ thần Duyên dáng", "source": W, "certainty": "contested", "keywords": ["ba thiếu nữ", "nữ thần duyên dáng", "múa", "tên gọi"],
   "trigger_condition": "Hỏi ba thiếu nữ đang múa là ai",
   "content": "Ba Nữ thần Duyên dáng là ba chị em thường đi theo Venus. Trong nghệ thuật cổ, họ thường khỏa thân và đứng yên; ở đây họ mặc vải trắng mỏng và múa, rất gần với cách mô tả của Leon Battista Alberti, một tác giả Botticelli chắc chắn đã đọc. Edgar Wind gọi tên họ là Khoái lạc, Trinh khiết và Vẻ đẹp, nhưng nhiều học giả không đặt tên."},
  {"code": "C6", "topic": "Mũi tên của thần Tình yêu", "source": W, "certainty": "contested", "keywords": ["cupid", "em bé có cánh", "mũi tên", "bịt mắt", "nhắm vào ai"],
   "trigger_condition": "Hỏi em bé có cánh nhắm vào ai",
   "content": "Thần Cupid bịt mắt nhắm mũi tên vào nàng ở giữa trong Ba Nữ thần Duyên dáng. Nhiều cách hiểu cho rằng đó là sức mạnh của tình yêu dẫn tới hôn nhân; nàng ấy đang nhìn về phía thần Mercury."},
  {"code": "C7", "topic": "Thần Mercury xua mây", "source": W, "keywords": ["mercury", "chàng trai", "cây gậy", "đám mây", "quay lưng"],
   "trigger_condition": "Hỏi chàng trai bên trái đang làm gì",
   "content": "Mercury, trong một bộ lịch La Mã cổ là thần của tháng Năm, mặc áo đỏ, đeo kiếm, giơ cây gậy thần lên xua những đám mây xám cuối cùng trước mùa hè. Ông như người canh giữ khu vườn, vì thế mặc đồ chiến binh và quay lưng lại những người khác."},
  {"code": "C8", "topic": "Năm trăm loài cây", "source": W, "keywords": ["bao nhiêu loài hoa", "cây cam", "khu vườn", "loài cây", "thực vật"],
   "trigger_condition": "Hỏi về hoa và cây trong vườn",
   "content": "Người ta đã nhận ra khoảng 500 loài cây trong tranh, với chừng 190 loại hoa, trong đó ít nhất 130 loại xác định được tên. Khu vườn là một vườn cam, loài cây gắn với nhà Medici; nó cũng gợi khu vườn Hesperides trong thần thoại, nơi có những quả táo vàng."},
  {"code": "C9", "topic": "Giống một tấm thảm", "source": W, "keywords": ["thảm", "phẳng", "xếp hàng", "bố cục", "gothic"],
   "trigger_condition": "Hỏi vì sao các nhân vật đứng thành hàng, trông phẳng",
   "content": "Bức tranh có dáng vẻ và kích thước gần với những tấm thảm 'nghìn hoa' của vùng Flanders thường treo trong cung điện thời ấy. Các nhân vật đứng thành một hàng ngang phía trước, như những viên ngọc xâu trên một sợi chỉ, và hoa không nhỏ dần về phía xa: những nét còn mang phong cách Gothic."},
  {"code": "C10", "topic": "Trang phục như đi lễ hội", "source": W, "keywords": ["trang phục", "váy", "áo", "thời trang", "lễ hội"],
   "trigger_condition": "Hỏi về trang phục các nhân vật",
   "content": "Trang phục là biến thể của quần áo Florence đương thời, gần với những bộ đồ hóa trang mà theo Vasari, Lorenzo de' Medici đã nghĩ ra cho các lễ hội và cuộc đấu thương của thành phố."},
  {"code": "C11", "topic": "Ai đặt vẽ, ở đâu", "source": W, "certainty": "contested", "keywords": ["ai đặt", "medici", "ở đâu", "uffizi", "ovid", "nguồn"],
   "trigger_condition": "Hỏi ai đặt vẽ, bức tranh ở đâu",
   "content": "Lịch sử bức tranh không được biết chắc; có thể một thành viên nhà Medici đã đặt vẽ. Tranh lấy cảm hứng từ thơ của Ovid và có thể từ một bài thơ của Poliziano, thi sĩ của nhà Medici. Tranh ở Phòng trưng bày Uffizi, Florence từ năm 1919, cạnh bức 'Sự ra đời của thần Vệ Nữ', dù hai bức không phải là một cặp."},
  {"code": "C12", "topic": "Các cách diễn giải", "source": W, "certainty": "contested", "keywords": ["ý nghĩa", "diễn giải", "tân platon", "biểu tượng", "hôn nhân"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì",
   "content": "Đây là một trong những bức tranh được viết về và tranh cãi nhiều nhất thế giới. Phần lớn đồng ý rằng ở một tầng nghĩa, tranh là phúng dụ về sức sống sinh sôi của mùa xuân. Nhiều cách hiểu khác dựa vào triết học Tân Platon; có lẽ Botticelli đã được Poliziano hoặc Marsilio Ficino giúp nghĩ ra bố cục."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Các nhân vật trong tranh là ai?",
                     "Vì sao bức tranh tên là Mùa xuân?", "Có bao nhiêu loài hoa trong tranh?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: khu vườn tối, chín nhân vật đứng thành hàng, và thảm cỏ đầy hoa. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Như một giấc mơ", "Bạn cảm thấy như một giấc mơ: các nhân vật như lướt đi, không ai chạm hẳn xuống mặt cỏ.", q("Q1.1_A")),
   ("Đẹp và thơ mộng", "Bạn thấy vẻ thơ mộng: vải mỏng, hoa dày, những đường cong mềm như một bài thơ.", q("Q1.1_B")),
   ("Bí ẩn, khó hiểu", "Rất nhiều người cũng thấy vậy: các nhân vật như mỗi người một chuyện riêng.", q("Q1.1_C")),
   ("Tươi mới, đầy sức sống", "Bạn cảm được sức sống: hoa nở khắp mặt đất, quả cam chín vàng trên những tán cây tối.", q("Q1.1_D")),
   ("Hơi u tối", "Bạn để ý vẻ u tối: tán cây phía sau rất tối, khác hẳn những tấm áo sáng phía trước.", q("Q1.1_E")),
   ("Có chuyển động, như một điệu múa", "Bạn thấy chuyển động như một điệu múa: ba thiếu nữ nắm tay, tà áo bay, có người như đang chạy.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng nhóm nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác mơ màng thường đến từ những điều không giống đời thường. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ba thiếu nữ múa nhẹ như không", "Bạn thấy ba thiếu nữ múa nhẹ như không, như lướt trên cỏ mà không có trọng lượng.", b("BRANCH_2B")),
   ("Nhân vật xanh lam bay giữa cây", "Bạn để ý nhân vật màu xanh lơ lửng giữa các thân cây bên phải, như từ trong khu rừng hiện ra.", b("BRANCH_2C")),
   ("Em bé có cánh bay trên cao", "Bạn để ý em bé có cánh bịt mắt lơ lửng phía trên người phụ nữ ở giữa.", b("BRANCH_2A")),
   ("Khu vườn tối và hoa sáng", "Bạn thấy khu vườn ngoài thời gian: tán cây gần như đen, hoa và áo sáng lên như trong một giấc mơ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem giấc mơ ấy được dệt nên từ đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ thơ mộng thường nằm ở những chi tiết rất nhỏ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Vải mỏng của ba thiếu nữ", "Bạn thấy lớp vải trắng mỏng như sương của ba thiếu nữ, mỏng tới mức nhìn xuyên được.", b("BRANCH_2B")),
   ("Chiếc váy hoa", "Bạn để ý chiếc váy hoa: phủ kín những bông hoa nhỏ nhiều màu, như được dệt từ chính khu vườn.", b("BRANCH_2C")),
   ("Người phụ nữ ở giữa", "Bạn để ý người phụ nữ ở giữa: đầu nghiêng dịu dàng, một tay giơ nhẹ, đứng trong một vòm cây sáng.", b("BRANCH_2A")),
   ("Hoa trên mặt cỏ", "Bạn để ý thảm cỏ: dày đặc những bông hoa nhỏ trải khắp mặt đất, như một tấm thảm thêu tay.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi vẻ thơ mộng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy điều gì khó hiểu nhất?", [
   ("Mỗi người một hướng nhìn", "Bạn thấy bí ẩn ở những hướng nhìn: có người nhìn nhau, có người nhìn ra, có người quay lưng.", b("BRANCH_2E")),
   ("Chàng trai quay lưng bên trái", "Bạn để ý chàng trai bên trái quay lưng với mọi người, giơ gậy lên trời.", b("BRANCH_2D")),
   ("Cảnh đuổi bắt bên phải", "Bạn để ý cảnh bên phải, nơi nhân vật xanh như đang túm lấy một thiếu nữ.", b("BRANCH_2C")),
   ("Em bé bịt mắt bắn tên", "Bạn để ý em bé bịt mắt mà vẫn giương cung, và tự hỏi em đang nhắm vào ai.", b("BRANCH_2A")),
 ], fb="Bức tranh này được tranh luận nhiều tới mức chính sự bí ẩn đã thành một phần của nó.", condition="Q1 == C"),
 "Q1.1_D": Q("Sức sống trong tranh hiện ra qua nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Hoa tuôn ra từ miệng thiếu nữ", "Bạn để ý bên phải: những bông hoa nhỏ tuôn ra từ miệng một thiếu nữ, như hơi thở cũng nở thành hoa.", b("BRANCH_2C")),
   ("Những quả cam trên cây", "Bạn để ý những quả cam: tròn, vàng, chín mọng, lấp lánh như đèn trong tán lá tối phía trên.", b("BRANCH_2E"), CL),
   ("Điệu múa của ba thiếu nữ", "Bạn thấy sức sống trong điệu múa: ba thiếu nữ nắm tay nhau, tà áo bay, bàn chân lướt trên cỏ.", b("BRANCH_2B")),
   ("Cô gái rải hoa", "Bạn để ý cô gái váy hoa: một tay nâng vạt váy đầy hoa, tay kia rải hoa xuống mặt đất.", b("BRANCH_2C")),
 ], fb="Mình cùng xem sức sống ấy lan khắp khu vườn thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Vẻ u tối của nền cây rất đáng để ý. Bạn muốn nhìn vào điều gì trước?", [
   ("Tán cây tối phía sau", "Bạn chọn tán cây tối, mình cùng nhìn khu vườn và cách ánh sáng chiếu vào nhé.", b("BRANCH_2E"), CL),
   ("Nhân vật xanh xám bên phải", "Bạn để ý nhân vật bên phải: da xanh xám, má phồng, như hòa vào màu tối của những thân cây.", b("BRANCH_2C")),
   ("Những đám mây xám bên trái", "Bạn để ý mấy đám mây xám mờ: vướng giữa tán lá, ngay phía trên chàng trai ngoài cùng bên trái.", b("BRANCH_2D")),
   ("Sự tương phản với áo sáng", "Bạn để ý áo trắng, áo hoa nổi bật trên nền tối, mình cùng nhìn ba thiếu nữ nhé.", b("BRANCH_2B")),
 ], fb="Bóng tối trong khu vườn có câu chuyện riêng của nó.", condition="Q1 == E"),
 "Q1.1_F": Q("Chuyển động trong tranh như một điệu múa. Bạn thấy nó bắt đầu từ đâu?", [
   ("Từ cơn gió bên phải", "Bạn thấy chuyển động bắt đầu từ cơn gió bên phải, như nhân vật xanh vừa bay vào.", b("BRANCH_2C")),
   ("Từ ba thiếu nữ đang múa", "Bạn thấy chuyển động rõ nhất ở ba thiếu nữ: tay đan cao, tà áo xoay, như một vòng múa không ngừng.", b("BRANCH_2B")),
   ("Từ cánh tay giơ lên bên trái", "Bạn để ý chàng trai bên trái giơ gậy lên, như khép lại cả dòng chuyển động.", b("BRANCH_2D")),
   ("Từ cả hàng người", "Bạn thấy cả hàng người như một dòng chảy: từ cơn gió bên phải lướt dần sang chàng trai bên trái.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo dòng chuyển động trong khu vườn nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người phụ nữ ở giữa", "Bạn chọn người ở giữa, mình cùng nhìn người phụ nữ áo đỏ và em bé có cánh nhé.", b("BRANCH_2A")),
   ("Nhóm múa bên trái", "Bạn chọn nhóm múa bên trái: mình cùng nhìn gần ba thiếu nữ nắm tay, áo trắng mỏng như sương nhé.", b("BRANCH_2B")),
   ("Nhóm bên phải", "Bạn chọn nhóm bên phải, mình cùng nhìn cơn gió và cô gái váy hoa nhé.", b("BRANCH_2C")),
   ("Người ngoài cùng bên trái", "Bạn chọn người ngoài cùng bên trái, mình cùng nhìn chàng trai giơ gậy nhé.", b("BRANCH_2D")),
   ("Khu vườn và bố cục", "Bạn chọn lùi lại: mình cùng nhìn cả khu vườn, hàng người, tán cây và thảm cỏ đầy hoa nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ áo đỏ đứng ở giữa khu vườn nhé. Điều gì ở bà giữ mắt bạn lại đầu tiên?", [
   ("Bàn tay giơ lên", "Bạn để ý bàn tay: giơ nhẹ, lòng bàn tay mở, như đang chào đón hay chúc phúc cho ai đó.", q("Q2A.2_A")),
   ("Gương mặt nghiêng", "Bạn để ý gương mặt: đầu nghiêng nhẹ sang một bên, ánh mắt dịu dàng nhìn ra phía người xem.", q("Q2A.2_B")),
   ("Vòm cây sau lưng", "Bạn để ý vòm cây: những thân cây sau lưng tách ra thành một khung vòm sáng quanh đầu bà.", q("Q2A.2_C")),
   ("Em bé có cánh phía trên", "Bạn để ý em bé có cánh: bay ngay trên đầu bà, mắt bịt kín, tay giương cung sắp bắn.", q("Q2A.2_D")),
 ], fb="Người phụ nữ ở giữa như người chủ của khu vườn."),
 "Q2A.2_A": Q("Bạn thử nhìn bàn tay phải giơ lên của bà: lòng bàn tay mở, ngón tay hơi cong. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Chào đón", "Bạn thấy một lời chào đón: bàn tay mở ra như mời người xem bước vào khu vườn.", None),
   ("Ban phước", "Bạn thấy cử chỉ giống một lời chúc phúc dành cho những ai đứng trước bà.", None),
   ("Ra hiệu dừng lại", "Bạn thấy một hiệu lệnh dừng lại: bàn tay giơ lên như bảo mọi người hãy chậm lại một chút.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu, vì một bàn tay mở có thể được đọc theo nhiều cách.", None),
 ], fb="Bàn tay giơ lên là một trong những cử chỉ trung tâm của bức tranh.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bà mặc áo kín, tóc có khăn che, khác hẳn những thiếu nữ mặc vải mỏng xung quanh. Bạn nghĩ điều đó nói gì về bà?", [
   ("Bà là người lớn, đứng đắn", "Bạn thấy trang phục kín đáo gợi một người phụ nữ trưởng thành, đứng đắn.", None),
   ("Bà quan trọng hơn", "Bạn thấy trang phục khác biệt làm bà nổi bật như người đứng đầu khu vườn.", None),
   ("Bà đã có gia đình", "Bạn để ý chiếc khăn che tóc: một chi tiết khác hẳn các thiếu nữ, gợi người đã có gia đình.", None),
 ], fb="Trang phục trong tranh luôn mang thông điệp về người mặc.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi người phụ nữ áo đỏ là ai", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho người phụ nữ áo đỏ một từ, bạn chọn từ nào?", [
   ("Dịu dàng", "Bạn chọn \"dịu dàng\": đầu nghiêng, bàn tay giơ nhẹ, mọi cử chỉ đều mềm mại.", None),
   ("Trang nghiêm", "Bạn chọn “trang nghiêm”, vì bà đứng yên giữa mọi chuyển động như một người chủ trì.", None),
   ("Ân cần", "Bạn chọn \"ân cần\": như một người mẹ đứng giữa, đón những người con bước vào vườn.", None),
   ("Bình thản", "Bạn chọn \"bình thản\": giữa điệu múa và cơn gió hai bên, bà đứng yên, không vội vã, không lo âu.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn gương mặt bà: đầu nghiêng, ánh mắt nhìn ra phía người xem. Bạn cảm thấy thế nào khi gặp ánh mắt ấy?", [
   ("Như được mời vào", "Bạn cảm thấy được mời vào, như ánh mắt ấy nói: hãy bước vào khu vườn này.", None),
   ("Như được quan sát", "Bạn cảm thấy như đang được quan sát, như bà đang nhìn kỹ người mới đến.", None),
   ("Bình yên", "Bạn cảm thấy bình yên: một ánh mắt nhẹ, không đòi hỏi gì, như lời chào của người quen.", None),
 ], fb="Ánh mắt nhìn ra là sợi dây nối người xem với khu vườn trong tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Hầu hết nhân vật khác đều không nhìn ra. Vì sao bạn nghĩ họa sĩ cho người phụ nữ ở giữa nhìn người xem?", [
   ("Để bà là người chủ nhà", "Bạn thấy bà như người chủ nhà: đứng giữa, nhìn ra, như người đang chào khách vào vườn.", b("BRANCH_3B")),
   ("Để nối người xem với khu vườn", "Bạn thấy ánh mắt ấy là cánh cửa: nối người đứng xem bên ngoài với khu vườn bên trong.", b("BRANCH_3B")),
   ("Mình muốn biết ai khác cũng nhìn ra", "Bạn muốn biết còn ai khác cũng nhìn ra, mình cùng nghĩ về những ánh mắt ấy nhé.", b("BRANCH_3B")),
 ], fb="Trong một bức tranh đông người, người nhìn ra luôn đặc biệt."),
 "Q2A.2_C": Q("Sau lưng bà, những thân cây tách ra tạo thành một vòm khuyết sáng hơn. Vòm cây ấy làm gì cho bà?", [
   ("Như một vầng hào quang", "Bạn thấy một vầng hào quang: khoảng sáng sau đầu bà như một vòng sáng tự nhiên.", None),
   ("Như một khung cửa", "Bạn thấy một khung cửa: bà như đứng ở lối vào một căn phòng xanh giữa khu vườn.", None),
   ("Kéo mắt về phía bà", "Bạn thấy vòm cây kéo mắt về bà: dù bà đứng lùi lại, mắt người xem vẫn tìm về chỗ ấy.", None),
 ], fb="Thiên nhiên trong tranh cũng có thể làm việc của kiến trúc.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bà đứng hơi lùi về sau so với các nhân vật khác nhưng vẫn to ngang họ. Bạn có để ý điều ấy không?", [
   ("Có, bà đứng cao hơn", "Bạn để ý chân bà đặt cao hơn chân những người khác, như đứng sâu hơn trong vườn.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao: bạn thử so vị trí bàn chân bà với bàn chân ba thiếu nữ bên trái nhé.", None),
   ("Bà to hơn mình nghĩ", "Bạn thấy đứng xa hơn mà vẫn to bằng, nên bà được nhấn mạnh hơn mọi người.", None),
 ], fb="Phá luật xa nhỏ gần to là cách nhấn mạnh tầm quan trọng của nhân vật.", d=b("BRANCH_3C")),
 "Q2A.2_D": Q("Mình đã phóng to em bé có cánh phía trên người phụ nữ trên màn hình rồi đó: mắt bịt kín, tay giương cung. Bạn nghĩ em bé đang nhắm vào ai?", [
   ("Một trong ba thiếu nữ", "Bạn thấy mũi tên hướng về ba thiếu nữ: em bé giương cung nhắm vào nhóm đang nắm tay múa.", None),
   ("Chàng trai bên trái", "Bạn thấy mũi tên có thể nhắm về chàng trai: người đứng ngoài cùng, đang quay lưng lại.", None),
   ("Bắn bừa vì bịt mắt", "Bạn thấy em bé bắn bừa: mắt bịt kín thì mũi tên trúng ai cũng là chuyện ngẫu nhiên.", None),
 ], fb="Mũi tên của em bé có cánh là một câu hỏi được tranh cãi nhiều.", d=q("Q2A.3_D"),
    **trig("Người dùng hỏi em bé nhắm vào ai", "C6")),
 "Q2A.3_D": Q("Thần tình yêu bị bịt mắt. Theo bạn, điều đó nói gì về tình yêu?", [
   ("Tình yêu là mù quáng", "Bạn đọc ra một câu nói quen thuộc được vẽ thành hình: tình yêu là mù quáng.", b("BRANCH_3A")),
   ("Tình yêu không chọn trước", "Bạn đọc ra tình yêu đến bất ngờ: người bắn không nhìn thấy, nên chẳng ai biết trước mình bị trúng.", b("BRANCH_3A")),
   ("Mình muốn biết câu chuyện phía sau", "Bạn muốn biết câu chuyện phía sau: mình cùng giữ câu hỏi ấy, rồi sẽ tìm hiểu ở phần sau nhé.", b("BRANCH_3D")),
 ], fb="Một chiếc khăn bịt mắt có thể là cả một quan niệm về tình yêu."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ba thiếu nữ đang nắm tay múa ở bên trái nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Những bàn tay đan cao", "Bạn để ý những bàn tay: đan vào nhau ở trên cao, tạo thành một nút tròn trên đầu ba người.", q("Q2B.2_A")),
   ("Áo trắng như sương", "Bạn để ý tấm áo: trắng, mỏng như sương, nhìn xuyên thấy cả dáng người bên trong.", q("Q2B.2_B")),
   ("Những gương mặt", "Bạn để ý ba gương mặt: dịu dàng, tóc vàng, mỗi người nghiêng đầu một kiểu khác nhau.", q("Q2B.2_C")),
   ("Đôi chân lướt trên cỏ", "Bạn để ý đôi chân: bàn chân trần như chỉ lướt qua cỏ, không chạm hẳn xuống mặt đất.", q("Q2B.2_A")),
 ], fb="Ba thiếu nữ múa là một trong những hình ảnh nổi tiếng nhất bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn những bàn tay đan vào nhau và đôi chân lướt nhẹ. Điệu múa ấy chậm hay nhanh, theo bạn?", [
   ("Rất chậm, như trôi", "Bạn thấy một điệu múa rất chậm: bàn tay đan nhẹ, bàn chân lướt, mọi thứ như đang trôi.", None),
   ("Nhẹ nhàng, vừa phải", "Bạn thấy một điệu múa thong thả: không vội, không dừng, như ba người đang bước theo một bài hát.", None),
   ("Nhanh, tà áo đang bay", "Bạn thấy nhịp nhanh: tà áo tung bay, mái tóc lay động, như điệu múa đang vào đoạn sôi nổi.", None),
 ], fb="Đoán nhịp điệu múa qua dáng người là một cách nghe bằng mắt.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Ba thiếu nữ nắm tay nhau thành một vòng. Bạn nghĩ hình ảnh ấy gợi điều gì?", [
   ("Sự gắn bó", "Bạn thấy sự gắn bó: những bàn tay đan chặt, ba người như không thể tách rời nhau.", None),
   ("Sự hài hòa", "Bạn thấy sự hài hòa: ba người, ba dáng khác nhau, mà vẫn cùng một nhịp bước.", None),
   ("Niềm vui", "Bạn thấy niềm vui: một điệu múa mừng mùa mới giữa cỏ hoa và quả chín.", None),
 ], fb="Một vòng tay nắm lại là biểu tượng quen thuộc của sự hòa hợp.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi ba thiếu nữ là ai", "C5")),
 "Q2B.4_A": Q("Nếu phải đặt cho điệu múa một tên, bạn chọn tên gì?", [
   ("Điệu múa mùa xuân", "Bạn đặt tên \"điệu múa mùa xuân\": mừng cây cối đâm chồi, hoa nở khắp thảm cỏ.", None),
   ("Điệu múa của tình bạn", "Bạn đặt tên \"điệu múa của tình bạn\": ba người bạn nắm tay nhau trong cùng một vòng.", None),
   ("Điệu múa trong mơ", "Bạn đặt tên \"điệu múa trong mơ\": bàn chân không chạm đất, áo như sương, không thuộc về đời thật.", None),
   ("Điệu múa của duyên dáng", "Bạn đặt tên \"điệu múa của duyên dáng\": từ ngón tay tới tà áo, mỗi đường nét đều mềm mại.", None),
 ], fb="Đặt tên cho một khoảnh khắc là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Lớp vải trắng mỏng đến mức thấy được dáng người bên trong. Bạn thấy họa sĩ vẽ độ mỏng ấy thế nào?", [
   ("Tinh tế như thật", "Bạn thấy lớp vải như thật: mỏng, có nếp, có độ trong, như có thể đưa tay chạm vào.", None),
   ("Như sương", "Bạn thấy lớp vải như sương: một làn mỏng mờ bao quanh cơ thể, chỉ lộ ra ở những nếp gấp.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn phần tay áo, nơi lớp vải trong suốt hiện rõ nhất nhé.", None),
 ], fb="Vẽ được vải trong suốt là một thử thách kỹ thuật lớn.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ba thiếu nữ mặc vải mỏng nhẹ, còn người phụ nữ ở giữa mặc áo kín, dày. Bạn thấy sự khác biệt ấy kể gì?", [
   ("Tuổi trẻ và sự trưởng thành", "Bạn đọc ra tuổi trẻ và sự trưởng thành, những thiếu nữ và người phụ nữ ở giữa.", None),
   ("Tự do và trang nghiêm", "Bạn đọc ra tự do và trang nghiêm: một bên vải mỏng bay bổng, một bên áo kín đứng yên.", None),
   ("Chỉ để làm nổi bật", "Bạn thấy màu trắng nhẹ làm màu đỏ nổi bật: áo của người ở giữa hiện rõ hơn bên cạnh ba tấm áo trắng.", None),
 ], fb="So sánh trang phục giữa các nhân vật giúp thấy vai trò của từng người.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử nhìn kỹ ánh mắt của ba thiếu nữ. Họ đang nhìn đi đâu?", [
   ("Nhìn nhau", "Bạn thấy hai thiếu nữ như đang nhìn nhau: gương mặt hướng vào nhau giữa vòng tay đan cao.", None),
   ("Một người nhìn sang chàng trai", "Bạn để ý người ở giữa nhóm: ánh mắt cô hướng về phía chàng trai đang quay lưng bên trái.", None),
   ("Mình không chắc", "Không sao, ánh mắt khá nhẹ: bạn thử nhìn kỹ từng gương mặt một, xem mỗi người hướng về đâu nhé.", None),
 ], fb="Hướng nhìn giữa các nhân vật kể những câu chuyện thầm lặng.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Người thiếu nữ ở giữa nhóm nhìn về phía chàng trai đang quay lưng. Bạn nghĩ ánh nhìn ấy nói gì?", [
   ("Một tình cảm chớm nở", "Bạn đọc ra một tình cảm chớm nở, ánh nhìn về một người không nhìn lại mình.", None),
   ("Sự tò mò", "Bạn đọc ra sự tò mò: chàng trai làm gì mà quay lưng lại, giơ tay lên tán cây như vậy?", None),
   ("Chỉ là tình cờ", "Bạn thấy đó chỉ là tình cờ: trong vòng múa, mỗi người xoay một hướng, ánh mắt cũng xoay theo.", None),
 ], fb="Một ánh nhìn không được đáp lại thường mang theo một câu chuyện.", d=q("Q2B.4_C"),
    **cond("Người dùng muốn biết về mũi tên tình yêu", b("BRANCH_3D"))),
 "Q2B.4_C": Q("Mình đã phóng to những bàn tay đan nhau phía trên đầu ba thiếu nữ trên màn hình rồi đó. Nhìn gần, bạn thấy những ngón tay đan theo kiểu nào?", [
   ("Đan nhẹ, chỉ chạm đầu ngón", "Bạn để ý những ngón tay chỉ khẽ móc vào nhau, như sợ làm điệu múa dừng lại.", None),
   ("Như một nút thắt", "Bạn thấy những bàn tay quấn vào nhau như một nút thắt nhỏ trên cao, buộc ba người lại.", None),
   ("Như những cành cây", "Bạn thấy những cánh tay vươn lên hòa với thân cây phía sau, như một cành nữa của khu vườn.", None),
   ("Mình không chắc", "Không sao, bạn thử đếm xem có bao nhiêu bàn tay trong cái nút ấy nhé.", None),
 ], fb="Một cử chỉ nhỏ trên cao có thể giữ cả nhịp của điệu múa.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn nhóm ba nhân vật ở bên phải nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Nhân vật xanh lam lơ lửng", "Bạn để ý nhân vật màu xanh lam, má phồng, lơ lửng giữa các thân cây.", q("Q2C.2_A")),
   ("Thiếu nữ có hoa trong miệng", "Bạn để ý thiếu nữ ngoái lại: những bông hoa nhỏ tuôn ra từ miệng cô, như hơi thở thành hoa.", q("Q2C.2_B")),
   ("Cô gái váy hoa", "Bạn để ý cô gái váy hoa: váy phủ kín hoa, vòng hoa quanh cổ, tay đang rải hoa xuống cỏ.", q("Q2C.2_C")),
   ("Cảnh như đang đuổi bắt", "Bạn để ý cảnh như đang đuổi bắt, nhân vật xanh như vừa túm lấy thiếu nữ.", q("Q2C.2_A")),
 ], fb="Nhóm bên phải là nơi câu chuyện mùa xuân bắt đầu."),
 "Q2C.2_A": Q("Nhân vật xanh lam có màu da khác hẳn những người khác, má phồng, cánh tay vươn ra. Bạn nghĩ đó là ai, hay là gì?", [
   ("Một cơn gió", "Bạn đoán đó là một cơn gió: má phồng như đang thổi, màu xanh như không khí lạnh.", None),
   ("Một vị thần", "Bạn đoán đó là một vị thần, vì bay lơ lửng thì không phải người thường.", None),
   ("Một bóng ma", "Bạn thấy một bóng ma: da xanh xám, dáng mờ ảo, như hiện ra từ giữa những thân cây tối.", None),
 ], fb="Một nhân vật khác màu là dấu hiệu họ không thuộc thế giới bình thường.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi nhân vật xanh là ai", "C2")),
 "Q2C.3_A": Q("Nhân vật xanh đang túm lấy thiếu nữ, cô ngoái lại như muốn chạy. Cảnh ấy cho bạn cảm giác gì?", [
   ("Căng thẳng, sợ hãi", "Bạn thấy sự căng thẳng: thiếu nữ ngoái lại, thân lao về trước, như đang chạy trốn một điều gì.", None),
   ("Như một trò chơi đuổi bắt", "Bạn thấy một trò chơi đuổi bắt: hai bàn tay vươn tới, một người chạy, nhẹ nhàng như trẻ con chơi.", None),
   ("Một khoảnh khắc chuyển giao", "Bạn thấy một khoảnh khắc chuyển giao: như ngay lúc này có một điều gì đó sắp thay đổi.", None),
 ], fb="Cảnh đuổi bắt là phần duy nhất có chút kịch tính trong khu vườn yên bình.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Từ nhân vật xanh tối, qua thiếu nữ, tới cô gái váy hoa: màu sắc sáng dần. Bạn thấy điều đó gợi gì?", [
   ("Một sự biến đổi", "Bạn đọc ra một sự biến đổi, như cuối đông chuyển sang xuân, từ lạnh sang ấm.", None),
   ("Một câu chuyện ba bước", "Bạn đọc ra một câu chuyện ba bước, ba nhân vật như ba khoảnh khắc nối nhau.", None),
   ("Chỉ là phối màu", "Bạn thấy đó chỉ là phối màu: tối ở mép phải, sáng dần vào trong, để các nhân vật không lẫn vào nhau.", None),
 ], fb="Màu sắc thay đổi trong một nhóm nhân vật có thể kể một quá trình.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Mình đã phóng to gương mặt thiếu nữ đang ngoái lại trên màn hình rồi đó: có những bông hoa tuôn ra từ miệng cô. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Cô đang biến thành hoa", "Bạn thấy cô đang biến thành hoa: những bông hoa mọc ra từ chính cô, như cô đang thay đổi.", None),
   ("Mỗi lời cô nói là hoa", "Bạn đọc ra một hình ảnh thơ: mỗi lời cô nói ra lại nở thành một bông hoa.", None),
   ("Rất lạ", "Bạn thấy một chi tiết kỳ lạ: những bông hoa nhỏ nơi khóe miệng rất dễ bị bỏ qua ở lần nhìn đầu.", None),
 ], fb="Hoa tuôn ra từ miệng là một trong những chi tiết bí ẩn nhất của bức tranh.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về hoa trong miệng", "C3")),
 "Q2C.3_B": Q("Ngay cạnh thiếu nữ có hoa trong miệng là cô gái mặc váy hoa. Bạn nghĩ hai người có liên quan gì không?", [
   ("Là cùng một người", "Bạn đoán họ là cùng một người: trước và sau khi thay đổi, hoa trên miệng thành hoa trên váy.", None),
   ("Là hai chị em", "Bạn thấy hai người như hai chị em: đứng sát nhau, cùng mang hoa, cùng bước về một hướng.", None),
   ("Không liên quan", "Bạn thấy mỗi người một vai riêng: một người đang chạy, một người đang rải hoa, không liên quan.", None),
 ], fb="Câu hỏi này cũng là câu hỏi mà các nhà nghiên cứu vẫn bàn luận.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết hai cô gái có phải cùng một người", b("BRANCH_3D"))),
 "Q2C.2_C": Q("Bạn thử nhìn kỹ cô gái váy hoa: váy phủ kín hoa, vòng hoa trên cổ và đầu, tay rải hoa. Cô ấy cho bạn cảm giác gì?", [
   ("Tươi vui", "Bạn thấy cô tươi vui: váy đầy hoa, tay rải hoa, như đang mang mùa xuân tới khắp nơi.", None),
   ("Tự tin", "Bạn thấy cô tự tin: bước đi vững vàng, nhìn thẳng ra phía trước, không ngoái lại.", None),
   ("Hào phóng", "Bạn thấy cô hào phóng: những bông hoa rơi khỏi tay như niềm vui được rải cho mọi người.", None),
 ], fb="Cô gái váy hoa là hiện thân của mùa xuân đang nở rộ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Mình đã phóng to gương mặt cô gái váy hoa trên màn hình rồi đó. Cô đang mỉm cười, điều khá hiếm trong những bức tranh cùng thời. Bạn thấy nụ cười ấy thế nào?", [
   ("Rất tự nhiên", "Bạn thấy nụ cười tự nhiên: khóe môi khẽ cong, làm cô gần gũi như một người thật.", None),
   ("Hơi bí ẩn", "Bạn thấy nụ cười hơi bí ẩn: như cô biết một điều gì đó mà những người khác chưa biết.", None),
   ("Mình chưa để ý cô cười", "Chưa để ý cũng không sao: bạn thử nhìn gần khóe môi cô gái váy hoa, xem nó cong thế nào nhé.", None),
 ], fb="Một nụ cười trong tranh xưa luôn là điều đáng để ý.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn chàng trai ở ngoài cùng bên trái nhé. Điều gì ở chàng thu hút bạn đầu tiên?", [
   ("Cánh tay giơ cao", "Bạn để ý cánh tay giơ cao: chàng giơ một cây gậy lên tận tán cây phía trên đầu.", q("Q2D.2_A")),
   ("Không nhìn ai trong vườn", "Bạn để ý chàng quay mặt đi: không nhìn ai trong khu vườn, mắt hướng lên phía trên.", q("Q2D.2_B")),
   ("Thanh kiếm bên hông", "Bạn để ý thanh kiếm: đeo bên hông, cùng chiếc mũ trên đầu, như dáng một người lính.", q("Q2D.2_C")),
   ("Áo đỏ nổi bật", "Bạn để ý tấm áo đỏ: ở mép trái, cân với màu đỏ của người phụ nữ đứng ở giữa.", q("Q2D.2_B")),
 ], fb="Chàng trai bên trái là người khép lại khu vườn."),
 "Q2D.2_A": Q("Mình đã phóng to phía trên cây gậy chàng giơ lên trên màn hình rồi đó: có vài đám mây xám mờ vướng giữa tán lá. Bạn nghĩ chàng đang làm gì?", [
   ("Xua mây đi", "Bạn thấy chàng đang xua mây: đầu gậy chạm vào những đám mây xám, như gạt chúng ra khỏi vườn.", None),
   ("Hái quả", "Bạn thấy chàng đang hái quả: cây gậy vươn lên tán lá, nơi những quả cam vàng đang treo.", None),
   ("Chỉ lên trời", "Bạn thấy chàng đang chỉ lên trời: như muốn cho ai đó thấy một điều gì ở phía trên tán cây.", None),
   ("Mình không thấy mây", "Không sao, những đám mây rất mờ; bạn thử nhìn ngay phía trên đầu cây gậy nhé.", None),
 ], fb="Cử chỉ của chàng trai là một trong những bí ẩn nhỏ của bức tranh.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi chàng trai đang làm gì", "C7")),
 "Q2D.3_A": Q("Nếu chàng đang xua đi những đám mây cuối cùng, bạn nghĩ điều đó có ý nghĩa gì với khu vườn?", [
   ("Mùa xuân sắp thành mùa hè", "Bạn thấy mây cuối cùng tan đi, như mùa sắp chuyển sang những ngày nắng.", None),
   ("Giữ cho khu vườn trong sáng", "Bạn thấy chàng giữ cho khu vườn trong sáng: gạt đi những đám mây u ám cuối cùng.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ lại; bạn thử nhìn lại cây gậy khi đi tiếp nhé.", None),
 ], fb="Một cử chỉ nhỏ ở rìa tranh có thể khép lại cả câu chuyện.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Chàng trai quay lưng lại mọi người, mắt nhìn lên. Bạn thấy chàng có thuộc về khu vườn này không?", [
   ("Có, chàng là người canh giữ", "Bạn thấy chàng là người canh giữ: quay lưng ra ngoài như người đứng ở cổng, giữ cho khu vườn.", None),
   ("Không hẳn, chàng như sắp rời đi", "Bạn thấy chàng như sắp rời đi, quay lưng như người chuẩn bị bước ra.", None),
   ("Chàng ở thế giới riêng", "Bạn thấy chàng ở thế giới riêng: không nhìn ai, chỉ chú tâm vào cây gậy và tán lá.", None),
 ], fb="Một nhân vật quay lưng luôn gợi những câu hỏi về vị trí của họ.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ở đầu bên phải là cơn gió bay vào, ở đầu bên trái là chàng trai quay ra. Bạn thấy hai đầu tranh nói với nhau điều gì?", [
   ("Mở đầu và kết thúc", "Bạn thấy hai đầu như mở đầu và kết thúc: một người mở ra, một người khép lại khu vườn.", None),
   ("Đến và đi", "Bạn thấy hai đầu như đến và đi: có người bước vào, có người bước ra.", None),
   ("Mình chưa thấy liên hệ", "Không sao, bạn thử nhìn hai đầu tranh cùng lúc, xem hai nhân vật quay về hướng nào nhé.", None),
 ], fb="Hai đầu của một bức tranh thường nói với nhau theo cách thầm lặng.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Chàng trai đeo kiếm, đội mũ, mặc áo đỏ như một chiến binh. Trong một khu vườn yên bình, điều đó gợi gì?", [
   ("Chàng bảo vệ khu vườn", "Bạn thấy chàng bảo vệ khu vườn: kiếm bên hông, mũ trên đầu, như người lính giữ bình yên.", None),
   ("Một sự đối lập", "Bạn thấy một sự đối lập: vũ khí đeo bên hông giữa một khu vườn chỉ có hoa và quả.", None),
   ("Chỉ là trang phục đẹp", "Bạn thấy đó là một bộ trang phục đẹp: áo đỏ, mũ, đôi ủng, sang trọng như đi dự hội.", None),
 ], fb="Đồ vật nhân vật mang theo luôn là lời giới thiệu về vai trò của họ.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi vì sao chàng trai đeo kiếm", "C7")),
 "Q2D.3_C": Q("Mình đã phóng to đôi chân của chàng trai trên màn hình rồi đó. Nhìn gần, bạn thấy đôi chân chàng có gì khác những người còn lại?", [
   ("Chàng mang ủng, họ đi chân trần", "Bạn để ý đôi ủng da của chàng, trong khi các thiếu nữ đều đi chân trần trên cỏ.", None),
   ("Đôi ủng có hình lạ", "Bạn thấy phần cổ ủng có những vạt như cánh nhỏ, một chi tiết rất dễ bị bỏ qua.", None),
   ("Chàng đứng vững hơn", "Bạn thấy chàng đặt hai chân chắc trên đất, không lướt nhẹ như ba thiếu nữ bên cạnh.", None),
   ("Mình không chắc", "Không sao, bạn thử so đôi chân chàng với bàn chân của thiếu nữ đứng ngay bên cạnh nhé.", None),
 ], fb="Đôi chân cho biết một nhân vật đang đứng trên mặt đất hay lướt trên nó.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách các nhân vật được sắp xếp nhé. Bạn thấy họ đứng thế nào?", [
   ("Thành một hàng ngang", "Bạn thấy một hàng ngang: các nhân vật đứng gần như trên cùng một đường ở phía trước tán cây.", None),
   ("Như một dải băng", "Bạn thấy một dải băng: các nhân vật xếp liền nhau như những hình thêu trên một tấm thảm.", None),
   ("Có nhóm, có người đứng riêng", "Bạn thấy có nhóm, có người lẻ: ba thiếu nữ, ba người bên phải, xen giữa là những người đứng riêng.", None),
   ("Lộn xộn", "Bạn thấy thoạt nhìn có vẻ không theo trật tự nào; nhìn lâu có thể sẽ thấy nhịp của nó.", None),
 ], fb="Cách xếp nhân vật thành hàng làm bức tranh giống một tấm thảm treo tường.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục, giống tấm thảm", "C9")),
 "Q2E.2": Q("Bạn thử nhìn xuống thảm cỏ: những bông hoa nhỏ phủ kín mặt đất. Bạn thấy chúng được vẽ thế nào?", [
   ("Rất nhiều và tỉ mỉ", "Bạn thấy hoa rất nhiều và tỉ mỉ: hàng trăm bông nhỏ, mỗi bông một kiểu cánh, một màu.", None),
   ("Như hoa văn trên thảm", "Bạn thấy hoa như hoa văn: trải đều khắp mặt cỏ như những mũi thêu trên một tấm vải tối.", None),
   ("Có những bông mình nhận ra", "Bạn nhận ra vài bông hoa quen: nhiều loài được vẽ đủ rõ để có thể gọi tên.", None),
 ], fb="Thảm hoa là một kho tàng thực vật được vẽ rất công phu.", d=q("Q2E.5"),
    **trig("Người dùng hỏi có bao nhiêu loài hoa", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết các nhân vật, chỉ để lại dải thảm cỏ dưới chân họ trên màn hình. Khi chỉ còn cỏ và hoa, bạn thấy nó giống gì?", [
   ("Một tấm thảm thêu", "Bạn thấy hoa rải đều khắp mặt cỏ như những mũi thêu trên một tấm vải tối.", None),
   ("Một đồng cỏ thật", "Bạn thấy những bông hoa mọc lẫn trong cỏ như ngoài một cánh đồng thật vào mùa xuân.", None),
   ("Một bầu trời đầy sao", "Bạn để ý những đốm hoa sáng trên nền tối như những vì sao, một liên tưởng rất riêng.", None),
   ("Mình không chắc", "Không sao, bạn thử tìm một bông hoa mình nhận ra được giữa thảm cỏ nhé.", None),
 ], fb="Tách riêng mặt đất giúp mình thấy khu vườn được dệt nên từ những gì.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Áo trắng của ba thiếu nữ", "Bạn tìm thấy áo trắng của ba thiếu nữ: mảng sáng nhất bên trái, nổi lên trên nền cây tối.", q("Q2E.3_A")),
   ("Váy hoa", "Bạn tìm thấy chiếc váy hoa: sáng, đầy hoa nhiều màu, nổi bật ở phía bên phải.", q("Q2E.3_A")),
   ("Vòm sáng sau người ở giữa", "Bạn tìm thấy vòm sáng: khoảng trời giữa những thân cây, ngay sau lưng người phụ nữ ở giữa.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn tán cây và các tấm áo nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Những tấm áo sáng nổi trên nền cây tối. Bạn thấy sự tương phản ấy làm gì cho các nhân vật?", [
   ("Làm họ nổi bật như ánh đèn sân khấu", "Bạn thấy các nhân vật như diễn viên dưới ánh đèn trước một phông màn tối.", None),
   ("Làm họ như phát sáng", "Bạn thấy các nhân vật như phát sáng: những tấm áo sáng như những ngọn đèn nhỏ giữa khu vườn tối.", None),
   ("Làm bức tranh có chiều sâu", "Bạn thấy chiều sâu: tán cây tối phía sau, áo sáng phía trước, khu vườn như có lớp lớp không gian.", None),
 ], fb="Tương phản sáng tối là cách tách nhân vật khỏi nền.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Sau lưng người phụ nữ ở giữa, những thân cây tách ra để lộ một khoảng sáng. Bạn thấy nó có tác dụng gì?", [
   ("Như hào quang", "Bạn thấy một vầng hào quang: khoảng sáng sau đầu bà như một vòng sáng bao quanh.", None),
   ("Như trung tâm của khu vườn", "Bạn thấy một trung tâm: khoảng sáng ấy kéo mắt người xem về chính giữa khu vườn.", None),
   ("Như một lối mở", "Bạn thấy một lối mở: khoảng sáng như một con đường đi sâu vào trong khu vườn.", None),
 ], fb="Một khoảng sáng nhỏ có thể trở thành trung tâm của cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn kỹ tán cây phía trên: lá sẫm màu và những quả tròn màu vàng cam. Bạn thấy khu vườn này là vườn gì?", [
   ("Vườn cam", "Bạn thấy một vườn cam: những quả vàng cam tròn treo khắp tán lá sẫm phía trên.", None),
   ("Một khu rừng thần thoại", "Bạn thấy một khu rừng thần thoại: tán cây đen, quả vàng, không giống khu vườn nào ngoài đời.", None),
   ("Mình không nhìn rõ quả", "Không sao, quả khá nhỏ: bạn thử phóng to phần tán cây phía trên đầu các nhân vật nhé.", None),
 ], fb="Loại cây trong vườn có thể là một manh mối về người đặt vẽ.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về cây cam", "C8")),
 "Q2E.4": Q("Hoa không nhỏ dần ở phía xa, các nhân vật như đứng trên một mặt phẳng nghiêng. Bạn thấy khu vườn trông thật hay như một tấm thảm?", [
   ("Như tấm thảm", "Bạn thấy khu vườn như tấm thảm: hoa không nhỏ dần ở xa, mọi thứ trải phẳng như hoa văn thêu.", None),
   ("Như thật", "Bạn thấy khu vườn như thật: tán cây lùi về sau, các nhân vật đứng trước, vẫn có chiều sâu.", None),
   ("Ở giữa thật và mơ", "Bạn thấy khu vườn ở giữa thật và mơ, vừa có không gian vừa như được trang trí.", None),
 ], fb="Sự lưng chừng giữa thật và trang trí là nét riêng của bức tranh này.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người phụ nữ áo đỏ đứng yên, ba thiếu nữ thì múa. Bạn thấy sự tĩnh và động ấy bổ sung cho nhau thế nào?",
   "Nếu người phụ nữ ở giữa cũng tham gia điệu múa, bạn nghĩ bà có còn là trung tâm không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bên phải có gió bay vào, bên trái có chàng trai quay ra. Bạn thấy khu vườn như một hành trình từ đâu tới đâu?",
   "Nếu đổi chỗ chàng trai và cơn gió, bạn nghĩ câu chuyện có còn hợp lý không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Cô gái váy hoa và người phụ nữ áo đỏ đều nhìn ra phía người xem. Bạn thấy hai ánh nhìn ấy khác nhau thế nào?",
   "Nếu cô gái váy hoa đứng ở giữa thay cho người phụ nữ áo đỏ, bạn nghĩ khu vườn sẽ mang không khí gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Một thiếu nữ nhìn về phía chàng trai, còn chàng thì quay lưng. Bạn thấy đó là câu chuyện gì?",
   "Nếu chàng trai quay lại nhìn thiếu nữ, bạn nghĩ bức tranh sẽ thay đổi cảm xúc ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Hoa tuôn ra từ miệng thiếu nữ, hoa trên váy, hoa trên cỏ. Bạn thấy hoa nối các phần của tranh thế nào?",
   "Nếu khu vườn không có hoa, chỉ có cỏ xanh, bạn nghĩ bức tranh có còn là mùa xuân không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Vòm cây mở ra sau người phụ nữ áo đỏ như một khung tranh. Bạn thấy thiên nhiên đang tôn vinh bà thế nào?",
   "Nếu người phụ nữ áo đỏ đứng trước tán lá tối, không có khoảng sáng, bạn nghĩ bà có còn nổi bật không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của khu vườn này là gì?", [
   ("Vui tươi", "Bạn thấy không khí vui tươi: hoa nở khắp cỏ, ba thiếu nữ múa, cô gái váy hoa đang rải hoa.", q("Q3A.2_A")),
   ("Mơ màng", "Bạn thấy sự mơ màng: bàn chân không chạm đất, áo như sương, mọi thứ lơ lửng giữa thật và mộng.", q("Q3A.2_B")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng trong những cử chỉ nhẹ và những gương mặt hiền.", q("Q3A.2_C")),
   ("Có chút căng thẳng", "Bạn thấy có chút căng thẳng: cảnh đuổi bắt bên phải và mũi tên đang nhắm.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: bên phải là cuộc đuổi bắt, ở giữa là bình yên, bên trái là điệu múa.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những khu vườn cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Niềm vui hiện rõ nhất ở ai, theo bạn?", [
   ("Cô gái váy hoa", "Bạn thấy niềm vui ở cô gái váy hoa, trong nụ cười và cử chỉ rải hoa.", None),
   ("Ba thiếu nữ múa", "Bạn thấy niềm vui ở ba thiếu nữ múa, biểu hiện tự nhiên nhất của niềm vui.", None),
   ("Cả khu vườn", "Bạn thấy cả khu vườn đang vui: từ hoa trên cỏ, quả trên cây, tới những người đang múa.", None),
 ], fb="Niềm vui trong tranh có thể nằm ở nhân vật hay ở cả thiên nhiên.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự mơ màng đến từ đâu, theo bạn?", [
   ("Nhân vật như không có trọng lượng", "Bạn thấy sự mơ màng ở những nhân vật như không có trọng lượng: lướt trên cỏ, không chạm đất.", None),
   ("Khu vườn không giống thật", "Bạn thấy sự mơ màng đến từ khu vườn không giống thật: hoa trải phẳng, cây tối như phông nền.", None),
   ("Không có câu chuyện rõ ràng", "Bạn thấy sự mơ màng đến từ chỗ không có câu chuyện rõ ràng nối mọi người lại.", None),
 ], fb="Sự mơ màng là một trong những nét quyến rũ nhất của bức tranh.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác mơ màng rõ hơn. Đó là chi tiết nào?", [
   ("Đôi chân lướt trên cỏ", "Bạn chọn đôi chân lướt trên cỏ: những bàn chân trần như chỉ chạm nhẹ, không đè lên hoa.", q("Q3A.4")),
   ("Lớp vải mỏng như sương", "Bạn chọn lớp vải mỏng như sương: trong suốt quanh cơ thể, làm người như tan vào không khí.", q("Q3A.4")),
   ("Khu vườn tối không có chân trời", "Bạn chọn khu vườn tối không có chân trời, khép kín như ở một thế giới khác; mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự dịu dàng hiện rõ nhất ở đâu?", [
   ("Ở người phụ nữ áo đỏ", "Bạn thấy sự dịu dàng ở người phụ nữ áo đỏ, đầu nghiêng và bàn tay giơ nhẹ.", None),
   ("Ở những bàn tay nắm nhau", "Bạn thấy sự dịu dàng ở những bàn tay nắm nhau, ngón tay đan vào nhau mềm mại.", None),
   ("Ở những gương mặt", "Bạn thấy sự dịu dàng ở những gương mặt: hiền hòa, đầu nghiêng, không ai giận dữ.", None),
 ], fb="Sự dịu dàng làm khu vườn trở thành một nơi an toàn.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự căng thẳng nhỏ trong một khu vườn yên bình làm bạn cảm thấy thế nào?", [
   ("Làm bức tranh thú vị hơn", "Bạn thấy một chút kịch tính làm bức tranh thú vị hơn giữa sự êm đềm.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu, vì cảnh đuổi bắt không hợp với không khí chung.", None),
   ("Như một lời nhắc", "Bạn thấy như một lời nhắc: mùa mới cũng có lúc đến từ những biến động.", None),
 ], fb="Một chút căng thẳng có thể làm sự bình yên xung quanh rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ phải sang trái, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ căng thẳng đến vui tươi đến yên bình", "Bạn thấy một hành trình cảm xúc dọc khu vườn: từ căng thẳng, tới vui tươi, tới yên bình.", None),
   ("Từ động sang tĩnh rồi lại động", "Bạn thấy nhịp điệu lên xuống như một bản nhạc: động, tĩnh, rồi lại động.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ phải sang trái một lần nữa, dừng ở từng nhóm nhé.", None),
 ], fb="Đọc cảm xúc theo chiều ngang là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người phụ nữ áo đỏ", "Bạn muốn nhìn lại người phụ nữ áo đỏ, mình cùng quay lại giữa khu vườn nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Những ánh mắt nhìn ra", "Bạn chọn những ánh mắt nhìn ra: mình cùng nghĩ xem bạn đang đứng ở đâu trước khu vườn nhé.", b("BRANCH_3B")),
   ("Dòng chảy của mùa xuân", "Bạn chọn dòng chảy của mùa xuân: mình cùng đọc tranh từ phải sang trái, như một câu chuyện nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một mùa. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Cả một mùa xuân", "Bạn thấy bức tranh giữ lại cả một mùa xuân, từ cơn gió đầu mùa tới những đám mây cuối cùng.", None),
   ("Một giấc mơ", "Bạn thấy bức tranh giữ lại một giấc mơ, một khu vườn không có ở đâu ngoài đời.", None),
   ("Tình yêu và hôn nhân", "Bạn thấy bức tranh giữ lại tình yêu và hôn nhân, từ cuộc đuổi bắt tới người phụ nữ ở giữa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C12")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì không khí mùa xuân khá rõ.", None),
   ("Có lẽ khác", "Bạn nghĩ một bức tranh không có cốt truyện sẽ được mỗi người đọc một kiểu.", None),
   ("Mỗi người sẽ thích một nhóm khác nhau", "Bạn nghĩ mỗi người sẽ thích một nhóm khác nhau, người thích điệu múa, người thích cô gái váy hoa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Trong khu vườn, có người nhìn nhau, có người quay đi, nhưng người phụ nữ áo đỏ và cô gái váy hoa nhìn ra phía bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một vị khách được mời", "Bạn thấy mình như một vị khách được mời, hai ánh mắt như gọi mình bước vào.", q("Q3B.2_A")),
   ("Một người đứng ngoài nhìn vào", "Bạn thấy mình như người đứng ngoài, nhìn qua hàng rào vào một khu vườn bí mật.", q("Q3B.2_B")),
   ("Một người bị quan sát", "Bạn thấy mình như đang bị quan sát: hai ánh mắt trong tranh nhìn ra, mình mới là người được nhìn.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bước vào khu vườn, bạn sẽ đến gần ai đầu tiên?", [
   ("Người phụ nữ áo đỏ", "Bạn sẽ đến gần người phụ nữ áo đỏ: người đã nhìn ra và giơ tay như chào đón mình.", None),
   ("Ba thiếu nữ múa", "Bạn sẽ đến gần ba thiếu nữ: có lẽ để được nắm tay và cùng bước vào vòng múa.", None),
   ("Cô gái váy hoa", "Bạn sẽ đến gần cô gái váy hoa: có lẽ cô sẽ rải cả cho bạn một nắm hoa từ vạt váy.", None),
 ], fb="Chọn người mình muốn đến gần cũng là chọn cảm xúc mình tìm kiếm.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng ngoài nhìn vào, bạn thấy khu vườn ấy gần hay xa thế giới của mình?", [
   ("Rất xa, như thần thoại", "Bạn thấy khu vườn rất xa: một thế giới thần thoại, nơi người ta lướt trên cỏ và thở ra hoa.", None),
   ("Gần, vì cảm xúc quen thuộc", "Bạn thấy khu vườn gần: niềm vui của một mùa xuân mới thì ai cũng từng có.", None),
   ("Vừa gần vừa xa", "Bạn thấy vừa gần vừa xa: gần về cảm xúc mùa xuân, xa về một thế giới thần thoại.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cảm giác bị quan sát bởi người trong tranh dễ chịu hay khó chịu với bạn?", [
   ("Dễ chịu", "Bạn thấy dễ chịu: như được chào đón, được để ý tới khi vừa bước tới khu vườn.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ: thường mình là người nhìn tranh, giờ lại có người trong tranh nhìn mình.", None),
   ("Khó chịu", "Bạn thấy khó chịu: như bị đánh giá khi bước vào một nơi lạ mà mọi người đã quen nhau.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người phụ nữ áo đỏ có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Chào mừng tới khu vườn", "Bạn nghe bà nói “chào mừng tới khu vườn”, một lời chào hợp với bàn tay giơ lên.", None),
   ("Hãy nhìn chậm lại", "Bạn nghe bà nói “hãy nhìn chậm lại”, một lời nhắc rằng khu vườn có nhiều điều để thấy.", None),
   ("Mình không đoán được", "Một gương mặt dịu dàng như vậy quả thật khó đoán lời, và có lẽ bà để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng mọi nhân vật trong khu vườn đều quay ra nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự sống động", "Bạn thấy những tương tác giữa các nhân vật mới làm khu vườn sống, quay ra thì mất điều ấy.", None),
   ("Như một bức ảnh tập thể", "Bạn thấy bức tranh sẽ như một bức ảnh tập thể, mọi người tạo dáng nhìn ra.", None),
   ("Đáng sợ hơn", "Bạn thấy sẽ đáng sợ hơn: chín ánh mắt cùng quay ra nhìn mình sẽ là một cảm giác rất lạ.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nếu đọc bức tranh từ phải sang trái: gió bay vào, hoa nở, người ở giữa chào đón, điệu múa, rồi chàng trai xua mây. Bạn thấy đó là câu chuyện gì?", [
   ("Một mùa xuân đang trôi qua", "Bạn đọc ra một mùa xuân đang trôi qua, từ đầu xuân lạnh tới cuối xuân sắp sang hè.", q("Q3C.2_A")),
   ("Một câu chuyện tình yêu", "Bạn đọc ra một câu chuyện tình yêu, từ cuộc đuổi bắt tới mũi tên đang nhắm.", q("Q3C.2_B")),
   ("Một nghi lễ", "Bạn đọc ra một nghi lễ: gió tới, hoa nở, người ở giữa chào đón, điệu múa, như các bước của ngày hội.", q("Q3C.2_C")),
 ], fb="Đọc tranh theo một hướng có thể biến một khung cảnh tĩnh thành một câu chuyện.",
    **trig("Người dùng hỏi về thứ tự đọc tranh", "C2")),
 "Q3C.2_A": Q("Nhớ lại một mùa xuân đáng nhớ của bạn, cảm giác ấy có giống khu vườn trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra cảm giác ấy: cây cối đâm chồi, hoa nở, lòng người nhẹ nhõm như khu vườn trong tranh.", None),
   ("Có, nhưng không mơ màng như vậy", "Bạn thấy mùa xuân ngoài đời thường thực tế hơn, không mơ màng như vậy.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu đây là câu chuyện tình yêu, bạn nghĩ nó kết thúc thế nào ở đầu bên trái?", [
   ("Hạnh phúc", "Bạn thấy kết thúc hạnh phúc, khu vườn yên bình như một cái kết êm đẹp.", None),
   ("Chưa kết thúc", "Bạn thấy chưa kết thúc: chàng trai quay lưng, câu chuyện còn bỏ ngỏ.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, một bức tranh không có cốt truyện thì kết thúc cũng mở.", None),
 ], fb="Đặt kết thúc cho một câu chuyện không có lời là cách mình viết tiếp bức tranh.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu đây là một nghi lễ mừng xuân, bạn nghĩ ai là người chủ trì?", [
   ("Người phụ nữ áo đỏ", "Bạn thấy người phụ nữ áo đỏ chủ trì: đứng ở giữa, tay giơ lên, như người dẫn dắt ngày hội.", None),
   ("Cô gái váy hoa", "Bạn thấy cô gái váy hoa chủ trì: người mang hoa tới, rải khắp mặt đất cho mọi người.", None),
   ("Không ai cả", "Bạn thấy không ai chủ trì: mỗi người tự góp một phần, người múa, người rải hoa, người xua mây.", None),
 ], fb="Đọc tranh như một nghi lễ giúp thấy vai trò của từng nhân vật.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về trang phục như lễ hội", "C10")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với câu chuyện ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một dòng chảy. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi các nhân vật nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sống động hơn", "Bạn thấy bức tranh sống động hơn, một khu vườn tĩnh giờ đã có thời gian trôi.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại nhóm bên phải", "Bạn muốn nhìn lại nhóm bên phải, mình cùng quay lại cơn gió và cô gái váy hoa nhé.", b("BRANCH_2C")),
 ], fb="Đọc tranh như một dòng chảy thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh kể chuyện gì?", "", q("Q3D.2_A"), {"context": ["C1", "C12"]}),
   ("Các nhân vật là ai?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Người phụ nữ áo đỏ và em bé có cánh?", "", q("Q3D.2_C"), {"context": ["C4", "C6"]}),
   ("Ba thiếu nữ và chàng trai là ai?", "", q("Q3D.2_D"), {"context": ["C5", "C7"]}),
   ("Khu vườn có những loài cây nào?", "", q("Q3D.2_E"), {"context": ["C8", "C9"]}),
   ("Trang phục các nhân vật nói gì?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Ai đặt vẽ, bức tranh ở đâu?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh không có cốt truyện chung lại là một trong những bức được tranh luận nhiều nhất. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Bạn thấy rất thú vị: không có đáp án nên ai cũng có thể góp một cách hiểu.", S4),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu: muốn biết chắc bức tranh kể gì mà không ai có câu trả lời cuối cùng.", S4),
   ("Mình thích cảm nhận hơn giải thích", "Bạn thích cảm nhận hơn giải thích: khu vườn, hoa và điệu múa với bạn đã đủ đẹp.", S4),
 ], fb="Có những bức tranh sống lâu chính nhờ những câu hỏi chưa có lời đáp."),
 "Q3D.2_B": Q("Biết thứ tự các nhân vật từ phải sang trái, bạn có muốn nhìn lại câu chuyện biến đổi ở bên phải không?", [
   ("Có", "Bạn muốn nhìn lại: mình cùng quay về cơn gió, thiếu nữ ngoái lại và cô gái váy hoa nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết tên gọi giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Một nữ thần tình yêu mặc áo kín như phụ nữ đã kết hôn. Bạn thấy điều đó có bất ngờ không?", [
   ("Có, mình tưởng bà sẽ khác", "Nữ thần tình yêu thường được vẽ rất khác, như trong 'Sự ra đời của thần Vệ Nữ'.", S4),
   ("Không, rất hợp với khu vườn", "Bạn thấy rất hợp: một nữ thần chủ trì hôn nhân hợp với không khí trang nghiêm ở giữa vườn.", S4),
   ("Mình muốn nhìn lại bà", "Bạn muốn nhìn lại bà: mình cùng quay về người phụ nữ áo đỏ đứng giữa vòm cây nhé.", b("BRANCH_2A")),
 ], fb="Cùng một nhân vật có thể mang những vai rất khác trong những bức tranh khác."),
 "Q3D.2_D": Q("Ba thiếu nữ có thể là Khoái lạc, Trinh khiết và Vẻ đẹp, và chàng trai là thần của tháng Năm. Bạn thấy những tên gọi ấy có hợp với những gì bạn thấy không?", [
   ("Rất hợp", "Bạn thấy những tên gọi ấy rất hợp: chúng làm rõ thêm điều mắt mình đã thấy ở từng nhân vật.", S4),
   ("Chưa chắc", "Bạn giữ sự thận trọng: những tên gọi ấy vẫn còn được bàn cãi, chưa ai khẳng định chắc.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Tên gọi là một cách đọc, không phải cách duy nhất."),
 "Q3D.2_E": Q("Khoảng năm trăm loài cây được nhận ra trong tranh. Bạn thấy điều đó nói gì về họa sĩ?", [
   ("Rất tỉ mỉ", "Bạn thấy một sự quan sát tỉ mỉ: từng bông hoa nhỏ trên cỏ đều được nhìn kỹ từ thiên nhiên thật.", None),
   ("Yêu thiên nhiên", "Bạn thấy tình yêu thiên nhiên: chỉ người yêu cây cỏ mới chịu vẽ từng loài kỹ đến vậy.", None),
   ("Muốn khoe tài", "Bạn thấy một màn trình diễn tay nghề: cả một thảm hoa như vậy cũng là cách khoe tài.", None),
 ], fb="Sự tỉ mỉ trong chi tiết nhỏ thường cho thấy tình yêu của người vẽ.", d=S4),
 "Q3D.2_F": Q("Trang phục giống đồ hóa trang lễ hội của Florence thời ấy. Bạn có muốn nhìn lại các bộ trang phục không?", [
   ("Có", "Bạn muốn nhìn lại trang phục: mình cùng quay về ba thiếu nữ với tấm áo mỏng như sương nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Trang phục là cầu nối giữa thần thoại và đời sống thật của người thời ấy."),
 "Q3D.2_G": Q("Bức tranh ở Florence, cạnh 'Sự ra đời của thần Vệ Nữ'. Bạn có muốn so sánh hai bức tranh không?", [
   ("Có, rất muốn", "Bạn muốn so sánh, vì hai bức tranh của cùng một người vẽ luôn đáng đặt cạnh nhau.", S4),
   ("Mình muốn tập trung vào bức này", "Bạn muốn tập trung vào bức này, nhìn kỹ một bức là cách tốt nhất để hiểu nó.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Đặt hai bức tranh cạnh nhau giúp thấy rõ hơn phong cách của họa sĩ."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác trong khu vườn để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại khu vườn qua mắt ai?", [
   ("Qua mắt cơn gió", "Bạn nhìn từ cơn gió: khu vườn là nơi mình vừa thổi sự sống vào, hoa nở theo hơi thở của mình.", None),
   ("Qua mắt em bé có cánh", "Bạn nhìn từ em bé có cánh: ai trong vườn cũng có thể là đích ngắm của mũi tên tình yêu.", None),
   ("Qua mắt chàng trai", "Bạn nhìn từ chàng trai: khu vườn sau lưng là thứ mình phải giữ cho trong sáng.", None),
   ("Qua mắt một bông hoa", "Bạn nhìn từ một bông hoa: mọi người đều là những vị khách đi ngang qua.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn khu vườn qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một khu vườn khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi đứng trước khu vườn mùa xuân ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã dừng lại ở người phụ nữ áo đỏ, người đứng giữa và nhìn ra phía mình.",
  "Điệu múa của ba thiếu nữ là hình ảnh nổi tiếng nhất, bạn đã nhìn nó thật chậm.",
  "Bạn nhớ nhóm bên phải: cơn gió xanh, thiếu nữ ngoái lại và cô gái váy hoa rải hoa xuống cỏ.",
  "Bạn đã để ý chàng trai quay lưng ở rìa tranh, người nhiều người lướt qua.",
  "Bạn nhớ cách khu vườn được dựng lên thành một hàng như tấm thảm, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
