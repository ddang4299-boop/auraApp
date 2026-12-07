"""Kịch bản Socratic: Bàn thờ Mérode (Truyền tin) (Robert Campin và xưởng vẽ).
Chạy: python content/paintings/merode-altarpiece/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Mérode Altarpiece"
M = "The Metropolitan Museum of Art: Annunciation Triptych (Merode Altarpiece), 56.70a–c"
BRIEF = {
 "title_vi": "Bàn thờ Mérode (Truyền tin)", "artist_vi": "Robert Campin", "painting_type": "figure",
 "figure_terms": "Đức Mẹ đọc sách, chiếc bàn với hoa huệ và cây nến, Thánh Giuse làm mộc, hai người đặt vẽ quỳ ngoài cửa",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đức Mẹ đọc sách", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "đọc sách", "áo đỏ", "tóc xõa", "ngồi dưới sàn", "thiên thần"]},
  {"id": "BRANCH_2B", "title": "Bàn tròn: hoa huệ và cây nến", "short": "Chiếc bàn",
   "keywords": ["hoa huệ", "cây nến", "bình gốm", "khói", "chiếc bàn", "cuộn giấy"]},
  {"id": "BRANCH_2C", "title": "Thánh Giuse làm mộc", "short": "Thánh Giuse",
   "keywords": ["thánh giuse", "thợ mộc", "bẫy chuột", "đồ nghề", "râu trắng", "khăn xanh"]},
  {"id": "BRANCH_2D", "title": "Hai người đặt vẽ", "short": "Người đặt vẽ",
   "keywords": ["người đặt vẽ", "hai vợ chồng", "khu vườn", "cánh cửa", "quỳ", "chuỗi hạt"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự tĩnh lặng, khiêm nhường và chờ đợi trong một căn phòng đời thường"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng cùng chỗ hai người đặt vẽ, nhìn qua cánh cửa hé"},
                 "BRANCH_3C": {"title": "Thiêng liêng giữa đời thường", "focus": "điều thiêng liêng ẩn trong những đồ vật hằng ngày"}},
 "facts": [
  {"code": "C1", "topic": "Bàn thờ: ai vẽ, khi nào, ở đâu", "source": W + "; " + M,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "campin", "cloisters", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bàn thờ ở đâu, lớn cỡ nào",
   "content": "Bàn thờ không có chữ ký, không ghi năm. Bảo tàng Metropolitan ghi là của xưởng vẽ Robert Campin (khoảng 1375–1444, làm việc ở Tournai), khoảng năm 1427–1432. Tranh sơn dầu trên gỗ sồi: tấm giữa 64,1 × 63,2 cm, mỗi cánh 64,5 × 27,3 cm; khi mở ra cả bộ rộng 117,8 cm. Kích thước nhỏ cho thấy nó được làm để cầu nguyện riêng trong nhà. Nay bàn thờ ở The Met Cloisters, New York, mã số 56.70a–c."},
  {"code": "C2", "topic": "Nhiều bàn tay, nhiều lần vẽ", "source": W + "; " + M, "certainty": "contested",
   "keywords": ["nhiều bàn tay", "bản ở brussels", "vẽ thêm", "master of flémalle", "rogier van der weyden", "campbell"],
   "trigger_condition": "Hỏi ai thực sự vẽ, vì sao có nhiều ý kiến",
   "content": "Kiểm tra gỗ cho thấy tấm giữa làm bằng gỗ khác và sớm hơn hai cánh; cách gắn bản lề cũng cho thấy ban đầu tấm giữa không định làm bàn thờ ba tấm. Có thể tấm giữa chép lại một bố cục của Campin; một bản khác ở Brussels, sớm hơn nhưng hư hại, có thể là bản gốc. Người vợ và người đàn ông râu ở cánh trái được vẽ đè lên phong cảnh; bầu trời ngoài cửa sổ tấm giữa vốn là nền vàng, vẽ lại về sau. Có thời người ta cho là của Rogier van der Weyden; nhà nghiên cứu Lorne Campbell còn nghi cả việc gắn bàn thờ với Campin."},
  {"code": "C3", "topic": "Truyền tin trong một phòng ăn", "source": W,
   "keywords": ["truyền tin", "căn phòng", "áo đỏ", "ngồi dưới sàn", "khiêm nhường", "chưa hay biết"],
   "trigger_condition": "Hỏi cảnh này là gì, vì sao Đức Mẹ ngồi dưới sàn",
   "content": "Đây là một trong những cảnh Truyền tin sớm nhất đặt trong một ngôi nhà đương thời ở phương Bắc, có lẽ là một phòng ăn. Tranh vẽ khoảnh khắc ngay trước lời báo tin: Đức Mẹ chưa biết thiên thần Gabriel đã tới. Bà mặc áo đỏ chứ không phải màu xanh quen thuộc, tóc xõa, ngồi bệt dưới sàn để tỏ lòng khiêm nhường, mải đọc một cuốn sách kinh. Hình Đức Mẹ đọc sách trong khung cảnh quen thuộc này được nhiều người học theo, nổi tiếng nhất là bức 'Mađalêna đọc sách' của Rogier van der Weyden."},
  {"code": "C4", "topic": "Chúa Thánh Thần không có hình chim bồ câu", "source": W,
   "keywords": ["chúa thánh thần", "chim bồ câu", "hài nhi", "tia sáng", "nến tắt", "làn gió"],
   "trigger_condition": "Hỏi Chúa Thánh Thần ở đâu, Hài Nhi trên cửa sổ là gì",
   "content": "Khác với hầu hết tranh Truyền tin thời Trung cổ, ở đây không thấy chim bồ câu của Chúa Thánh Thần. Thay vào đó là tia sáng xiên qua ô cửa sổ tròn bên trái, mang theo một Hài Nhi tí hon vác thập giá bay về phía Đức Mẹ, nhìn thẳng vào bà: dấu hiệu bà thụ thai bởi Thiên Chúa. Cây nến trên bàn vừa tắt, khói còn cuộn, bấc còn đỏ; một số tác giả cuối thời Trung cổ viết rằng Chúa Thánh Thần hiện xuống 'như một làn gió'."},
  {"code": "C5", "topic": "Hoa huệ, khăn trắng và cuốn sách", "source": W,
   "keywords": ["hoa huệ", "khăn trắng", "bình gốm", "de campyn", "cuốn sách", "cuộn giấy"],
   "trigger_condition": "Hỏi hoa huệ, cây nến, đồ vật trên bàn có ý nghĩa gì",
   "content": "Cành huệ trắng trong bình gốm kiểu Tuscany tượng trưng cho sự trinh khiết của Đức Mẹ, cũng như chiếc khăn trắng treo trên tường. Trên bình có những chữ bí ẩn kiểu Latinh và Do Thái; vài nhà nghiên cứu đọc ra 'De Campyn' và cho là chữ ký của họa sĩ. Cuốn sách mở đặt trên túi nhung xanh có trang giấy sờn, như đã được đọc nhiều; cuộn giấy và cuốn sách trước mặt Đức Mẹ có thể gợi Cựu Ước và Tân Ước."},
  {"code": "C6", "topic": "Hai người đặt vẽ ngoài cánh cửa", "source": W,
   "keywords": ["người đặt vẽ", "engelbrecht", "mechelen", "cánh cửa hé", "huy hiệu", "khu vườn"],
   "trigger_condition": "Hỏi hai người quỳ bên trái là ai",
   "content": "Hai vợ chồng người đặt vẽ quỳ trong khu vườn, nhìn qua cánh cửa hé vào phòng Đức Mẹ; lạ thay, ở tấm giữa không thấy cánh cửa nào. Họ là thị dân từ Mechelen, nhận ra được nhờ huy hiệu trên ô kính màu ở tấm giữa. Người đặt vẽ có thể là Peter Engelbrecht, thương nhân gốc Cologne, cùng vợ là Margarete Scrynmaker. 'Engelbrecht' tiếng Đức nghĩa là 'thiên thần mang tới', còn 'Scrynmaker' nghĩa là 'thợ đóng tủ', có lẽ vì thế Thánh Giuse thợ mộc được vẽ ở cánh phải."},
  {"code": "C7", "topic": "Chiếc bẫy chuột của Thánh Giuse", "source": W,
   "keywords": ["bẫy chuột", "augustinô", "ma quỷ", "mồi nhử", "meyer schapiro", "thập giá"],
   "trigger_condition": "Hỏi vì sao Thánh Giuse làm bẫy chuột",
   "content": "Thánh Giuse, thợ mộc, ngồi làm việc giữa đồ nghề; trên bàn thợ có một chiếc bẫy chuột. Thánh Augustinô từng ba lần dùng hình ảnh này: 'Thập giá của Chúa là bẫy chuột của ma quỷ; mồi nhử bắt được nó là cái chết của Chúa.' Nhà sử học Meyer Schapiro là người mở đầu việc nghiên cứu ý nghĩa chiếc bẫy chuột. Việc Thánh Giuse ở cùng nhà với Đức Mẹ cũng lạ, vì hai người chỉ thành hôn sau lời Truyền tin."},
  {"code": "C8", "topic": "Bẫy chuột hay vật khác?", "source": W, "certainty": "contested",
   "keywords": ["cái bào", "zupnick", "bẫy thử", "scandalum", "russell", "ba cây thập giá"],
   "trigger_condition": "Hỏi Thánh Giuse đang làm gì, đồ nghề có ý nghĩa gì",
   "content": "Năm 1966, Irving Zupnick cho rằng vật ấy không phải bẫy chuột mà là một cái bào. Để chứng minh ngược lại, John Jacob ở Walker Art Gallery, Liverpool, cho làm một bản sao chiếc bẫy và bắt được một con chuột thật trong phòng tranh. Nhà nghiên cứu Russell lại cho rằng tấm gỗ Thánh Giuse đang khoan là một khối gỗ có gai, dụng cụ hành hình đeo ở thắt lưng người bị phạt. Ông cũng thấy đồ nghề trên bàn được xếp như ba cây thập giá của Chúa và hai người trộm."},
  {"code": "C9", "topic": "Đồ vật nào cũng có nghĩa?", "source": W, "certainty": "contested",
   "keywords": ["biểu tượng ẩn", "panofsky", "mười sáu cạnh", "phó tế", "tượng sư tử", "chậu rửa"],
   "trigger_condition": "Hỏi các đồ vật trong phòng có ý nghĩa gì",
   "content": "Erwin Panofsky mở rộng việc đọc biểu tượng ra gần như mọi món đồ trong phòng, có khi bị cho là quá đà. Chiếc bàn mười sáu cạnh có thể gợi mười sáu ngôn sứ, và được xem như một bàn thờ; thiên thần Gabriel mặc lễ phục của một phó tế. Tượng sư tử nhỏ trên băng ghế có thể gợi ngai vua Salomon, 'tòa Đấng Khôn ngoan'. Chậu rửa và khăn ở góc phòng, lạ trong một ngôi nhà, có thể gợi chỗ linh mục rửa tay trong Thánh lễ."},
  {"code": "C10", "topic": "Một cột mốc giữa hai thời", "source": W,
   "keywords": ["cột mốc", "sơn dầu", "phối cảnh dốc", "tiểu họa", "liège", "hai thời"],
   "trigger_condition": "Hỏi vì sao bàn thờ quan trọng, phong cách thế nào",
   "content": "Bàn thờ được gọi là 'cột mốc giữa hai thời': nó vừa tóm lại truyền thống Trung cổ vừa đặt nền cho hội họa hiện đại. Tranh gần như hoàn toàn bằng sơn dầu, mở ra nhiều cách dùng chất liệu này về sau. Phối cảnh rất dốc, như người xem nhìn từ trên cao; chiếc bàn nghiêng khó hiểu, Đức Mẹ và thiên thần như không đặt chân vững. Độ tỉ mỉ gần với tranh minh họa sách. Phố ngoài cửa sổ Thánh Giuse có lẽ là tưởng tượng, với tháp của hai nhà thờ ở Liège."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Chúa Thánh Thần ở đâu trong tranh?",
                     "Vì sao Thánh Giuse làm bẫy chuột?", "Hai người quỳ bên trái là ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ ba tấm tranh một lượt: bên trái hai người quỳ ngoài cửa, ở giữa Đức Mẹ đọc sách bên thiên thần, bên phải Thánh Giuse làm mộc. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Yên tĩnh", "Bạn thấy sự yên tĩnh.", q("Q1.1_A")),
   ("Ấm cúng", "Bạn thấy sự ấm cúng.", q("Q1.1_B")),
   ("Thiêng liêng", "Bạn thấy sự thiêng liêng.", q("Q1.1_C")),
   ("Hơi lạ", "Bạn thấy có điều gì hơi lạ.", q("Q1.1_D")),
   ("Tò mò", "Bạn tò mò về những đồ vật.", q("Q1.1_E")),
   ("Thân quen", "Bạn thấy như một ngôi nhà bình thường.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự yên tĩnh ấy rõ nhất ở đâu, theo bạn?", [
   ("Đức Mẹ mải đọc", "Bạn thấy nó ở Đức Mẹ đang mải đọc.", b("BRANCH_2A")),
   ("Cây nến tắt", "Bạn thấy nó ở cây nến vừa tắt.", b("BRANCH_2B")),
   ("Căn phòng sáng dịu", "Bạn thấy nó ở cả căn phòng sáng dịu.", b("BRANCH_2E"), CL),
   ("Hai người cầu nguyện", "Bạn thấy nó ở hai người đang cầu nguyện bên trái.", b("BRANCH_2D")),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự ấm cúng ấy đến từ đâu, theo bạn?", [
   ("Xưởng mộc", "Bạn thấy nó từ xưởng mộc của Thánh Giuse.", b("BRANCH_2C")),
   ("Hoa huệ", "Bạn thấy nó từ bình hoa huệ trên bàn.", b("BRANCH_2B")),
   ("Đồ đạc trong phòng", "Bạn thấy nó từ đồ đạc trong phòng.", b("BRANCH_2E"), CL),
   ("Áo đỏ", "Bạn thấy nó từ tấm áo đỏ của Đức Mẹ.", b("BRANCH_2A")),
 ], fb="Mình cùng bước vào căn nhà ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự thiêng liêng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Thiên thần", "Bạn thấy nó ở thiên thần áo trắng.", b("BRANCH_2A")),
   ("Tia sáng qua cửa sổ", "Bạn thấy nó ở tia sáng qua ô cửa sổ tròn.", b("BRANCH_2E"), CL),
   ("Người quỳ", "Bạn thấy nó ở những người đang quỳ.", b("BRANCH_2D")),
   ("Khói nến", "Bạn thấy nó ở làn khói nến.", b("BRANCH_2B")),
 ], fb="Điều thiêng liêng ở đây nằm giữa những đồ vật rất đời thường.", condition="Q1 == C"),
 "Q1.1_D": Q("Điều hơi lạ ấy nằm ở đâu, theo bạn?", [
   ("Chiếc bàn nghiêng", "Bạn thấy chiếc bàn như nghiêng đổ.", b("BRANCH_2E"), CL),
   ("Đức Mẹ chưa hay biết", "Bạn thấy lạ vì Đức Mẹ như chưa hay biết gì.", b("BRANCH_2A")),
   ("Bẫy chuột", "Bạn thấy lạ khi có một chiếc bẫy chuột.", b("BRANCH_2C")),
   ("Cửa hé", "Bạn thấy lạ ở cánh cửa hé bên trái.", b("BRANCH_2D")),
 ], fb="Những điều lạ thường là lối vào hay nhất của một bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Bạn tò mò về đồ vật nào trước?", [
   ("Bình hoa", "Bạn tò mò về bình hoa trên bàn.", b("BRANCH_2B")),
   ("Đồ nghề", "Bạn tò mò về đồ nghề trên bàn thợ.", b("BRANCH_2C")),
   ("Chậu rửa và khăn", "Bạn tò mò về chậu rửa và khăn trên tường.", b("BRANCH_2E"), CL),
   ("Sách bọc vải", "Bạn tò mò về cuốn sách Đức Mẹ cầm.", b("BRANCH_2A")),
 ], fb="Mỗi đồ vật ở đây đều có thể mang một ý nghĩa.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác thân quen ấy đến từ đâu, theo bạn?", [
   ("Một người thợ", "Bạn thấy một người thợ đang làm việc.", b("BRANCH_2C")),
   ("Người đọc sách", "Bạn thấy một người đang đọc sách ở nhà.", b("BRANCH_2A")),
   ("Phố ngoài cửa sổ", "Bạn thấy con phố ngoài cửa sổ.", b("BRANCH_2E"), CL),
   ("Khu vườn", "Bạn thấy khu vườn trước cửa.", b("BRANCH_2D")),
 ], fb="Thoạt nhìn đây là một ngôi nhà bình thường; mình cùng xem có gì sâu hơn nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Chiếc bàn", "Bạn chọn chiếc bàn với hoa và nến, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Thánh Giuse", "Bạn chọn Thánh Giuse, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Người đặt vẽ", "Bạn chọn hai người quỳ bên trái, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bàn thờ và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm áo đỏ", "Bạn để ý tấm áo đỏ trải rộng.", q("Q2A.2_A")),
   ("Mái tóc xõa", "Bạn để ý mái tóc xõa.", q("Q2A.2_A")),
   ("Ngồi dưới sàn", "Bạn để ý Đức Mẹ ngồi bệt dưới sàn.", q("Q2A.2_B")),
   ("Thiên thần bên cạnh", "Bạn để ý thiên thần quỳ bên cạnh.", q("Q2A.2_C")),
 ], fb="Đức Mẹ đang mải mê với cuốn sách."),
 "Q2A.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: tóc vàng xoăn xõa xuống vai, mắt cúi nhìn cuốn sách bọc vải trắng trong tay; tấm áo đỏ trải rộng thành những nếp gấp lớn trên sàn; sau lưng là băng ghế gỗ có gối xanh, bên trái là góc bàn với cuốn sách và cây nến. Bạn thấy Đức Mẹ thế nào?", [
   ("Bình thản", "Bạn thấy bình thản.", None),
   ("Mải mê", "Bạn thấy mải mê.", None),
   ("Rất đời thường", "Bạn thấy rất đời thường.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đôi mắt cúi nhé.", None),
 ], fb="Đức Mẹ chưa biết thiên thần đã tới bên mình.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi cảnh này là gì, vì sao Đức Mẹ ngồi dưới sàn", "C3")),
 "Q2A.3_A": Q("Tranh vẽ khoảnh khắc ngay trước lời báo tin: thiên thần đã quỳ đó, mà Đức Mẹ vẫn đọc. Bạn thấy chọn khoảnh khắc ấy tạo cảm giác gì?", [
   ("Hồi hộp", "Bạn thấy hồi hộp, như sắp có điều gì xảy ra.", None),
   ("Bình yên", "Bạn thấy bình yên trước biến cố.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Một giây nữa thôi, Đức Mẹ sẽ ngẩng lên.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu Đức Mẹ ngẩng lên đúng lúc này và nhìn thấy thiên thần, bạn nghĩ câu đầu tiên bà nói là gì?", [
   ("Ngài là ai?", "Bạn nghe bà hỏi ngài là ai.", None),
   ("Tôi đang nghe", "Bạn nghe bà nói tôi đang lắng nghe.", None),
   ("Không nói gì", "Bạn nghĩ bà sẽ im lặng.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Đức Mẹ không ngồi trên ghế mà ngồi bệt dưới sàn, lưng tựa băng ghế. Bạn nghĩ vì sao?", [
   ("Để tỏ lòng khiêm nhường", "Bạn nghĩ đó là sự khiêm nhường.", None),
   ("Vì mải đọc", "Bạn nghĩ vì mải đọc nên ngồi đâu cũng được.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử so với chiếc ghế dài bên cạnh nhé.", None),
 ], fb="Ngồi dưới sàn là dấu hiệu của lòng khiêm nhường.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi vì sao Đức Mẹ ngồi dưới sàn", "C3")),
 "Q2A.3_B": Q("Đức Mẹ mặc áo đỏ, trong khi nhiều tranh khác vẽ bà áo xanh. Bạn thấy màu đỏ ấy làm bà thế nào?", [
   ("Ấm áp", "Bạn thấy bà ấm áp hơn.", None),
   ("Nổi bật", "Bạn thấy bà nổi bật giữa phòng.", None),
   ("Gần gũi", "Bạn thấy bà như một người phụ nữ bình thường.", None),
 ], fb="Màu đỏ ấm của áo Đức Mẹ đối với màu trắng xanh nhạt của thiên thần.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Thiên thần Gabriel áo trắng, cánh nhiều màu, quỳ ngay bên cạnh, tay giơ lên như sắp nói. Bạn thấy thiên thần đang làm gì?", [
   ("Chờ được nhìn thấy", "Bạn thấy thiên thần đang chờ Đức Mẹ ngẩng lên.", None),
   ("Sắp chào", "Bạn thấy thiên thần sắp cất lời chào.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn bàn tay thiên thần nhé.", None),
 ], fb="Thiên thần như đang chờ một khoảnh khắc thích hợp.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Thiên thần đến một căn phòng có chậu rửa, khăn tay, bàn ghế như mọi nhà. Bạn thấy đặt điều thiêng liêng vào nơi đời thường như thế có ý gì?", [
   ("Chúa ở gần", "Bạn thấy điều thiêng liêng ở rất gần người thường.", None),
   ("Dễ hiểu hơn", "Bạn thấy người xem dễ hình dung hơn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử tưởng tượng căn phòng nhà mình nhé.", None),
 ], fb="Căn phòng giống hệt nhà của người đặt vẽ.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn chiếc bàn ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hoa huệ trắng", "Bạn để ý cành huệ trắng.", q("Q2B.2_A")),
   ("Làn khói", "Bạn để ý làn khói mảnh.", q("Q2B.2_A")),
   ("Bình gốm hoa văn", "Bạn để ý chiếc bình gốm có hoa văn.", q("Q2B.2_B")),
   ("Cuộn giấy buông xuống", "Bạn để ý cuộn giấy buông xuống mép bàn.", q("Q2B.2_C")),
 ], fb="Chiếc bàn như một bức tĩnh vật nhỏ."),
 "Q2B.2_A": Q("Mình đã phóng to chiếc bàn rồi đó: trên chiếc bàn gỗ nhiều cạnh là một bình gốm trắng hoa văn xanh cắm cành huệ trắng, một cây nến trên chân đồng vừa tắt, sợi khói mảnh còn bay lên; phía trước là cuốn sách mở đặt trên túi nhung xanh và một cuộn giấy buông xuống mép bàn. Bạn thấy chiếc bàn thế nào?", [
   ("Như thật", "Bạn thấy như thật, sờ được.", None),
   ("Tĩnh lặng", "Bạn thấy tĩnh lặng.", None),
   ("Có gì vừa xảy ra", "Bạn thấy như có điều gì vừa xảy ra.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn sợi khói nhé.", None),
 ], fb="Cây nến vừa tắt, như có một làn gió vừa lướt qua.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi Chúa Thánh Thần ở đâu trong tranh", "C4")),
 "Q2B.3_A": Q("Không có gió từ cửa sổ, vậy mà nến vừa tắt. Bạn đoán điều gì đã làm tắt ngọn nến?", [
   ("Thiên thần bước vào", "Bạn đoán thiên thần bước vào làm nến tắt.", None),
   ("Một điều thiêng liêng", "Bạn đoán một điều thiêng liêng vừa tới.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, nhiều người cũng tự hỏi như bạn.", None),
 ], fb="Có người đọc ngọn nến tắt như dấu hiệu Chúa Thánh Thần hiện xuống.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu ngọn nến vẫn cháy sáng, bạn thấy căn phòng sẽ khác đi thế nào?", [
   ("Bình thường hơn", "Bạn thấy căn phòng bình thường hơn.", None),
   ("Mất đi bí ẩn", "Bạn thấy mất đi điều bí ẩn.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Một chi tiết nhỏ đủ để báo rằng có điều gì vừa đến.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Cành huệ trắng trong bình gốm thường gắn với Đức Mẹ. Bạn đoán màu trắng ấy nói gì về bà?", [
   ("Sự trong sạch", "Bạn đoán là sự trong sạch.", None),
   ("Sự dịu dàng", "Bạn đoán là sự dịu dàng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm thêm một vật trắng khác trong phòng nhé.", None),
 ], fb="Hoa huệ trắng và chiếc khăn trắng trên tường cùng gợi sự trinh khiết.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi hoa huệ, cây nến, đồ vật trên bàn có ý nghĩa gì", "C5")),
 "Q2B.3_B": Q("Trên bình gốm có những chữ lạ; có người đọc ra tên họa sĩ. Bạn thấy giấu tên mình trên một chiếc bình là thế nào?", [
   ("Khiêm tốn", "Bạn thấy họa sĩ khiêm tốn.", None),
   ("Tinh nghịch", "Bạn thấy họa sĩ tinh nghịch.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cách đọc ấy cũng chưa chắc chắn.", None),
 ], fb="Không ai chắc những chữ ấy là chữ ký.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Cuốn sách mở có trang hơi sờn, như được đọc nhiều; cạnh đó là một cuộn giấy. Bạn thấy hai thứ ấy nói gì về chủ nhân?", [
   ("Người hay đọc", "Bạn thấy chủ nhân là người hay đọc.", None),
   ("Người sùng đạo", "Bạn thấy chủ nhân là người sùng đạo.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía trước bình hoa nhé.", None),
 ], fb="Cuốn sách nằm ngay bên Đức Mẹ chứ không cất trên kệ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Có người đọc cuộn giấy và cuốn sách như hai phần Kinh Thánh: Cựu Ước và Tân Ước. Bạn thấy cách đọc ấy thế nào?", [
   ("Hợp lý", "Bạn thấy hợp lý.", None),
   ("Hơi xa", "Bạn thấy hơi xa.", None),
   ("Thú vị", "Bạn thấy thú vị dù chưa chắc.", None),
 ], fb="Nhiều đồ vật trong phòng có thể được đọc như biểu tượng.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi các đồ vật trong phòng có ý nghĩa gì", "C9")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn cánh phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Khăn xanh", "Bạn để ý chiếc khăn quấn đầu màu xanh.", q("Q2C.2_A")),
   ("Chiếc khoan", "Bạn để ý chiếc khoan trong tay.", q("Q2C.2_A")),
   ("Chiếc hộp trên bàn thợ", "Bạn để ý chiếc hộp nhỏ trên bàn thợ.", q("Q2C.2_B")),
   ("Phố ngoài cửa sổ", "Bạn để ý con phố ngoài cửa sổ.", q("Q2C.2_C")),
 ], fb="Thánh Giuse đang chăm chú làm việc."),
 "Q2C.2_A": Q("Mình đã phóng to cánh phải rồi đó: Thánh Giuse râu tóc bạc, khăn xanh, áo nâu đỏ, cúi khoan một tấm gỗ đặt trên ghế; trên bàn thợ là búa, kìm, bát đinh và một chiếc bẫy chuột nhỏ bằng gỗ; dưới sàn là cưa, ghế đẩu và rìu. Bạn thấy Thánh Giuse thế nào?", [
   ("Cần mẫn", "Bạn thấy cần mẫn.", None),
   ("Già và mệt", "Bạn thấy già và hơi mệt.", None),
   ("Bình dị", "Bạn thấy bình dị.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đôi tay ông nhé.", None),
 ], fb="Thánh Giuse làm việc như một người thợ bình thường.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Thánh Giuse ở ngay phòng bên, mải làm việc, không hay biết chuyện ở tấm giữa. Bạn thấy sự có mặt của ông làm bàn thờ thế nào?", [
   ("Như một gia đình", "Bạn thấy như một gia đình.", None),
   ("Như người canh giữ", "Bạn thấy ông như người canh giữ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Có người thấy Thánh Giuse như một sự hiện diện che chở.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn bước vào xưởng của Thánh Giuse, bạn sẽ hỏi ông điều gì?", [
   ("Ông đang làm gì", "Bạn hỏi ông đang làm gì.", None),
   ("Ông có biết chuyện bên kia", "Bạn hỏi ông có biết chuyện ở phòng bên.", None),
   ("Xin học nghề", "Bạn xin học nghề mộc.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào xưởng mộc là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Chiếc hộp gỗ nhỏ có thanh chắn trên bàn thợ là một chiếc bẫy chuột. Bạn nghĩ nó làm gì trong một bàn thờ?", [
   ("Chỉ là đồ nghề", "Bạn nghĩ đó chỉ là đồ của người thợ.", None),
   ("Có ý nghĩa ẩn", "Bạn đoán nó có một ý nghĩa ẩn.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bàn thợ bên trái ông nhé.", None),
 ], fb="Có một lời cổ nói thập giá là chiếc bẫy bắt ma quỷ.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi vì sao Thánh Giuse làm bẫy chuột", "C7")),
 "Q2C.3_B": Q("Thánh Augustinô viết: thập giá là chiếc bẫy chuột bắt ma quỷ, và cái chết của Chúa là mồi nhử. Bạn thấy hình ảnh ấy thế nào?", [
   ("Bất ngờ", "Bạn thấy bất ngờ.", None),
   ("Dễ nhớ", "Bạn thấy dễ nhớ.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ khi dùng chuyện bẫy chuột.", None),
 ], fb="Một món đồ tầm thường mang một ý nghĩa lớn.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Sau lưng Thánh Giuse, cửa sổ mở ra một con phố có nhà cửa, người qua lại và tháp nhà thờ. Bạn thấy con phố ấy thêm gì cho cánh tranh?", [
   ("Sự sống", "Bạn thấy nó thêm sự sống.", None),
   ("Không gian rộng", "Bạn thấy nó mở rộng không gian.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía trên đầu ông nhé.", None),
 ], fb="Con phố có lẽ là tưởng tượng, nhưng rất giống một thành phố xứ Flanders.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Có người thấy đồ nghề trên bàn được xếp như những cây thập giá nhỏ. Bạn thử nhìn lại: bạn có thấy không?", [
   ("Có, thấy rõ", "Bạn thấy rõ những hình chữ thập.", None),
   ("Thấy mờ mờ", "Bạn thấy mờ mờ.", None),
   ("Không thấy", "Bạn không thấy, và đó cũng là một cách nhìn.", None),
 ], fb="Đồ nghề được xếp hơi lạ, như có chủ ý.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi Thánh Giuse đang làm gì, đồ nghề có ý nghĩa gì", "C8")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn cánh trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hai vợ chồng quỳ", "Bạn để ý hai vợ chồng đang quỳ.", q("Q2D.2_A")),
   ("Chuỗi hạt", "Bạn để ý chuỗi hạt trong tay người vợ.", q("Q2D.2_A")),
   ("Cánh cửa hé", "Bạn để ý cánh cửa đang hé mở.", q("Q2D.2_B")),
   ("Người đứng ở cổng", "Bạn để ý người đứng ở cổng vườn.", q("Q2D.2_C")),
 ], fb="Hai người quỳ ngoài cửa, như đang ghé nhìn vào."),
 "Q2D.2_A": Q("Mình đã phóng to cánh trái rồi đó: người vợ đội khăn trắng, áo đỏ, khoác áo choàng tối, quỳ, tay cầm chuỗi hạt; người chồng mặc áo đen, tay cầm mũ, đeo túi ở thắt lưng, quỳ trên bãi cỏ; phía sau là cổng vườn có một người đứng; bên phải là cánh cửa gỗ đóng đinh đang hé mở. Bạn thấy hai người thế nào?", [
   ("Thành kính", "Bạn thấy thành kính.", None),
   ("Rụt rè", "Bạn thấy rụt rè.", None),
   ("Mong mỏi", "Bạn thấy họ đang mong mỏi điều gì.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ánh mắt người chồng nhé.", None),
 ], fb="Hai người là những người đã đặt vẽ bàn thờ.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi hai người quỳ bên trái là ai", "C6")),
 "Q2D.3_A": Q("Người đặt vẽ cho chính mình quỳ ngay ngoài cửa phòng Đức Mẹ. Bạn nghĩ họ muốn điều gì khi được vẽ vào đây?", [
   ("Được ở gần Đức Mẹ", "Bạn nghĩ họ muốn được ở gần Đức Mẹ.", None),
   ("Được nhớ tới", "Bạn nghĩ họ muốn được người sau nhớ tới.", None),
   ("Cầu xin một điều", "Bạn nghĩ họ đang cầu xin một điều.", None),
 ], fb="Bàn thờ nhỏ này được làm để cầu nguyện ở nhà.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu bạn là người chồng đang quỳ, bạn sẽ thầm cầu xin điều gì?", [
   ("Bình an cho gia đình", "Bạn cầu bình an cho gia đình.", None),
   ("Có con", "Bạn cầu có con.", None),
   ("Làm ăn thuận lợi", "Bạn cầu làm ăn thuận lợi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Có người đoán hai vợ chồng cầu xin có một gia đình.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Cánh cửa bên phải hé mở vào phòng Đức Mẹ, nhưng ở tấm giữa lại không thấy cánh cửa nào. Bạn giải thích thế nào?", [
   ("Họ đang tưởng tượng", "Bạn nghĩ họ đang tưởng tượng cảnh bên trong.", None),
   ("Họa sĩ vẽ nhầm", "Bạn nghĩ họa sĩ vẽ nhầm.", None),
   ("Cửa dẫn vào lòng tin", "Bạn nghĩ cánh cửa dẫn vào một nơi thiêng liêng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, chính các nhà nghiên cứu cũng tranh luận.", None),
 ], fb="Có người cho rằng người chồng đang hình dung Đức Mẹ bước vào nhà mình.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Người chồng như đã mở cửa từ bên ngoài, và nhìn vào bằng chính đôi mắt mình. Bạn thấy mở cửa phòng Đức Mẹ như vậy là thế nào?", [
   ("Táo bạo", "Bạn thấy khá táo bạo.", None),
   ("Cảm động", "Bạn thấy cảm động.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại cánh cửa nhé.", None),
 ], fb="Cánh cửa mở rộng như gợi lối vào cửa thiên đàng.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Ở cổng vườn phía sau có một người đàn ông ăn mặc chỉnh tề đứng nhìn. Bạn đoán người ấy là ai?", [
   ("Người hầu", "Bạn đoán là người hầu.", None),
   ("Người đưa tin", "Bạn đoán là người đưa tin.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía sau hai người quỳ nhé.", None),
 ], fb="Người ấy được một họa sĩ khác vẽ thêm vào về sau.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi ai thực sự vẽ, vì sao có nhiều ý kiến", "C2")),
 "Q2D.3_C": Q("Bàn thờ được vẽ qua nhiều lần, nhiều bàn tay: có người được vẽ thêm, có chỗ được sửa lại. Bạn thấy điều đó làm bàn thờ kém đi hay thú vị hơn?", [
   ("Thú vị hơn", "Bạn thấy thú vị hơn, như một cuốn sổ nhiều trang.", None),
   ("Kém đi", "Bạn thấy kém đi.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm ở phần sau nhé.", None),
 ], fb="Mỗi lớp sơn là một dấu vết của người đặt vẽ và xưởng vẽ.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả ba tấm nhé. Bạn thấy cách nhìn từ trên xuống thế nào?", [
   ("Dốc quá", "Bạn thấy sàn nhà dốc quá.", None),
   ("Như nhìn từ trên cao", "Bạn thấy như đang nhìn từ trên cao.", None),
   ("Chiếc bàn nghiêng", "Bạn thấy chiếc bàn nghiêng như sắp đổ.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mặt bàn và sàn nhà nhé.", None),
 ], fb="Phối cảnh rất dốc, chưa đều tay, nhưng cho thấy được nhiều đồ vật.", d=q("Q2E.2"),
    **trig("Người dùng hỏi vì sao bàn thờ quan trọng, phong cách thế nào", "C10")),
 "Q2E.2": Q("Ở góc phòng phía sau có một chậu rửa treo và một chiếc khăn trắng. Bạn đoán chúng làm gì ở đó?", [
   ("Đồ dùng hằng ngày", "Bạn đoán đó là đồ dùng hằng ngày.", None),
   ("Có ý nghĩa ẩn", "Bạn đoán chúng có ý nghĩa ẩn.", None),
   ("Để rửa tay trước bữa ăn", "Bạn đoán là để rửa tay trước bữa ăn.", None),
 ], fb="Có người đọc chậu rửa như chỗ linh mục rửa tay trong Thánh lễ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi các đồ vật trong phòng có ý nghĩa gì", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng bỏ hai cánh bên, chỉ còn tấm giữa. Bạn thấy bàn thờ sẽ khác đi thế nào?", [
   ("Gọn hơn", "Bạn thấy gọn hơn.", None),
   ("Mất đi người cầu nguyện", "Bạn thấy mất đi người cầu nguyện.", None),
   ("Mất đi ngôi nhà", "Bạn thấy mất đi cảm giác một ngôi nhà đầy đủ.", None),
   ("Mình không chắc", "Không sao, bạn thử che hai cánh bằng tay nhé.", None),
 ], fb="Hai cánh có thể được đặt làm thêm sau, để người đặt vẽ có mặt trong tranh.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Áo trắng thiên thần", "Bạn thấy áo trắng của thiên thần sáng nhất.", q("Q2E.3_A")),
   ("Áo đỏ Đức Mẹ", "Bạn thấy áo đỏ của Đức Mẹ sáng nhất.", q("Q2E.3_B")),
   ("Bức tường phía sau", "Bạn thấy bức tường xám phía sau sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_A")),
 ], fb="Ánh sáng đến từ phía bên trái, đổ bóng nhẹ trên tường.", _light_entry=True),
 "Q2E.3_A": Q("Áo trắng của thiên thần sáng như phát ra ánh sáng. Bạn thấy màu trắng xanh ấy đặt cạnh áo đỏ Đức Mẹ thế nào?", [
   ("Mát và ấm", "Bạn thấy một bên mát, một bên ấm.", None),
   ("Cân đối", "Bạn thấy hai màu cân đối.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn hai tấm áo cạnh nhau nhé.", None),
 ], fb="Đỏ ấm và trắng xanh nhạt là cặp màu chính của tấm giữa.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Tấm áo đỏ của Đức Mẹ trải thành những nếp gấp lớn, sắc cạnh. Bạn thấy những nếp gấp ấy giống gì?", [
   ("Như được tạc", "Bạn thấy như được tạc bằng đá.", None),
   ("Như sóng", "Bạn thấy như những con sóng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại một lần nhé.", None),
 ], fb="Những nếp áo nặng và sắc như tượng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nửa trên tấm giữa là tường xám và gỗ nâu, nửa dưới là màu đỏ, xanh lá đậm. Bạn thấy sự chia đôi ấy thế nào?", [
   ("Làm phòng cao hơn", "Bạn thấy căn phòng như cao hơn.", None),
   ("Kéo mắt xuống người", "Bạn thấy mắt bị kéo xuống các nhân vật.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn nửa trên rồi nửa dưới nhé.", None),
 ], fb="Màu lạnh ở trên, màu ấm ở dưới.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to ô cửa sổ tròn rồi đó: trên bức tường xám là hai ô cửa sổ tròn có song chì; từ một ô, những tia sáng vàng mảnh xiên xuống, và theo tia sáng ấy là một Hài Nhi tí hon đang bay, vác một cây thập giá nhỏ. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một bí mật nhỏ", "Bạn thấy nó như một bí mật nhỏ cho người tinh mắt.", None),
   ("Điều sắp xảy ra", "Bạn thấy nó báo trước điều sắp xảy ra.", None),
   ("Phép lạ trong nhà", "Bạn thấy một phép lạ ngay trong căn phòng thường.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phía trên đầu thiên thần nhé.", None),
 ], fb="Không có chim bồ câu: Hài Nhi theo tia sáng thay cho hình ảnh quen thuộc.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Chúa Thánh Thần ở đâu, Hài Nhi trên cửa sổ là gì", "C4")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đức Mẹ mải đọc, cây nến vừa tắt bên cạnh. Bạn thấy Đức Mẹ có nhận ra làn khói không?",
   "Nếu Đức Mẹ ngẩng lên nhìn cây nến thay vì thiên thần, bạn nghĩ câu chuyện sẽ khác thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Đức Mẹ đọc sách ở phòng giữa, Thánh Giuse làm mộc ở phòng bên. Bạn thấy hai người như đang sống chung một ngôi nhà thế nào?",
   "Nếu Thánh Giuse bước sang phòng giữa đúng lúc này, bạn nghĩ ông sẽ thấy gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Cây nến tắt ở tấm giữa, bẫy chuột ở cánh phải: cả hai là đồ vật thường mang nghĩa lớn. Bạn thấy món nào 'nói' nhiều hơn?",
   "Nếu bỏ hết đồ vật, chỉ còn người, bạn nghĩ bàn thờ có còn nhiều điều để kể không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Hai người đặt vẽ nhìn qua cửa hé, Đức Mẹ không hề hay biết. Bạn thấy họ giống người khách hay người ghé trộm?",
   "Nếu Đức Mẹ quay ra nhìn hai người ấy, bạn nghĩ họ sẽ phản ứng ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Hai cánh bên: một bên là người cầu nguyện, một bên là người làm việc. Bạn thấy hai cánh ấy cân nhau không?",
   "Nếu đổi chỗ hai cánh, bạn nghĩ bàn thờ có còn hợp lý không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Chiếc bàn nghiêng dốc như để khoe hết đồ vật trên đó. Bạn thấy sự 'sai' phối cảnh ấy có ích gì không?",
   "Nếu chiếc bàn được vẽ đúng phối cảnh, bạn nghĩ mình còn thấy rõ bình hoa và cây nến không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bàn thờ là gì?", [
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng.", q("Q3A.2_A")),
   ("Khiêm nhường", "Bạn thấy sự khiêm nhường.", q("Q3A.2_B")),
   ("Chờ đợi", "Bạn thấy sự chờ đợi.", q("Q3A.2_C")),
   ("Ấm áp", "Bạn thấy sự ấm áp.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy tĩnh lặng, chờ đợi, ấm áp cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự tĩnh lặng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở Đức Mẹ đọc sách", "Bạn thấy nó ở Đức Mẹ đọc sách.", None),
   ("Ở làn khói nến", "Bạn thấy nó ở làn khói nến.", None),
   ("Ở hai người quỳ", "Bạn thấy nó ở hai người quỳ.", None),
 ], fb="Trong căn phòng, chỉ có tiếng lật sách và tiếng khoan gỗ.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự khiêm nhường ấy làm bạn thấy thế nào?", [
   ("Gần gũi", "Bạn thấy gần gũi.", None),
   ("Cảm phục", "Bạn thấy cảm phục.", None),
   ("Tò mò", "Bạn tò mò vì sao lại vẽ như vậy.", None),
 ], fb="Đức Mẹ ngồi dưới sàn, người đặt vẽ quỳ ngoài cửa.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự khiêm nhường rõ hơn. Đó là chi tiết nào?", [
   ("Đức Mẹ ngồi dưới sàn", "Bạn chọn Đức Mẹ ngồi bệt dưới sàn.", q("Q3A.4")),
   ("Người quỳ ngoài cửa", "Bạn chọn hai người quỳ ngoài cửa.", q("Q3A.4")),
   ("Thiêng liêng giữa đời thường", "Bạn chọn ý nghĩ về điều thiêng liêng trong đồ vật hằng ngày; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự chờ đợi rõ nhất ở đâu, theo bạn?", [
   ("Ở thiên thần", "Bạn thấy nó ở thiên thần đang chờ.", None),
   ("Ở người đặt vẽ", "Bạn thấy nó ở người đặt vẽ đang mong.", None),
   ("Ở Hài Nhi đang bay tới", "Bạn thấy nó ở Hài Nhi đang bay tới.", None),
 ], fb="Mọi thứ đều dừng ngay trước một khoảnh khắc lớn.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự ấm áp đến từ đâu, theo bạn?", [
   ("Từ màu đỏ", "Bạn thấy nó từ màu đỏ.", None),
   ("Từ ngôi nhà", "Bạn thấy nó từ một ngôi nhà đầy đồ dùng.", None),
   ("Từ người thợ già", "Bạn thấy nó từ người thợ già cần mẫn.", None),
 ], fb="Một ngôi nhà thật, ấm và đầy đủ.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ cầu nguyện sang làm việc", "Bạn thấy từ cầu nguyện sang làm việc.", None),
   ("Từ ngoài vào trong rồi ra phố", "Bạn thấy từ khu vườn vào phòng rồi ra con phố.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải nhé.", None),
 ], fb="Bên trái là khu vườn, ở giữa là căn phòng, bên phải là xưởng mộc.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về tấm giữa nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ đứng của mình, cùng hai người đặt vẽ.", b("BRANCH_3B")),
   ("Thiêng liêng giữa đời thường", "Bạn chọn nghĩ về những đồ vật hằng ngày mang nghĩa đạo.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Có người thấy mỗi đồ vật trong phòng đều là một biểu tượng; có người cho rằng đọc như thế là quá đà. Bạn nghiêng về cách nào?", [
   ("Mọi thứ đều có nghĩa", "Bạn thấy mọi thứ đều có nghĩa.", None),
   ("Chỉ vài thứ có nghĩa", "Bạn thấy chỉ vài thứ có nghĩa.", None),
   ("Đẹp là đủ", "Bạn thấy chỉ cần đẹp là đủ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, các nhà nghiên cứu cũng còn tranh luận.", None),
 ], fb="Bức tranh để ngỏ cho người xem tự đọc.", d=q("Q3A.6"),
    **trig("Người dùng hỏi các đồ vật trong phòng có ý nghĩa gì", "C9")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bàn thờ này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự tĩnh lặng ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ một người thợ mộc sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý hoa huệ, người để ý bẫy chuột, người để ý cánh cửa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bàn thờ theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bàn thờ nhỏ này được đặt trong nhà để cầu nguyện; người cầu nguyện quỳ trước nó, giống như hai người đặt vẽ quỳ ngoài cửa. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người cầu nguyện", "Bạn thấy mình như người đang cầu nguyện.", q("Q3B.2_A")),
   ("Như người ghé nhìn", "Bạn thấy mình như người ghé nhìn qua cửa.", q("Q3B.2_B")),
   ("Như người trong nhà", "Bạn thấy mình như người trong nhà.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn quỳ trước bàn thờ này mỗi ngày, bạn nghĩ mình sẽ nhìn chi tiết nào nhiều nhất?", [
   ("Đức Mẹ", "Bạn sẽ nhìn Đức Mẹ.", None),
   ("Hài Nhi trong tia sáng", "Bạn sẽ nhìn Hài Nhi trong tia sáng.", None),
   ("Chính mình trong tranh", "Bạn sẽ nhìn hình người đặt vẽ, như nhìn chính mình.", None),
 ], fb="Bàn thờ nhỏ nên người cầu nguyện đứng rất gần, thấy rõ từng chi tiết.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn ghé nhìn qua cửa như hai người đặt vẽ, bạn có dám bước vào không?", [
   ("Có", "Bạn dám bước vào.", None),
   ("Không", "Bạn chỉ đứng nhìn.", None),
   ("Chờ được mời", "Bạn chờ được mời vào.", None),
 ], fb="Cánh cửa hé là lời mời, nhưng ai bước vào là tùy mỗi người.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn là người trong nhà, bạn sẽ ngồi ở phòng của Đức Mẹ hay xưởng của Thánh Giuse?", [
   ("Phòng Đức Mẹ", "Bạn chọn phòng Đức Mẹ.", None),
   ("Xưởng Thánh Giuse", "Bạn chọn xưởng Thánh Giuse.", None),
   ("Ngoài vườn", "Bạn chọn ra ngoài vườn.", None),
 ], fb="Ba tấm tranh như ba gian của một ngôi nhà.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chiếc bẫy chuột trên bàn thợ có thể nói. Bạn nghĩ nó sẽ nói gì?", [
   ("Ta đang chờ", "Bạn nghe nó nói nó đang chờ con mồi.", None),
   ("Ta có ý nghĩa lớn", "Bạn nghe nó khoe nó có ý nghĩa lớn.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, một chiếc bẫy thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một đồ vật cất lời là cách bước vào bức tranh từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Tên người đặt vẽ có thể là Engelbrecht, nghĩa là 'thiên thần mang tới'. Nếu đúng vậy, bạn thấy tên ấy gắn với cảnh Truyền tin thế nào?", [
   ("Rất khéo", "Bạn thấy rất khéo.", None),
   ("Như một lời cầu", "Bạn thấy như một lời cầu nguyện.", None),
   ("Có thể chỉ là trùng hợp", "Bạn thấy có thể chỉ là trùng hợp.", None),
 ], fb="Đây chỉ là một giả thuyết, nhưng nó mở ra một cách đọc mới.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi hai người quỳ bên trái là ai", "C6")),
}

B3C = {
 "Q3C.1": Q("Hoa huệ, cây nến, chậu rửa, bẫy chuột: những đồ vật hằng ngày được cho là mang nghĩa đạo. Bạn thấy điều thiêng liêng có thể ẩn trong đồ vật bình thường không?", [
   ("Có", "Bạn thấy có thể.", q("Q3C.2_A")),
   ("Chỉ khi ta tìm", "Bạn thấy chỉ khi ta chịu tìm.", q("Q3C.2_B")),
   ("Khó tin", "Bạn thấy khó tin.", q("Q3C.2_C")),
 ], fb="Bàn thờ không nói thẳng, mà để người xem tự tìm.",
    **trig("Người dùng hỏi hoa huệ, cây nến, đồ vật trên bàn có ý nghĩa gì", "C5")),
 "Q3C.2_A": Q("Nhớ lại một đồ vật trong nhà bạn mang một ý nghĩa đặc biệt. Bạn thấy cảm giác ấy có giống bàn thờ này không?", [
   ("Có, rất giống", "Bạn nhận ra ai cũng có những đồ vật mang kỷ niệm.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, nhà ta đầy điện thoại, ấm nước, chìa khóa. Nếu vẽ một cảnh thiêng liêng trong nhà bạn, bạn sẽ đặt đồ vật nào vào?", [
   ("Một ngọn đèn", "Bạn sẽ đặt một ngọn đèn.", None),
   ("Một cuốn sách", "Bạn sẽ đặt một cuốn sách.", None),
   ("Một bình hoa", "Bạn sẽ đặt một bình hoa.", None),
 ], fb="Họa sĩ cũng chọn những đồ vật quen thuộc nhất của thời mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có nhà nghiên cứu cho rằng đọc mọi đồ vật thành biểu tượng là quá đà. Bạn thấy nếu chúng chỉ là đồ đạc, bàn thờ có kém đi không?", [
   ("Không, vẫn đẹp", "Bạn thấy vẫn đẹp.", None),
   ("Có, mất một lớp nghĩa", "Bạn thấy mất một lớp nghĩa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chính là điều khiến tranh có nhiều cách đọc.", None),
 ], fb="Đồ vật vừa là đồ vật, vừa có thể là lời nhắn.", d=q("Q3C.6"),
    **trig("Người dùng hỏi các đồ vật trong phòng có ý nghĩa gì", "C9")),
 "Q3C.3": Q("Bạn thử nhìn lại bàn thờ như câu chuyện về điều thiêng liêng giữa đời thường. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bàn thờ như câu chuyện về điều thiêng liêng giữa đời thường. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại chiếc bàn", "Bạn muốn nhìn lại chiếc bàn, mình cùng quay về tấm giữa nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Vì sao Đức Mẹ ngồi dưới sàn?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Hài Nhi và cây nến?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Hai người đặt vẽ là ai?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Chiếc bẫy chuột?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Đồ vật nào cũng có nghĩa?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Vì sao bàn thờ quan trọng?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bàn thờ không ký tên; được cho là của xưởng vẽ Robert Campin, tấm giữa làm trước, hai cánh đặt thêm sau, và có người được vẽ đè lên phong cảnh. Biết vậy, bạn nhìn bàn thờ khác đi không?", [
   ("Có, thấy nhiều lớp", "Bạn thấy bàn thờ có nhiều lớp thời gian.", S4),
   ("Có, thấy người đặt vẽ", "Bạn thấy vai trò của người đặt vẽ rõ hơn.", S4),
   ("Không khác lắm", "Bạn thấy bàn thờ vẫn đứng vững một mình.", S4),
 ], fb="Biết bàn thờ ra đời thế nào giúp mình hiểu vì sao có những điều lạ."),
 "Q3D.2_B": Q("Đức Mẹ ngồi bệt dưới sàn để tỏ lòng khiêm nhường, mặc áo đỏ, mải đọc, chưa biết thiên thần đã tới. Bạn có muốn nhìn lại Đức Mẹ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Đức Mẹ nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Không có chim bồ câu: Hài Nhi vác thập giá bay theo tia sáng, nến vừa tắt như có làn gió; hoa huệ trắng gợi sự trinh khiết. Bạn có muốn nhìn lại chiếc bàn không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về chiếc bàn nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Những dấu hiệu nhỏ thay cho hình ảnh quen thuộc."),
 "Q3D.2_D": Q("Hai người đặt vẽ là thị dân từ Mechelen, có thể là Peter Engelbrecht ('thiên thần mang tới') và vợ Margarete Scrynmaker ('thợ đóng tủ'). Bạn thấy chi tiết nào đáng nhớ nhất?", [
   ("Cái tên 'thiên thần mang tới'", "Bạn thấy cái tên ấy đáng nhớ nhất.", None),
   ("Cái tên 'thợ đóng tủ'", "Bạn thấy cái tên gợi tới Thánh Giuse đáng nhớ nhất.", None),
   ("Cánh cửa hé", "Bạn thấy cánh cửa hé đáng nhớ nhất.", None),
 ], fb="Người đặt vẽ để lại dấu vết của mình khắp bàn thờ.", d=S4),
 "Q3D.2_E": Q("Thánh Augustinô gọi thập giá là bẫy chuột bắt ma quỷ; có người còn làm bản sao chiếc bẫy và bắt được chuột thật. Bạn có muốn nhìn lại Thánh Giuse không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về cánh phải nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một chiếc bẫy chuột nhỏ mà gây nhiều tranh luận."),
 "Q3D.2_F": Q("Bàn mười sáu cạnh gợi mười sáu ngôn sứ, thiên thần mặc lễ phục phó tế, tượng sư tử gợi ngai vua Salomon; có người cho rằng đọc như vậy là quá đà. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Chiếc bàn như bàn thờ", "Bạn thấy chiếc bàn như bàn thờ đáng nhớ nhất.", S4),
   ("Tượng sư tử", "Bạn thấy tượng sư tử đáng nhớ nhất.", S4),
   ("Cuộc tranh luận", "Bạn thấy cuộc tranh luận đáng nhớ nhất.", S4),
 ], fb="Một căn phòng nhỏ mà chứa nhiều lớp nghĩa."),
 "Q3D.2_G": Q("Bàn thờ được gọi là 'cột mốc giữa hai thời', gần như vẽ hoàn toàn bằng sơn dầu; hình Đức Mẹ đọc sách được nhiều họa sĩ học theo. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Cột mốc giữa hai thời", "Bạn thấy cụm từ ấy đáng nhớ nhất.", S4),
   ("Sơn dầu", "Bạn thấy việc dùng sơn dầu đáng nhớ nhất.", S4),
   ("Người đọc sách được học theo", "Bạn thấy hình Đức Mẹ đọc sách được học theo đáng nhớ nhất.", S4),
 ], fb="Một bàn thờ nhỏ mà đi rất xa trong lịch sử hội họa."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bàn thờ? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bàn thờ. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bàn thờ qua mắt ai?", [
   ("Qua mắt Đức Mẹ", "Bạn nhìn từ Đức Mẹ: một giờ đọc sách yên tĩnh sắp đổi khác.", None),
   ("Qua mắt thiên thần", "Bạn nhìn từ thiên thần: chờ được nhìn thấy.", None),
   ("Qua mắt Thánh Giuse", "Bạn nhìn từ Thánh Giuse: một ngày làm việc như mọi ngày.", None),
   ("Qua mắt người đặt vẽ", "Bạn nhìn từ người đặt vẽ: được ghé nhìn một phép lạ.", None),
 ], fb="Đổi người nhìn thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bàn thờ qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người nhìn khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước căn phòng yên tĩnh ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Đức Mẹ áo đỏ ngồi bệt dưới sàn, mải đọc, chưa hay thiên thần đã tới.",
  "Bạn đã để ý chiếc bàn với cành huệ trắng và cây nến vừa tắt còn bốc khói.",
  "Bạn nhớ Thánh Giuse râu trắng làm mộc, và chiếc bẫy chuột trên bàn thợ.",
  "Bạn đã nhìn hai người đặt vẽ quỳ trong vườn, ghé nhìn qua cánh cửa hé.",
  "Bạn nhớ Hài Nhi tí hon vác thập giá bay theo tia sáng qua ô cửa sổ tròn.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
