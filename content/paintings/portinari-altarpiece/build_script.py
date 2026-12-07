"""Kịch bản Socratic: Bàn thờ Portinari (Hugo van der Goes).
Chạy: python content/paintings/portinari-altarpiece/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Portinari Altarpiece"
U = "Gallerie degli Uffizi: Trittico Portinari (Inv. 1890 nn. 3191–3193)"
BRIEF = {
 "title_vi": "Bàn thờ Portinari", "artist_vi": "Hugo van der Goes", "painting_type": "figure",
 "figure_terms": "ba người chăn cừu, Đức Mẹ và Hài Nhi, bình hoa và gia đình Portinari",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Ba người chăn cừu", "short": "Mục đồng",
   "keywords": ["mục đồng", "người chăn cừu", "tay thô", "mặt sạm", "chen nhau", "thô mộc"]},
  {"id": "BRANCH_2B", "title": "Đức Mẹ và Hài Nhi", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "hài nhi", "nằm trên đất", "tia sáng", "thiên thần", "áo lễ"]},
  {"id": "BRANCH_2C", "title": "Bình hoa", "short": "Bình hoa",
   "keywords": ["bình hoa", "hoa ly", "diên vĩ", "cẩm chướng", "bó lúa", "cốc thủy tinh"]},
  {"id": "BRANCH_2D", "title": "Gia đình Portinari", "short": "Gia đình",
   "keywords": ["portinari", "người đặt vẽ", "hai con trai", "vợ", "con gái", "vị thánh"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự lặng lẽ, kính cẩn và giản dị quanh Hài Nhi"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng trong nhà thờ của một bệnh viện, trước bàn thờ mở ra ngày lễ"},
                 "BRANCH_3C": {"title": "Giàu và nghèo", "focus": "chủ ngân hàng giàu có và những người chăn cừu nghèo cùng quỳ trước Hài Nhi"}},
 "facts": [
  {"code": "C1", "topic": "Bàn thờ: ai vẽ, khi nào, ở đâu", "source": W + "; " + U,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "hugo van der goes", "uffizi", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bàn thờ ở đâu, lớn cỡ nào",
   "content": "Họa sĩ xứ Flanders Hugo van der Goes vẽ bàn thờ ba tấm này khoảng năm 1475, bằng sơn dầu trên gỗ. Tranh cao 253 cm; tấm giữa rộng 304 cm, mỗi cánh rộng 141 cm. Trong các tác phẩm Flanders cuối thế kỷ 15, đây được cho là bức được nghiên cứu nhiều nhất. Nay bàn thờ ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Người đặt vẽ: Tommaso Portinari", "source": W,
   "keywords": ["người đặt vẽ", "tommaso portinari", "medici", "bruges", "bệnh viện", "santa maria nuova"],
   "trigger_condition": "Hỏi ai đặt vẽ, vẽ cho đâu",
   "content": "Tommaso Portinari, người đại diện ngân hàng nhà Medici ở Bruges suốt hơn bốn mươi năm, đặt vẽ bàn thờ cho nhà thờ trong bệnh viện Santa Maria Nuova, một trong những bệnh viện lớn nhất Florence, do tổ tiên ông là Folco Portinari lập năm 1285. Bệnh viện mở đầu với 12 giường, đến thế kỷ 15 có khoảng 200 giường. Kích thước khổng lồ và việc chọn họa sĩ là lời khẳng định sự giàu có và quyền thế của ông."},
  {"code": "C3", "topic": "Gia đình Portinari và các thánh bổn mạng", "source": W,
   "keywords": ["vợ", "con trai", "con gái", "thánh bổn mạng", "ngọn giáo", "con rồng"],
   "trigger_condition": "Hỏi những người ở hai cánh là ai",
   "content": "Tấm trái vẽ Tommaso Portinari với hai con trai Antonio và Pigello; tấm phải vẽ vợ ông, Maria Baroncelli, với con gái Margarita. Mọi người, trừ Pigello, đều có thánh bổn mạng đứng sau: Thánh Tôma cầm ngọn giáo, Thánh Antôn cầm chuông, Maria Mađalêna cầm bình dầu thơm, Thánh Margarita cầm sách, bên chân có con rồng."},
  {"code": "C4", "topic": "Những người chăn cừu và họa sĩ Ý", "source": W,
   "keywords": ["mục đồng", "chân thực", "họa sĩ ý", "ghirlandaio", "năm 1483", "học theo"],
   "trigger_condition": "Hỏi vì sao người Ý ngưỡng mộ bức tranh",
   "content": "Ba người chăn cừu quỳ trước Hài Nhi được vẽ rất chân thực, thô mộc. Năm 1483, bàn thờ tới Florence; các họa sĩ Ý thấy nó đều ngưỡng mộ, nhiều người tìm cách học theo, như bức 'Các mục đồng thờ lạy' năm 1485 của Domenico Ghirlandaio. Tuy vậy, mục đồng chân thực đã có trước đó trong tranh của Andrea Mantegna, khoảng năm 1450."},
  {"code": "C5", "topic": "Hài Nhi nằm trên mặt đất", "source": W,
   "keywords": ["hài nhi", "nằm trên đất", "không có máng cỏ", "tia sáng vàng", "thánh bridget"],
   "trigger_condition": "Hỏi vì sao Hài Nhi nằm trên đất",
   "content": "Hài Nhi không nằm trong máng cỏ mà nằm trên mặt đất, quanh người tỏa vầng tia sáng vàng; các thiên thần quỳ quanh Đức Mẹ và Hài Nhi. Cách vẽ khác thường này có lẽ dựa trên một thị kiến của Thánh Bridget xứ Thụy Điển."},
  {"code": "C6", "topic": "Những cảnh nhỏ ở phía xa", "source": W,
   "keywords": ["phía xa", "đường tới bêlem", "báo tin", "ba vua", "kể chuyện liên tục"],
   "trigger_condition": "Hỏi phía xa vẽ gì",
   "content": "Ở phía xa, họa sĩ vẽ những cảnh liên quan: tấm trái là Giuse và Đức Mẹ trên đường tới Bêlem; tấm giữa, bên phải, là thiên thần báo tin cho các mục đồng; tấm phải là Ba Vua trên đường tới Bêlem. Đây là lối kể chuyện liên tục: cùng các mục đồng xuất hiện hai lần, ở xa lúc nghe tin, ở gần lúc thờ lạy."},
  {"code": "C7", "topic": "Thiên thần áo lễ và bó lúa", "source": W,
   "keywords": ["thiên thần", "áo lễ", "thánh lễ", "bó lúa", "thánh thể"],
   "trigger_condition": "Hỏi vì sao thiên thần mặc áo lễ",
   "content": "Các thiên thần mặc áo lễ như những người phụ lễ trong một thánh lễ trọng: áo choàng lễ, áo dalmatic, áo trắng bằng vải lanh. Cùng với bó lúa ở tiền cảnh, chúng làm thành biểu tượng của Thánh Thể, nhắc người đứng trước bàn thờ về bí tích được cử hành ngay tại đó."},
  {"code": "C8", "topic": "Bò, lừa, nhà đổ và chiếc guốc", "source": W,
   "keywords": ["con bò", "con lừa", "nhà đổ nát", "chiếc guốc", "đất thánh", "cây cột"],
   "trigger_condition": "Hỏi chiếc guốc, con bò, con lừa có ý nghĩa gì",
   "content": "Cái chuồng cũ bên phải và tòa nhà kiểu Roman bên trái đang đổ nát, tượng trưng cho thời Cựu Ước khép lại khi Chúa đến. Con bò ngẩng đầu nhận ra Chúa, tượng trưng cho Giáo hội; con lừa cúi đầu, tượng trưng cho những người không nhận ra. Trước Thánh Giuse áo đỏ có một chiếc guốc bị bỏ lại: người ta cởi giày khi bước vào nơi thánh, nên mặt đất nơi Hài Nhi nằm là đất thánh."},
  {"code": "C9", "topic": "Bình hoa của một bệnh viện", "source": W,
   "keywords": ["hoa ly", "diên vĩ", "hoa tím", "cẩm chướng", "bình thuốc", "cây thuốc"],
   "trigger_condition": "Hỏi bình hoa có ý nghĩa gì",
   "content": "Hoa ở tiền cảnh đều mang nghĩa: hoa ly đỏ và diên vĩ trắng, tím gợi cuộc Khổ nạn; hoa tím (violet) là sự khiêm nhường; ba bông cẩm chướng đỏ là ba cây đinh trên thập giá; hoa bồ câu (columbine) là Chúa Thánh Thần. Hoa cắm trong một bình gốm albarello, loại bình dùng đựng thảo dược, thuốc men; và mọi loài hoa được vẽ đều là cây thuốc."},
  {"code": "C10", "topic": "Mặt ngoài: Truyền tin màu xám", "source": W,
   "keywords": ["mặt ngoài", "truyền tin", "grisaille", "giả tượng", "ngày lễ", "đóng lại"],
   "trigger_condition": "Hỏi mặt ngoài vẽ gì",
   "content": "Bàn thờ thường đóng, chỉ mở vào ngày lễ. Mặt ngoài vẽ cảnh Truyền tin: Đức Mẹ và Thiên thần Gabriel vẽ một màu xám (grisaille) giả như tượng, đứng trong hai hốc tường nông. Đây là truyền thống của Hà Lan thời ấy, khi điêu khắc từng được coi là chất liệu chính của nghệ thuật sùng kính; một họa sĩ vẽ được cả 'tượng' bằng màu thì người đặt vẽ đỡ phải thuê nhiều thợ."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ai đặt vẽ bàn thờ này?",
                     "Vì sao Hài Nhi nằm trên đất?", "Bình hoa có ý nghĩa gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bàn thờ ba tấm một lượt: Đức Mẹ áo xanh quỳ giữa, Hài Nhi nằm trên đất, người chăn cừu chen bên phải, gia đình người đặt vẽ quỳ ở hai cánh. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm.", q("Q1.1_A")),
   ("Lặng lẽ", "Bạn thấy sự lặng lẽ.", q("Q1.1_B")),
   ("Chân thật", "Bạn thấy sự chân thật của con người.", q("Q1.1_C")),
   ("Lạ mắt", "Bạn thấy có điều lạ mắt.", q("Q1.1_D")),
   ("Ấm áp", "Bạn thấy sự ấm áp.", q("Q1.1_E")),
   ("Tò mò", "Bạn tò mò về những chi tiết nhỏ.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự trang nghiêm ấy đến từ đâu, theo bạn?", [
   ("Đức Mẹ quỳ", "Bạn thấy nó ở Đức Mẹ đang quỳ.", b("BRANCH_2B")),
   ("Gia đình áo đen", "Bạn thấy nó ở gia đình áo đen quỳ ở hai cánh.", b("BRANCH_2D")),
   ("Kích thước lớn", "Bạn thấy nó ở kích thước rất lớn của bàn thờ.", b("BRANCH_2E"), CL),
   ("Thiên thần áo lễ", "Bạn thấy nó ở các thiên thần mặc áo lễ.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm hiểu sự trang nghiêm ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự lặng lẽ ấy đến từ đâu, theo bạn?", [
   ("Mọi người cùng quỳ", "Bạn thấy nó từ việc mọi người cùng quỳ.", b("BRANCH_2B")),
   ("Khoảng đất trống", "Bạn thấy nó từ khoảng đất trống quanh Hài Nhi.", b("BRANCH_2E"), CL),
   ("Bình hoa đứng yên", "Bạn thấy nó ở bình hoa đứng yên phía trước.", b("BRANCH_2C")),
   ("Gương mặt nghiêm", "Bạn thấy nó ở gương mặt nghiêm của người đặt vẽ.", b("BRANCH_2D")),
 ], fb="Mình cùng lắng nghe sự lặng lẽ ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự chân thật ấy rõ nhất ở đâu, theo bạn?", [
   ("Gương mặt mục đồng", "Bạn thấy nó ở gương mặt mục đồng.", b("BRANCH_2A")),
   ("Hai cậu bé", "Bạn thấy nó ở hai cậu bé quỳ ở tấm trái.", b("BRANCH_2D")),
   ("Cánh hoa", "Bạn thấy nó ở từng cánh hoa.", b("BRANCH_2C")),
   ("Từng đồ vật", "Bạn thấy nó ở từng đồ vật nhỏ khắp tranh.", b("BRANCH_2E"), CL),
 ], fb="Họa sĩ vẽ con người và đồ vật rất thật.", condition="Q1 == C"),
 "Q1.1_D": Q("Điều gì lạ mắt nhất với bạn?", [
   ("Hài Nhi trên đất", "Bạn thấy lạ vì Hài Nhi nằm trên đất.", b("BRANCH_2B")),
   ("Tỉ lệ người khác nhau", "Bạn thấy lạ vì người to người nhỏ khác nhau.", b("BRANCH_2E"), CL),
   ("Bình hoa giữa đất", "Bạn thấy lạ vì có bình hoa giữa nền đất.", b("BRANCH_2C")),
   ("Mục đồng chen vào", "Bạn thấy lạ vì người chăn cừu chen vào cảnh thiêng.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm hiểu điều lạ ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự ấm áp ấy đến từ đâu, theo bạn?", [
   ("Ánh mắt mục đồng", "Bạn thấy nó ở ánh mắt mục đồng.", b("BRANCH_2A")),
   ("Áo đỏ", "Bạn thấy nó ở những vạt áo đỏ.", b("BRANCH_2E"), CL),
   ("Đức Mẹ cúi nhìn", "Bạn thấy nó ở Đức Mẹ cúi nhìn con.", b("BRANCH_2B")),
   ("Gia đình bên nhau", "Bạn thấy nó ở cha con quỳ bên nhau.", b("BRANCH_2D")),
 ], fb="Mình cùng nhìn gần sự ấm áp ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Bạn tò mò về chi tiết nào trước?", [
   ("Bó lúa", "Bạn tò mò về bó lúa.", b("BRANCH_2C")),
   ("Chiếc mũ trong tay", "Bạn tò mò về chiếc mũ trong tay mục đồng.", b("BRANCH_2A")),
   ("Tia sáng vàng", "Bạn tò mò về tia sáng vàng quanh Hài Nhi.", b("BRANCH_2B")),
   ("Chuông nhỏ", "Bạn tò mò về chiếc chuông nhỏ trong tay vị thánh.", b("BRANCH_2D")),
 ], fb="Bàn thờ này đầy chi tiết nhỏ mang nghĩa, mình cùng bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Mục đồng", "Bạn chọn ba người chăn cừu, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Đức Mẹ", "Bạn chọn Đức Mẹ và Hài Nhi, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Bình hoa", "Bạn chọn bình hoa phía trước, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Gia đình", "Bạn chọn gia đình người đặt vẽ, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bàn thờ và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn ba người chăn cừu bên phải tấm giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt nhăn", "Bạn để ý gương mặt nhăn của ông hói.", q("Q2A.2_A")),
   ("Đôi tay thô", "Bạn để ý những đôi tay thô.", q("Q2A.2_A")),
   ("Chiếc mũ ôm ngực", "Bạn để ý người ôm chiếc mũ vào ngực.", q("Q2A.2_B")),
   ("Đồi cỏ phía xa", "Bạn để ý đồi cỏ có đàn cừu phía xa.", q("Q2A.2_C")),
 ], fb="Ba người chăn cừu là những nhân vật được bàn tới nhiều nhất."),
 "Q2A.2_A": Q("Mình đã phóng to các mục đồng rồi đó: ba người chăn cừu chen nhau: một ông hói, mặt nhăn, chắp tay; một người đội mũ cầm gậy, tay ôm ngực; một người trẻ dang tay; sau lưng là đồng cỏ và đàn cừu. Bạn thấy họ thế nào?", [
   ("Mộc mạc", "Bạn thấy mộc mạc.", None),
   ("Sững sờ", "Bạn thấy sững sờ.", None),
   ("Thành kính", "Bạn thấy thành kính.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn từng đôi tay nhé.", None),
 ], fb="Họ được vẽ rất chân thực, thô mộc.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao người Ý ngưỡng mộ bức tranh", "C4")),
 "Q2A.3_A": Q("Gương mặt mục đồng khác hẳn những gương mặt thanh tú của thiên thần. Bạn nghĩ vì sao họa sĩ vẽ họ thô mộc như vậy?", [
   ("Để họ thật hơn", "Bạn nghĩ để họ thật hơn.", None),
   ("Để nói người nghèo cũng được gọi", "Bạn nghĩ để nói người nghèo cũng được gọi tới.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Những gương mặt ấy đã làm các họa sĩ Ý sững sờ.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu bạn là người chăn cừu vừa chạy từ đồi xuống, đứng trước Hài Nhi, bạn sẽ làm gì?", [
   ("Quỳ xuống", "Bạn sẽ quỳ xuống.", None),
   ("Bỏ mũ", "Bạn sẽ bỏ mũ ra.", None),
   ("Đứng nhìn", "Bạn sẽ đứng nhìn, chưa tin vào mắt mình.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào cảnh là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Một người chăn cừu đội mũ, cầm gậy, tay kia đặt lên ngực. Bạn thấy cử chỉ ấy nói gì?", [
   ("Xúc động", "Bạn thấy sự xúc động.", None),
   ("Kính cẩn", "Bạn thấy sự kính cẩn.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn người ở giữa nhóm mục đồng nhé.", None),
 ], fb="Mỗi người chăn cừu phản ứng một kiểu.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ba người có ba cử chỉ: chắp tay, ôm ngực, dang tay. Bạn thấy họ như ba bước của cùng một cảm xúc không?", [
   ("Có", "Bạn thấy như ba bước: ngạc nhiên, xúc động, thờ lạy.", None),
   ("Không", "Bạn thấy mỗi người một cảm xúc riêng.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại ba đôi tay nhé.", None),
 ], fb="Đôi tay nói nhiều như gương mặt.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Phía xa trên đồi, có những người chăn cừu đang ngước nhìn một thiên thần trên trời. Bạn thấy cảnh nhỏ ấy là gì?", [
   ("Lúc nghe tin", "Bạn thấy đó là lúc mục đồng nghe tin.", None),
   ("Một nhóm khác", "Bạn thấy đó là một nhóm mục đồng khác.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc trên bên phải tấm giữa nhé.", None),
 ], fb="Đó là thiên thần báo tin cho các mục đồng.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi phía xa vẽ gì", "C6")),
 "Q2A.3_C": Q("Cùng những người chăn cừu xuất hiện hai lần: ở xa lúc nghe tin, ở gần lúc quỳ. Bạn thấy cách kể ấy giống gì?", [
   ("Truyện tranh", "Bạn thấy giống truyện tranh.", None),
   ("Phim", "Bạn thấy giống một đoạn phim.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó gọi là lối kể chuyện liên tục.", None),
 ], fb="Một bức tranh có thể kể cả một câu chuyện theo thời gian.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn giữa tấm giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Áo xanh đậm", "Bạn để ý tấm áo xanh đậm của Đức Mẹ.", q("Q2B.2_A")),
   ("Hài Nhi nhỏ bé", "Bạn để ý Hài Nhi nhỏ bé trên đất.", q("Q2B.2_A")),
   ("Thiên thần áo lễ", "Bạn để ý các thiên thần mặc áo lễ.", q("Q2B.2_B")),
   ("Con bò, con lừa", "Bạn để ý con bò và con lừa sau cây cột.", q("Q2B.2_C")),
 ], fb="Đức Mẹ và Hài Nhi là trung tâm của bàn thờ."),
 "Q2B.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: Đức Mẹ áo xanh đậm quỳ, cúi nhìn, hai tay chụm lại; trước mặt, Hài Nhi nhỏ bé nằm trần trên nền đất, quanh người tỏa những tia sáng vàng mảnh; hai thiên thần áo xanh nhạt quỳ chắp tay. Bạn thấy cảnh ấy thế nào?", [
   ("Dịu dàng", "Bạn thấy dịu dàng.", None),
   ("Mong manh", "Bạn thấy mong manh.", None),
   ("Thiêng liêng", "Bạn thấy thiêng liêng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn khoảng đất trống quanh Hài Nhi nhé.", None),
 ], fb="Hài Nhi không nằm trong máng cỏ mà nằm ngay trên đất.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi vì sao Hài Nhi nằm trên đất", "C5")),
 "Q2B.3_A": Q("Hài Nhi nằm trên đất trần, nhỏ bé hơn mọi người xung quanh. Bạn thấy điều đó gợi gì?", [
   ("Sự khiêm nhường", "Bạn thấy sự khiêm nhường.", None),
   ("Sự mong manh", "Bạn thấy sự mong manh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cách vẽ này có lẽ dựa trên thị kiến của một vị thánh.", None),
 ], fb="Cách vẽ khác thường này có lẽ dựa trên thị kiến của Thánh Bridget.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn quỳ cạnh Đức Mẹ lúc ấy, bạn nghĩ mình sẽ nói gì với Hài Nhi?", [
   ("Không nói gì", "Bạn sẽ im lặng nhìn.", None),
   ("Một lời chào", "Bạn sẽ thì thầm một lời chào.", None),
   ("Một lời cầu", "Bạn sẽ nói một lời cầu nguyện.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào cảnh là cách cảm được sự lặng lẽ ấy.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Các thiên thần mặc áo trắng, áo choàng gấm như những người phụ lễ trong nhà thờ. Bạn thấy họ giống gì?", [
   ("Ban hát lễ", "Bạn thấy giống một ban hát lễ.", None),
   ("Người phụ lễ", "Bạn thấy giống người phụ lễ.", None),
   ("Thiên thần thường", "Bạn thấy họ vẫn là thiên thần thường.", None),
 ], fb="Áo của họ là áo dùng trong một thánh lễ trọng.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi vì sao thiên thần mặc áo lễ", "C7")),
 "Q2B.3_B": Q("Áo lễ của thiên thần và bó lúa phía trước cùng nhắc tới thánh lễ. Bạn nghĩ người đứng trước bàn thờ thời ấy sẽ nhớ tới điều gì?", [
   ("Thánh lễ trước mặt", "Bạn nghĩ họ nhớ tới thánh lễ đang diễn ra trước mặt.", None),
   ("Bánh và rượu", "Bạn nghĩ họ nhớ tới bánh lễ làm từ lúa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một biểu tượng của Thánh Thể.", None),
 ], fb="Bàn thờ nối cảnh Giáng Sinh với thánh lễ cử hành ngay tại đó.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Sau cây cột, con bò ngẩng đầu, con lừa cúi đầu. Bạn thấy hai con vật khác nhau thế nào?", [
   ("Một con nhìn, một con không", "Bạn thấy một con nhìn Hài Nhi, một con không.", None),
   ("Như hai thái độ", "Bạn thấy như hai thái độ khác nhau.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bóng tối sau cây cột bên trái nhé.", None),
 ], fb="Con bò ngẩng đầu như nhận ra Chúa.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi con bò, con lừa có ý nghĩa gì", "C8")),
 "Q2B.3_C": Q("Chuồng cũ và tòa nhà sau lưng đang đổ nát. Bạn thấy những công trình hỏng ấy nói gì?", [
   ("Cái cũ qua đi", "Bạn thấy cái cũ đang qua đi.", None),
   ("Sự nghèo khó", "Bạn thấy sự nghèo khó của nơi Chúa sinh ra.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn mái chuồng nhé.", None),
 ], fb="Những công trình đổ nát tượng trưng cho thời Cựu Ước khép lại.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bình hoa ở phía trước nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hoa ly đỏ", "Bạn để ý bông hoa ly đỏ cam.", q("Q2C.2_A")),
   ("Hoa diên vĩ", "Bạn để ý những bông diên vĩ trắng, tím.", q("Q2C.2_A")),
   ("Bình gốm", "Bạn để ý chiếc bình gốm có hoa văn.", q("Q2C.2_B")),
   ("Bó lúa", "Bạn để ý bó lúa vàng nằm ngang.", q("Q2C.2_C")),
 ], fb="Đây là một bức tĩnh vật ngay giữa cảnh thiêng."),
 "Q2C.2_A": Q("Mình đã phóng to bình hoa rồi đó: một bình gốm hoa văn cắm hoa ly đỏ cam và hoa diên vĩ trắng, tím; cạnh đó là một cốc thủy tinh cắm hoa tím sẫm và hoa đỏ; phía sau là bó lúa vàng, dưới đất rải những bông hoa tím nhỏ. Bạn thấy bình hoa ấy thế nào?", [
   ("Tươi tắn", "Bạn thấy tươi tắn.", None),
   ("Như thật", "Bạn thấy như thật.", None),
   ("Lạc lõng", "Bạn thấy hơi lạc lõng giữa nền đất.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đếm số bông cẩm chướng đỏ nhé.", None),
 ], fb="Mỗi bông hoa ở đây đều mang một ý nghĩa.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi bình hoa có ý nghĩa gì", "C9")),
 "Q2C.3_A": Q("Hoa ly và diên vĩ gợi cuộc Khổ nạn, ba bông cẩm chướng đỏ gợi ba cây đinh. Bạn thấy đặt những bông hoa ấy trước Hài Nhi mới sinh nói gì?", [
   ("Báo trước tương lai", "Bạn thấy chúng báo trước tương lai.", None),
   ("Niềm vui pha nỗi buồn", "Bạn thấy niềm vui pha nỗi buồn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để những bông hoa ấy lại đó.", None),
 ], fb="Ngay lúc mới sinh, bức tranh đã nhắc tới cuộc Khổ nạn.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn được thêm một bông hoa vào bình, bạn sẽ chọn hoa gì, mang ý nghĩa gì?", [
   ("Hoa sen", "Bạn chọn hoa sen.", None),
   ("Hoa hồng trắng", "Bạn chọn hoa hồng trắng.", None),
   ("Hoa dại", "Bạn chọn một bông hoa dại.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Chọn một bông hoa là cách để lại dấu ấn của mình trong tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Chiếc bình gốm có hoa văn là loại bình dùng đựng thảo dược, thuốc men. Bạn thấy chi tiết ấy hợp với nơi đặt bàn thờ thế nào?", [
   ("Rất hợp", "Bạn thấy rất hợp với một bệnh viện.", None),
   ("Bất ngờ", "Bạn thấy bất ngờ.", None),
   ("Mình chưa biết", "Không sao, bàn thờ được vẽ cho nhà thờ trong một bệnh viện.", None),
 ], fb="Mọi loài hoa được vẽ đều là cây thuốc.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bàn thờ đặt trong bệnh viện, hoa trong bình đều là cây thuốc. Bạn nghĩ người bệnh nhìn bình hoa ấy sẽ cảm thấy gì?", [
   ("Được an ủi", "Bạn nghĩ họ thấy được an ủi.", None),
   ("Có hy vọng", "Bạn nghĩ họ thấy có hy vọng.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ thử tưởng tượng nhé.", None),
 ], fb="Bàn thờ vừa thiêng liêng vừa gần với đời sống bệnh viện.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Bó lúa vàng nằm ngang phía sau bình hoa. Bạn thấy bó lúa ấy gợi gì?", [
   ("Mùa màng", "Bạn thấy nó gợi mùa màng.", None),
   ("Bánh mì", "Bạn thấy nó gợi bánh mì.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn ngay sau bình gốm nhé.", None),
 ], fb="Lúa làm ra bánh, và bánh nhắc tới thánh lễ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Bình hoa, cốc thủy tinh, bó lúa được vẽ rất tỉ mỉ, ngang tầm mắt người xem. Bạn thấy họa sĩ đặt chúng ở phía trước để làm gì?", [
   ("Để người xem dừng lại", "Bạn thấy để người xem dừng lại nhìn.", None),
   ("Như một lễ vật", "Bạn thấy như một lễ vật dâng lên.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn xem chúng ở gần ai nhất nhé.", None),
 ], fb="Những đồ vật nhỏ ở đây đều mang nghĩa.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn tấm bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người đàn ông áo đen", "Bạn để ý người đàn ông áo đen quỳ.", q("Q2D.2_A")),
   ("Hai cậu bé", "Bạn để ý hai cậu bé quỳ phía trước.", q("Q2D.2_A")),
   ("Vị thánh áo xanh lá", "Bạn để ý vị thánh cao lớn áo xanh lá.", q("Q2D.2_B")),
   ("Phía xa", "Bạn để ý con đường phía xa sau lưng.", q("Q2D.2_C")),
 ], fb="Đây là gia đình người đặt vẽ."),
 "Q2D.2_A": Q("Mình đã phóng to tấm trái rồi đó: Tommaso Portinari áo đen quỳ chắp tay, mặt nghiêm trang; hai cậu con trai nhỏ áo đen tay đỏ quỳ phía trước; sau lưng là vị thánh áo choàng xanh lá cầm ngọn giáo và vị thánh cầm chuông nhỏ, chuỗi hạt. Bạn thấy gia đình ấy thế nào?", [
   ("Nghiêm trang", "Bạn thấy nghiêm trang.", None),
   ("Giàu có", "Bạn thấy giàu có.", None),
   ("Nhỏ bé", "Bạn thấy họ nhỏ bé bên các vị thánh.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so chiều cao người và thánh nhé.", None),
 ], fb="Ông là chủ ngân hàng nhà Medici ở Bruges.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi ai đặt vẽ", "C2")),
 "Q2D.3_A": Q("Các vị thánh to lớn hơn hẳn người trong gia đình. Bạn nghĩ vì sao họa sĩ vẽ to nhỏ khác nhau như vậy?", [
   ("Để thánh quan trọng hơn", "Bạn nghĩ để cho thấy thánh quan trọng hơn.", None),
   ("Để thánh che chở", "Bạn nghĩ để các thánh như đang che chở.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Các thánh bổn mạng đứng sau như người đỡ đầu.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi những người ở hai cánh là ai", "C3")),
 "Q2D.4_A": Q("Nếu bạn là một trong hai cậu bé quỳ trước bàn thờ lớn ấy, bạn nghĩ mình sẽ cảm thấy gì?", [
   ("Tự hào", "Bạn sẽ thấy tự hào.", None),
   ("Mỏi chân", "Bạn sẽ thấy mỏi chân.", None),
   ("Nghiêm trang", "Bạn sẽ thấy phải nghiêm trang.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào nhân vật là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Mỗi người trong gia đình có một vị thánh đứng sau, cầm một vật riêng: ngọn giáo, chuông, bình dầu thơm, cuốn sách. Bạn thấy những vật ấy giúp gì cho người xem?", [
   ("Nhận ra vị thánh", "Bạn thấy chúng giúp nhận ra vị thánh.", None),
   ("Kể chuyện", "Bạn thấy chúng kể chuyện về các thánh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó là cách người xưa nhận ra các thánh.", None),
 ], fb="Mỗi vị thánh mang một vật như dấu hiệu riêng.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Người đặt vẽ cho cả nhà mình vào bàn thờ, quỳ cạnh các thánh. Bạn thấy điều đó thế nào?", [
   ("Sùng đạo", "Bạn thấy đó là lòng sùng đạo.", None),
   ("Phô trương", "Bạn thấy hơi phô trương.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
 ], fb="Kích thước và họa sĩ được chọn là lời khẳng định sự giàu có.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Phía xa sau lưng gia đình là một con đường đồi có hai người nhỏ xíu đang đi. Bạn đoán đó là ai?", [
   ("Giuse và Đức Mẹ", "Bạn đoán là Giuse và Đức Mẹ.", None),
   ("Người hành hương", "Bạn đoán là người hành hương.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc trên bên trái tấm trái nhé.", None),
 ], fb="Đó là Giuse và Đức Mẹ trên đường tới Bêlem.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi phía xa vẽ gì", "C6")),
 "Q2D.3_C": Q("Cảnh nhỏ phía xa xảy ra trước cảnh Giáng Sinh ở giữa. Bạn thấy đặt quá khứ ở xa, hiện tại ở gần tạo cảm giác gì?", [
   ("Như một hành trình", "Bạn thấy như một hành trình.", None),
   ("Như ký ức", "Bạn thấy như ký ức.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn cảnh xa ở tấm phải nhé.", None),
 ], fb="Ba tấm cùng kể một hành trình về Bêlem.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả ba tấm nhé. Bạn thấy kích thước các nhân vật thế nào?", [
   ("To nhỏ khác nhau", "Bạn thấy to nhỏ khác nhau.", None),
   ("Thánh to nhất", "Bạn thấy các thánh to nhất.", None),
   ("Thiên thần nhỏ nhất", "Bạn thấy thiên thần nhỏ nhất.", None),
   ("Mình không chắc", "Không sao, bạn thử so Thánh Giuse với thiên thần bên dưới nhé.", None),
 ], fb="Kích thước các nhân vật ở đây không theo đúng khoảng cách.", d=q("Q2E.2")),
 "Q2E.2": Q("Bàn thờ thường đóng lại; mặt ngoài vẽ cảnh Truyền tin một màu xám, giả như tượng. Bạn thấy lúc mở ra, người xem sẽ cảm thấy gì?", [
   ("Ngỡ ngàng", "Bạn thấy họ sẽ ngỡ ngàng.", None),
   ("Như mở quà", "Bạn thấy như mở một món quà.", None),
   ("Háo hức", "Bạn thấy họ sẽ háo hức.", None),
 ], fb="Mặt ngoài xám làm màu sắc bên trong càng rực rỡ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi mặt ngoài vẽ gì", "C10")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng bỏ bình hoa và bó lúa ở phía trước đi. Bạn thấy tấm giữa sẽ khác đi thế nào?", [
   ("Trống trải", "Bạn thấy trống trải.", None),
   ("Mất một lớp nghĩa", "Bạn thấy mất một lớp nghĩa.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại khoảng đất phía trước nhé.", None),
 ], fb="Bình hoa nối người xem với Hài Nhi.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Quanh Hài Nhi", "Bạn thấy quanh Hài Nhi sáng nhất.", q("Q2E.3_A")),
   ("Áo trắng thiên thần", "Bạn thấy áo trắng thiên thần sáng nhất.", q("Q2E.3_B")),
   ("Trời phía xa", "Bạn thấy bầu trời phía xa sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_A")),
 ], fb="Ánh sáng ở đây vừa tự nhiên vừa thiêng liêng.", _light_entry=True),
 "Q2E.3_A": Q("Quanh Hài Nhi là vầng tia sáng vàng mảnh. Bạn thấy ánh sáng ấy đến từ đâu?", [
   ("Từ chính Hài Nhi", "Bạn thấy nó tỏa ra từ chính Hài Nhi.", None),
   ("Từ trời", "Bạn thấy nó đến từ trời.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn những tia sáng quanh Hài Nhi nhé.", None),
 ], fb="Hài Nhi như chính là nguồn sáng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Áo trắng của thiên thần quỳ phía trước sáng rực. Bạn thấy màu trắng ấy dẫn mắt bạn đi đâu?", [
   ("Về Hài Nhi", "Bạn thấy nó dẫn mắt về Hài Nhi.", None),
   ("Về bình hoa", "Bạn thấy nó dẫn mắt về bình hoa.", None),
   ("Đi khắp tranh", "Bạn thấy nó dẫn mắt đi khắp tranh.", None),
 ], fb="Những mảng trắng như những điểm dừng cho mắt.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Trời phía xa sáng nhạt, cây trơ cành như mùa đông. Bạn thấy khung cảnh ấy hợp với đêm Giáng Sinh thế nào?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Như một buổi sớm", "Bạn thấy như một buổi sớm lạnh.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn hàng cây tấm phải nhé.", None),
 ], fb="Cây trơ cành ở tấm phải gợi một mùa đông lạnh.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to dưới chân Thánh Giuse rồi đó: một chiếc guốc gỗ quai đen nằm một mình trên nền đất, cạnh vạt áo đỏ của Thánh Giuse và áo trắng của thiên thần. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Sự giản dị", "Bạn thấy nó thêm sự giản dị.", None),
   ("Một ý nghĩa ẩn", "Bạn đoán nó có một ý nghĩa ẩn.", None),
   ("Sự tỉ mỉ", "Bạn thấy sự tỉ mỉ của họa sĩ.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc dưới bên trái tấm giữa nhé.", None),
 ], fb="Người ta cởi giày khi bước vào nơi thánh.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi chiếc guốc dưới đất là gì", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Ba người chăn cừu nghèo và một chủ ngân hàng giàu có cùng quỳ trước Hài Nhi. Bạn thấy hai nhóm ấy khác và giống nhau ở đâu?",
   "Nếu đổi chỗ, cho gia đình Portinari đứng sát Hài Nhi và mục đồng ra cánh, bạn nghĩ bức tranh sẽ nói điều gì khác?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Mục đồng thô mộc, thiên thần thanh tú, cùng quỳ quanh Hài Nhi. Bạn thấy sự tương phản ấy làm gì cho tấm giữa?",
   "Nếu mục đồng cũng được vẽ đẹp đẽ như thiên thần, bạn có còn tin vào cảnh ấy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Hài Nhi nằm trên đất, bình hoa nhắc tới Khổ nạn đặt ngay phía trước. Bạn thấy khởi đầu và kết thúc gặp nhau thế nào?",
   "Nếu bình hoa được thay bằng một giỏ trái cây, bạn nghĩ ý nghĩa tấm giữa có đổi không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bình hoa là cây thuốc, người đặt vẽ là hậu duệ người lập bệnh viện. Bạn thấy bàn thờ nói gì về nơi nó được treo?",
   "Nếu bàn thờ được đặt ở một cung điện chứ không phải bệnh viện, bạn nghĩ bình hoa có còn ý nghĩa như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Hài Nhi nhỏ nhất mà sáng nhất, các thánh to nhất mà đứng ở hai cánh. Bạn thấy họa sĩ dùng kích thước và ánh sáng thế nào?",
   "Nếu Hài Nhi được vẽ to bằng thiên thần, bạn nghĩ cảm giác của tấm giữa sẽ đổi ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Mục đồng xuất hiện hai lần, ở xa và ở gần. Bạn thấy cách kể ấy làm tấm giữa giống điều gì?",
   "Nếu bỏ cảnh nhỏ phía xa đi, bạn có còn biết các mục đồng từ đâu đến không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bàn thờ là gì?", [
   ("Kính cẩn", "Bạn thấy sự kính cẩn.", q("Q3A.2_A")),
   ("Lặng lẽ", "Bạn thấy sự lặng lẽ.", q("Q3A.2_B")),
   ("Giản dị", "Bạn thấy sự giản dị.", q("Q3A.2_C")),
   ("Vui mừng", "Bạn thấy niềm vui mừng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy kính cẩn, giản dị, vui mừng cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự kính cẩn hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở những người quỳ", "Bạn thấy nó ở mọi người đang quỳ.", None),
   ("Ở đôi tay chắp", "Bạn thấy nó ở những đôi tay chắp.", None),
   ("Ở chiếc guốc bỏ lại", "Bạn thấy nó ở chiếc guốc bị bỏ lại.", None),
 ], fb="Gần như ai trong tranh cũng đang quỳ.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự lặng lẽ ấy làm bạn thấy thế nào?", [
   ("Bình yên", "Bạn thấy bình yên.", None),
   ("Muốn nói khẽ", "Bạn thấy muốn nói khẽ.", None),
   ("Hơi lạnh", "Bạn thấy hơi lạnh.", None),
 ], fb="Không ai trong tranh đang nói.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự lặng lẽ rõ hơn. Đó là chi tiết nào?", [
   ("Khoảng đất trống", "Bạn chọn khoảng đất trống quanh Hài Nhi.", q("Q3A.4")),
   ("Cây trơ cành", "Bạn chọn hàng cây trơ cành phía xa.", q("Q3A.4")),
   ("Người giàu, người nghèo", "Bạn chọn ý nghĩ người giàu, người nghèo cùng quỳ; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự giản dị rõ nhất ở đâu, theo bạn?", [
   ("Ở Hài Nhi trên đất", "Bạn thấy nó ở Hài Nhi nằm trên đất.", None),
   ("Ở chuồng đổ nát", "Bạn thấy nó ở cái chuồng đổ nát.", None),
   ("Ở mục đồng", "Bạn thấy nó ở những người chăn cừu.", None),
 ], fb="Sự giản dị đứng cạnh sự giàu có của người đặt vẽ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Niềm vui mừng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở mục đồng dang tay", "Bạn thấy nó ở người chăn cừu dang tay.", None),
   ("Ở thiên thần bay", "Bạn thấy nó ở thiên thần bay trên cao.", None),
   ("Ở bình hoa", "Bạn thấy nó ở bình hoa tươi.", None),
 ], fb="Niềm vui ở đây kín đáo, không ồn ào.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ nghiêm sang vui", "Bạn thấy từ nghiêm trang sang vui mừng.", None),
   ("Như một vòng tròn", "Bạn thấy như một vòng tròn quanh Hài Nhi.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải nhé.", None),
 ], fb="Mọi ánh mắt đều hướng về Hài Nhi.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về tấm giữa nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bàn thờ.", b("BRANCH_3B")),
   ("Giàu và nghèo", "Bạn chọn nghĩ về người giàu và người nghèo trong tranh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bàn thờ đầy biểu tượng ẩn: hoa, lúa, bò, lừa, guốc, nhà đổ. Bạn thấy biết những ý nghĩa ấy làm bức tranh đẹp hơn hay khó gần hơn?", [
   ("Đẹp hơn", "Bạn thấy đẹp hơn.", None),
   ("Khó gần hơn", "Bạn thấy khó gần hơn.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bức tranh vẫn đẹp dù chưa biết hết ý nghĩa.", None),
 ], fb="Đây được cho là một trong những cảnh Giáng Sinh có biểu tượng phức tạp nhất thế kỷ 15.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bàn thờ này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự kính cẩn.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ đọc được nhiều biểu tượng hơn.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý mục đồng, người để ý bình hoa, người để ý chiếc guốc.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trong nhà thờ của một bệnh viện, trước bàn thờ vừa mở ra ngày lễ. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người bệnh", "Bạn thấy mình như một người bệnh đến cầu nguyện.", q("Q3B.2_A")),
   ("Như một mục đồng", "Bạn thấy mình như một mục đồng vừa đến.", q("Q3B.2_B")),
   ("Như khách quý", "Bạn thấy mình như khách quý của nhà Portinari.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người bệnh đứng trước bàn thờ, bạn sẽ nhìn vào đâu lâu nhất?", [
   ("Hài Nhi", "Bạn sẽ nhìn Hài Nhi.", None),
   ("Bình hoa thuốc", "Bạn sẽ nhìn bình hoa thuốc.", None),
   ("Đức Mẹ", "Bạn sẽ nhìn Đức Mẹ.", None),
 ], fb="Bàn thờ được làm cho một nơi chăm sóc người bệnh.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn là mục đồng thứ tư vừa đến, bạn sẽ đứng ở đâu?", [
   ("Sau ba người kia", "Bạn sẽ đứng sau ba người kia.", None),
   ("Gần Hài Nhi hơn", "Bạn sẽ chen lại gần Hài Nhi hơn.", None),
   ("Ở xa nhìn vào", "Bạn sẽ đứng xa nhìn vào.", None),
 ], fb="Mục đồng là những người đầu tiên được báo tin.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn là khách quý của nhà Portinari, bạn nghĩ mình sẽ khen điều gì đầu tiên?", [
   ("Kích thước", "Bạn sẽ khen kích thước bàn thờ.", None),
   ("Gia đình trong tranh", "Bạn sẽ khen chân dung gia đình.", None),
   ("Mục đồng chân thực", "Bạn sẽ khen những mục đồng chân thực.", None),
 ], fb="Bàn thờ cũng là cách khẳng định vị thế của gia đình.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con bò sau cây cột quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ta nhận ra rồi", "Bạn nghe con bò nói nó đã nhận ra.", None),
   ("Hãy nhìn kỹ", "Bạn nghe con bò bảo hãy nhìn kỹ.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, một con bò thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một con vật cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Khi bàn thờ tới Florence, các họa sĩ Ý đều đến xem và học theo. Bạn nghĩ họ đứng trước nó sẽ chú ý điều gì nhất?", [
   ("Mục đồng", "Bạn nghĩ họ chú ý mục đồng.", None),
   ("Sơn dầu", "Bạn nghĩ họ chú ý màu sơn dầu.", None),
   ("Chi tiết nhỏ", "Bạn nghĩ họ chú ý những chi tiết nhỏ.", None),
 ], fb="Domenico Ghirlandaio đã học theo cách vẽ mục đồng.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi vì sao người Ý ngưỡng mộ bức tranh", "C4")),
}

B3C = {
 "Q3C.1": Q("Một chủ ngân hàng giàu có và những người chăn cừu nghèo cùng quỳ trước Hài Nhi. Bạn thấy bàn thờ nói gì về giàu và nghèo?", [
   ("Trước Chúa ai cũng như nhau", "Bạn thấy trước Chúa ai cũng như nhau.", q("Q3C.2_A")),
   ("Người nghèo được gần hơn", "Bạn thấy người nghèo được đứng gần hơn.", q("Q3C.2_B")),
   ("Người giàu vẫn nổi bật", "Bạn thấy người giàu vẫn nổi bật.", q("Q3C.2_C")),
 ], fb="Mục đồng ở ngay cạnh Hài Nhi, gia đình Portinari ở hai cánh."),
 "Q3C.2_A": Q("Nhớ lại một lúc bạn thấy mọi người, dù khác nhau, cùng chung một cảm xúc. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra có những khoảnh khắc làm mọi người ngang nhau.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, người giàu vẫn tài trợ bệnh viện, bảo tàng và ghi tên mình lên đó. Bạn thấy bàn thờ có còn nói được với thời nay không?", [
   ("Có, rất hợp", "Bạn thấy rất hợp với thời nay.", None),
   ("Một phần", "Bạn thấy hợp một phần.", None),
   ("Không", "Bạn thấy không còn hợp.", None),
 ], fb="Làm việc thiện và để lại tên tuổi vẫn đi cùng nhau.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Gia đình Portinari được vẽ rất lớn, có thánh đứng sau. Bạn thấy họ đang khiêm nhường hay đang khẳng định mình?", [
   ("Khiêm nhường", "Bạn thấy họ khiêm nhường quỳ.", None),
   ("Khẳng định mình", "Bạn thấy họ đang khẳng định mình.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có lẽ là cả hai.", None),
 ], fb="Lòng sùng kính và sự giàu sang cùng có mặt.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bàn thờ như câu chuyện về giàu và nghèo. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bàn thờ như câu chuyện về giàu và nghèo. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bàn thờ có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bàn thờ gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại mục đồng", "Bạn muốn nhìn lại mục đồng, mình cùng quay về ba người chăn cừu nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ai đặt vẽ?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Những người ở hai cánh?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Vì sao Hài Nhi nằm trên đất?", "", q("Q3D.2_C"), {"context": ["C5", "C7"]}),
   ("Mục đồng và họa sĩ Ý?", "", q("Q3D.2_D"), {"context": ["C4", "C6"]}),
   ("Bò, lừa và chiếc guốc?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Ý nghĩa bình hoa?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Mặt ngoài bàn thờ?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Hugo van der Goes vẽ ở xứ Flanders cho Tommaso Portinari, chủ ngân hàng nhà Medici ở Bruges, để đặt trong bệnh viện do tổ tiên ông lập ở Florence. Biết vậy, bạn nhìn bàn thờ khác đi không?", [
   ("Có, thấy chuyến đi xa", "Bạn thấy chuyến đi xa của bàn thờ từ Flanders sang Ý.", S4),
   ("Có, thấy niềm tự hào gia đình", "Bạn thấy niềm tự hào của một gia đình.", S4),
   ("Không khác lắm", "Bạn thấy bàn thờ vẫn đứng vững một mình.", S4),
 ], fb="Biết ai đặt vẽ giúp mình đọc ra những dấu hiệu nhỏ."),
 "Q3D.2_B": Q("Tommaso cùng hai con trai ở tấm trái, vợ và con gái ở tấm phải; mỗi người có thánh bổn mạng: Tôma cầm giáo, Antôn cầm chuông, Mađalêna cầm bình dầu, Margarita với con rồng. Bạn có muốn nhìn lại gia đình ấy không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về tấm trái nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Hài Nhi nằm trên đất trong vầng sáng, có lẽ theo thị kiến của Thánh Bridget; thiên thần mặc áo lễ, cùng bó lúa nhắc tới Thánh Thể. Bạn có muốn nhìn lại Đức Mẹ và Hài Nhi không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về giữa tấm giữa nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Mỗi chi tiết quanh Hài Nhi đều mang nghĩa."),
 "Q3D.2_D": Q("Mục đồng chân thực đã làm họa sĩ Ý ngưỡng mộ và học theo; ở xa, họ xuất hiện thêm một lần lúc nghe thiên thần báo tin. Bạn có muốn nhìn lại các mục đồng không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về ba người chăn cừu nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Những gương mặt thô mộc ấy đã đi vào hội họa Ý."),
 "Q3D.2_E": Q("Bò ngẩng đầu nhận ra Chúa, lừa cúi đầu; nhà đổ nát là thời cũ khép lại; chiếc guốc cho biết đây là đất thánh. Bạn thấy chi tiết nào đáng nhớ nhất?", [
   ("Con bò, con lừa", "Bạn thấy con bò, con lừa đáng nhớ nhất.", None),
   ("Nhà đổ nát", "Bạn thấy nhà đổ nát đáng nhớ nhất.", None),
   ("Chiếc guốc", "Bạn thấy chiếc guốc đáng nhớ nhất.", None),
 ], fb="Những chi tiết nhỏ mang cả một câu chuyện lớn.", d=S4),
 "Q3D.2_F": Q("Hoa ly, diên vĩ là Khổ nạn, hoa tím là khiêm nhường, ba bông cẩm chướng là ba cây đinh, hoa bồ câu là Chúa Thánh Thần; tất cả đều là cây thuốc trong bình đựng thuốc. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Ba bông cẩm chướng", "Bạn thấy ba bông cẩm chướng đáng nhớ nhất.", S4),
   ("Bình đựng thuốc", "Bạn thấy chiếc bình đựng thuốc đáng nhớ nhất.", S4),
   ("Hoa nào cũng là thuốc", "Bạn thấy việc hoa nào cũng là thuốc đáng nhớ nhất.", S4),
 ], fb="Bình hoa nối cảnh thiêng với đời sống bệnh viện."),
 "Q3D.2_G": Q("Mặt ngoài vẽ cảnh Truyền tin một màu xám, giả như tượng đứng trong hốc tường; bàn thờ chỉ mở vào ngày lễ. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Tượng vẽ bằng màu", "Bạn thấy 'tượng' vẽ bằng màu đáng nhớ nhất.", S4),
   ("Chỉ mở ngày lễ", "Bạn thấy việc chỉ mở vào ngày lễ đáng nhớ nhất.", S4),
   ("Truyền tin rồi Giáng Sinh", "Bạn thấy thứ tự Truyền tin rồi Giáng Sinh đáng nhớ nhất.", S4),
 ], fb="Đóng là Truyền tin, mở là Giáng Sinh: câu chuyện đi tiếp khi mở bàn thờ."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bàn thờ. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bàn thờ qua mắt ai?", [
   ("Qua mắt Tommaso", "Bạn nhìn từ người đặt vẽ: một món quà cho thành phố quê nhà.", None),
   ("Qua mắt ông mục đồng hói", "Bạn nhìn từ người chăn cừu: một người nghèo được gọi tới.", None),
   ("Qua mắt Thánh Giuse", "Bạn nhìn từ Thánh Giuse: đứng lặng sau Đức Mẹ.", None),
   ("Qua mắt một họa sĩ Ý", "Bạn nhìn từ một họa sĩ Florence: lần đầu thấy cách vẽ ấy.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bàn thờ qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước cảnh lặng lẽ ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn ba người chăn cừu mặt sạm nắng, tay thô, chen nhau trước Hài Nhi.",
  "Bạn đã để ý Hài Nhi nằm trên đất trong vầng sáng vàng, Đức Mẹ áo xanh quỳ cúi nhìn.",
  "Bạn nhớ bình hoa ly, diên vĩ, cẩm chướng và bó lúa ở phía trước.",
  "Bạn đã nhìn gia đình Portinari quỳ ở hai cánh, các thánh bổn mạng đứng sau.",
  "Bạn nhớ chiếc guốc bỏ lại dưới chân Thánh Giuse, dấu hiệu của đất thánh.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
