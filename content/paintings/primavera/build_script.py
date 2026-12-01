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
   ("Như một giấc mơ", "Cảm giác ấy có cơ sở: các nhân vật như lướt đi, không ai chạm hẳn xuống đất.", q("Q1.1_A")),
   ("Đẹp và thơ mộng", "Vải mỏng, hoa dày, những đường cong mềm: mọi thứ như một bài thơ.", q("Q1.1_B")),
   ("Bí ẩn, khó hiểu", "Rất nhiều người cũng thấy vậy: các nhân vật như mỗi người một chuyện riêng.", q("Q1.1_C")),
   ("Tươi mới, đầy sức sống", "Hoa nở khắp mặt đất, quả cam chín trên cây: một khu vườn đang sinh sôi.", q("Q1.1_D")),
   ("Hơi u tối", "Bạn để ý đúng: tán cây phía sau rất tối, khác hẳn những tấm áo sáng phía trước.", q("Q1.1_E")),
   ("Có chuyển động, như một điệu múa", "Ba thiếu nữ đang múa, tà áo bay, có người như đang chạy.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng nhóm nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác mơ màng thường đến từ những điều không giống đời thường. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ba thiếu nữ múa nhẹ như không", "Ba thiếu nữ như lướt trên cỏ, không có trọng lượng.", b("BRANCH_2B")),
   ("Nhân vật xanh lam bay giữa cây", "Một nhân vật màu xanh lơ lửng giữa các thân cây bên phải.", b("BRANCH_2C")),
   ("Em bé có cánh bay trên cao", "Một em bé bịt mắt lơ lửng phía trên người phụ nữ áo đỏ.", b("BRANCH_2A")),
   ("Khu vườn tối và hoa sáng", "Nền tối, hoa sáng: khu vườn như ở ngoài thời gian.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem giấc mơ ấy được dệt nên từ đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ thơ mộng thường nằm ở những chi tiết rất nhỏ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Vải mỏng của ba thiếu nữ", "Lớp vải trắng mỏng như sương, nhìn xuyên được.", b("BRANCH_2B")),
   ("Chiếc váy hoa", "Một chiếc váy phủ kín hoa, như được dệt từ chính khu vườn.", b("BRANCH_2C")),
   ("Người phụ nữ ở giữa", "Người phụ nữ áo đỏ nghiêng đầu dịu dàng, tay giơ nhẹ.", b("BRANCH_2A")),
   ("Hoa trên mặt cỏ", "Thảm cỏ dày đặc những bông hoa nhỏ, như một tấm thảm thêu.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi vẻ thơ mộng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy điều gì khó hiểu nhất?", [
   ("Mỗi người một hướng nhìn", "Có người nhìn nhau, có người nhìn ra, có người quay lưng.", b("BRANCH_2E")),
   ("Chàng trai quay lưng bên trái", "Một chàng trai quay lưng, giơ gậy lên trời.", b("BRANCH_2D")),
   ("Cảnh đuổi bắt bên phải", "Một nhân vật xanh như đang túm lấy một thiếu nữ.", b("BRANCH_2C")),
   ("Em bé bịt mắt bắn tên", "Bịt mắt mà vẫn nhắm bắn: nhắm vào ai?", b("BRANCH_2A")),
 ], fb="Bức tranh này được tranh luận nhiều tới mức chính sự bí ẩn đã thành một phần của nó.", condition="Q1 == C"),
 "Q1.1_D": Q("Sức sống trong tranh hiện ra qua nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Hoa tuôn ra từ miệng thiếu nữ", "Ở bên phải, hoa như mọc ra từ chính hơi thở một thiếu nữ.", b("BRANCH_2C")),
   ("Những quả cam trên cây", "Những quả cam vàng chín lấp lánh trong tán lá tối.", b("BRANCH_2E"), CL),
   ("Điệu múa của ba thiếu nữ", "Ba thiếu nữ nắm tay múa như mừng mùa mới.", b("BRANCH_2B")),
   ("Cô gái rải hoa", "Một cô gái váy hoa đang rải hoa xuống mặt đất.", b("BRANCH_2C")),
 ], fb="Mình cùng xem sức sống ấy lan khắp khu vườn thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Vẻ u tối của nền cây rất đáng để ý. Bạn muốn nhìn vào điều gì trước?", [
   ("Tán cây tối phía sau", "Mình cùng nhìn khu vườn và cách ánh sáng chiếu vào nhé.", b("BRANCH_2E"), CL),
   ("Nhân vật xanh xám bên phải", "Nhân vật bên phải có màu xanh tối như hòa vào cây.", b("BRANCH_2C")),
   ("Những đám mây xám bên trái", "Phía trên chàng trai bên trái có vài đám mây xám mờ.", b("BRANCH_2D")),
   ("Sự tương phản với áo sáng", "Áo trắng, áo hoa nổi bật trên nền tối, mình cùng nhìn ba thiếu nữ nhé.", b("BRANCH_2B")),
 ], fb="Bóng tối trong khu vườn có câu chuyện riêng của nó.", condition="Q1 == E"),
 "Q1.1_F": Q("Chuyển động trong tranh như một điệu múa. Bạn thấy nó bắt đầu từ đâu?", [
   ("Từ cơn gió bên phải", "Nhân vật bên phải như vừa bay vào, kéo theo mọi chuyển động.", b("BRANCH_2C")),
   ("Từ ba thiếu nữ đang múa", "Điệu múa của ba thiếu nữ là chuyển động rõ nhất.", b("BRANCH_2B")),
   ("Từ cánh tay giơ lên bên trái", "Chàng trai bên trái giơ gậy lên, như kết thúc điệu múa.", b("BRANCH_2D")),
   ("Từ cả hàng người", "Cả hàng người như một dòng chảy từ phải sang trái.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo dòng chuyển động trong khu vườn nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người phụ nữ ở giữa", "Mình cùng nhìn người phụ nữ áo đỏ và em bé có cánh nhé.", b("BRANCH_2A")),
   ("Nhóm múa bên trái", "Mình cùng nhìn ba thiếu nữ đang nắm tay nhé.", b("BRANCH_2B")),
   ("Nhóm bên phải", "Mình cùng nhìn cơn gió và cô gái váy hoa nhé.", b("BRANCH_2C")),
   ("Người ngoài cùng bên trái", "Mình cùng nhìn chàng trai giơ gậy nhé.", b("BRANCH_2D")),
   ("Khu vườn và bố cục", "Mình cùng lùi lại nhìn khu vườn nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ áo đỏ đứng ở giữa khu vườn nhé. Điều gì ở bà giữ mắt bạn lại đầu tiên?", [
   ("Bàn tay giơ lên", "Một bàn tay giơ nhẹ, như đang chào đón hay ban phước.", q("Q2A.2_A")),
   ("Gương mặt nghiêng", "Đầu nghiêng nhẹ, ánh mắt dịu dàng nhìn ra.", q("Q2A.2_B")),
   ("Vòm cây sau lưng", "Hàng cây mở ra thành một khung vòm quanh đầu bà.", q("Q2A.2_C")),
   ("Em bé có cánh phía trên", "Một em bé bịt mắt bay ngay trên đầu bà, giương cung.", q("Q2A.2_D")),
 ], fb="Người phụ nữ ở giữa như người chủ của khu vườn."),
 "Q2A.2_A": Q("Bạn thử nhìn bàn tay phải giơ lên của bà: lòng bàn tay mở, ngón tay hơi cong. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Chào đón", "Như đang chào mừng người xem bước vào khu vườn.", None),
   ("Ban phước", "Cử chỉ giống một lời chúc phúc.", None),
   ("Ra hiệu dừng lại", "Như đang bảo mọi người hãy chậm lại.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý, cử chỉ này được đọc theo nhiều cách.", None),
 ], fb="Bàn tay giơ lên là một trong những cử chỉ trung tâm của bức tranh.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bà mặc áo kín, tóc có khăn che, khác hẳn những thiếu nữ mặc vải mỏng xung quanh. Bạn nghĩ điều đó nói gì về bà?", [
   ("Bà là người lớn, đứng đắn", "Trang phục kín đáo gợi một người phụ nữ trưởng thành.", None),
   ("Bà quan trọng hơn", "Trang phục khác biệt làm bà nổi bật như người đứng đầu.", None),
   ("Bà đã có gia đình", "Khăn che tóc thời ấy là dấu hiệu của phụ nữ đã kết hôn.", None),
 ], fb="Trang phục trong tranh luôn mang thông điệp về người mặc.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi người phụ nữ áo đỏ là ai", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho người phụ nữ áo đỏ một từ, bạn chọn từ nào?", [
   ("Dịu dàng", "Đầu nghiêng và cử chỉ mềm mại toát lên sự dịu dàng.", None),
   ("Trang nghiêm", "Bà đứng yên giữa mọi chuyển động như một người chủ trì.", None),
   ("Ân cần", "Như người mẹ đón những người con vào vườn.", None),
   ("Bình thản", "Không vội vã, không lo âu.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn gương mặt bà: đầu nghiêng, ánh mắt nhìn ra phía người xem. Bạn cảm thấy thế nào khi gặp ánh mắt ấy?", [
   ("Như được mời vào", "Ánh mắt ấy như nói: hãy bước vào khu vườn này.", None),
   ("Như được quan sát", "Bà nhìn mình như đang đánh giá người mới đến.", None),
   ("Bình yên", "Ánh mắt nhẹ nhàng làm mình thấy yên lòng.", None),
 ], fb="Ánh mắt nhìn ra là sợi dây nối người xem với khu vườn trong tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Hầu hết nhân vật khác đều không nhìn ra. Vì sao bạn nghĩ họa sĩ cho người phụ nữ ở giữa nhìn người xem?", [
   ("Để bà là người chủ nhà", "Người chủ nhà là người nhìn và chào khách.", b("BRANCH_3B")),
   ("Để nối người xem với khu vườn", "Ánh mắt là cánh cửa dẫn người xem vào tranh.", b("BRANCH_3B")),
   ("Mình muốn biết ai khác cũng nhìn ra", "Mình cùng nghĩ về những ánh mắt nhìn ra nhé.", b("BRANCH_3B")),
 ], fb="Trong một bức tranh đông người, người nhìn ra luôn đặc biệt."),
 "Q2A.2_C": Q("Sau lưng bà, những thân cây tách ra tạo thành một vòm khuyết sáng hơn. Vòm cây ấy làm gì cho bà?", [
   ("Như một vầng hào quang", "Khoảng sáng sau đầu như một vầng sáng thiêng liêng.", None),
   ("Như một khung cửa", "Bà như đứng ở cửa một căn phòng trong khu vườn.", None),
   ("Kéo mắt về phía bà", "Dù bà đứng lùi lại, mắt người xem vẫn tìm về đó.", None),
 ], fb="Thiên nhiên trong tranh cũng có thể làm việc của kiến trúc.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bà đứng hơi lùi về sau so với các nhân vật khác nhưng vẫn to ngang họ. Bạn có để ý điều ấy không?", [
   ("Có, bà đứng cao hơn", "Chân bà cao hơn chân những người khác, nghĩa là đứng sâu hơn trong vườn.", None),
   ("Mình chưa để ý", "Thử so vị trí bàn chân bà với chân ba thiếu nữ nhé.", None),
   ("Bà to hơn mình nghĩ", "Đứng xa hơn mà vẫn to bằng, nghĩa là bà được nhấn mạnh.", None),
 ], fb="Phá luật xa nhỏ gần to là cách nhấn mạnh tầm quan trọng của nhân vật.", d=b("BRANCH_3C")),
 "Q2A.2_D": Q("Phía trên bà, một em bé có cánh bịt mắt, giương cung nhắm về bên trái. Bạn nghĩ em bé đang nhắm vào ai?", [
   ("Một trong ba thiếu nữ", "Mũi tên hướng về nhóm ba thiếu nữ đang múa.", None),
   ("Chàng trai bên trái", "Cũng có thể nhắm về chàng trai ở ngoài cùng.", None),
   ("Bắn bừa vì bịt mắt", "Bịt mắt nên trúng ai cũng là ngẫu nhiên.", None),
 ], fb="Mũi tên của em bé có cánh là một câu hỏi được tranh cãi nhiều.", d=q("Q2A.3_D"),
    **trig("Người dùng hỏi em bé nhắm vào ai", "C6")),
 "Q2A.3_D": Q("Thần tình yêu bị bịt mắt. Theo bạn, điều đó nói gì về tình yêu?", [
   ("Tình yêu là mù quáng", "Một câu nói quen thuộc được vẽ thành hình.", b("BRANCH_3A")),
   ("Tình yêu không chọn trước", "Tình yêu đến bất ngờ, không biết sẽ trúng ai.", b("BRANCH_3A")),
   ("Mình muốn biết câu chuyện phía sau", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Một chiếc khăn bịt mắt có thể là cả một quan niệm về tình yêu."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ba thiếu nữ đang nắm tay múa ở bên trái nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Những bàn tay đan cao", "Những bàn tay đan vào nhau ở trên cao, như một vòng tròn.", q("Q2B.2_A")),
   ("Áo trắng như sương", "Áo trắng mỏng đến mức nhìn xuyên thấy dáng người.", q("Q2B.2_B")),
   ("Những gương mặt", "Ba gương mặt dịu dàng, mỗi người một vẻ.", q("Q2B.2_C")),
   ("Đôi chân lướt trên cỏ", "Bàn chân như không chạm hẳn xuống đất.", q("Q2B.2_A")),
 ], fb="Ba thiếu nữ múa là một trong những hình ảnh nổi tiếng nhất bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn những bàn tay đan vào nhau và đôi chân lướt nhẹ. Điệu múa ấy chậm hay nhanh, theo bạn?", [
   ("Rất chậm, như trôi", "Mọi thứ như chuyển động chậm, êm đềm.", None),
   ("Nhẹ nhàng, vừa phải", "Một điệu múa thong thả, không vội.", None),
   ("Nhanh, tà áo đang bay", "Tà áo tung bay cho thấy điệu múa có nhịp nhanh.", None),
 ], fb="Đoán nhịp điệu múa qua dáng người là một cách nghe bằng mắt.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Ba thiếu nữ nắm tay nhau thành một vòng. Bạn nghĩ hình ảnh ấy gợi điều gì?", [
   ("Sự gắn bó", "Ba người như không thể tách rời.", None),
   ("Sự hài hòa", "Ba người khác nhau mà vẫn cùng một nhịp.", None),
   ("Niềm vui", "Một điệu múa mừng mùa xuân.", None),
 ], fb="Một vòng tay nắm lại là biểu tượng quen thuộc của sự hòa hợp.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi ba thiếu nữ là ai", "C5")),
 "Q2B.4_A": Q("Nếu phải đặt cho điệu múa một tên, bạn chọn tên gì?", [
   ("Điệu múa mùa xuân", "Một điệu múa mừng cây cối đâm chồi.", None),
   ("Điệu múa của tình bạn", "Ba người bạn nắm tay nhau.", None),
   ("Điệu múa trong mơ", "Một điệu múa không thuộc về đời thật.", None),
   ("Điệu múa của duyên dáng", "Mỗi đường nét đều duyên dáng.", None),
 ], fb="Đặt tên cho một khoảnh khắc là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Lớp vải trắng mỏng đến mức thấy được dáng người bên trong. Bạn thấy họa sĩ vẽ độ mỏng ấy thế nào?", [
   ("Tinh tế như thật", "Như có thể chạm vào lớp vải mềm.", None),
   ("Như sương", "Lớp vải như làn sương bao quanh cơ thể.", None),
   ("Mình chưa để ý", "Thử phóng to phần tay áo, bạn sẽ thấy lớp vải trong suốt.", None),
 ], fb="Vẽ được vải trong suốt là một thử thách kỹ thuật lớn.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ba thiếu nữ mặc vải mỏng nhẹ, còn người phụ nữ ở giữa mặc áo kín, dày. Bạn thấy sự khác biệt ấy kể gì?", [
   ("Tuổi trẻ và sự trưởng thành", "Những thiếu nữ trẻ và người phụ nữ đã trưởng thành.", None),
   ("Tự do và trang nghiêm", "Nhẹ nhàng bay bổng và đứng yên nghiêm trang.", None),
   ("Chỉ để làm nổi bật", "Màu trắng nhẹ làm màu đỏ ở giữa nổi bật hơn.", None),
 ], fb="So sánh trang phục giữa các nhân vật giúp thấy vai trò của từng người.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử nhìn kỹ ánh mắt của ba thiếu nữ. Họ đang nhìn đi đâu?", [
   ("Nhìn nhau", "Hai người như đang nhìn nhau trong điệu múa.", None),
   ("Một người nhìn sang chàng trai", "Người ở giữa nhìn về phía chàng trai bên trái.", None),
   ("Mình không chắc", "Ánh mắt khá nhẹ, thử phóng to từng gương mặt nhé.", None),
 ], fb="Hướng nhìn giữa các nhân vật kể những câu chuyện thầm lặng.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Người thiếu nữ ở giữa nhóm nhìn về phía chàng trai đang quay lưng. Bạn nghĩ ánh nhìn ấy nói gì?", [
   ("Một tình cảm chớm nở", "Ánh nhìn về một người không nhìn lại mình.", None),
   ("Sự tò mò", "Chàng trai làm gì mà quay lưng lại mọi người?", None),
   ("Chỉ là tình cờ", "Với bạn, đó chỉ là hướng nhìn trong điệu múa.", None),
 ], fb="Một ánh nhìn không được đáp lại thường mang theo một câu chuyện.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết về mũi tên tình yêu", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn nhóm ba nhân vật ở bên phải nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Nhân vật xanh lam lơ lửng", "Một nhân vật màu xanh lam, má phồng, lơ lửng giữa các thân cây.", q("Q2C.2_A")),
   ("Thiếu nữ có hoa trong miệng", "Một thiếu nữ đang ngoái lại, có hoa tuôn ra từ miệng.", q("Q2C.2_B")),
   ("Cô gái váy hoa", "Một cô gái mặc váy phủ kín hoa, đang rải hoa.", q("Q2C.2_C")),
   ("Cảnh như đang đuổi bắt", "Nhân vật xanh như vừa túm lấy thiếu nữ.", q("Q2C.2_A")),
 ], fb="Nhóm bên phải là nơi câu chuyện mùa xuân bắt đầu."),
 "Q2C.2_A": Q("Nhân vật xanh lam có màu da khác hẳn những người khác, má phồng, cánh tay vươn ra. Bạn nghĩ đó là ai, hay là gì?", [
   ("Một cơn gió", "Má phồng như đang thổi, màu xanh như không khí lạnh.", None),
   ("Một vị thần", "Bay lơ lửng nên hẳn không phải người thường.", None),
   ("Một bóng ma", "Màu xanh xám và hình dáng mờ ảo gợi một bóng ma.", None),
 ], fb="Một nhân vật khác màu là dấu hiệu họ không thuộc thế giới bình thường.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi nhân vật xanh là ai", "C2")),
 "Q2C.3_A": Q("Nhân vật xanh đang túm lấy thiếu nữ, cô ngoái lại như muốn chạy. Cảnh ấy cho bạn cảm giác gì?", [
   ("Căng thẳng, sợ hãi", "Thiếu nữ như đang chạy trốn một điều gì.", None),
   ("Như một trò chơi đuổi bắt", "Có thể chỉ là một cuộc đuổi bắt nhẹ nhàng.", None),
   ("Một khoảnh khắc chuyển giao", "Như một điều gì sắp thay đổi.", None),
 ], fb="Cảnh đuổi bắt là phần duy nhất có chút kịch tính trong khu vườn yên bình.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Từ nhân vật xanh tối, qua thiếu nữ, tới cô gái váy hoa: màu sắc sáng dần. Bạn thấy điều đó gợi gì?", [
   ("Một sự biến đổi", "Như cuối đông chuyển sang xuân, từ lạnh sang ấm.", None),
   ("Một câu chuyện ba bước", "Ba nhân vật như ba khoảnh khắc nối nhau.", None),
   ("Chỉ là phối màu", "Với bạn, đó là cách phối màu cho đẹp.", None),
 ], fb="Màu sắc thay đổi trong một nhóm nhân vật có thể kể một quá trình.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử phóng to miệng thiếu nữ đang ngoái lại: có những bông hoa tuôn ra. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Cô đang biến thành hoa", "Như hoa mọc ra từ chính cô, cô đang thay đổi.", None),
   ("Mỗi lời cô nói là hoa", "Một hình ảnh thơ: lời nói nở thành hoa.", None),
   ("Rất lạ", "Một chi tiết kỳ lạ mà nhiều người không để ý ngay.", None),
 ], fb="Hoa tuôn ra từ miệng là một trong những chi tiết bí ẩn nhất của bức tranh.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về hoa trong miệng", "C3")),
 "Q2C.3_B": Q("Ngay cạnh thiếu nữ có hoa trong miệng là cô gái mặc váy hoa. Bạn nghĩ hai người có liên quan gì không?", [
   ("Là cùng một người", "Có thể là một người trước và sau khi thay đổi.", None),
   ("Là hai chị em", "Hai người gần gũi như chị em.", None),
   ("Không liên quan", "Với bạn, mỗi người một vai riêng.", None),
 ], fb="Câu hỏi này cũng là câu hỏi mà các nhà nghiên cứu vẫn bàn luận.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết hai cô gái có phải cùng một người", b("BRANCH_3D"))),
 "Q2C.2_C": Q("Bạn thử nhìn kỹ cô gái váy hoa: váy phủ kín hoa, vòng hoa trên cổ và đầu, tay rải hoa. Cô ấy cho bạn cảm giác gì?", [
   ("Tươi vui", "Cô như đang mang mùa xuân tới khắp nơi.", None),
   ("Tự tin", "Bước đi vững vàng, nhìn thẳng ra phía trước.", None),
   ("Hào phóng", "Rải hoa như rải niềm vui cho mọi người.", None),
 ], fb="Cô gái váy hoa là hiện thân của mùa xuân đang nở rộ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Cô gái váy hoa đang mỉm cười, điều khá hiếm trong tranh thời ấy. Bạn thấy nụ cười ấy thế nào?", [
   ("Rất tự nhiên", "Một nụ cười làm cô gần gũi như người thật.", None),
   ("Hơi bí ẩn", "Một nụ cười nhẹ, như biết một điều gì đó.", None),
   ("Mình chưa để ý cô cười", "Thử phóng to gương mặt cô nhé.", None),
 ], fb="Một nụ cười trong tranh xưa luôn là điều đáng để ý.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn chàng trai ở ngoài cùng bên trái nhé. Điều gì ở chàng thu hút bạn đầu tiên?", [
   ("Cánh tay giơ cao", "Chàng giơ một cây gậy lên phía trên tán cây.", q("Q2D.2_A")),
   ("Không nhìn ai trong vườn", "Chàng quay mặt đi, không nhìn ai trong khu vườn.", q("Q2D.2_B")),
   ("Thanh kiếm bên hông", "Một thanh kiếm đeo bên hông, như một người lính.", q("Q2D.2_C")),
   ("Áo đỏ nổi bật", "Tấm áo đỏ cân với áo đỏ của người phụ nữ ở giữa.", q("Q2D.2_B")),
 ], fb="Chàng trai bên trái là người khép lại khu vườn."),
 "Q2D.2_A": Q("Bạn thử nhìn kỹ phía trên cây gậy chàng giơ lên: có vài đám mây xám mờ. Bạn nghĩ chàng đang làm gì?", [
   ("Xua mây đi", "Như đang gạt những đám mây ra khỏi khu vườn.", None),
   ("Hái quả", "Có thể chàng đang với lấy một quả cam trên cây.", None),
   ("Chỉ lên trời", "Như đang chỉ cho ai đó thấy điều gì phía trên.", None),
   ("Mình không thấy mây", "Những đám mây rất mờ, thử phóng to phía trên cây gậy nhé.", None),
 ], fb="Cử chỉ của chàng trai là một trong những bí ẩn nhỏ của bức tranh.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi chàng trai đang làm gì", "C7")),
 "Q2D.3_A": Q("Nếu chàng đang xua đi những đám mây cuối cùng, bạn nghĩ điều đó có ý nghĩa gì với khu vườn?", [
   ("Mùa xuân sắp thành mùa hè", "Mây cuối cùng tan đi, những ngày nắng tới.", None),
   ("Giữ cho khu vườn trong sáng", "Chàng như người bảo vệ khu vườn khỏi u ám.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Một cử chỉ nhỏ ở rìa tranh có thể khép lại cả câu chuyện.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Chàng trai quay lưng lại mọi người, mắt nhìn lên. Bạn thấy chàng có thuộc về khu vườn này không?", [
   ("Có, chàng là người canh giữ", "Quay ra ngoài như một người canh cổng.", None),
   ("Không hẳn, chàng như sắp rời đi", "Quay lưng như người chuẩn bị bước ra.", None),
   ("Chàng ở thế giới riêng", "Không để ý ai, chỉ chú tâm vào việc của mình.", None),
 ], fb="Một nhân vật quay lưng luôn gợi những câu hỏi về vị trí của họ.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ở đầu bên phải là cơn gió bay vào, ở đầu bên trái là chàng trai quay ra. Bạn thấy hai đầu tranh nói với nhau điều gì?", [
   ("Mở đầu và kết thúc", "Một người mở ra, một người khép lại khu vườn.", None),
   ("Đến và đi", "Có người bước vào, có người bước ra.", None),
   ("Mình chưa thấy liên hệ", "Thử nhìn hai đầu tranh cùng lúc nhé.", None),
 ], fb="Hai đầu của một bức tranh thường nói với nhau theo cách thầm lặng.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Chàng trai đeo kiếm, đội mũ, mặc áo đỏ như một chiến binh. Trong một khu vườn yên bình, điều đó gợi gì?", [
   ("Chàng bảo vệ khu vườn", "Một người lính canh giữ sự bình yên.", None),
   ("Một sự đối lập", "Vũ khí giữa hoa lá, một sự tương phản thú vị.", None),
   ("Chỉ là trang phục đẹp", "Với bạn, đó chỉ là trang phục sang trọng.", None),
 ], fb="Đồ vật nhân vật mang theo luôn là lời giới thiệu về vai trò của họ.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao chàng trai đeo kiếm", "C7")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách các nhân vật được sắp xếp nhé. Bạn thấy họ đứng thế nào?", [
   ("Thành một hàng ngang", "Họ đứng gần như cùng một đường ngang phía trước.", None),
   ("Như một dải băng", "Như những hình trên một tấm thảm hoặc dải trang trí.", None),
   ("Có nhóm, có người đứng riêng", "Ba nhóm và hai người đứng lẻ, xen kẽ nhau.", None),
   ("Lộn xộn", "Thoạt nhìn có vẻ không theo trật tự nào.", None),
 ], fb="Cách xếp nhân vật thành hàng làm bức tranh giống một tấm thảm treo tường.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục, giống tấm thảm", "C9")),
 "Q2E.2": Q("Bạn thử nhìn xuống thảm cỏ: những bông hoa nhỏ phủ kín mặt đất. Bạn thấy chúng được vẽ thế nào?", [
   ("Rất nhiều và tỉ mỉ", "Hàng trăm bông hoa nhỏ, mỗi bông một kiểu.", None),
   ("Như hoa văn trên thảm", "Hoa trải đều như họa tiết thêu.", None),
   ("Có những bông mình nhận ra", "Bạn tinh mắt đấy: nhiều loài hoa được vẽ đủ rõ để gọi tên.", None),
 ], fb="Thảm hoa là một kho tàng thực vật được vẽ rất công phu.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi có bao nhiêu loài hoa", "C8")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Áo trắng của ba thiếu nữ", "Lớp vải trắng là mảng sáng nhất bên trái.", q("Q2E.3_A")),
   ("Váy hoa", "Chiếc váy sáng với hoa nhiều màu bên phải.", q("Q2E.3_A")),
   ("Vòm sáng sau người ở giữa", "Khoảng trời sáng sau lưng người phụ nữ áo đỏ.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn tán cây nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Những tấm áo sáng nổi trên nền cây tối. Bạn thấy sự tương phản ấy làm gì cho các nhân vật?", [
   ("Làm họ nổi bật như ánh đèn sân khấu", "Như các diễn viên dưới ánh đèn trước phông màn tối.", None),
   ("Làm họ như phát sáng", "Như những ngọn đèn nhỏ giữa khu vườn.", None),
   ("Làm bức tranh có chiều sâu", "Tối phía sau, sáng phía trước tạo cảm giác không gian.", None),
 ], fb="Tương phản sáng tối là cách tách nhân vật khỏi nền.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Sau lưng người phụ nữ ở giữa, những thân cây tách ra để lộ một khoảng sáng. Bạn thấy nó có tác dụng gì?", [
   ("Như hào quang", "Khoảng sáng như một vầng sáng sau đầu bà.", None),
   ("Như trung tâm của khu vườn", "Mắt người xem được kéo về giữa.", None),
   ("Như một lối mở", "Như có một lối đi sâu vào khu vườn.", None),
 ], fb="Một khoảng sáng nhỏ có thể trở thành trung tâm của cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn kỹ tán cây phía trên: lá sẫm màu và những quả tròn màu vàng cam. Bạn thấy khu vườn này là vườn gì?", [
   ("Vườn cam", "Những quả vàng cam tròn rất giống cam.", None),
   ("Một khu rừng thần thoại", "Một khu vườn không giống ở đâu ngoài đời.", None),
   ("Mình không nhìn rõ quả", "Thử phóng to phần tán cây phía trên nhé.", None),
 ], fb="Loại cây trong vườn có thể là một manh mối về người đặt vẽ.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về cây cam", "C8")),
 "Q2E.4": Q("Hoa không nhỏ dần ở phía xa, các nhân vật như đứng trên một mặt phẳng nghiêng. Bạn thấy khu vườn trông thật hay như một tấm thảm?", [
   ("Như tấm thảm", "Mọi thứ trải phẳng như hoa văn thêu trên vải.", None),
   ("Như thật", "Với bạn, khu vườn vẫn có chiều sâu thật.", None),
   ("Ở giữa thật và mơ", "Một khu vườn vừa có không gian, vừa như được trang trí.", None),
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
   ("Vui tươi", "Hoa nở, múa hát, rải hoa: một không khí vui tươi.", q("Q3A.2_A")),
   ("Mơ màng", "Mọi thứ như lơ lửng giữa thật và mộng.", q("Q3A.2_B")),
   ("Dịu dàng", "Những cử chỉ nhẹ nhàng, những gương mặt hiền.", q("Q3A.2_C")),
   ("Có chút căng thẳng", "Cảnh đuổi bắt bên phải và mũi tên đang nhắm.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Mỗi nhóm một cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Niềm vui hiện rõ nhất ở ai, theo bạn?", [
   ("Cô gái váy hoa", "Nụ cười và cử chỉ rải hoa của cô tràn đầy niềm vui.", None),
   ("Ba thiếu nữ múa", "Điệu múa là biểu hiện tự nhiên của niềm vui.", None),
   ("Cả khu vườn", "Hoa lá cây cỏ cũng như đang vui.", None),
 ], fb="Niềm vui trong tranh có thể nằm ở nhân vật hay ở cả thiên nhiên.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự mơ màng đến từ đâu, theo bạn?", [
   ("Nhân vật như không có trọng lượng", "Họ như lướt đi, không chạm đất.", None),
   ("Khu vườn không giống thật", "Hoa trải phẳng, cây tối như phông nền.", None),
   ("Không có câu chuyện rõ ràng", "Không biết họ đang làm gì cùng nhau.", None),
 ], fb="Sự mơ màng là một trong những nét quyến rũ nhất của bức tranh.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác mơ màng rõ hơn. Đó là chi tiết nào?", [
   ("Đôi chân lướt trên cỏ", "Những bàn chân như không chạm đất.", q("Q3A.4")),
   ("Lớp vải mỏng như sương", "Vải trong suốt như làn sương.", q("Q3A.4")),
   ("Khu vườn tối không có chân trời", "Khu vườn khép kín như ở một thế giới khác, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự dịu dàng hiện rõ nhất ở đâu?", [
   ("Ở người phụ nữ áo đỏ", "Đầu nghiêng và bàn tay giơ nhẹ.", None),
   ("Ở những bàn tay nắm nhau", "Những ngón tay đan vào nhau mềm mại.", None),
   ("Ở những gương mặt", "Những gương mặt hiền hòa, không ai giận dữ.", None),
 ], fb="Sự dịu dàng làm khu vườn trở thành một nơi an toàn.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự căng thẳng nhỏ trong một khu vườn yên bình làm bạn cảm thấy thế nào?", [
   ("Làm bức tranh thú vị hơn", "Một chút kịch tính giữa sự êm đềm.", None),
   ("Hơi khó chịu", "Cảnh đuổi bắt không hợp với không khí chung.", None),
   ("Như một lời nhắc", "Mùa xuân cũng có lúc đến từ những biến động.", None),
 ], fb="Một chút căng thẳng có thể làm sự bình yên xung quanh rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ phải sang trái, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ căng thẳng đến vui tươi đến yên bình", "Một hành trình cảm xúc dọc khu vườn.", None),
   ("Từ động sang tĩnh rồi lại động", "Nhịp điệu lên xuống như một bản nhạc.", None),
   ("Mình chưa thấy quy luật", "Thử đi chậm từ phải sang trái một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo chiều ngang là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người phụ nữ áo đỏ", "Mình cùng quay lại người phụ nữ ở giữa nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Những ánh mắt nhìn ra", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Dòng chảy của mùa xuân", "Mình cùng đọc tranh từ phải sang trái nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một mùa. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Cả một mùa xuân", "Từ cơn gió đầu mùa tới những đám mây cuối cùng.", None),
   ("Một giấc mơ", "Một khu vườn không có ở đâu ngoài đời.", None),
   ("Tình yêu và hôn nhân", "Từ cuộc đuổi bắt tới người phụ nữ đã kết hôn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, chính các học giả cũng chưa đồng ý.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C12")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Không khí mùa xuân đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Một bức tranh không có cốt truyện sẽ được mỗi người đọc một kiểu.", None),
   ("Mỗi người sẽ thích một nhóm khác nhau", "Có người thích điệu múa, có người thích cô gái váy hoa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Trong khu vườn, có người nhìn nhau, có người quay đi, nhưng người phụ nữ áo đỏ và cô gái váy hoa nhìn ra phía bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một vị khách được mời", "Hai ánh mắt như mời mình bước vào khu vườn.", q("Q3B.2_A")),
   ("Một người đứng ngoài nhìn vào", "Như nhìn qua hàng rào vào một khu vườn bí mật.", q("Q3B.2_B")),
   ("Một người bị quan sát", "Như mình mới là người đang được nhìn.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bước vào khu vườn, bạn sẽ đến gần ai đầu tiên?", [
   ("Người phụ nữ áo đỏ", "Người chủ khu vườn, người đã nhìn và chào mình.", None),
   ("Ba thiếu nữ múa", "Có lẽ bạn muốn được nắm tay cùng múa.", None),
   ("Cô gái váy hoa", "Cô đang rải hoa, có lẽ sẽ rải cả cho bạn.", None),
 ], fb="Chọn người mình muốn đến gần cũng là chọn cảm xúc mình tìm kiếm.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng ngoài nhìn vào, bạn thấy khu vườn ấy gần hay xa thế giới của mình?", [
   ("Rất xa, như thần thoại", "Một thế giới không thuộc về đời thường.", None),
   ("Gần, vì cảm xúc quen thuộc", "Niềm vui mùa xuân thì ai cũng từng có.", None),
   ("Vừa gần vừa xa", "Gần về cảm xúc, xa về thế giới.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cảm giác bị quan sát bởi người trong tranh dễ chịu hay khó chịu với bạn?", [
   ("Dễ chịu", "Như được chào đón và để ý tới.", None),
   ("Hơi lạ", "Thường mình nhìn tranh, giờ tranh nhìn mình.", None),
   ("Khó chịu", "Như bị đánh giá khi bước vào một nơi lạ.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người phụ nữ áo đỏ có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Chào mừng tới khu vườn", "Một lời chào hợp với bàn tay giơ lên.", None),
   ("Hãy nhìn chậm lại", "Một lời nhắc rằng khu vườn có nhiều điều để thấy.", None),
   ("Mình không đoán được", "Một gương mặt dịu dàng như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng mọi nhân vật trong khu vườn đều quay ra nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự sống động", "Những tương tác giữa các nhân vật mới làm khu vườn sống.", None),
   ("Như một bức ảnh tập thể", "Mọi người tạo dáng nhìn ra, không còn là khoảnh khắc tự nhiên.", None),
   ("Đáng sợ hơn", "Chín ánh mắt cùng nhìn sẽ là một cảm giác rất lạ.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nếu đọc bức tranh từ phải sang trái: gió bay vào, hoa nở, người ở giữa chào đón, điệu múa, rồi chàng trai xua mây. Bạn thấy đó là câu chuyện gì?", [
   ("Một mùa xuân đang trôi qua", "Từ đầu xuân lạnh tới cuối xuân sắp sang hè.", q("Q3C.2_A")),
   ("Một câu chuyện tình yêu", "Từ cuộc đuổi bắt tới mũi tên tình yêu.", q("Q3C.2_B")),
   ("Một nghi lễ", "Như các bước trong một lễ hội mừng xuân.", q("Q3C.2_C")),
 ], fb="Đọc tranh theo một hướng có thể biến một khung cảnh tĩnh thành một câu chuyện.",
    **trig("Người dùng hỏi về thứ tự đọc tranh", "C2")),
 "Q3C.2_A": Q("Nhớ lại một mùa xuân đáng nhớ của bạn, cảm giác ấy có giống khu vườn trong tranh không?", [
   ("Có, rất giống", "Cảm giác cây cối đâm chồi, lòng người nhẹ nhõm.", None),
   ("Có, nhưng không mơ màng như vậy", "Mùa xuân ngoài đời thường thực tế hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu đây là câu chuyện tình yêu, bạn nghĩ nó kết thúc thế nào ở đầu bên trái?", [
   ("Hạnh phúc", "Khu vườn yên bình cho thấy một kết thúc êm đẹp.", None),
   ("Chưa kết thúc", "Chàng trai quay lưng, câu chuyện còn bỏ ngỏ.", None),
   ("Mình không đoán được", "Một bức tranh không có cốt truyện thì kết thúc cũng mở.", None),
 ], fb="Đặt kết thúc cho một câu chuyện không có lời là cách mình viết tiếp bức tranh.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu đây là một nghi lễ mừng xuân, bạn nghĩ ai là người chủ trì?", [
   ("Người phụ nữ áo đỏ", "Bà đứng ở giữa, như người dẫn dắt nghi lễ.", None),
   ("Cô gái váy hoa", "Cô mang hoa tới cho mọi người.", None),
   ("Không ai cả", "Mỗi người tự góp một phần vào lễ hội.", None),
 ], fb="Đọc tranh như một nghi lễ giúp thấy vai trò của từng nhân vật.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về trang phục như lễ hội", "C10")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với câu chuyện ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một dòng chảy. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Khi các nhân vật nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sống động hơn", "Một khu vườn tĩnh giờ đã có thời gian trôi.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại nhóm bên phải", "Mình cùng quay lại cơn gió và cô gái váy hoa nhé.", b("BRANCH_2C")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh không có cốt truyện chung lại là một trong những bức được tranh luận nhiều nhất. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Không có đáp án nên ai cũng có thể góp một cách hiểu.", S4),
   ("Hơi khó chịu", "Muốn biết chắc mà không thể biết là cảm giác rất thật.", S4),
   ("Mình thích cảm nhận hơn giải thích", "Với bạn, cái đẹp đã đủ.", S4),
 ], fb="Có những bức tranh sống lâu chính nhờ những câu hỏi chưa có lời đáp."),
 "Q3D.2_B": Q("Biết thứ tự các nhân vật từ phải sang trái, bạn có muốn nhìn lại câu chuyện biến đổi ở bên phải không?", [
   ("Có", "Mình cùng quay lại cơn gió và cô gái váy hoa nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Biết tên gọi giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Một nữ thần tình yêu mặc áo kín như phụ nữ đã kết hôn. Bạn thấy điều đó có bất ngờ không?", [
   ("Có, mình tưởng bà sẽ khác", "Nữ thần tình yêu thường được vẽ rất khác, như trong 'Sự ra đời của thần Vệ Nữ'.", S4),
   ("Không, rất hợp với khu vườn", "Một nữ thần chủ trì hôn nhân hợp với không khí trang nghiêm.", S4),
   ("Mình muốn nhìn lại bà", "Mình cùng quay lại người phụ nữ áo đỏ nhé.", b("BRANCH_2A")),
 ], fb="Cùng một nhân vật có thể mang những vai rất khác trong những bức tranh khác."),
 "Q3D.2_D": Q("Ba thiếu nữ có thể là Khoái lạc, Trinh khiết và Vẻ đẹp, và chàng trai là thần của tháng Năm. Bạn thấy những tên gọi ấy có hợp với những gì bạn thấy không?", [
   ("Rất hợp", "Những tên gọi làm rõ thêm điều mắt đã thấy.", S4),
   ("Chưa chắc", "Những tên gọi ấy vẫn còn bị tranh cãi.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Tên gọi là một cách đọc, không phải cách duy nhất."),
 "Q3D.2_E": Q("Khoảng năm trăm loài cây được nhận ra trong tranh. Bạn thấy điều đó nói gì về họa sĩ?", [
   ("Rất tỉ mỉ", "Một sự quan sát thiên nhiên đáng kinh ngạc.", None),
   ("Yêu thiên nhiên", "Chỉ người yêu cây cỏ mới vẽ kỹ như vậy.", None),
   ("Muốn khoe tài", "Một khu vườn như vậy cũng là màn trình diễn kỹ năng.", None),
 ], fb="Sự tỉ mỉ trong chi tiết nhỏ thường cho thấy tình yêu của người vẽ.", d=S4),
 "Q3D.2_F": Q("Trang phục giống đồ hóa trang lễ hội của Florence thời ấy. Bạn có muốn nhìn lại các bộ trang phục không?", [
   ("Có", "Mình cùng quay lại ba thiếu nữ múa nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Trang phục là cầu nối giữa thần thoại và đời sống thật của người thời ấy."),
 "Q3D.2_G": Q("Bức tranh ở Florence, cạnh 'Sự ra đời của thần Vệ Nữ'. Bạn có muốn so sánh hai bức tranh không?", [
   ("Có, rất muốn", "Hai bức tranh của cùng một họa sĩ luôn đáng để đặt cạnh nhau.", S4),
   ("Mình muốn tập trung vào bức này", "Nhìn kỹ một bức tranh là cách tốt nhất để hiểu nó.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Đặt hai bức tranh cạnh nhau giúp thấy rõ hơn phong cách của họa sĩ."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại khu vườn qua mắt ai?", [
   ("Qua mắt cơn gió", "Nhìn từ đó, khu vườn là nơi mình vừa thổi sự sống vào.", None),
   ("Qua mắt em bé có cánh", "Nhìn từ đó, mọi người đều là đích ngắm của tình yêu.", None),
   ("Qua mắt chàng trai", "Nhìn từ đó, khu vườn là thứ mình phải bảo vệ.", None),
   ("Qua mắt một bông hoa", "Nhìn từ đó, mọi người đều là những vị khách đi ngang qua.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn khu vườn qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một khu vườn khác.", None),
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
  "Người phụ nữ áo đỏ là người chủ khu vườn, và bạn đã dừng lại đúng chỗ ấy.",
  "Điệu múa của ba thiếu nữ là hình ảnh nổi tiếng nhất, bạn đã nhìn nó thật chậm.",
  "Cơn gió và cô gái váy hoa giấu câu chuyện biến đổi, bạn có con mắt tinh tường.",
  "Chàng trai quay lưng ở rìa tranh là người nhiều người lướt qua.",
  "Bạn nhớ cách khu vườn được dựng lên, như cách nhìn của người họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
