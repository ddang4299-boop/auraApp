"""Kịch bản Socratic: Hai vị đại sứ (Hans Holbein con). Chạy: python content/paintings/the-ambassadors/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Ambassadors (Holbein)"
BRIEF = {
 "title_vi": "Hai vị đại sứ", "artist_vi": "Hans Holbein con", "painting_type": "portrait",
 "figure_terms": "hai người đàn ông",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Hai người đàn ông", "short": "Hai người đàn ông",
   "keywords": ["người bên trái", "người bên phải", "áo lông", "áo dài", "gương mặt", "ánh mắt", "dinteville", "selve"]},
  {"id": "BRANCH_2B", "title": "Hình lạ trên sàn", "short": "Hình lạ trên sàn",
   "keywords": ["hình lạ", "trên sàn", "hộp sọ", "đầu lâu", "méo", "kéo dài", "nhìn nghiêng"]},
  {"id": "BRANCH_2C", "title": "Kệ tầng trên: bầu trời", "short": "Kệ tầng trên",
   "keywords": ["tầng trên", "quả cầu thiên văn", "dụng cụ", "đồng hồ mặt trời", "tấm thảm"]},
  {"id": "BRANCH_2D", "title": "Kệ tầng dưới: mặt đất", "short": "Kệ tầng dưới",
   "keywords": ["tầng dưới", "quả địa cầu", "đàn luýt", "dây đàn", "cuốn sách", "sách nhạc"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích thái độ", "focus": "vẻ tự tin và sự im lặng của hai người đàn ông"},
                 "BRANCH_3B": {"title": "Người xem phải bước đi", "focus": "người xem phải đổi chỗ đứng để thấy hết bức tranh"},
                 "BRANCH_3C": {"title": "Trời, đất và cái chết", "focus": "ba tầng: trời, đời sống và cái chết"}},
 "facts": [
  {"code": "C1", "topic": "Hai người trong tranh", "source": W, "keywords": ["là ai", "hai người", "đại sứ", "giám mục", "dinteville", "selve"],
   "trigger_condition": "Hỏi hai người đàn ông là ai",
   "content": "Người bên trái là Jean de Dinteville, đại sứ Pháp tại Anh, mặc trang phục thế tục. Người bên phải là Georges de Selve, giám mục xứ Lavaur, mặc áo của giới tu sĩ. Bức tranh vì thế còn được gọi theo tên hai người."},
  {"code": "C2", "topic": "Năm 1533 và người đặt vẽ", "source": W, "certainty": "contested", "keywords": ["vẽ khi nào", "năm nào", "ai đặt", "anne boleyn", "tudor"],
   "trigger_condition": "Hỏi bức tranh vẽ năm nào, cho ai",
   "content": "Hans Holbein con vẽ bức tranh năm 1533, thời nhà Tudor ở Anh, cũng là năm công chúa Elizabeth I ra đời. Nhà viết tiểu sử Franny Moyle phỏng đoán chính hoàng hậu Anne Boleyn có thể đã đặt vẽ để tặng Dinteville; đây chỉ là giả thuyết."},
  {"code": "C3", "topic": "Hộp sọ méo trên sàn", "source": W, "keywords": ["hộp sọ", "đầu lâu", "hình méo", "nhìn nghiêng", "anamorphosis", "memento mori"],
   "trigger_condition": "Hỏi hình lạ trên sàn là gì",
   "content": "Hình kéo dài màu xám trên sàn là một hộp sọ vẽ theo phép phối cảnh biến dạng (anamorphosis). Phải nhìn từ cao phía bên phải hoặc từ thấp phía bên trái thì mới thấy ra hộp sọ. Đây là lời nhắc về cái chết (memento mori); có ý kiến cho rằng 'memento mori' là châm ngôn của Dinteville."},
  {"code": "C4", "topic": "Giả thuyết ống kính", "source": W, "certainty": "contested", "keywords": ["ống kính", "ống thủy tinh", "nhìn thẳng", "cách xem hộp sọ"],
   "trigger_condition": "Hỏi có cách nào nhìn thẳng thấy hộp sọ không",
   "content": "Năm 1962, Edgar Samuel đưa ra giả thuyết hộp sọ được xem qua một ống thủy tinh rỗng đặt trước mắt, loại ống đã có vào thời đó; nhìn như vậy, hộp sọ hiện ra tự nhiên hơn cả khi nhìn nghiêng. Giả thuyết này được coi là hợp lý nhưng chưa được chứng minh."},
  {"code": "C5", "topic": "Các dụng cụ khoa học", "source": W, "keywords": ["dụng cụ", "quả cầu", "đồng hồ mặt trời", "đo thời gian", "thiên văn"],
   "trigger_condition": "Hỏi các đồ vật trên kệ là gì",
   "content": "Trên kệ có hai quả cầu (một quả địa cầu, một quả cầu thiên văn), một đồng hồ mặt trời kiểu người chăn cừu, một thước đo góc, một dụng cụ torquetum và một đồng hồ mặt trời nhiều mặt. Đó là những dụng cụ đắt tiền để đo thời gian và bầu trời, cho thấy học vấn của hai người."},
  {"code": "C6", "topic": "Cây đàn đứt dây và cuốn thánh ca", "source": W, "certainty": "contested", "keywords": ["đàn luýt", "dây đứt", "bất hòa", "sách thánh ca", "luther"],
   "trigger_condition": "Hỏi về cây đàn, cuốn sách nhạc",
   "content": "Cây đàn luýt bị đứt một dây, một biểu tượng quen thuộc của sự bất hòa, nằm cạnh cuốn thánh ca do Martin Luther dịch. Nhiều người đọc đây là hình ảnh xung đột tôn giáo thời ấy; cũng có người cho rằng hai bài hát mở trên trang sách gợi sự hòa hợp."},
  {"code": "C7", "topic": "Cây thánh giá bị che", "source": W, "keywords": ["thánh giá", "góc trên", "tấm rèm", "huy hiệu trên mũ"],
   "trigger_condition": "Hỏi về góc trên bên trái, tấm rèm",
   "content": "Sát góc trên bên trái, sau tấm rèm xanh, có một tượng Chúa trên thánh giá bị che gần hết, rất khó thấy. Trên mũ của Dinteville còn có một huy hiệu nhỏ hình đầu lâu. Cùng với hộp sọ lớn, chúng có thể nhắc người xem nghĩ về cái chết và sự phục sinh."},
  {"code": "C8", "topic": "Sàn nhà khảm", "source": W, "certainty": "contested", "keywords": ["sàn nhà", "hoa văn sàn", "westminster", "khảm"],
   "trigger_condition": "Hỏi về hoa văn sàn nhà",
   "content": "Hoa văn sàn lấy theo sàn khảm Cosmati trước bàn thờ chính của Tu viện Westminster. Nhà viết tiểu sử Eric Ives cho rằng đó là ám chỉ lễ đăng quang sắp diễn ra của Anne Boleyn, vì đó là nơi tổ chức nghi lễ."},
  {"code": "C9", "topic": "Tấm thảm trên kệ", "source": W, "keywords": ["tấm thảm", "thảm trải bàn", "anatolia"],
   "trigger_condition": "Hỏi về tấm thảm trên kệ trên",
   "content": "Tấm thảm phủ kệ trên là một tấm thảm Anatolia, loại xuất hiện nhiều trong tranh Holbein tới mức ngày nay được gọi là 'thảm Holbein'."},
  {"code": "C10", "topic": "Kỹ thuật vẽ", "source": W, "keywords": ["chất liệu", "sơn dầu", "kỹ thuật", "chi tiết", "van eyck"],
   "trigger_condition": "Hỏi họa sĩ vẽ bằng chất liệu gì, vì sao chi tiết như vậy",
   "content": "Holbein sinh ở Đức, sống nhiều năm ở Anh, và chịu ảnh hưởng hội họa Hà Lan sơ kỳ: ông vẽ sơn dầu trên gỗ, kỹ thuật đã được các họa sĩ như Jan van Eyck phát triển một thế kỷ trước. Giống họ, ông dùng đồ vật quanh nhân vật để gợi ý nghĩa, nhưng ở đây phần lớn là những ý nghĩa thế tục."},
  {"code": "C11", "topic": "Nơi lưu giữ và phục chế", "source": W, "keywords": ["ở đâu", "bảo tàng", "national gallery", "phục chế", "london"],
   "trigger_condition": "Hỏi bức tranh ở đâu",
   "content": "Bức tranh thuộc Phòng trưng bày Quốc gia London từ năm 1890. Đợt phục chế lớn năm 1997 bị phê bình, nhất là vì kích thước hộp sọ được cho là đã thay đổi; phần hàm dưới và hốc mũi bị mất đã được tính toán lại để vẽ bù."},
  {"code": "C12", "topic": "Ba tầng ý nghĩa", "source": W, "certainty": "contested", "keywords": ["ba tầng", "ý nghĩa", "trời đất", "biểu tượng"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì",
   "content": "Một cách đọc chia bức tranh thành ba tầng: bầu trời với các dụng cụ thiên văn ở kệ trên, đời sống với sách và nhạc cụ ở kệ dưới, và cái chết với hộp sọ trên sàn. Đây là một trong nhiều cách diễn giải, chưa có cách nào được tất cả đồng ý."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Hình lạ trên sàn là gì?",
                     "Hai người đàn ông này là ai?", "Các đồ vật trên kệ có ý nghĩa gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: hai người đàn ông, chiếc kệ đầy đồ vật ở giữa, và sàn nhà phía trước. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Sang trọng, quyền lực", "Bạn thấy sự sang trọng: áo lông dày, tay áo lụa hồng, rèm gấm xanh lục và cả một kệ đồ quý ở giữa.", q("Q1.1_A")),
   ("Nghiêm nghị, xa cách", "Hai người đứng thẳng, nhìn thẳng mà không cười, như giữ một khoảng cách với người xem.", q("Q1.1_B")),
   ("Bí ẩn, như một câu đố", "Bạn cảm thấy một câu đố: đồ vật chất đầy kệ, một hình lạ trên sàn, như có điều gì được giấu đi.", q("Q1.1_C")),
   ("Có gì đó kỳ lạ", "Bạn để ý điều kỳ lạ: có một hình xám kéo xiên trên sàn, không giống bất cứ thứ gì quanh nó.", q("Q1.1_D")),
   ("Chi tiết, như thật", "Bạn thấy độ chi tiết: từ sợi lông trên cổ áo tới vạch chia trên dụng cụ đồng đều sắc nét như chạm được.", q("Q1.1_E")),
   ("Lạnh lẽo, nặng nề", "Bạn cảm thấy sự nặng nề: rèm xanh sẫm, áo đen, hai gương mặt nghiêm trang không một nụ cười.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa gọi được cảm xúc cũng không sao, mình cùng nhìn chậm từng phần, từ hai người tới chiếc kệ nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác sang trọng thường đến từ những chi tiết rất cụ thể. Bạn thử nhìn lại nhé: chỗ nào nói về sự giàu có rõ nhất?", [
   ("Trang phục của hai người", "Bạn để ý trang phục: áo khoác lông, tay áo lụa hồng, áo dài nhung tối màu, lớp nào cũng đắt giá.", b("BRANCH_2A")),
   ("Những dụng cụ trên kệ trên", "Quả cầu thiên văn và các dụng cụ đo đạc thời ấy là đồ của người giàu và có học.", b("BRANCH_2C")),
   ("Tấm rèm và tấm thảm", "Bạn để ý tấm rèm và tấm thảm: gấm xanh lục phủ kín nền, thảm hoa văn đỏ rủ xuống mép kệ trên.", b("BRANCH_2E"), CL),
   ("Những thú vui ở tầng dưới", "Bạn để ý tầng dưới: sách in, đàn luýt, hộp sáo, thú vui của người có thời gian và tiền bạc.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem sự sang trọng ấy được kể bằng những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Hai người đàn ông nhìn ra mà không cười. Theo bạn, điều gì khiến họ trông xa cách nhất?", [
   ("Ánh mắt nhìn thẳng", "Bạn để ý ánh mắt: cả hai nhìn thẳng về phía người xem, điềm tĩnh, không để lộ điều gì.", b("BRANCH_2A")),
   ("Chiếc kệ đứng giữa họ", "Bạn để ý chiếc kệ: chất đầy đồ vật, đứng chắn giữa hai người như một bức tường nhỏ.", b("BRANCH_2C")),
   ("Dáng đứng cứng cỏi", "Bạn để ý dáng đứng: một người cầm bao dao ngang hông, một người tì khuỷu tay lên sách, cả hai vững như tượng.", b("BRANCH_2A")),
   ("Nền tối phía sau", "Bạn để ý nền tối: tấm rèm xanh sẫm phía sau làm hai người như đứng tách khỏi thế giới bên ngoài.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem khoảng cách ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Một bức tranh như câu đố thường để lại những manh mối. Bạn muốn bắt đầu tìm manh mối ở đâu?", [
   ("Hình kéo dài trên sàn", "Bạn chọn hình kéo dài trên sàn: một vệt xám xiên chéo, manh mối lớn nhất và cũng khó đọc nhất.", b("BRANCH_2B")),
   ("Đồ vật trên kệ dưới", "Có một cây đàn, một cuốn sách mở, một quả địa cầu: mỗi thứ là một manh mối.", b("BRANCH_2D")),
   ("Đồ vật trên kệ trên", "Bạn chọn kệ trên: những dụng cụ bằng đồng có vạch chia, mặt số, như đang đo một điều gì đó.", b("BRANCH_2C")),
   ("Góc trên cùng bên trái", "Bạn chọn góc trên cùng bên trái: sát mép tấm rèm có một vật rất nhỏ, gần như bị che kín.", b("BRANCH_2E")),
 ], fb="Đọc bức tranh này như giải một câu đố: mỗi chi tiết là một mảnh ghép.", condition="Q1 == C"),
 "Q1.1_D": Q("Thứ kỳ lạ trong tranh thường làm mắt mình vấp lại. Bạn thấy điều kỳ lạ ở đâu?", [
   ("Vệt xám xiên trên sàn", "Một hình dài, xám, xiên chéo, như bị kéo giãn: không giống bất cứ thứ gì quanh nó.", b("BRANCH_2B")),
   ("Hai người đứng như tượng", "Bạn thấy hai người như tượng: đứng bất động, nhìn thẳng, không một cử chỉ của người đang sống.", b("BRANCH_2A")),
   ("Quá nhiều đồ vật", "Bạn thấy quá nhiều đồ vật: giữa hai người chất đầy dụng cụ, như một tủ trưng bày hơn là một căn phòng.", b("BRANCH_2C")),
   ("Mình không chỉ ra được", "Không chỉ ra được cũng không sao: mình cùng lùi lại nhìn tổng thể, có khi điều lạ sẽ tự hiện ra.", b("BRANCH_2E")),
 ], fb="Điều kỳ lạ trong tranh thường là cánh cửa dẫn vào ý nghĩa của nó.", condition="Q1 == D"),
 "Q1.1_E": Q("Độ chi tiết như thật là thế mạnh lớn của bức tranh này. Chỗ nào khiến bạn bất ngờ nhất?", [
   ("Lông áo và vải vóc", "Bạn để ý lông áo và vải: từng sợi lông trắng trên cổ áo, lớp lụa hồng bóng như vừa được ủi.", b("BRANCH_2A")),
   ("Các dụng cụ bằng đồng", "Bạn để ý các dụng cụ đồng: vạch chia, con số, bóng sáng trên kim loại như một bản vẽ kỹ thuật.", b("BRANCH_2C")),
   ("Cuốn sách nhạc và cây đàn", "Bạn để ý cuốn sách nhạc: nốt nhạc và lời ca trên trang mở rõ tới mức gần như đọc được.", b("BRANCH_2D")),
   ("Hoa văn sàn nhà", "Bạn để ý sàn nhà: những hình tròn, hình vuông khảm đá nhiều màu, vẽ tỉ mỉ tới từng mảnh nhỏ.", b("BRANCH_2E")),
 ], fb="Sự tỉ mỉ ấy có lý do, và mình sẽ thấy ở những phần sau.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác lạnh lẽo, nặng nề thường có nguồn gốc. Theo bạn, nó đến từ đâu?", [
   ("Hình xám trên sàn", "Bạn để ý hình xám trên sàn: màu xám nhợt của nó lạnh hẳn so với mọi màu ấm quanh nó.", b("BRANCH_2B")),
   ("Gương mặt không cảm xúc", "Bạn để ý hai gương mặt: nghiêm, lặng, không cảm xúc, làm cả căn phòng trầm xuống.", b("BRANCH_2A")),
   ("Màu tối của rèm và áo", "Bạn để ý bảng màu: xanh sẫm, đen, nâu phủ gần hết bức tranh, chỉ còn vài mảng sáng.", b("BRANCH_2E"), CL),
   ("Cây đàn trông bị bỏ quên", "Bạn để ý cây đàn: nằm im trên kệ dưới, cạnh cuốn sách nhạc, như đã lâu không ai chơi.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Hai người đàn ông", "Bạn chọn hai người đàn ông: mình cùng nhìn gần trang phục, ánh mắt và những bàn tay của họ nhé.", b("BRANCH_2A")),
   ("Vệt xám dưới chân họ", "Bạn chọn vệt xám trên sàn: mình cùng nhìn gần cái hình kỳ lạ nằm giữa chân hai người nhé.", b("BRANCH_2B")),
   ("Kệ phía trên", "Bạn chọn kệ trên: mình cùng nhìn gần quả cầu và những dụng cụ bằng đồng nhé.", b("BRANCH_2C")),
   ("Kệ phía dưới", "Bạn chọn kệ dưới: mình cùng nhìn gần cây đàn, cuốn sách nhạc và quả địa cầu nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại: mình cùng nhìn cách hai người, chiếc kệ và sàn nhà được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh nhiều chi tiết.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn hai người đàn ông đứng hai bên chiếc kệ nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Trang phục rất khác nhau", "Một người khoác áo lông rộng và lụa hồng, người kia mặc áo dài tối màu kín cổ.", q("Q2A.2_A")),
   ("Ánh mắt nhìn thẳng", "Bạn để ý ánh mắt: cả hai nhìn thẳng ra phía người xem, điềm tĩnh và rất khó đoán.", q("Q2A.2_B")),
   ("Dáng đứng và bàn tay", "Một người cầm bao dao, một người tì tay lên cuốn sách: những bàn tay có chủ ý.", q("Q2A.2_C")),
   ("Họ đứng như hai cột trụ", "Bạn thấy hai cột trụ: hai người đứng thẳng hai bên chiếc kệ như hai cột đỡ một cánh cổng.", q("Q2A.2_D")),
 ], fb="Hai người đàn ông là chủ thể của bức chân dung, nhưng họ không phải là tất cả."),
 "Q2A.2_A": Q("Bạn thử so trang phục của hai người: bên trái lộng lẫy, bên phải kín đáo. Hai bộ trang phục gợi cho bạn điều gì về họ?", [
   ("Một người đời, một người tu", "Bạn đọc thấy một người đời và một người tu: áo lông lụa lộng lẫy bên trái, áo dài kín cổ bên phải.", None),
   ("Hai tính cách khác nhau", "Bạn đọc thấy hai tính cách: một người phô ra với áo khoác xòe rộng, một người thu lại trong áo dài tối.", None),
   ("Cả hai đều giàu có", "Bạn thấy cả hai đều giàu: lông thú bên trái, nhung và lông viền bên phải, đều là chất liệu đắt tiền.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: bạn thử nhìn tiếp ánh mắt và bàn tay, có khi họ sẽ tự kể nhiều hơn.", None),
 ], fb="Thời ấy, trang phục cho biết ngay người mặc thuộc tầng lớp và giới nào.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi hai người là ai, làm nghề gì", "C1")),
 "Q2A.3_A": Q("Nếu hai người đổi áo cho nhau, bạn nghĩ cách bạn nhìn họ sẽ thay đổi thế nào?", [
   ("Mình sẽ đoán sai về họ", "Bạn thấy mình sẽ đoán sai: trang phục là thứ đầu tiên ta dùng để đoán một người là ai.", None),
   ("Bức tranh mất cân bằng", "Bạn nhìn bằng bố cục: mảng lụa hồng, lông trắng bên trái đang cân với mảng áo tối bên phải.", None),
   ("Không khác mấy", "Với bạn, gương mặt và dáng đứng nói nhiều hơn bộ áo: họ vẫn là họ dù mặc gì.", None),
 ], fb="Thử đổi một chi tiết giúp thấy chi tiết ấy đang gánh vác điều gì.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải tả mỗi người bằng một từ, bạn chọn từ gì cho người bên trái?", [
   ("Tự tin", "Bạn chọn \"tự tin\": dáng đứng chân dạng, áo khoác xòe rộng, một người rất chắc chắn về mình.", None),
   ("Phô trương", "Bạn chọn \"phô trương\": áo lông, dây chuyền vàng, bao dao chạm khắc, mọi thứ đều để người khác thấy.", None),
   ("Mệt mỏi", "Bạn chọn \"mệt mỏi\": nhìn kỹ đôi mắt, có một chút uể oải sau vẻ oai vệ.", None),
   ("Nghiêm khắc", "Bạn chọn \"nghiêm khắc\": râu rậm, môi mím, ánh mắt thẳng, một gương mặt không dễ gần.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn thật lâu vào ánh mắt của hai người. Họ đang nhìn bạn, hay nhìn xuyên qua bạn?", [
   ("Nhìn thẳng vào mình", "Bạn thấy họ nhìn thẳng vào mình: ánh mắt hướng ra ngoài khiến mình như đang bị quan sát lại.", None),
   ("Nhìn xuyên qua mình", "Bạn thấy họ nhìn xuyên qua mình: ánh mắt dừng ở một điểm xa nào đó phía sau người xem.", None),
   ("Mỗi người một kiểu", "Bạn thấy mỗi người một kiểu: người bên trái nhìn thẳng hơn, người bên phải hơi trầm ngâm hơn.", None),
   ("Mình không chắc", "Không chắc cũng không sao: bạn thử che một người, chỉ nhìn người còn lại, rồi đổi lại nhé.", None),
 ], fb="Ánh mắt trong chân dung là cách nhân vật bắt chuyện với người xem qua nhiều thế kỷ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Hai người không nhìn nhau, cũng không nhìn những đồ vật quý giữa họ. Bạn nghĩ điều đó nói gì?", [
   ("Họ muốn được nhìn", "Bạn thấy họ muốn được nhìn: đây là một bức chân dung, nên họ hướng ra ngoài, về phía người ngắm.", None),
   ("Đồ vật nói thay họ", "Bạn thấy đồ vật nói thay họ: không cần nhìn, những dụng cụ và sách đã kể về học vấn của họ.", None),
   ("Có một khoảng cách giữa họ", "Bạn thấy một khoảng cách: đứng cạnh nhau mà không nhìn nhau, như ở hai thế giới riêng.", None),
 ], fb="Điều nhân vật không nhìn đôi khi cũng nói nhiều như điều họ nhìn.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Mình đã phóng to bàn tay người bên trái trên màn hình rồi đó: ông cầm một bao dao vàng có khắc chữ. Còn người bên phải tì tay lên một cuốn sách đóng. Theo bạn, hai vật ấy nói gì về hai người?", [
   ("Một người hành động, một người suy nghĩ", "Bạn thấy hành động và suy nghĩ: một bao dao ở người bên trái, một cuốn sách dưới tay người bên phải.", None),
   ("Cả hai đều quan trọng", "Bạn thấy cả hai đều là đồ quý: bao dao chạm khắc và cuốn sách đóng bìa đều cho thấy địa vị.", None),
   ("Mình chưa để ý những vật ấy", "Bao dao nằm trong tay phải người bên trái, cuốn sách dưới khuỷu tay người bên phải.", None),
 ], fb="Đồ vật cầm trong tay là cách họa sĩ giới thiệu nhân vật mà không cần chữ.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Mình đã phóng to chiếc mũ đen của người bên trái trên màn hình rồi đó. Bạn thử nhìn mép mũ: có một huy hiệu nhỏ đính ở đó. Nó có hình gì?", [
   ("Một chiếc đầu lâu nhỏ", "Một huy hiệu hình đầu lâu, rất nhỏ, ngay trên mũ của một người đang ở đỉnh cao.", None),
   ("Mình không nhìn rõ", "Huy hiệu rất nhỏ trên nền mũ đen: bạn thử phóng to phần mũ của người bên trái lên nhé.", None),
   ("Một món trang sức bình thường", "Bạn thấy một món trang sức: một điểm sáng nhỏ trên nền mũ đen, phóng to sẽ thấy hình dạng của nó.", None),
 ], fb="Có những chi tiết nhỏ đến mức phải đi tìm mới thấy, và chúng thường không tình cờ.", d=q("Q2A.4_C"),
    **trig("Người dùng hỏi về huy hiệu trên mũ", "C7")),
 "Q2A.4_C": Q("Mình đã phóng to ngực áo người bên trái trên màn hình rồi đó: một sợi dây chuyền vàng to, treo một mặt đeo có hình người nhỏ. Bạn nghĩ mặt đeo ấy nói gì về ông?", [
   ("Một phần thưởng, một tước hiệu", "Bạn đọc mặt đeo như một huân chương: dây xích nặng, đeo ngay giữa ngực để ai cũng thấy.", None),
   ("Chỉ là trang sức đắt tiền", "Bạn thấy vàng và dây xích to là một món trang sức, hợp với áo lông và lụa hồng.", None),
   ("Một dấu hiệu đức tin", "Bạn để ý hình người nhỏ trên mặt đeo, như một vị thánh bảo hộ ông mang theo bên mình.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn hình nhỏ ở giữa mặt đeo, xem nó đang làm gì nhé.", None),
 ], fb="Đồ đeo trên người là một cách chân dung kể về chỗ đứng của nhân vật.", d=b("BRANCH_3C")),
 "Q2A.2_D": Q("Hai người đứng hai bên, chiếc kệ ở giữa, như một cánh cổng. Bạn thấy bố cục này giống gì?", [
   ("Một sân khấu", "Bạn thấy một sân khấu: hai người như hai diễn viên đứng hai bên một bày biện ở giữa.", None),
   ("Một bàn thờ", "Bạn thấy một bàn thờ: bố cục đối xứng với đồ vật xếp tầng ở giữa gợi tới một nơi thờ phụng.", None),
   ("Một tủ trưng bày", "Bạn thấy một tủ trưng bày: chiếc kệ như tủ kính, hai người như hai người giữ tủ.", None),
 ], fb="Cách sắp xếp quen thuộc làm ta liên tưởng đến những nơi trang trọng.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Hai người đứng như cột trụ, còn trọng tâm bức tranh lại là những đồ vật ở giữa. Theo bạn, ai mới là nhân vật chính?", [
   ("Hai người đàn ông", "Bạn chọn hai người: đây là chân dung của họ, họ đứng hai bên và nhìn ra, vẫn là nhân vật chính.", b("BRANCH_3A")),
   ("Những đồ vật", "Bạn chọn đồ vật: chúng chiếm trung tâm, được chiếu sáng, và kể nhiều nhất về thế giới của hai người.", b("BRANCH_3C")),
   ("Mình muốn xem các dụng cụ trước", "Bạn muốn xem các dụng cụ trước: mình cùng nhìn gần kệ trên, nơi đồ đồng lấp lánh nhé.", b("BRANCH_2C")),
 ], fb="Câu hỏi ai là chính trong bức tranh này không có câu trả lời đơn giản."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn xuống sàn, nơi có một hình màu xám kéo xiên giữa chân hai người nhé. Lần đầu nhìn, bạn nghĩ nó là gì?", [
   ("Một vật bị kéo giãn", "Hình như bị kéo dài ra theo một hướng, giống hình phản chiếu trên mặt cong.", q("Q2B.2_A")),
   ("Một cái bóng", "Bạn thấy một cái bóng: màu xám như bóng, nhưng không khớp với bất kỳ vật nào trong phòng.", q("Q2B.2_A")),
   ("Một khúc xương hay vỏ ốc", "Bạn thấy một khúc xương hay vỏ ốc: hình cong, dài, màu ngà, ở lần nhìn đầu nó gợi đúng như vậy.", q("Q2B.2_B")),
   ("Mình không đoán được", "Đó có lẽ chính là phản ứng họa sĩ chờ đợi, mình cùng thử một cách nhìn khác nhé.", q("Q2B.2_A")),
 ], fb="Hình lạ trên sàn là chi tiết nổi tiếng nhất và cũng khó đọc nhất bức tranh."),
 "Q2B.2_A": Q("Mình thử một thí nghiệm: bạn nghiêng màn hình thật mạnh sang một bên, hoặc nhìn bức tranh từ sát mép phải lên. Hình xám ấy bây giờ trông thế nào?", [
   ("Thành một hộp sọ", "Bạn thấy nó hiện ra: nhìn nghiêng từ phía bên phải, hình xám co lại thành một hộp sọ người.", None),
   ("Gọn lại nhưng chưa rõ", "Bạn thấy nó gọn lại: thử nghiêng thêm nữa, gần như song song với màn hình, nhìn từ mép phải nhé.", None),
   ("Mình không làm được", "Không sao, màn hình phẳng khó nghiêng: mình sẽ cho bạn biết người ta đã thấy gì khi nhìn từ bên.", None),
 ], fb="Đây là phép phối cảnh biến dạng: hình chỉ hiện ra đúng khi nhìn từ một góc rất lệch.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi hình lạ trên sàn là gì", "C3")),
 "Q2B.3_A": Q("Một hộp sọ ẩn giữa những đồ vật quý và hai người đàn ông quyền lực. Bạn cảm thấy thế nào khi phát hiện ra nó?", [
   ("Giật mình, rợn người", "Phát hiện cái chết nằm ngay dưới chân hai người đang ở đỉnh cao là một cú giật mình.", None),
   ("Thích thú như giải được đố", "Bạn thấy thích thú: cảm giác \"à, ra là thế\" khi hình méo hóa thành hộp sọ là phần thưởng của câu đố.", None),
   ("Buồn", "Bạn thấy buồn: một hộp sọ giữa bao đồ quý như nhắc rằng mọi giàu sang rồi cũng qua đi.", None),
   ("Khó hiểu", "Bạn thấy khó hiểu: vì sao nó ở đó, và vì sao phải vẽ méo đi, là một câu hỏi rất đáng giữ lại.", None),
 ], fb="Cảm xúc khi phát hiện ra hộp sọ là một phần của trải nghiệm bức tranh muốn tạo ra.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nhìn thẳng thì thấy hai người và đồ vật rõ nét, nhưng hộp sọ méo mó. Nhìn nghiêng thì thấy hộp sọ, nhưng mọi thứ khác lại méo. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Không thể thấy cả hai cùng lúc", "Bạn thấy không thể nhìn cả hai cùng lúc: đời sống và cái chết như không cùng hiện rõ trong một ánh mắt.", None),
   ("Phải đổi góc nhìn mới thấy sự thật", "Một bài học về cách nhìn: có những điều chỉ hiện ra khi ta đứng ở chỗ khác.", None),
   ("Chỉ là trò khoe tài", "Bạn thấy một màn khoe tài: vẽ một hình méo mà vẫn đúng khi nhìn nghiêng cần một tay nghề rất cao.", None),
 ], fb="Một kỹ thuật thị giác có thể đồng thời là một câu hỏi về cách nhìn cuộc đời.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ màu sắc của hình trên sàn so với mọi thứ quanh nó. Bạn thấy khác thế nào?", [
   ("Xám nhợt, không có màu ấm", "Bạn để ý màu xám nhợt: giữa đỏ, xanh, vàng ấm áp quanh nó, đây là mảng duy nhất lạnh tanh.", None),
   ("Không có bóng đổ như vật khác", "Bạn để ý nó không đổ bóng: nó như không nằm trong cùng ánh sáng với mọi vật khác trong phòng.", None),
   ("Nó trông như được vẽ chồng lên", "Bạn thấy nó như được vẽ chồng lên: đặt xiên qua sàn khảm, như đến từ một thế giới khác.", None),
 ], fb="Màu sắc và ánh sáng khác biệt là dấu hiệu vật ấy được vẽ theo một luật riêng.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Có người cho rằng bức tranh được treo cạnh một cửa ra vào hay cầu thang, để người đi ngang bỗng thấy hộp sọ hiện ra. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Một bức tranh 'bất ngờ' dành cho người đi ngang qua: rất táo bạo với thời ấy.", None),
   ("Khó tin", "Bạn thấy khó tin: một ý tưởng hay, nhưng chỉ là suy đoán, không có gì cho biết tranh từng treo ở đâu.", None),
   ("Mình muốn biết thêm các giả thuyết", "Bạn muốn biết thêm các giả thuyết: mình cùng giữ câu hỏi ấy, phần câu chuyện phía sau sẽ quay lại nhé.", None),
 ], fb="Các giả thuyết về cách xem hộp sọ cho thấy bức tranh này vẫn còn là một câu đố mở.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết thêm các giả thuyết về hộp sọ", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn kệ trên, nơi phủ tấm thảm hoa văn và đặt nhiều dụng cụ bằng đồng nhé. Thứ gì thu hút bạn đầu tiên?", [
   ("Quả cầu thiên văn", "Bạn để ý quả cầu thiên văn: một quả cầu xanh vẽ các chòm sao, đặt ở góc trái kệ trên.", q("Q2C.2_A")),
   ("Những dụng cụ có vạch chia", "Có những dụng cụ hình trụ, hình bán nguyệt, nhiều mặt: đều có vạch chia nhỏ.", q("Q2C.2_B")),
   ("Tấm thảm hoa văn", "Bạn để ý tấm thảm: nền đỏ với hoa văn hình học, phủ kín mặt kệ trên rồi rủ xuống mép.", q("Q2C.2_C")),
   ("Cách đồ vật được sắp xếp", "Bạn để ý cách sắp xếp: đồ vật san sát mà vẫn gọn gàng, mỗi thứ một chỗ như trong tủ trưng bày.", q("Q2C.2_B")),
 ], fb="Kệ trên là thế giới của bầu trời và thời gian."),
 "Q2C.2_A": Q("Quả cầu thiên văn mô tả bầu trời, không phải mặt đất. Bạn nghĩ người thời ấy muốn khoe điều gì khi đặt nó trong chân dung?", [
   ("Hiểu biết về vũ trụ", "Bạn nghĩ họ khoe hiểu biết: biết đọc bầu trời, đo các vì sao là dấu hiệu của học vấn cao.", None),
   ("Sự giàu có", "Bạn nghĩ họ khoe sự giàu có: những dụng cụ tinh xảo bằng đồng như vậy chỉ người giàu mới có.", None),
   ("Sự tò mò về thế giới", "Bạn nghĩ họ khoe sự tò mò: muốn hiểu cả bầu trời là muốn thuộc về một thời của những khám phá.", None),
 ], fb="Đồ vật trong chân dung là cách nhân vật tự giới thiệu với hậu thế.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi các dụng cụ là gì", "C5")),
 "Q2C.3_A": Q("Phần lớn dụng cụ trên kệ trên dùng để đo thời gian và bầu trời. Theo bạn, vì sao thời gian lại quan trọng trong bức tranh này?", [
   ("Vì đây là một khoảnh khắc cụ thể", "Bạn thấy một khoảnh khắc cụ thể: các dụng cụ như cùng chỉ một ngày, một giờ trong đời hai người.", None),
   ("Vì thời gian trôi qua", "Bạn thấy thời gian trôi: đo thời gian cũng là nhắc rằng nó không bao giờ đứng yên.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình để nó mở: bạn thử nhìn lại mặt số trên những dụng cụ ở kệ trên nhé.", None),
 ], fb="Thời gian là một sợi chỉ ngầm nối các đồ vật trong bức tranh.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử chọn một dụng cụ bất kỳ và nhìn thật gần: vạch chia, con số, bóng sáng trên kim loại. Bạn thấy họa sĩ vẽ chúng thế nào?", [
   ("Chính xác như thật", "Bạn thấy sự chính xác: vạch chia, mặt số, ánh đồng trên từng mặt đều rõ như một vật thật.", None),
   ("Như đang khoe tài", "Bạn thấy một màn khoe tài: vẽ được từng vạch chia nhỏ trên kim loại cũng là cách khoe tay nghề.", None),
   ("Mình không hiểu chúng dùng làm gì", "Không sao, chính các dụng cụ này cũng là một câu đố: bạn chỉ cần thấy chúng được vẽ kỹ tới mức nào.", None),
 ], fb="Sự tỉ mỉ trong từng vạch chia cho thấy họa sĩ học từ truyền thống vẽ chi tiết của Hà Lan.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi họa sĩ vẽ bằng kỹ thuật gì", "C10")),
 "Q2C.3_B": Q("Nếu thay tất cả dụng cụ bằng một bình hoa lớn, bạn nghĩ bức tranh sẽ nói gì khác về hai người?", [
   ("Họ chỉ còn giàu, không còn uyên bác", "Bạn thấy họ chỉ còn giàu: hoa nói về vẻ đẹp, còn dụng cụ nói về tri thức và sự tìm hiểu.", None),
   ("Bức tranh nhẹ nhàng hơn", "Bạn thấy bức tranh nhẹ nhàng hơn: một bình hoa sẽ làm căn phòng bớt nghiêm trang, bớt lạnh.", None),
   ("Mất đi câu đố", "Bạn thấy câu đố sẽ mất: không còn dụng cụ thì cũng không còn những manh mối để giải.", None),
 ], fb="Thay một nhóm đồ vật giúp thấy nhóm ấy đang kể gì về nhân vật.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Tấm thảm phủ kệ trên có hoa văn hình học đỏ và vàng. Bạn thấy nó làm gì cho phần trên của bức tranh?", [
   ("Thêm màu ấm", "Bạn thấy màu ấm: mảng đỏ của thảm làm sáng lên vùng giữa tranh, giữa rèm xanh và áo tối.", None),
   ("Nối hai người lại với nhau", "Bạn thấy một sợi dây nối: tấm thảm trải ngang từ khuỷu tay người này tới người kia.", None),
   ("Thể hiện sự giàu có", "Bạn thấy sự giàu có: một tấm thảm hoa văn từ phương xa trải lên kệ chứ không trải dưới sàn.", None),
 ], fb="Tấm thảm là một chi tiết trang trí, nhưng cũng là một lời kể về thương mại và giàu sang.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về tấm thảm", "C9")),
 "Q2C.3_C": Q("Mình đã phóng to quả cầu xanh và những dụng cụ bên cạnh trên màn hình rồi đó. Nhìn gần, bạn thấy điều gì trên chúng?", [
   ("Các chòm sao trên quả cầu", "Bạn để ý quả cầu xanh vẽ những hình người và con vật, như một tấm bản đồ bầu trời.", None),
   ("Vạch chia và con số", "Bạn để ý dụng cụ hình bán nguyệt có những vạch chia rất nhỏ, như một chiếc thước đo trời.", None),
   ("Ánh sáng trên kim loại", "Bạn để ý đồ đồng bắt sáng lấp lánh, mỗi mặt một độ sáng khác nhau, như vật thật.", None),
   ("Mình không chắc", "Không sao, bạn thử chọn một dụng cụ rồi dò theo các vạch trên mép nó nhé.", None),
 ], fb="Nhìn gần từng dụng cụ cho thấy họa sĩ đã vẽ chúng kỹ tới mức nào.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn kệ dưới nhé, nơi có quả địa cầu, cây đàn, sách và sáo. Điều gì ở đây bạn thấy trước tiên?", [
   ("Quả địa cầu", "Bạn để ý quả địa cầu: các vùng đất và biển vẽ trên một quả cầu nhỏ, ở góc trái kệ dưới.", q("Q2D.2_A")),
   ("Cây đàn luýt", "Bạn để ý cây đàn: thân gỗ tròn bóng, cần đàn dài nằm nghiêng ngay giữa kệ dưới.", q("Q2D.2_B")),
   ("Cuốn sách nhạc mở", "Bạn để ý cuốn sách mở: hai trang có nốt nhạc và lời ca, rõ tới mức gần như đọc được.", q("Q2D.2_C")),
   ("Hộp sáo bên dưới", "Bạn để ý hộp sáo: mấy ống sáo xếp trong một chiếc hộp nằm khuất ngay dưới cần đàn.", q("Q2D.2_D")),
 ], fb="Kệ dưới là thế giới của mặt đất: học hành, âm nhạc, đời sống con người."),
 "Q2D.2_A": Q("Quả địa cầu ở kệ dưới, quả cầu thiên văn ở kệ trên. Bạn thấy sự sắp xếp này có ý nghĩa gì không?", [
   ("Trời ở trên, đất ở dưới", "Bạn thấy trời ở trên, đất ở dưới: quả cầu các vì sao ở kệ trên, quả địa cầu ở kệ dưới.", None),
   ("Như hai tầng của thế giới", "Bạn thấy hai tầng của thế giới: hai quả cầu như một vũ trụ thu nhỏ xếp lên chiếc kệ.", None),
   ("Mình nghĩ chỉ là cách bày", "Với bạn, đó chỉ là cách bày: đồ lớn đặt chỗ rộng, đồ nhỏ đặt chỗ hẹp, cho gọn gàng.", None),
 ], fb="Vị trí của đồ vật trên dưới có thể kể về một trật tự mà người thời ấy tin.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Bức tranh được vẽ vào thời của những chuyến đi biển và khám phá lớn. Bạn nghĩ quả địa cầu nói gì về thế giới của hai người?", [
   ("Thế giới đang mở rộng", "Bản đồ đang được vẽ lại liên tục, và họ là những người đi lại giữa các quốc gia.", None),
   ("Họ có tầm nhìn rộng", "Bạn thấy tầm nhìn rộng: người đi lại giữa các nước cần hiểu cả thế giới, không chỉ quê hương mình.", None),
   ("Mình không chắc", "Không chắc cũng không sao, quả địa cầu này vẫn còn nhiều điều chưa giải hết.", None),
 ], fb="Quả địa cầu trong tranh là một bức ảnh chụp về cách người thời ấy nhìn thế giới.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Mình đã phóng to cây đàn luýt trên màn hình rồi đó. Bạn thử nhìn thật kỹ phần dây chạy dọc cần đàn. Bạn có thấy điều gì bất thường không?", [
   ("Có một dây bị đứt", "Bạn tìm thấy sợi dây đứt: một dây đàn bung ra trên cần đàn, nhỏ tới mức rất dễ lướt qua.", None),
   ("Không thấy gì lạ", "Chưa thấy cũng dễ hiểu: bạn thử phóng to phần cần đàn và đếm từng sợi dây nhé.", None),
   ("Cây đàn bị bỏ quên", "Bạn thấy cây đàn bị bỏ quên: nằm im trên kệ, nghiêng sang một bên, như lâu rồi không ai chơi.", None),
 ], fb="Một sợi dây đứt là chi tiết nhỏ nhưng mang một ý nghĩa rất lớn với người thời ấy.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Một cây đàn đứt dây thì không thể chơi hòa âm. Theo bạn, điều đó có thể là ẩn ý về điều gì?", [
   ("Sự bất hòa", "Bạn thấy sự bất hòa: một cây đàn không còn chơi được hòa âm là hình ảnh của những điều không hòa hợp.", None),
   ("Một mất mát", "Bạn thấy một mất mát: sợi dây đứt như một điều gì đó đã mất, không dễ nối lại.", None),
   ("Chỉ là sự tình cờ", "Với bạn, đó có thể chỉ là tình cờ: họa sĩ vẽ đúng cây đàn đang nằm trước mặt mình.", None),
 ], fb="Đồ vật trong tranh thời ấy thường được chọn để gợi ý nghĩa, không chỉ để trang trí.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cây đàn đứt dây có ý nghĩa gì", "C6")),
 "Q2D.2_C": Q("Mình đã phóng to cuốn sách mở trên màn hình rồi đó: có nốt nhạc và lời ca in rõ. Bạn nghĩ vì sao họa sĩ cho cuốn sách mở ra, chứ không đóng lại?", [
   ("Để người xem đọc được", "Bạn thấy một lời mời đọc: cuốn sách mở hướng về người xem, như một lời nhắn được để lại.", None),
   ("Để cho thấy họ đang dùng nó", "Bạn thấy sách đang được dùng: một cuốn sách mở là sách đang được đọc, đang được hát.", None),
   ("Để khoe kỹ thuật", "Bạn thấy một thử thách tay nghề: vẽ được từng nốt nhạc rõ ràng trên trang sách không hề dễ.", None),
 ], fb="Một trang sách mở trong tranh thường không phải là trang được chọn ngẫu nhiên.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Cuốn sách nhạc nằm ngay cạnh cây đàn đứt dây. Hai đồ vật nằm cạnh nhau khiến bạn nghĩ gì?", [
   ("Như một câu chuyện về âm nhạc tan vỡ", "Bạn thấy âm nhạc tan vỡ: bài ca vẫn nằm trên trang, nhưng cây đàn bên cạnh đã không chơi được.", None),
   ("Như hai ý trái ngược", "Bạn thấy hai ý trái ngược: một bên là bài ca, một bên là sợi dây đứt, đặt sát nhau.", None),
   ("Mình muốn biết đó là sách gì", "Bạn muốn biết đó là sách gì: mình cùng giữ câu hỏi ấy, phần câu chuyện phía sau sẽ quay lại nhé.", None),
 ], fb="Hai đồ vật đặt cạnh nhau có thể tạo nên một ý nghĩa mà mỗi thứ riêng lẻ không có.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết cuốn sách là sách gì", b("BRANCH_3D"))),
 "Q2D.2_D": Q("Mình đã phóng to hộp sáo dưới cần đàn trên màn hình rồi đó: mấy ống sáo xếp trong hộp, có một chỗ dường như bị trống. Bạn thấy chi tiết ấy thế nào?", [
   ("Như thiếu mất một ống", "Một chỗ trống trong hộp sáo gợi cảm giác có thứ gì đã mất, giống sợi dây đàn đứt.", None),
   ("Chỉ là đồ vật bình thường", "Với bạn, hộp sáo chỉ là một nhạc cụ khác trên kệ, không cần mang thêm nghĩa nào.", None),
   ("Mình không nhìn rõ", "Hộp sáo nằm khuất dưới cần đàn: bạn thử phóng to góc ấy và đếm các ống sáo nhé.", None),
 ], fb="Những chỗ trống nhỏ trong tranh đôi khi cũng mang ý nghĩa như một vật được vẽ.", d=q("Q2D.3_D")),
 "Q2D.3_D": Q("Âm nhạc chiếm cả kệ dưới mà không ai đang chơi. Một căn phòng đầy nhạc cụ im lặng khiến bạn cảm thấy thế nào?", [
   ("Trống trải", "Bạn thấy trống trải: nhạc cụ không ai chơi làm căn phòng sang trọng bỗng như vắng tiếng.", None),
   ("Trang nghiêm", "Bạn thấy trang nghiêm: sự im lặng của nhạc cụ hợp với vẻ nghiêm của hai gương mặt.", None),
   ("Như đang chờ đợi", "Bạn thấy sự chờ đợi: âm nhạc như chỉ tạm dừng, chờ ai đó cầm cây đàn lên.", None),
 ], fb="Sự im lặng của nhạc cụ là một kiểu âm thanh riêng trong bức tranh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục bức tranh thế nào?", [
   ("Đối xứng hai bên", "Bạn thấy sự đối xứng: hai người hai bên, chiếc kệ ở giữa, cân nhau như hai cánh cửa.", None),
   ("Chia thành ba tầng", "Bạn thấy ba tầng: kệ trên, kệ dưới và sàn nhà chồng lên nhau như ba tầng của một tòa nhà.", None),
   ("Có một vệt xiên phá vỡ trật tự", "Bạn thấy vệt xiên phá vỡ trật tự: hình xám trên sàn chạy chéo, ngược với mọi đường thẳng đứng.", None),
   ("Chật chội", "Bạn thấy sự chật chội: hai người và đống đồ vật chiếm gần hết khung, ít chỗ để mắt nghỉ.", None),
 ], fb="Trật tự của bố cục làm nổi bật cái phá vỡ trật tự.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về ý nghĩa ba tầng", "C12")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào chiếm nhiều nhất?", [
   ("Xanh lục của tấm rèm", "Bạn để ý xanh lục: tấm rèm gấm phủ kín nền phía sau, từ mép trái sang mép phải.", None),
   ("Hồng và đen của trang phục", "Bạn để ý hồng và đen: lụa hồng và áo đen tạo nên hai mảng tương phản mạnh ở bên trái.", None),
   ("Đỏ của tấm thảm", "Bạn để ý mảng đỏ: tấm thảm ở giữa kéo mắt người xem vào chiếc kệ giữa hai người.", None),
   ("Xám của hình trên sàn", "Bạn để ý mảng xám: hình trên sàn là màu lạc lõng nhất giữa một bảng màu ấm và sâu.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hai người đàn ông, chỉ để lại chiếc kệ đầy đồ ở giữa trên màn hình. Khi không còn ai đứng hai bên, chiếc kệ trông thế nào?", [
   ("Như một tủ trưng bày", "Bạn thấy đồ vật xếp tầng, gọn gàng, như một tủ kính trong viện bảo tàng.", None),
   ("Như một bức tĩnh vật", "Bạn thấy chiếc kệ đứng được một mình, như một bức tranh đồ vật hoàn chỉnh.", None),
   ("Trống trải, thiếu chủ", "Bạn để ý không còn ai, đồ vật bỗng như bị bỏ lại, không biết của ai.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn kệ trên rồi kệ dưới, xem tầng nào giữ mắt mình lâu hơn nhé.", None),
 ], fb="Che hai người đi giúp mình thấy đồ vật kể được bao nhiêu khi đứng một mình.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt hai người", "Bạn tìm thấy hai gương mặt: sáng rõ trên nền rèm tối, như được đặt dưới một ngọn đèn.", q("Q2E.3_A")),
   ("Các dụng cụ bằng đồng", "Bạn tìm thấy đồ đồng: các dụng cụ bắt sáng, lấp lánh ngay giữa tranh.", q("Q2E.3_B")),
   ("Tay áo lụa hồng", "Bạn tìm thấy tay áo lụa hồng: lớp lụa phản chiếu ánh sáng mạnh nhất ở bên trái.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, ánh sáng ở đây khá đều: mình thử nhìn lên góc trên cùng bên trái nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu đều lên hai gương mặt, không có bóng tối sâu. Điều đó làm họ trông như thế nào?", [
   ("Rõ ràng, chân thực", "Bạn thấy sự rõ ràng: như dưới ánh sáng ban ngày, từng sợi râu, từng nếp da đều hiện ra.", None),
   ("Lạnh lùng, như tượng", "Bạn thấy sự lạnh lùng: ánh sáng đều làm gương mặt bất động như được tạc từ đá.", None),
   ("Quan trọng", "Bạn thấy sự tôn vinh: hai gương mặt sáng nhất trên nền tối, như được chọn để mắt dừng lại.", None),
 ], fb="Cách chiếu sáng gương mặt cho thấy họa sĩ muốn ta nhìn nhân vật thế nào.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Các dụng cụ bằng đồng lấp lánh ánh sáng ở giữa tranh. Ánh sáng ấy làm chúng trông thế nào?", [
   ("Quý giá", "Bạn thấy sự quý giá: kim loại sáng bóng là đồ được lau chùi, chăm chút, rất đắt tiền.", None),
   ("Như trung tâm của bức tranh", "Bạn thấy một trung tâm: ánh sáng trên đồ đồng kéo mắt về giữa, nơi đồ vật được bày.", None),
   ("Lạnh lẽo", "Bạn thấy sự lạnh lẽo: ánh kim loại sắc và lạnh, khác hẳn hơi ấm của lông thú và lụa.", None),
 ], fb="Ánh sáng trên đồ vật cũng là một cách kể về giá trị của chúng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Mình đã phóng to góc trên cùng bên trái trên màn hình rồi đó, sát mép tấm rèm. Có một vật rất nhỏ gần như bị che kín. Đó là gì?", [
   ("Một cây thánh giá", "Bạn nhìn ra một cây thánh giá nhỏ màu bạc, bị mép rèm che gần hết, nằm sát góc trên bên trái.", None),
   ("Mình không nhìn thấy", "Vật ấy rất nhỏ và tối: bạn thử phóng to góc trên cùng bên trái, ngay mép tấm rèm nhé.", None),
   ("Một món trang trí", "Bạn thấy một món trang trí: nhìn lướt thì đúng vậy, phóng to sẽ thấy rõ hình dáng của nó.", None),
 ], fb="Một vật bị che gần hết vẫn có mặt, và đôi khi chính vì bị che mà nó đáng chú ý.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về vật ở góc trên bên trái", "C7")),
 "Q2E.4": Q("Trong bức tranh có ba thứ liên quan đến cái chết hoặc đức tin nằm ở ba chỗ khó thấy: hộp sọ méo, huy hiệu trên mũ, cây thánh giá sau rèm. Bạn nghĩ vì sao họa sĩ giấu chúng?", [
   ("Để người xem phải tìm", "Bạn nghĩ để người xem phải tìm: những thứ phải tìm mới thấy thường đọng lại lâu hơn.", None),
   ("Vì đó là điều người ta không muốn nhìn", "Bạn nghĩ vì đó là điều người ta không muốn nhìn: cái chết ai cũng biết nhưng ít ai muốn nhìn thẳng.", None),
   ("Để không làm lu mờ hai người", "Bạn nghĩ để không làm lu mờ hai người: họ vẫn là chủ thể, những lời nhắc kia chỉ nằm ở rìa.", None),
 ], fb="Giấu một điều quan trọng ở chỗ khó thấy là một cách để nó được nhớ lâu hơn.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Hai người đàn ông đứng tự tin, còn dưới chân họ là một hộp sọ méo. Bạn thấy hai điều ấy đặt cạnh nhau muốn nói gì?",
   "Nếu hai người cúi xuống nhìn thấy hộp sọ, bạn nghĩ gương mặt họ sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Kệ trên là bầu trời và thời gian, kệ dưới là mặt đất và âm nhạc. Bạn thấy hai tầng này bổ sung hay đối lập nhau?",
   "Nếu đổi chỗ hai kệ, đặt quả địa cầu lên trên và quả cầu thiên văn xuống dưới, bạn nghĩ có điều gì sai không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Hai người không nhìn những dụng cụ quý giữa họ. Bạn nghĩ các dụng cụ ấy đang nói thay họ điều gì?",
   "Nếu một trong hai người đang cầm quả cầu thiên văn, bạn nghĩ bức tranh sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Cây đàn đứt dây và hộp sọ méo đều là những chi tiết dễ bị bỏ qua. Bạn thấy chúng có liên quan đến nhau không?",
   "Nếu cây đàn còn nguyên dây và sàn nhà không có hộp sọ, bạn nghĩ bức tranh có còn bí ẩn không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Bố cục ngay ngắn, chỉ có hình trên sàn là xiên chéo. Bạn thấy sự phá vỡ ấy có tác dụng gì?",
   "Nếu hộp sọ được vẽ thẳng, rõ ràng, giữa sàn nhà, bạn nghĩ cảm giác của bức tranh sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Hai gương mặt được chiếu sáng rõ, còn cây thánh giá bị che trong góc tối. Bạn thấy sự sắp xếp ánh sáng ấy kể điều gì?",
   "Nếu tấm rèm được kéo ra để lộ cây thánh giá, bạn nghĩ hai người có còn là trung tâm của bức tranh không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, hai người đàn ông đang thể hiện thái độ gì?", [
   ("Tự tin", "Dáng đứng vững, ánh mắt thẳng, đồ vật quý quanh mình: họ rất chắc về vị trí của mình.", q("Q3A.2_A")),
   ("Kiêu hãnh", "Bạn thấy sự kiêu hãnh: họ muốn được nhìn cùng với mọi thứ họ có và mọi điều họ biết.", q("Q3A.2_B")),
   ("Trầm tư", "Bạn thấy sự trầm tư: một chút suy nghĩ trong ánh mắt, nhất là ở người áo tối bên phải.", q("Q3A.2_C")),
   ("Dè dặt", "Bạn thấy sự dè dặt: đứng xa nhau, không nhìn nhau, không cười, họ giữ kín cảm xúc.", q("Q3A.2_D")),
   ("Nhiều thái độ cùng lúc", "Bạn thấy nhiều thái độ cùng lúc: mỗi người một vẻ, và mỗi vẻ lại có nhiều lớp chồng lên.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật: hai gương mặt này vốn được vẽ để giữ kín.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự tự tin của họ dựa vào điều gì, theo bạn?", [
   ("Địa vị và quyền lực", "Bạn thấy địa vị và quyền lực: hai người đại diện cho vua chúa và giáo hội, với mọi thứ quanh mình.", None),
   ("Học vấn", "Bạn thấy học vấn: những dụng cụ, sách, quả cầu cho thấy họ tự hào về hiểu biết của mình.", None),
   ("Tuổi trẻ", "Bạn thấy tuổi trẻ: cả hai còn trẻ, râu còn đen, đang ở thời đỉnh cao của cuộc đời.", None),
 ], fb="Sự tự tin trong chân dung luôn được dựng lên từ một điều gì đó cụ thể.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Hộp sọ dưới chân họ có làm sự tự tin ấy lung lay trong mắt bạn không?", [
   ("Có, rất nhiều", "Bạn thấy sự tự tin lung lay nhiều: cái chết nằm ngay dưới chân khiến mọi vẻ vững vàng trở nên mong manh.", None),
   ("Một chút", "Bạn thấy nó lung lay một chút: hộp sọ như một lời thì thầm, không đủ phá vỡ dáng đứng ấy.", None),
   ("Không, họ vẫn rất vững", "Với bạn, hai người vẫn đứng vững: hộp sọ ở đó nhưng không làm họ bớt chắc chắn.", None),
 ], fb="Đặt cạnh nhau sự tự tin và cái chết là cách bức tranh đặt câu hỏi cho người xem.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Kiêu hãnh có thể là một điều tốt hoặc không. Bạn thấy sự kiêu hãnh của họ thế nào?", [
   ("Xứng đáng", "Bạn thấy sự kiêu hãnh xứng đáng: với những gì họ biết và đạt được, họ có lý do để tự hào.", None),
   ("Hơi quá", "Bạn thấy hơi quá: phô bày nhiều đồ quý như vậy có thể bị coi là khoe khoang.", None),
   ("Bị nhắc nhở bởi hộp sọ", "Bạn thấy hộp sọ đang nhắc nhở: nằm ngay dưới chân, nó đặt một giới hạn cho mọi kiêu hãnh.", None),
 ], fb="Đánh giá thái độ của nhân vật cũng là cách nhìn vào giá trị của chính mình.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Bạn thấy sự trầm tư rõ nhất ở ai?", [
   ("Người bên phải", "Bạn chọn người bên phải: áo dài tối màu, tay tì lên sách, trông kín đáo và suy tư hơn.", None),
   ("Người bên trái", "Bạn chọn người bên trái: dưới vẻ oai vệ, ánh mắt ông cũng có một chút mệt mỏi.", None),
   ("Cả hai", "Bạn thấy ở cả hai: hai gương mặt đều như đang nghĩ về một điều gì không nói ra.", None),
 ], fb="Sự trầm tư thường ẩn sau vẻ ngoài nghiêm trang.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn nghĩ họ đang trầm tư về điều gì?", [
   ("Về những xung đột của thời mình", "Bạn nghĩ họ trầm tư về những xung đột: thời ấy đầy biến động về tôn giáo và chính trị.", q("Q3A.4")),
   ("Về cái chết", "Bạn nghĩ họ trầm tư về cái chết: huy hiệu đầu lâu nhỏ trên mũ cho thấy ý nghĩ ấy luôn gần.", q("Q3A.4")),
   ("Về công việc ngoại giao", "Bạn nghĩ họ trầm tư về công việc: những người đi sứ luôn mang theo những điều không được nói.", q("Q3A.4")),
   ("Mình muốn nghĩ về không gian quanh họ", "Bạn muốn nghĩ về không gian quanh họ: mình cùng nghĩ về ba tầng kệ trên, kệ dưới và sàn nhà nhé.", b("BRANCH_3C")),
 ], fb="Đoán ý nghĩ của nhân vật là cách bước vào câu chuyện của họ."),
 "Q3A.2_D": Q("Sự dè dặt của họ có thể đến từ đâu, theo bạn?", [
   ("Từ nghề ngoại giao", "Bạn nghĩ đến nghề nghiệp: người làm ngoại giao thường giữ kín cảm xúc trước người lạ.", None),
   ("Từ quy ước của tranh chân dung", "Bạn nghĩ đến quy ước: chân dung trang trọng thời ấy hiếm khi vẽ một nụ cười.", None),
   ("Từ những điều họ biết mà không nói", "Bạn nghĩ đến những bí mật: có lẽ họ biết những điều mà người xem không được biết.", None),
 ], fb="Sự dè dặt cũng có thể là một cách thể hiện quyền lực.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai người, bạn thấy thái độ của họ giống hay khác nhau nhiều?", [
   ("Khác nhau rõ", "Bạn thấy hai thái độ khác nhau: một người phô ra, một người thu lại, như hai mặt bổ sung.", None),
   ("Giống nhau nhiều", "Bạn thấy hai thái độ giống nhau: cả hai đều nghiêm trang, tự tin và giữ kín cảm xúc.", None),
   ("Mình chưa so sánh được", "Chưa so được cũng không sao: bạn thử che người này rồi người kia, so từng gương mặt nhé.", None),
 ], fb="So sánh hai nhân vật là cách thấy mỗi người rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên thái độ cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai người đàn ông", "Bạn muốn quay lại hai người: ánh mắt và bàn tay của họ vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn giữ nhiều khả năng: hai gương mặt kín đáo vốn cho phép nhiều cách đọc cùng lúc.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng: mình cùng nhìn bức tranh từ một góc khác, có khi sẽ thấy điều mới nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn chỗ đứng của người xem: mình cùng nghĩ xem phải đứng đâu mới thấy hết bức tranh nhé.", b("BRANCH_3B")),
   ("Trời, đất và cái chết", "Bạn chọn trời, đất và cái chết: mình cùng nghĩ về kệ trên, kệ dưới và sàn nhà nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một gương mặt, cũng có thể giữ lại cả một thời đại. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Hai con người ở đỉnh cao", "Bạn thấy hai con người ở đỉnh cao: trẻ, quyền lực, hiểu biết, được giữ lại đúng lúc rực rỡ nhất.", None),
   ("Một thời đại nhiều biến động", "Bạn thấy một thời đại biến động: cây đàn đứt dây, quả địa cầu, cuốn sách nhạc là những manh mối.", None),
   ("Một lời nhắc về cái chết", "Bạn thấy một lời nhắc về cái chết: giữa mọi giàu sang, hộp sọ nằm xiên dưới chân hai người.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao: bức tranh vừa là chân dung vừa là câu đố, câu hỏi này vẫn còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ người khác cũng thấy giống: những manh mối trên kệ và trên sàn đủ rõ để nhiều người cùng thấy.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: có người chỉ thấy hai người giàu, có người thấy cả một câu đố.", None),
   ("Tùy họ có phát hiện ra hộp sọ không", "Bạn để ý điều này: thấy hay không thấy hộp sọ có thể làm thay đổi cả cách đọc bức tranh.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình: nó đã dựa vào những chi tiết bạn tự thấy, như hình trên sàn và đồ trên kệ.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử hướng khác: mình cùng nhìn lại bức tranh từ một góc chưa đi qua nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh này buộc người xem phải đổi chỗ đứng mới thấy hết. Bạn nghĩ điều đó biến người xem thành gì?", [
   ("Một người đi tìm", "Bạn thấy mình là người đi tìm: phải chủ động đổi chỗ đứng mới thấy hết điều bức tranh giấu.", q("Q3B.2_A")),
   ("Một người bị bất ngờ", "Bạn thấy mình là người bị bất ngờ: đang đi ngang qua, bỗng thấy hộp sọ hiện ra dưới chân hai người.", q("Q3B.2_B")),
   ("Một người được thử thách", "Bạn thấy mình được thử thách: bức tranh như một bài kiểm tra xem người xem có nhìn kỹ không.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một vị trí: đứng thẳng trước tranh, nhìn nó như nó hiện ra.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này thì bắt người xem phải bước đi."),
 "Q3B.2_A": Q("Bạn có thích những tác phẩm bắt mình phải tìm tòi không, hay thích những tác phẩm nói thẳng?", [
   ("Thích phải tìm tòi", "Bạn thích phải tìm tòi: điều mình tự tìm ra, như hộp sọ méo, luôn đọng lại lâu hơn điều được kể.", None),
   ("Thích nói thẳng", "Bạn thích nói thẳng: một tác phẩm rõ ràng cũng có sức mạnh riêng, không bắt ai phải đoán.", None),
   ("Tùy từng lúc", "Bạn chọn tùy lúc: có hôm muốn giải đố như bức tranh này, có hôm chỉ muốn ngắm.", None),
 ], fb="Cách mình thích xem tranh cũng nói lên cách mình nhìn thế giới.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Hãy tưởng tượng bạn đang bước ra khỏi phòng, ngoái lại và bỗng thấy hộp sọ hiện ra. Bạn sẽ cảm thấy thế nào?", [
   ("Rùng mình", "Bạn thấy rùng mình: cái chết bỗng hiện ra đúng lúc mình đang rời đi, một cảm giác rất mạnh.", None),
   ("Thích thú", "Bạn thấy thích thú: như vừa phát hiện một bí mật mà người khác trong phòng chưa biết.", None),
   ("Muốn quay lại nhìn kỹ", "Bạn muốn quay lại nhìn kỹ: một hình vừa thoáng hiện ra là lý do để bước lại gần bức tranh.", None),
 ], fb="Một bức tranh có thể được thiết kế để tác động đúng vào lúc người xem không ngờ nhất.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn không biết trước về hộp sọ, bạn nghĩ mình có phát hiện ra nó không?", [
   ("Có, mình sẽ thấy nó lạ", "Bạn nghĩ mình sẽ thấy nó lạ: hình xám ấy đủ khác mọi thứ quanh nó để làm mắt vấp lại.", None),
   ("Có lẽ không", "Bạn nghĩ có lẽ không: nhiều người xem lướt qua chỉ thấy một vệt lạ, không nhận ra hộp sọ.", None),
   ("Mình sẽ thấy nhưng không hiểu", "Bạn nghĩ mình sẽ thấy mà chưa hiểu: thấy một điều lạ là bước đầu tiên của mọi khám phá.", None),
 ], fb="Thành thật với cách nhìn của mình là điểm khởi đầu tốt nhất.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng hai người đàn ông có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn xuống chân chúng tôi", "Bạn nghe câu \"hãy nhìn xuống chân chúng tôi\": một lời gợi ý về bí mật đang nằm xiên trên sàn.", None),
   ("Hãy nhớ chúng tôi đã từng ở đây", "Bạn nghe câu \"hãy nhớ chúng tôi đã ở đây\": một bức chân dung là cách để không bị quên.", None),
   ("Mình không đoán được", "Hai gương mặt kín đáo như vậy thật khó đoán lời: có lẽ chính sự im lặng ấy đã là một câu trả lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được vẽ theo cách thông thường, hộp sọ rõ ràng ở giữa sàn. Trải nghiệm của bạn khi xem sẽ thay đổi thế nào?", [
   ("Mất đi sự bất ngờ", "Bạn thấy sự bất ngờ sẽ mất: không cần tìm, nên cũng không còn khoảnh khắc \"à, ra thế\".", None),
   ("Đáng sợ hơn", "Bạn thấy sẽ đáng sợ hơn: một hộp sọ rõ ràng dưới chân hai người sẽ làm cả bức tranh nặng nề.", None),
   ("Dễ hiểu hơn", "Bạn thấy sẽ dễ hiểu hơn: thông điệp rõ ràng ngay, nhưng có lẽ không còn đọng lại lâu như thế.", None),
   ("Không thay đổi nhiều", "Với bạn, ý nghĩa vẫn vậy: hộp sọ vẫn là hộp sọ, dù được vẽ rõ hay vẽ méo.", None),
 ], fb="Tưởng tượng một cách vẽ khác giúp thấy lựa chọn của họa sĩ quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Kệ trên là bầu trời, kệ dưới là đời sống, sàn nhà là cái chết. Bạn thấy ba tầng ấy cùng nói lên điều gì?", [
   ("Một bức tranh về toàn bộ thế giới", "Từ vũ trụ, qua con người, đến cái chết: cả một trật tự trong một khung tranh.", q("Q3C.2_A")),
   ("Mọi hiểu biết rồi cũng kết thúc", "Bạn thấy mọi hiểu biết rồi cũng kết thúc: hiểu cả trời đất, con người vẫn phải đối diện cái chết.", q("Q3C.2_B")),
   ("Con người đứng giữa trời và đất", "Bạn thấy con người đứng giữa: hai người cao từ sàn nhà lên ngang kệ trên, nối liền các tầng.", q("Q3C.2_C")),
 ], fb="Đọc bức tranh theo tầng là một cách thấy cấu trúc ẩn của nó.",
    **trig("Người dùng hỏi về ý nghĩa của ba tầng", "C12")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn thấy mình nhỏ bé trước bầu trời hay trước thời gian, cảm giác ấy có giống điều bức tranh gợi ra không?", [
   ("Có, rất giống", "Bạn thấy rất giống: bức tranh gom cả trời đất vào một chiếc kệ, rồi nhắc rằng con người có hạn.", None),
   ("Có, nhưng bức tranh lạnh lùng hơn", "Bạn thấy bức tranh lạnh lùng hơn: nó nói điều ấy bằng đồ vật và hình méo, không bằng cảm xúc.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn: ai cũng có lúc thấy mình nhỏ trước thời gian.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu mọi hiểu biết rồi cũng kết thúc, bạn nghĩ bức tranh muốn người xem làm gì?", [
   ("Sống khiêm tốn hơn", "Bạn nghĩ bức tranh muốn người xem khiêm tốn: biết giới hạn của mình là bước đầu của sự khiêm tốn.", None),
   ("Trân trọng hiện tại", "Bạn nghĩ bức tranh muốn người xem trân trọng hiện tại: biết thời gian có hạn thì mỗi khoảnh khắc quý hơn.", None),
   ("Tìm đến đức tin", "Bạn nghĩ đến đức tin: cây thánh giá nhỏ trong góc gợi câu trả lời mà người thời ấy tìm đến.", None),
 ], fb="Một bức tranh về cái chết thường cũng là một bức tranh về cách sống.", d=q("Q3C.3"),
    **trig("Người dùng hỏi về thánh giá, đức tin", "C7")),
 "Q3C.2_C": Q("Hai người đứng từ sàn nhà lên cao ngang kệ trên. Bạn nghĩ vị trí ấy nói gì về con người?", [
   ("Con người nối liền trời và đất", "Bạn thấy con người nối trời và đất: đứng giữa các tầng kệ, họ như cầu nối của mọi thứ.", None),
   ("Con người đứng trên cái chết", "Bạn thấy con người đứng trên cái chết: họ đứng ngay trên hộp sọ, nhưng không hề nhìn xuống.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, bạn cứ giữ nó lại: thử nhìn lại chân hai người và hình xám dưới sàn nhé.", None),
 ], fb="Vị trí của con người trong bố cục có thể là một tuyên bố về vị trí của con người trong thế giới.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như ba tầng của thế giới. Khi nghĩ về mối liên hệ ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Bạn thấy bức tranh sâu sắc hơn: khi kệ trên, kệ dưới và sàn nối vào nhau, nó có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó buồn hơn", "Bạn thấy nó buồn hơn: biết về lời nhắc cái chết, vẻ lộng lẫy bỗng mang một chút buồn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững: những gì bạn thấy bằng mắt không cần đổi khi nghĩ thêm.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hình trên sàn", "Bạn muốn quay lại hình trên sàn: mình cùng nhìn lại vệt xám xiên với những gì vừa nghĩ nhé.", b("BRANCH_2B")),
 ], fb="Nhìn bức tranh như một cấu trúc thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Hai người đàn ông là ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Hình lạ trên sàn là gì, xem thế nào?", "", q("Q3D.2_B"), {"context": ["C3", "C4"]}),
   ("Các dụng cụ khoa học là gì?", "", q("Q3D.2_C"), {"context": ["C5", "C9"]}),
   ("Cây đàn và cuốn sách có ý nghĩa gì?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Còn những bí mật nào khác?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Họa sĩ đã vẽ bằng kỹ thuật gì?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Bức tranh hiện ở đâu?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một đại sứ và một giám mục, hai con người của hai thế giới khác nhau. Biết vậy, bạn nhìn lại họ có thấy khác không?", [
   ("Trang phục của họ rõ nghĩa hơn", "Bạn thấy trang phục rõ nghĩa hơn: áo lông của người đời và áo dài của người tu giờ đã có tên gọi.", S4),
   ("Mình muốn nhìn lại hai người", "Bạn muốn nhìn lại hai người: mình cùng quay về hai nhân vật với những gì vừa biết nhé.", b("BRANCH_2A")),
   ("Cảm nhận vẫn như trước", "Cảm nhận của bạn vẫn như trước: những gì bạn tự thấy ở họ đã đủ để hiểu họ.", S4),
 ], fb="Tên tuổi giúp ta hiểu, nhưng ánh mắt mới là điều ta nhớ."),
 "Q3D.2_B": Q("Đến nay người ta vẫn tranh luận phải xem hộp sọ thế nào cho đúng. Bạn thích cách giải thích nào hơn?", [
   ("Nhìn nghiêng từ một bên", "Bạn thích cách nhìn nghiêng: cách quen thuộc nhất, ai đứng trước bản gốc cũng có thể tự thử.", S4),
   ("Nhìn qua một ống thủy tinh", "Bạn thích giả thuyết ống thủy tinh: một ý tưởng hợp lý, dù đến nay vẫn chưa được chứng minh.", S4),
   ("Mình muốn thử lại", "Bạn muốn thử lại: mình cùng quay về hình méo trên sàn nhé.", b("BRANCH_2B")),
 ], fb="Một câu đố chưa có lời giải cuối cùng là một câu đố còn sống."),
 "Q3D.2_C": Q("Những dụng cụ ấy từng là công nghệ cao nhất thời đó. Nếu vẽ chân dung bạn hôm nay, bạn sẽ đặt đồ vật gì bên cạnh?", [
   ("Điện thoại, máy tính", "Bạn chọn điện thoại, máy tính: công cụ của thời mình cũng sẽ kể về mình như những dụng cụ đồng kia.", None),
   ("Sách vở", "Bạn chọn sách vở: như cuốn sách dưới tay người bên phải, sách vẫn là biểu tượng của hiểu biết.", None),
   ("Một món đồ kỷ niệm", "Bạn chọn một món đồ kỷ niệm: đồ gắn với ký ức kể về con người hơn mọi thứ đắt tiền.", None),
 ], fb="Đồ vật ta chọn đặt bên mình nói lên ta muốn được nhớ đến như thế nào.", d=S4),
 "Q3D.2_D": Q("Cây đàn đứt dây có thể là bất hòa, cuốn thánh ca có thể là hòa hợp. Bạn nghiêng về cách hiểu nào?", [
   ("Bất hòa", "Bạn nghiêng về bất hòa: một thời đại đầy xung đột được gói vào một sợi dây đàn đứt.", S4),
   ("Hòa hợp", "Bạn nghiêng về hòa hợp: bài ca vẫn còn trên trang sách, dù cây đàn bên cạnh đã hỏng.", S4),
   ("Mình muốn nhìn lại kệ dưới", "Bạn muốn nhìn lại kệ dưới: mình cùng quay về cây đàn và cuốn sách nhạc nhé.", b("BRANCH_2D")),
 ], fb="Hai cách hiểu cùng tồn tại cho thấy bức tranh được vẽ để người xem suy ngẫm."),
 "Q3D.2_E": Q("Sàn nhà, cây thánh giá, huy hiệu trên mũ: bức tranh còn giấu nhiều thứ. Bạn có muốn tự mình đi tìm lại không?", [
   ("Có", "Bạn muốn tự đi tìm: mình cùng lùi lại nhìn tổng thể và từng góc khuất của bức tranh nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Tự tìm ra một bí mật bao giờ cũng thú vị hơn được kể lại."),
 "Q3D.2_F": Q("Họa sĩ học kỹ thuật vẽ chi tiết từ các bậc thầy Hà Lan. Bạn thấy sự chi tiết ấy làm bức tranh mạnh hơn hay rối hơn?", [
   ("Mạnh hơn", "Bạn thấy sự chi tiết làm bức tranh mạnh hơn: mỗi chi tiết là một manh mối, càng kỹ càng nhiều điều để đọc.", S4),
   ("Rối hơn", "Bạn thấy nó rối hơn: nhiều đồ vật quá khiến mắt không biết dừng ở đâu trước.", S4),
   ("Cả hai", "Bạn thấy cả hai: sự chi tiết vừa làm bức tranh phong phú vừa thử thách người xem.", S4),
 ], fb="Sự chi tiết là một lựa chọn có giá của nó."),
 "Q3D.2_G": Q("Bức tranh ở London và từng được phục chế gây tranh cãi. Bạn có muốn được đứng trước bản gốc không?", [
   ("Có, để thử nhìn nghiêng", "Bạn muốn thử nhìn nghiêng: đứng trước bản gốc, bạn có thể tự đi tìm góc để thấy hộp sọ hiện ra.", S4),
   ("Xem qua màn hình là đủ", "Bạn thấy xem qua màn hình là đủ: nhìn chậm trên màn hình cũng đã giúp bạn thấy rất nhiều.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Mỗi cách xem tranh đều có điều thú vị riêng."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một chi tiết khác trong tranh để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại: nó đã dựa vào những chi tiết bạn tự tìm thấy trên bức tranh.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra lại: mình cùng xem cách hiểu ấy dựa vào những chi tiết nào trên tranh nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ đâu?", [
   ("Từ hộp sọ thay vì hai người", "Bạn bắt đầu từ hộp sọ: nhìn từ cái chết, hai người lộng lẫy bỗng trở nên mong manh.", None),
   ("Từ cây thánh giá trong góc", "Bạn bắt đầu từ cây thánh giá: nhìn từ đức tin, cả bức tranh như một lời cầu nguyện kín đáo.", None),
   ("Từ cây đàn đứt dây", "Bạn bắt đầu từ cây đàn đứt dây: nhìn từ sự bất hòa, bức tranh là một thời đại đầy xung đột.", None),
   ("Từ quả cầu thiên văn", "Bạn bắt đầu từ quả cầu thiên văn: nhìn từ bầu trời, bức tranh là niềm say mê hiểu biết.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy khác hẳn: chỉ cần đổi điểm bắt đầu, cả bức tranh đã mang một câu chuyện khác.", None),
   ("Có, một chút", "Bạn thấy khác một chút: một thay đổi nhỏ cũng cho thấy bạn đã thật sự nhìn lại bức tranh.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác: nó đã có những chi tiết trên tranh làm điểm tựa.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh: hình méo, đồ vật, ánh mắt là điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi phát hiện hộp sọ cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn nhớ hai người đàn ông: áo lông và áo dài tối, hai ánh mắt nhìn thẳng ra không một nụ cười.",
  "Bạn nhớ hình méo trên sàn: vệt xám xiên chéo, chỉ hiện ra thành hộp sọ khi nhìn nghiêng.",
  "Bạn nhớ kệ trên: quả cầu các vì sao và những dụng cụ đồng như cùng đo một khoảnh khắc.",
  "Bạn nhớ cây đàn đứt dây: một sợi dây bung ra ngay cạnh cuốn sách nhạc đang mở.",
  "Bạn nhớ cách bức tranh được dựng: hai người hai bên, hai tầng kệ ở giữa, một vệt xiên dưới sàn.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
