"""Kịch bản Socratic: Người cho vay tiền và vợ (Quinten Massys).
Chạy: python content/paintings/moneylender-and-his-wife/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

FR = "Wikipedia (fr): Le Prêteur et sa Femme"
NL = "Wikipedia (nl): De geldwisselaar en zijn vrouw"
L = "Musée du Louvre: Le Prêteur et sa femme (INV 1444)"
BRIEF = {
 "title_vi": "Người cho vay tiền và vợ", "artist_vi": "Quinten Massys", "painting_type": "figure",
 "figure_terms": "người chồng cân vàng, người vợ với cuốn sách kinh, tấm gương lồi và đống tiền vàng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người chồng cân vàng", "short": "Người chồng",
   "keywords": ["người chồng", "chiếc cân", "cân vàng", "mũ đen", "chăm chú", "đồng vàng"]},
  {"id": "BRANCH_2B", "title": "Người vợ và cuốn sách", "short": "Người vợ",
   "keywords": ["người vợ", "sách kinh", "đức mẹ", "ánh mắt", "áo đỏ", "lật trang"]},
  {"id": "BRANCH_2C", "title": "Tấm gương lồi", "short": "Tấm gương",
   "keywords": ["tấm gương", "gương lồi", "cửa sổ", "mũ đỏ", "người thứ ba", "khách hàng"]},
  {"id": "BRANCH_2D", "title": "Đống tiền vàng", "short": "Tiền vàng",
   "keywords": ["tiền vàng", "ngọc trai", "nhẫn", "quả cân", "cốc pha lê", "nhiều nước"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự chăm chú, lơ đãng và lặng lẽ trong một cửa hàng đổi tiền"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng đúng chỗ người khách phản chiếu trong gương"},
                 "BRANCH_3C": {"title": "Tiền bạc và lương tâm", "focus": "ranh giới giữa làm ăn trung thực và lòng tham"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": FR + "; " + L,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "massys", "louvre", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Quinten Massys, họa sĩ thành viên phường hội họa sĩ Antwerp từ năm 1491, ký tên và ghi năm trên cuộn giấy da ở kệ trên: 'Quentin Metsys / Schilder 1514'. Cạnh chữ ký là một hình như cây thập giá làm từ búa và đe, có lẽ nhắc nghề thợ rèn đầu tiên của ông. Tranh sơn dầu trên gỗ sồi, 70,5 × 67 cm, được Louvre mua năm 1806 và nay ở Bảo tàng Louvre, Paris."},
  {"code": "C2", "topic": "Antwerp, thành phố của thương nhân", "source": FR + "; " + "Wikipedia (en): The Money Changer and His Wife",
   "keywords": ["antwerp", "hải cảng", "thương nhân", "đổi tiền", "cho vay", "thị dân"],
   "trigger_condition": "Hỏi bức tranh vẽ ở đâu, vì sao có nghề đổi tiền",
   "content": "Antwerp và Bruges xứ Flanders là những trung tâm buôn bán lớn, nơi thương nhân và chủ ngân hàng khắp châu Âu gặp nhau. Khi thương mại quốc tế ở hải cảng Antwerp tăng mạnh, người ta rất cần người đổi tiền và cho vay. Hai vợ chồng trong tranh không ăn mặc như quý tộc mà như những thị dân khá giả của Antwerp."},
  {"code": "C3", "topic": "Cho vay hay đổi tiền? Cân để làm gì?", "source": FR,
   "keywords": ["cho vay", "đổi tiền", "cân tiểu ly", "tiền nhiều nước", "cắt rìa", "trọng lượng vàng"],
   "trigger_condition": "Hỏi người chồng đang làm gì, đây là người cho vay hay người đổi tiền",
   "content": "Không rõ người chồng đang cho vay hay đổi tiền, vì thế tranh có nhiều tên gọi. Trước mặt ông là đống tiền vàng của nhiều nước, nhiều thời: đồng sequin thành Venice, đồng écu của Pháp có ba bông huệ, đồng augustale của hoàng đế Frederick II. Thời ấy, giá trị đồng tiền tính theo trọng lượng vàng; người ta cân từng đồng để biết giá thật, và để phát hiện những đồng bị cắt rìa lấy bớt vàng. Hộp quả cân lồng nhau mở sẵn bên cạnh."},
  {"code": "C4", "topic": "Hai vợ chồng: đối xứng và đối lập", "source": FR,
   "keywords": ["đối xứng", "đối lập", "màu đỏ", "xanh xám", "cử chỉ giống nhau", "viền lông"],
   "trigger_condition": "Hỏi về bố cục, hai vợ chồng",
   "content": "Bức tranh đối xứng rõ hai bên một trục giữa: hai vợ chồng cùng nghiêng người về phía nhau. Áo xanh xám và mũ xanh lá của chồng đối với áo đỏ của vợ; cùng màu ấy lặp lại, thu nhỏ, trong những ô kính màu phản chiếu ở tấm gương. Hai người cũng giống nhau ở áo viền lông, nhẫn, và cử chỉ: tay trái chồng nhón chiếc cân, tay trái vợ nhón trang sách; tay phải chồng cầm đồng vàng, tay phải vợ giữ khóa sách."},
  {"code": "C5", "topic": "Chiếc cân và cuốn sách kinh", "source": FR + "; " + NL,
   "keywords": ["chiếc cân", "sách kinh", "đức mẹ và hài nhi", "lơ đãng", "cân linh hồn", "sách lêvi"],
   "trigger_condition": "Hỏi vì sao người vợ nhìn sang đống tiền, bức tranh muốn răn điều gì",
   "content": "Chiếc cân thuộc thế giới vật chất, cuốn sách kinh có hình Đức Mẹ và Hài Nhi thuộc thế giới tâm linh. Người vợ lại rời mắt khỏi sách, nhìn sang chiếc cân và đống vàng: của cải làm người ta xao lãng việc đạo. Chiếc cân có thể gợi việc cân linh hồn trong ngày Phán xét. Khung tranh gốc (nay đã mất) từng có câu Latinh từ sách Lêvi 19:36, được chép lại năm 1658: 'Hãy để cán cân công bằng và quả cân đúng'."},
  {"code": "C6", "topic": "Những đồ vật trên kệ", "source": FR + "; " + NL,
   "keywords": ["kệ", "nến tắt", "bình nước", "quả táo", "chuỗi hạt", "chiếc cân thứ hai"],
   "trigger_condition": "Hỏi các đồ vật trên kệ có ý nghĩa gì",
   "content": "Kệ phía sau là một bức tĩnh vật mang nghĩa biểu tượng. Kệ dưới: một hộp đóng kín (sự thánh thiêng ẩn giấu) và một cây nến tắt (sự phù phiếm, cái chết). Kệ trên: bình thủy tinh đựng nước (ánh sáng xuyên qua mà không làm vỡ, gợi sự trinh khiết của Đức Mẹ), chuỗi hạt thủy tinh, chiếc cân thứ hai (có thể gợi cán cân Phán xét), một quả táo (có lẽ gợi tội của Eva), giấy tờ, sổ sách và cuộn giấy da có chữ ký họa sĩ."},
  {"code": "C7", "topic": "Tấm gương lồi và người thứ ba", "source": FR + "; " + NL,
   "keywords": ["gương lồi", "cửa sổ", "mũ đỏ", "khách hàng", "tháp chuông", "người xem"],
   "trigger_condition": "Hỏi trong tấm gương có ai",
   "content": "Tấm gương lồi trên bàn phản chiếu một khung cửa sổ có hai ô kính màu đỏ và xanh; ngoài kia là ngọn tháp chuông kiểu Gothic. Bên cửa sổ, một người đội mũ đỏ ngồi, tay tựa vào chân khung cửa hình chữ thập; có lẽ đó là khách hàng đang đợi. Gương cho thấy khoảng không phía trước bức tranh, chính là chỗ người xem đứng: người xem cũng như một khách hàng."},
  {"code": "C8", "topic": "Lời răn hay sự cân bằng?", "source": NL, "certainty": "contested",
   "keywords": ["lời răn", "lòng tham", "cân bằng", "erasmus", "pieter gillis", "quà cưới"],
   "trigger_condition": "Hỏi bức tranh muốn nói gì",
   "content": "Cách đọc quen thuộc: lòng mộ đạo của người vợ đối lập với lòng tham của người chồng, và cây nến tắt nhắc rằng đời người ngắn ngủi. Nhưng hai nhân vật được vẽ rất đàng hoàng, nên có nhà nghiên cứu thấy đây là thông điệp về sự cân bằng giữa lợi nhuận và lời cầu nguyện, hợp với đạo đức thị dân ở Antwerp. Massys là bạn của các học giả nhân văn Erasmus và Pieter Gillis; nhà nghiên cứu Joanna Woodall còn cho rằng bức tranh có thể là quà cưới cho Gillis năm 1514."},
  {"code": "C9", "topic": "Dư âm của Jan van Eyck", "source": FR + "; " + NL,
   "keywords": ["van eyck", "arnolfini", "panofsky", "petrus christus", "trang phục cũ"],
   "trigger_condition": "Hỏi bức tranh chịu ảnh hưởng của ai",
   "content": "Phong cách bức tranh gợi tới Jan van Eyck, nhất là bức 'Vợ chồng Arnolfini', dù đây không phải chân dung. Erwin Panofsky cho rằng Massys đã dựng lại một bức tranh đã mất của Van Eyck, vẽ một chủ nhân ngồi tính sổ với người làm, dựa vào trang phục cũ hơn thời đại và căn phòng giống bức 'Thánh Giêrônimô trong phòng làm việc'. Theo ông, tấm gương lồi lấy ý từ bức 'Người thợ kim hoàn' của Petrus Christus, học trò của Van Eyck."},
  {"code": "C10", "topic": "Một đề tài được học theo", "source": NL + "; " + FR,
   "keywords": ["ảnh hưởng", "reymerswaele", "vermeer", "người cân vàng", "georges perec", "học theo"],
   "trigger_condition": "Hỏi bức tranh ảnh hưởng ra sao",
   "content": "Đây là bức tranh đầu tiên vẽ người đổi tiền, và được học theo nhiều đến mức thành một đề tài: Marinus van Reymerswaele vẽ nhiều phiên bản; rồi 'Người cân vàng' của Gerard Dou, Salomon Koninck, và 'Người phụ nữ cầm cân' của Vermeer. Khoảng năm 1628, Willem van Haecht vẽ bức tranh này trong phòng sưu tập của Cornelis van der Geest. Nhà văn Georges Perec nhắc tới nó mười lần trong tiểu thuyết 'Đời sống, cách dùng' (1978)."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Người chồng đang làm gì?",
                     "Trong tấm gương có ai?", "Bức tranh muốn răn điều gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: hai vợ chồng ngồi sau chiếc bàn phủ dạ xanh, người chồng cân vàng, người vợ cầm sách, phía sau là kệ đầy đồ vật. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Chăm chú", "Bạn thấy sự chăm chú.", q("Q1.1_A")),
   ("Yên tĩnh", "Bạn thấy sự yên tĩnh.", q("Q1.1_B")),
   ("Giàu có", "Bạn thấy sự giàu có.", q("Q1.1_C")),
   ("Hơi căng thẳng", "Bạn thấy có chút căng thẳng.", q("Q1.1_D")),
   ("Tò mò", "Bạn tò mò về những đồ vật.", q("Q1.1_E")),
   ("Thân quen", "Bạn thấy như một cảnh đời thường.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự chăm chú ấy rõ nhất ở đâu, theo bạn?", [
   ("Ánh mắt người chồng", "Bạn thấy nó ở ánh mắt người chồng.", b("BRANCH_2A")),
   ("Ánh mắt người vợ", "Bạn thấy nó ở ánh mắt người vợ.", b("BRANCH_2B")),
   ("Cả hai cùng nhìn", "Bạn thấy cả hai cùng nhìn về một chỗ.", b("BRANCH_2E"), CL),
   ("Bàn tay nhón vàng", "Bạn thấy nó ở bàn tay nhón đồng vàng.", b("BRANCH_2D")),
 ], fb="Mình cùng xem họ chăm chú vào điều gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự yên tĩnh ấy đến từ đâu, theo bạn?", [
   ("Căn phòng kín", "Bạn thấy nó từ căn phòng kín.", b("BRANCH_2E"), CL),
   ("Trang sách", "Bạn thấy nó ở trang sách đang lật.", b("BRANCH_2B")),
   ("Người ngồi đọc", "Bạn thấy nó ở người ngồi đọc trong gương.", b("BRANCH_2C")),
   ("Gương mặt cúi", "Bạn thấy nó ở gương mặt cúi của người chồng.", b("BRANCH_2A")),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự giàu có ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ngọc trai", "Bạn thấy nó ở túi ngọc trai.", b("BRANCH_2D")),
   ("Áo viền lông", "Bạn thấy nó ở áo viền lông của hai người.", b("BRANCH_2E"), CL),
   ("Cuốn sách đẹp", "Bạn thấy nó ở cuốn sách kinh trang trí đẹp.", b("BRANCH_2B")),
   ("Chiếc cân", "Bạn thấy nó ở chiếc cân trong tay người chồng.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn gần những món đồ quý ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự căng thẳng ấy đến từ đâu, theo bạn?", [
   ("Ánh mắt liếc", "Bạn thấy nó từ ánh mắt liếc của người vợ.", b("BRANCH_2B")),
   ("Người ngoài cửa", "Bạn thấy nó từ người lạ phản chiếu trong gương.", b("BRANCH_2C")),
   ("Chiếc cân chênh", "Bạn thấy nó từ chiếc cân đang chênh.", b("BRANCH_2A")),
   ("Quá nhiều đồ", "Bạn thấy nó từ quá nhiều đồ quanh hai người.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nguồn của sự căng thẳng ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Bạn tò mò về đồ vật nào trước?", [
   ("Tấm gương tròn", "Bạn tò mò về tấm gương tròn trên bàn.", b("BRANCH_2C")),
   ("Cốc pha lê", "Bạn tò mò về chiếc cốc pha lê có nắp.", b("BRANCH_2D")),
   ("Đồ trên kệ", "Bạn tò mò về những đồ trên kệ.", b("BRANCH_2E"), CL),
   ("Hình trong sách", "Bạn tò mò về bức hình trong sách.", b("BRANCH_2B")),
 ], fb="Mỗi đồ vật ở đây đều có thể mang một ý nghĩa.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác đời thường ấy đến từ đâu, theo bạn?", [
   ("Một ngày làm việc", "Bạn thấy như một ngày làm việc bình thường.", b("BRANCH_2A")),
   ("Hai người bên nhau", "Bạn thấy hai vợ chồng ngồi bên nhau.", b("BRANCH_2B")),
   ("Người qua lại", "Bạn thấy người qua lại ngoài cửa.", b("BRANCH_2E"), CL),
   ("Khách đang đợi", "Bạn thấy người khách đang đợi trong gương.", b("BRANCH_2C")),
 ], fb="Thoạt nhìn đây là cảnh đời thường; mình cùng xem có gì sâu hơn nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người chồng", "Bạn chọn người chồng, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Người vợ", "Bạn chọn người vợ, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Tấm gương", "Bạn chọn tấm gương lồi, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Tiền vàng", "Bạn chọn đống tiền vàng, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bức tranh và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người chồng nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mũ đen lớn", "Bạn để ý chiếc mũ đen lớn.", q("Q2A.2_A")),
   ("Chiếc cân nhỏ", "Bạn để ý chiếc cân nhỏ trong tay.", q("Q2A.2_A")),
   ("Đôi mắt cúi", "Bạn để ý đôi mắt cúi chăm chú.", q("Q2A.2_B")),
   ("Hộp quả cân", "Bạn để ý hộp quả cân đồng trên bàn.", q("Q2A.2_C")),
 ], fb="Người chồng hoàn toàn chìm vào việc cân."),
 "Q2A.2_A": Q("Mình đã phóng to người chồng rồi đó: ông đội mũ vải đen lớn, mặt cúi, mắt chăm chú; ngón tay kẹp sợi dây của chiếc cân tí hon, đĩa cân lơ lửng trước ngực; áo xanh xám, cổ áo viền lông nâu. Bạn thấy ông thế nào?", [
   ("Cẩn thận", "Bạn thấy cẩn thận.", None),
   ("Tham lam", "Bạn thấy tham lam.", None),
   ("Lành nghề", "Bạn thấy lành nghề.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn kỹ ngón tay ông nhé.", None),
 ], fb="Ông cân từng đồng vàng một.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi người chồng đang làm gì", "C3")),
 "Q2A.3_A": Q("Giá trị đồng tiền khi ấy tính theo trọng lượng vàng; có người cắt rìa đồng tiền để lấy bớt vàng. Biết vậy, bạn thấy việc cân của ông là gì?", [
   ("Làm ăn trung thực", "Bạn thấy đó là làm ăn trung thực.", None),
   ("Đề phòng bị lừa", "Bạn thấy đó là đề phòng bị lừa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Cân là để biết giá thật của từng đồng.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu bạn là khách mang tiền tới, đứng nhìn ông cân, bạn sẽ cảm thấy gì?", [
   ("Yên tâm", "Bạn sẽ thấy yên tâm vì ông cẩn thận.", None),
   ("Hồi hộp", "Bạn sẽ thấy hồi hộp chờ kết quả.", None),
   ("Không tin lắm", "Bạn sẽ không tin lắm.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Người xem cũng có thể là một khách hàng.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Đôi mắt người chồng cúi xuống, không nhìn vợ, không nhìn khách. Bạn thấy ông đang ở trong thế giới nào?", [
   ("Thế giới của vàng", "Bạn thấy ông ở trong thế giới của vàng.", None),
   ("Thế giới công việc", "Bạn thấy ông ở trong thế giới công việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn theo ánh mắt ông nhé.", None),
 ], fb="Vàng là tâm điểm của mọi ánh nhìn trong tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Cả người chồng, người vợ, và có lẽ cả người khách, đều nhìn về vàng. Vậy mà vàng chỉ chiếm một góc nhỏ của tranh. Bạn thấy điều đó nói gì?", [
   ("Vàng có sức hút lớn", "Bạn thấy vàng có sức hút rất lớn.", None),
   ("Một lời nhắc", "Bạn thấy đó như một lời nhắc khéo.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử đếm xem ai đang nhìn vàng nhé.", None),
 ], fb="Vàng chỉ chiếm khoảng một phần sáu bức tranh, nhưng kéo hết mọi ánh mắt.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Trên bàn có một hộp đồng mở nắp, bên trong là những quả cân lồng vào nhau. Bạn thấy món đồ ấy nói gì về nghề của ông?", [
   ("Nghề cần chính xác", "Bạn thấy nghề này cần chính xác.", None),
   ("Nghề có dụng cụ riêng", "Bạn thấy nghề này có dụng cụ riêng.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn giữa đống tiền và tấm gương nhé.", None),
 ], fb="Bộ quả cân lồng nhau giúp kiểm tra trọng lượng từng đồng.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Khung tranh gốc từng có câu: 'Hãy để cán cân công bằng và quả cân đúng'. Bạn thấy câu ấy nói với người chồng điều gì?", [
   ("Hãy trung thực", "Bạn thấy câu ấy bảo ông hãy trung thực.", None),
   ("Hãy nhớ có người cân mình", "Bạn thấy câu ấy nhắc rằng chính ông cũng sẽ bị 'cân'.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu ấy lấy từ Kinh Thánh.", None),
 ], fb="Câu ấy lấy từ sách Lêvi trong Kinh Thánh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh muốn răn điều gì", "C5")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người vợ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ánh mắt liếc", "Bạn để ý ánh mắt liếc sang bên.", q("Q2B.2_A")),
   ("Cuốn sách", "Bạn để ý cuốn sách đang mở.", q("Q2B.2_A")),
   ("Hình Đức Mẹ", "Bạn để ý hình Đức Mẹ trong sách.", q("Q2B.2_B")),
   ("Khăn trắng", "Bạn để ý chiếc khăn trắng trên đầu.", q("Q2B.2_C")),
 ], fb="Người vợ đang cầm một cuốn sách kinh."),
 "Q2B.2_A": Q("Mình đã phóng to người vợ rồi đó: bà đội khăn trắng dưới chiếc mũ nâu, áo đỏ viền lông; tay trái lật một trang sách kinh có tranh Đức Mẹ và Hài Nhi, tay phải đặt lên trang sách, nhưng mắt lại liếc sang bên trái. Bạn thấy bà thế nào?", [
   ("Lơ đãng", "Bạn thấy bà lơ đãng.", None),
   ("Tò mò", "Bạn thấy bà tò mò.", None),
   ("Lo lắng", "Bạn thấy bà lo lắng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn theo ánh mắt bà nhé.", None),
 ], fb="Bà rời mắt khỏi sách kinh, nhìn sang chiếc cân và đống vàng.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi vì sao người vợ nhìn sang đống tiền", "C5")),
 "Q2B.3_A": Q("Một tay lật sách kinh, mắt lại nhìn vàng. Bạn thấy người vợ đang bị giằng co giữa hai điều nào?", [
   ("Đức tin và của cải", "Bạn thấy bà giằng co giữa đức tin và của cải.", None),
   ("Việc nhà và việc buôn", "Bạn thấy bà giằng co giữa việc riêng và việc buôn bán.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, ánh mắt bà vốn khó đoán.", None),
 ], fb="Chiếc cân thuộc thế giới vật chất, cuốn sách thuộc thế giới tâm linh.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu người vợ có thể nói một câu lúc này, bạn nghĩ bà sẽ nói gì?", [
   ("Đồng ấy có đủ cân không", "Bạn nghe bà hỏi đồng vàng có đủ cân không.", None),
   ("Mình nên đọc tiếp", "Bạn nghe bà tự nhắc nên đọc tiếp.", None),
   ("Khách đang đợi", "Bạn nghe bà nhắc khách đang đợi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ánh mắt bà có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Trong sách kinh là một bức tranh nhỏ Đức Mẹ và Hài Nhi, cùng màu đỏ với áo người vợ. Bạn thấy chi tiết ấy thế nào?", [
   ("Như một lời nhắc", "Bạn thấy như một lời nhắc.", None),
   ("Rất tinh tế", "Bạn thấy rất tinh tế.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn trang bên trái cuốn sách nhé.", None),
 ], fb="Màu đỏ của tranh nhỏ trong sách vọng lại màu áo người vợ.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Bạn thử so tay hai vợ chồng: một người nhón cân, một người nhón trang sách; một người cầm đồng vàng, một người giữ khóa sách. Bạn thấy hai đôi tay ấy thế nào?", [
   ("Như soi gương", "Bạn thấy như soi gương nhau.", None),
   ("Giống mà khác", "Bạn thấy cử chỉ giống mà việc làm khác.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn lần lượt bốn bàn tay nhé.", None),
 ], fb="Họa sĩ cố ý cho hai đôi tay làm những cử chỉ tương tự.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về bố cục, hai vợ chồng", "C4")),
 "Q2B.2_C": Q("Người vợ đội khăn trắng, trên trán có cài một chiếc ghim vàng nhỏ. Bạn thấy trang phục của bà nói gì?", [
   ("Khá giả", "Bạn thấy bà khá giả.", None),
   ("Đứng đắn", "Bạn thấy bà đứng đắn.", None),
   ("Hơi cổ", "Bạn thấy trang phục hơi cổ.", None),
 ], fb="Hai vợ chồng ăn mặc như những thị dân khá giả, không phải quý tộc.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi bức tranh vẽ ở đâu, vì sao có nghề đổi tiền", "C2")),
 "Q2B.3_C": Q("Có nhà nghiên cứu thấy trang phục hai người hơi 'cổ' so với thời của họa sĩ. Bạn nghĩ vì sao họa sĩ chọn quần áo cũ hơn?", [
   ("Để gợi tranh xưa", "Bạn nghĩ để gợi lại những bức tranh xưa.", None),
   ("Để nhân vật không là ai cụ thể", "Bạn nghĩ để nhân vật không là ai cụ thể.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm ở phần sau nhé.", None),
 ], fb="Có người cho rằng họa sĩ dựng lại một bức tranh đã mất của Jan van Eyck.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh chịu ảnh hưởng của ai", "C9")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn tấm gương tròn trên bàn nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Khung cửa sổ", "Bạn để ý khung cửa sổ trong gương.", q("Q2C.2_A")),
   ("Người mũ đỏ", "Bạn để ý người đội mũ đỏ.", q("Q2C.2_A")),
   ("Kính màu", "Bạn để ý những ô kính màu đỏ, xanh.", q("Q2C.2_B")),
   ("Ngọn tháp xa", "Bạn để ý ngọn tháp ở xa.", q("Q2C.2_C")),
 ], fb="Tấm gương cho thấy những gì nằm ngoài khung tranh."),
 "Q2C.2_A": Q("Mình đã phóng to tấm gương rồi đó: trong tấm gương tròn viền gỗ là khung cửa sổ có kính màu đỏ, xanh, ngoài kia có cây và một ngọn tháp; bên phải, một người đội mũ đỏ ngồi tựa bậu cửa, cúi nhìn một cuốn sách. Bạn thấy người ấy là ai?", [
   ("Một khách hàng", "Bạn đoán là khách hàng đang đợi.", None),
   ("Một người hàng xóm", "Bạn đoán là một người hàng xóm.", None),
   ("Chính họa sĩ", "Bạn đoán là chính họa sĩ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, chẳng ai biết chắc người ấy là ai.", None),
 ], fb="Có lẽ đó là khách hàng ngồi đợi trước bàn.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi trong tấm gương có ai", "C7")),
 "Q2C.3_A": Q("Tấm gương phản chiếu khoảng không phía trước bức tranh, đúng chỗ bạn đang đứng. Bạn thấy điều đó đặt bạn vào vai ai?", [
   ("Một khách hàng", "Bạn thấy mình như một khách hàng.", None),
   ("Một người rình xem", "Bạn thấy mình như người đứng rình xem.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Người xem cũng có thể bị cuốn vào thế giới của vàng.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn là người đội mũ đỏ ngồi bên cửa sổ, bạn đang đợi điều gì?", [
   ("Đợi đổi tiền", "Bạn đang đợi đổi tiền.", None),
   ("Đợi vay tiền", "Bạn đang đợi vay tiền.", None),
   ("Chỉ ngồi đọc", "Bạn chỉ ngồi đọc sách.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào nhân vật là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Hai ô kính màu đỏ và xanh trong gương lặp lại màu áo hai vợ chồng, chỉ nhỏ hơn. Bạn thấy chi tiết ấy thế nào?", [
   ("Tinh tế", "Bạn thấy tinh tế.", None),
   ("Như trò chơi màu", "Bạn thấy như một trò chơi màu sắc.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phần trên tấm gương nhé.", None),
 ], fb="Màu đỏ, xanh lặp lại từ áo người tới kính cửa sổ.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Người trong gương tựa tay vào chân khung cửa, nơi các thanh gỗ cắt nhau như một chữ thập. Bạn thấy hình chữ thập ấy có ý gì không?", [
   ("Có, một lời nhắc đạo", "Bạn thấy đó là một lời nhắc về đức tin.", None),
   ("Không, chỉ là khung cửa", "Bạn thấy đó chỉ là khung cửa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có người đọc nó như một cây thập giá.", None),
 ], fb="Khung cửa hình chữ thập có thể gợi tới cây thập giá.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Ngoài cửa sổ trong gương, một ngọn tháp nhọn vươn lên trên hàng cây. Bạn đoán đó là gì?", [
   ("Tháp nhà thờ", "Bạn đoán là tháp nhà thờ.", None),
   ("Tháp chuông thành phố", "Bạn đoán là tháp chuông thành phố.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn ô kính dưới bên trái trong gương nhé.", None),
 ], fb="Ngọn tháp gợi tới những tháp chuông của xứ Flanders.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Một tấm gương nhỏ mở ra cả thế giới bên ngoài: cửa sổ, cây, tháp, người. Bạn thấy nó làm căn phòng kín thế nào?", [
   ("Rộng ra", "Bạn thấy căn phòng như rộng ra.", None),
   ("Có thêm người", "Bạn thấy căn phòng có thêm người.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử che tấm gương lại bằng tay nhé.", None),
 ], fb="Họa sĩ Flanders hay dùng gương để mở ra những gì nằm ngoài khung.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn mặt bàn bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đống tiền vàng", "Bạn để ý đống tiền vàng.", q("Q2D.2_A")),
   ("Túi ngọc trai", "Bạn để ý túi ngọc trai.", q("Q2D.2_A")),
   ("Cốc pha lê", "Bạn để ý chiếc cốc pha lê có nắp.", q("Q2D.2_B")),
   ("Nhẫn trong giấy", "Bạn để ý những chiếc nhẫn xâu trong cuộn giấy.", q("Q2D.2_C")),
 ], fb="Mặt bàn đầy những món đồ quý."),
 "Q2D.2_A": Q("Mình đã phóng to mặt bàn rồi đó: bàn tay đeo nhẫn nhón một đồng vàng; trước mặt là đống tiền vàng lớn nhỏ, một cuộn giấy xâu những chiếc nhẫn đỏ, xanh, một túi đen đựng ngọc trai và chiếc hộp quả cân bằng đồng. Bạn thấy mặt bàn ấy thế nào?", [
   ("Lấp lánh", "Bạn thấy lấp lánh.", None),
   ("Ngổn ngang", "Bạn thấy ngổn ngang.", None),
   ("Như thật", "Bạn thấy như thật, sờ được.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn từng đồng vàng nhé.", None),
 ], fb="Các đồng tiền được vẽ kỹ đến mức nhận ra được nước làm ra chúng.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Các đồng vàng đến từ nhiều nước: Venice, Pháp, cả đồng tiền của một hoàng đế xưa. Bạn thấy chi tiết ấy nói gì về thành phố nơi cặp vợ chồng sống?", [
   ("Một thành phố buôn bán", "Bạn thấy đó là một thành phố buôn bán lớn.", None),
   ("Nhiều người từ xa tới", "Bạn thấy nhiều người từ xa tới đây.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Antwerp là hải cảng nơi thương nhân khắp châu Âu đổ về.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi bức tranh vẽ ở đâu, vì sao có nghề đổi tiền", "C2")),
 "Q2D.4_A": Q("Nếu bạn được chọn một món đồ trên bàn để mang về, bạn chọn gì?", [
   ("Đồng vàng", "Bạn chọn một đồng vàng.", None),
   ("Ngọc trai", "Bạn chọn túi ngọc trai.", None),
   ("Cốc pha lê", "Bạn chọn chiếc cốc pha lê.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Chính câu hỏi này cho thấy sức hút của của cải.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Chiếc cốc pha lê có nắp kim loại chạm trổ đứng ở góc trái. Bạn thấy nó làm gì ở đây?", [
   ("Món đồ gán nợ", "Bạn đoán đó là món đồ người ta mang tới gán nợ.", None),
   ("Đồ của gia đình", "Bạn đoán đó là đồ của gia đình.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, không ai biết chắc.", None),
 ], fb="Những món quý trên bàn có thể đang chờ được đổi thành tiền.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Không rõ người chồng đang cho vay hay đổi tiền, vì thế tranh có nhiều tên gọi. Bạn thấy tên nào hợp hơn?", [
   ("Người cho vay", "Bạn thấy 'người cho vay' hợp hơn.", None),
   ("Người đổi tiền", "Bạn thấy 'người đổi tiền' hợp hơn.", None),
   ("Người cân vàng", "Bạn thấy 'người cân vàng' hợp hơn.", None),
 ], fb="Tranh còn được gọi là 'Người cân vàng và vợ'.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi đây là người cho vay hay người đổi tiền", "C3")),
 "Q2D.2_C": Q("Những chiếc nhẫn đỏ, xanh được xâu trong một cuộn giấy. Bạn thấy chúng giống gì?", [
   ("Hàng mẫu", "Bạn thấy như hàng mẫu.", None),
   ("Đồ cầm cố", "Bạn thấy như đồ cầm cố.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bên trái đống tiền nhé.", None),
 ], fb="Nhẫn, ngọc, cốc quý: tất cả đều có thể quy ra tiền.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Vàng chỉ chiếm một góc nhỏ, nhưng mọi ánh mắt đều hướng về nó. Bạn thấy họa sĩ muốn người xem nghĩ gì?", [
   ("Vàng có sức hút", "Bạn thấy họa sĩ muốn nói vàng có sức hút lớn.", None),
   ("Hãy cẩn thận", "Bạn thấy họa sĩ muốn nhắc hãy cẩn thận.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử đếm xem ai đang nhìn vàng nhé.", None),
 ], fb="Nhiều người đọc bức tranh như một lời răn về lòng tham.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bức tranh nhé. Bạn thấy hai bên tranh thế nào?", [
   ("Đối xứng", "Bạn thấy hai bên đối xứng.", None),
   ("Một bên xanh, một bên đỏ", "Bạn thấy một bên xanh, một bên đỏ.", None),
   ("Cùng nghiêng vào giữa", "Bạn thấy hai người cùng nghiêng vào giữa.", None),
   ("Mình không chắc", "Không sao, bạn thử chia đôi tranh theo khoảng giữa hai người nhé.", None),
 ], fb="Bức tranh đối xứng rõ hai bên một trục giữa.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục, hai vợ chồng", "C4")),
 "Q2E.2": Q("Ở góc phải, qua khe cửa hé, hai người đàn ông đang nói chuyện ngoài phố, một người giơ ngón tay. Bạn đoán họ nói gì?", [
   ("Bàn chuyện tiền", "Bạn đoán họ bàn chuyện tiền.", None),
   ("Cảnh báo nhau", "Bạn đoán một người đang cảnh báo người kia.", None),
   ("Chuyện phiếm", "Bạn đoán họ nói chuyện phiếm.", None),
 ], fb="Có người đọc cử chỉ ấy như lời cảnh báo đừng bước vào chốn này.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng người vợ đang chăm chú đọc sách, không nhìn sang. Bạn thấy bức tranh sẽ khác đi thế nào?", [
   ("Bình yên hơn", "Bạn thấy bình yên hơn.", None),
   ("Mất đi câu chuyện", "Bạn thấy mất đi câu chuyện.", None),
   ("Đạo đức rõ hơn", "Bạn thấy bài học đạo đức rõ hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại ánh mắt người vợ nhé.", None),
 ], fb="Ánh mắt liếc của người vợ là nút thắt của bức tranh.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt hai người", "Bạn thấy gương mặt hai người sáng nhất.", q("Q2E.3_A")),
   ("Khăn trắng", "Bạn thấy khăn trắng của người vợ sáng nhất.", q("Q2E.3_B")),
   ("Mặt bàn", "Bạn thấy mặt bàn với vàng sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_A")),
 ], fb="Ánh sáng đến từ cửa sổ bên trái, ngoài khung tranh.", _light_entry=True),
 "Q2E.3_A": Q("Hai gương mặt được chiếu sáng dịu. Bạn thấy ánh sáng ấy làm họ thế nào?", [
   ("Hiền hòa", "Bạn thấy họ hiền hòa.", None),
   ("Nghiêm túc", "Bạn thấy họ nghiêm túc.", None),
   ("Như tượng", "Bạn thấy họ như tượng.", None),
 ], fb="Ánh sáng làm hai nhân vật trông đàng hoàng, không hề xấu xa.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Khăn trắng người vợ là mảng sáng lớn nhất bên phải. Bạn thấy nó dẫn mắt bạn đi đâu?", [
   ("Xuống cuốn sách", "Bạn thấy nó dẫn mắt xuống cuốn sách.", None),
   ("Sang người chồng", "Bạn thấy nó dẫn mắt sang người chồng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại một lần nhé.", None),
 ], fb="Mảng trắng là điểm dừng đầu tiên bên phải.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Mặt bàn xanh làm vàng nổi bật. Bạn thấy màu xanh ấy làm gì cho những đồng vàng?", [
   ("Làm vàng sáng hơn", "Bạn thấy nó làm vàng sáng hơn.", None),
   ("Làm bức tranh dịu lại", "Bạn thấy nó làm bức tranh dịu lại.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn đồng vàng trên nền dạ xanh nhé.", None),
 ], fb="Nền dạ xanh như sân khấu cho những đồng vàng.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to cái kệ phía trên rồi đó: trên kệ gỗ là một bình thủy tinh đựng nước, một chiếc đĩa kim loại chạm hoa văn, một quả táo đỏ, một cuốn sách bìa da dựng đứng, giấy tờ cuộn và những cuốn sổ. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một bức tĩnh vật", "Bạn thấy nó như một bức tĩnh vật riêng.", None),
   ("Những ý nghĩa ẩn", "Bạn đoán mỗi món đồ có một ý nghĩa ẩn.", None),
   ("Không khí cửa hàng", "Bạn thấy nó tạo không khí một cửa hàng.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phía trên đầu hai vợ chồng nhé.", None),
 ], fb="Quả táo, bình nước, cây nến tắt trên kệ đều có thể mang nghĩa biểu tượng.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi các đồ vật trên kệ có ý nghĩa gì", "C6")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người chồng cân vàng, người vợ lật sách kinh mà mắt nhìn vàng. Bạn thấy ai trong hai người 'tỉnh táo' hơn?",
   "Nếu người chồng cũng ngẩng lên nhìn cuốn sách, bạn nghĩ bức tranh sẽ nói điều gì khác?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người chồng cân vàng cho người khách trong gương. Bạn thấy mối quan hệ giữa hai người ấy là tin tưởng hay dè chừng?",
   "Nếu tấm gương bị lấy đi, bạn có còn biết có khách đang đợi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Hình Đức Mẹ trong sách và đống vàng trên bàn nằm hai bên tấm gương. Bạn thấy hai thứ ấy đặt cạnh nhau nói gì?",
   "Nếu cuốn sách là một cuốn sổ kế toán, bạn nghĩ ý nghĩa bức tranh sẽ đổi thế nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Tấm gương phản chiếu thế giới ngoài, đống vàng thu hút mọi ánh mắt trong phòng. Bạn thấy tấm gương giống một con mắt đang canh chừng không?",
   "Nếu tấm gương phản chiếu đống vàng thay vì cửa sổ, bạn nghĩ cảm giác sẽ ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Màu đỏ của áo người vợ lặp lại trong tranh nhỏ trong sách. Bạn thấy màu đỏ ấy nối người vợ với điều gì?",
   "Nếu áo người vợ màu xanh như chồng, bạn nghĩ bức tranh có còn cân đối không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Vàng nằm trên dạ xanh, nến tắt nằm trên kệ. Bạn thấy hai chi tiết ấy nói chuyện với nhau thế nào?",
   "Nếu bỏ hết đồ vật trên kệ, bạn nghĩ bức tranh có còn là một lời răn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Chăm chú", "Bạn thấy sự chăm chú.", q("Q3A.2_A")),
   ("Lơ đãng", "Bạn thấy sự lơ đãng.", q("Q3A.2_B")),
   ("Yên tĩnh", "Bạn thấy sự yên tĩnh.", q("Q3A.2_C")),
   ("Thèm muốn", "Bạn thấy sự thèm muốn.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy chăm chú, lơ đãng, thèm muốn cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự chăm chú hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người chồng", "Bạn thấy nó ở người chồng.", None),
   ("Ở người khách trong gương", "Bạn thấy nó ở người khách đang đọc.", None),
   ("Ở bàn tay", "Bạn thấy nó ở những bàn tay.", None),
 ], fb="Mọi người trong tranh đều đang tập trung vào một điều gì đó.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự lơ đãng ấy làm bạn thấy thế nào?", [
   ("Gần gũi", "Bạn thấy gần gũi, ai cũng có lúc lơ đãng.", None),
   ("Đáng trách", "Bạn thấy hơi đáng trách.", None),
   ("Tò mò", "Bạn thấy tò mò bà đang nghĩ gì.", None),
 ], fb="Ánh mắt người vợ không rõ ràng: lơ đãng hay đang nghĩ ngợi?", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự lơ đãng rõ hơn. Đó là chi tiết nào?", [
   ("Trang sách đang lật", "Bạn chọn trang sách đang lật dở.", q("Q3A.4")),
   ("Ánh mắt liếc", "Bạn chọn ánh mắt liếc sang chiếc cân.", q("Q3A.4")),
   ("Tiền và lương tâm", "Bạn chọn ý nghĩ về tiền bạc và lương tâm; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự yên tĩnh rõ nhất ở đâu, theo bạn?", [
   ("Ở căn phòng", "Bạn thấy nó ở căn phòng kín.", None),
   ("Ở ánh sáng dịu", "Bạn thấy nó ở ánh sáng dịu.", None),
   ("Ở những đồ vật", "Bạn thấy nó ở những đồ vật nằm yên.", None),
 ], fb="Không ai nói gì, chỉ có tiếng lật sách và tiếng đồng vàng.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự thèm muốn đến từ đâu, theo bạn?", [
   ("Từ ánh mắt người vợ", "Bạn thấy nó từ ánh mắt người vợ.", None),
   ("Từ đống vàng", "Bạn thấy nó từ đống vàng lấp lánh.", None),
   ("Từ chính mình", "Bạn thấy chính mình cũng muốn nhìn vàng.", None),
 ], fb="Vàng kéo mọi ánh mắt, kể cả của người xem.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ công việc sang đức tin", "Bạn thấy từ công việc sang đức tin.", None),
   ("Từ chắc chắn sang phân vân", "Bạn thấy từ chắc chắn sang phân vân.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải nhé.", None),
 ], fb="Bên trái là chiếc cân, bên phải là cuốn sách.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người vợ", "Bạn muốn nhìn lại người vợ, mình cùng quay về bên phải nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ đứng của mình, như một khách hàng.", b("BRANCH_3B")),
   ("Tiền bạc và lương tâm", "Bạn chọn nghĩ về làm ăn trung thực và lòng tham.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Có người đọc bức tranh như lời răn về lòng tham; có người thấy đó là sự cân bằng giữa làm ăn và cầu nguyện. Bạn nghiêng về cách đọc nào?", [
   ("Lời răn", "Bạn thấy đó là lời răn về lòng tham.", None),
   ("Sự cân bằng", "Bạn thấy đó là sự cân bằng.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có lẽ họa sĩ cố ý để ngỏ.", None),
 ], fb="Họa sĩ dường như cố ý tạo ra một tình huống có nhiều cách hiểu.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C8")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy ánh mắt người vợ.", None),
   ("Có lẽ khác", "Bạn nghĩ một người làm ngân hàng sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý vàng, người để ý gương, người để ý kệ.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Tấm gương lồi phản chiếu khoảng không phía trước bức tranh, chỗ bạn đang đứng. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một khách hàng", "Bạn thấy mình như một khách hàng.", q("Q3B.2_A")),
   ("Như người giám sát", "Bạn thấy mình như người đang giám sát.", q("Q3B.2_B")),
   ("Như người bị thử thách", "Bạn thấy mình như người đang bị vàng thử thách.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là khách hàng, bạn mang gì tới bàn?", [
   ("Tiền để đổi", "Bạn mang tiền nước ngoài tới đổi.", None),
   ("Đồ quý để cầm", "Bạn mang đồ quý tới cầm.", None),
   ("Không mang gì", "Bạn tới để vay.", None),
 ], fb="Người xem cũng là một khách hàng tiềm năng.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn là người giám sát, bạn sẽ để ý điều gì nhất?", [
   ("Chiếc cân có đúng không", "Bạn sẽ để ý chiếc cân có đúng không.", None),
   ("Người vợ nhìn gì", "Bạn sẽ để ý người vợ nhìn gì.", None),
   ("Khách là ai", "Bạn sẽ để ý khách là ai.", None),
 ], fb="'Hãy để cán cân công bằng' là câu từng viết trên khung tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Đứng trước đống vàng, bạn có thấy mắt mình bị kéo về phía ấy không?", [
   ("Có", "Bạn thấy mắt mình bị kéo về vàng.", None),
   ("Không", "Bạn thấy mắt mình nhìn chỗ khác.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn lại bức tranh một giây nhé.", None),
 ], fb="Bức tranh như thử xem người xem có bị vàng cuốn hút không.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một đồng vàng trên bàn có thể nói. Bạn nghĩ nó sẽ nói gì?", [
   ("Ta đến từ xa", "Bạn nghe nó kể nó đến từ một nước xa.", None),
   ("Cân ta đi", "Bạn nghe nó bảo hãy cân nó đi.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, một đồng vàng thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một đồ vật cất lời là cách bước vào bức tranh từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Có nhà nghiên cứu cho rằng bức tranh có thể là quà cưới Massys tặng một người bạn học giả. Nếu vậy, bạn nghĩ đôi vợ chồng mới cưới sẽ đọc được lời nhắn gì?", [
   ("Làm ăn trung thực", "Bạn nghĩ lời nhắn là hãy làm ăn trung thực.", None),
   ("Đừng quên đức tin", "Bạn nghĩ lời nhắn là đừng quên đức tin.", None),
   ("Cùng nhau cân nhắc", "Bạn nghĩ lời nhắn là vợ chồng cùng nhau cân nhắc.", None),
 ], fb="Đây chỉ là một giả thuyết, nhưng nó mở ra một cách đọc mới.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C8")),
}

B3C = {
 "Q3C.1": Q("Người chồng cân vàng cẩn thận, người vợ xao lãng sách kinh. Bạn thấy ranh giới giữa làm ăn trung thực và lòng tham nằm ở đâu?", [
   ("Ở cán cân đúng", "Bạn thấy nó ở cán cân đúng hay sai.", q("Q3C.2_A")),
   ("Ở chỗ để tâm vào đâu", "Bạn thấy nó ở chỗ lòng người để vào đâu.", q("Q3C.2_B")),
   ("Khó phân biệt", "Bạn thấy rất khó phân biệt.", q("Q3C.2_C")),
 ], fb="Bức tranh không nói thẳng, mà để người xem tự cân nhắc.",
    **trig("Người dùng hỏi bức tranh muốn răn điều gì", "C5")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn phải tự giữ mình trung thực với tiền bạc. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra ai cũng có lúc phải tự 'cân' mình.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, ngân hàng, ví điện tử, chứng khoán ở khắp nơi. Bạn thấy bức tranh có còn nói được với thời nay không?", [
   ("Có, rất hợp", "Bạn thấy rất hợp với thời nay.", None),
   ("Một phần", "Bạn thấy hợp một phần.", None),
   ("Không", "Bạn thấy không còn hợp.", None),
 ], fb="Câu hỏi về tiền bạc và lương tâm vẫn còn nguyên.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Hai vợ chồng được vẽ đàng hoàng, không xấu xí như những bức tranh châm biếm về sau. Bạn thấy điều đó làm lời răn mạnh hơn hay yếu đi?", [
   ("Mạnh hơn", "Bạn thấy mạnh hơn, vì ai cũng có thể như họ.", None),
   ("Yếu đi", "Bạn thấy yếu đi, vì họ không có vẻ xấu.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chính là điều khiến tranh có nhiều cách đọc.", None),
 ], fb="Họ không phải người xấu, chỉ là những người bình thường giữa cám dỗ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về tiền bạc và lương tâm. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về tiền bạc và lương tâm. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người vợ", "Bạn muốn nhìn lại người vợ, mình cùng quay về bên phải nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ ở đâu?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Cho vay hay đổi tiền?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Chiếc cân và cuốn sách?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Đồ vật trên kệ?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Người trong gương?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Lời răn hay sự cân bằng?", "", q("Q3D.2_F"), {"context": ["C8", "C9"]}),
   ("Ảnh hưởng về sau?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Quinten Massys vẽ ở Antwerp, hải cảng buôn bán sầm uất; chữ ký trên cuộn giấy da có hình búa và đe, có lẽ nhắc nghề thợ rèn đầu tiên của ông. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy thành phố", "Bạn thấy cả một thành phố buôn bán phía sau.", S4),
   ("Có, thấy người họa sĩ", "Bạn thấy dấu vết đời người họa sĩ.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết nơi bức tranh ra đời giúp mình hiểu vì sao có cảnh này."),
 "Q3D.2_B": Q("Tiền vàng nhiều nước, giá tính theo trọng lượng; người ta cân để phát hiện đồng bị cắt rìa. Bạn có muốn nhìn lại đống tiền vàng không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về mặt bàn nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Chiếc cân là vật chất, cuốn sách kinh là tâm linh; người vợ rời mắt khỏi sách; khung gốc từng ghi 'Hãy để cán cân công bằng'. Bạn có muốn nhìn lại người vợ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về người vợ nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Hai món đồ trong tay hai người mang hai thế giới."),
 "Q3D.2_D": Q("Nến tắt là sự phù phiếm, bình nước là sự trinh khiết của Đức Mẹ, quả táo gợi tội Eva, chiếc cân thứ hai gợi ngày Phán xét. Bạn thấy món nào đáng nhớ nhất?", [
   ("Cây nến tắt", "Bạn thấy cây nến tắt đáng nhớ nhất.", None),
   ("Quả táo", "Bạn thấy quả táo đáng nhớ nhất.", None),
   ("Chiếc cân thứ hai", "Bạn thấy chiếc cân thứ hai đáng nhớ nhất.", None),
 ], fb="Cái kệ là cả một bài giảng nhỏ bằng đồ vật.", d=S4),
 "Q3D.2_E": Q("Người mũ đỏ trong gương có lẽ là khách hàng, tựa tay vào khung cửa hình chữ thập; gương cho thấy chỗ người xem đứng. Bạn có muốn nhìn lại tấm gương không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về tấm gương nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một tấm gương nhỏ kéo người xem vào tranh."),
 "Q3D.2_F": Q("Có người đọc là lời răn, có người thấy sự cân bằng giữa lợi nhuận và cầu nguyện; Panofsky còn cho rằng Massys dựng lại một bức tranh đã mất của Van Eyck. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Hai cách đọc", "Bạn thấy hai cách đọc đáng nhớ nhất.", S4),
   ("Bức tranh đã mất", "Bạn thấy chuyện bức tranh đã mất đáng nhớ nhất.", S4),
   ("Tình bạn với Erasmus", "Bạn thấy tình bạn với các học giả đáng nhớ nhất.", S4),
 ], fb="Một bức tranh nhỏ mà chứa nhiều lớp nghĩa."),
 "Q3D.2_G": Q("Đây là bức tranh đầu tiên vẽ người đổi tiền; về sau Reymerswaele, Dou, Vermeer đều vẽ người cân; Georges Perec nhắc tới nó mười lần trong một tiểu thuyết. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Một đề tài mới", "Bạn thấy việc mở ra một đề tài mới đáng nhớ nhất.", S4),
   ("Vermeer học theo", "Bạn thấy việc Vermeer vẽ người cầm cân đáng nhớ nhất.", S4),
   ("Tiểu thuyết của Perec", "Bạn thấy chuyện tiểu thuyết của Perec đáng nhớ nhất.", S4),
 ], fb="Một hình ảnh đã đi rất xa khỏi Antwerp."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người chồng", "Bạn nhìn từ người chồng: một ngày làm việc cẩn thận.", None),
   ("Qua mắt người vợ", "Bạn nhìn từ người vợ: giằng co giữa sách kinh và đống vàng.", None),
   ("Qua mắt người khách", "Bạn nhìn từ người khách trong gương: chờ được cân cho công bằng.", None),
   ("Qua mắt một linh mục", "Bạn nhìn từ một linh mục: thấy một lời răn về lòng tham.", None),
 ], fb="Đổi người nhìn thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người nhìn khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước cảnh cân vàng ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn người chồng đội mũ đen chăm chú cân từng đồng vàng.",
  "Bạn đã để ý người vợ lật sách kinh có hình Đức Mẹ mà mắt lại liếc sang đống vàng.",
  "Bạn nhớ tấm gương lồi phản chiếu cửa sổ và người khách đội mũ đỏ ngoài khung tranh.",
  "Bạn đã nhìn đống tiền vàng nhiều nước, nhẫn, ngọc trai và cốc pha lê trên bàn.",
  "Bạn nhớ cái kệ phía sau với bình nước, quả táo, và câu 'Hãy để cán cân công bằng'.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
