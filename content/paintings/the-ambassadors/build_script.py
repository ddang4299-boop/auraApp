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
   ("Sang trọng, quyền lực", "Áo lông dày, gấm lụa, rèm xanh lục và đồ quý: mọi thứ đều nói về địa vị.", q("Q1.1_A")),
   ("Nghiêm nghị, xa cách", "Hai người đứng thẳng, nhìn thẳng mà không cười, như giữ một khoảng cách với người xem.", q("Q1.1_B")),
   ("Bí ẩn, như một câu đố", "Cảm giác ấy có cơ sở: bức tranh giấu nhiều điều hơn bạn thấy ở lần nhìn đầu.", q("Q1.1_C")),
   ("Có gì đó kỳ lạ", "Bạn tinh mắt đấy: có một hình rất lạ trên sàn mà nhiều người không nhận ra ngay.", q("Q1.1_D")),
   ("Chi tiết, như thật", "Từ sợi lông áo tới vạch số trên dụng cụ đều sắc nét như có thể chạm vào.", q("Q1.1_E")),
   ("Lạnh lẽo, nặng nề", "Nền rèm tối và hai gương mặt nghiêm trang khiến không khí khá nặng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác sang trọng thường đến từ những chi tiết rất cụ thể. Bạn thử nhìn lại nhé: chỗ nào nói về sự giàu có rõ nhất?", [
   ("Trang phục của hai người", "Áo khoác lông, tay áo lụa hồng, áo dài nhung: mỗi lớp áo đều đắt giá.", b("BRANCH_2A")),
   ("Những dụng cụ trên kệ trên", "Quả cầu thiên văn và các dụng cụ đo đạc thời ấy là đồ của người giàu và có học.", b("BRANCH_2C")),
   ("Tấm rèm và tấm thảm", "Rèm gấm xanh lục và tấm thảm hoa văn phủ kín nền và kệ.", b("BRANCH_2E"), CL),
   ("Những thú vui ở tầng dưới", "Sách in, đàn luýt, sáo: những thú vui của người có thời gian và tiền bạc.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem sự sang trọng ấy được kể bằng những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Hai người đàn ông nhìn ra mà không cười. Theo bạn, điều gì khiến họ trông xa cách nhất?", [
   ("Ánh mắt nhìn thẳng", "Cả hai nhìn thẳng về phía người xem, điềm tĩnh và không biểu lộ.", b("BRANCH_2A")),
   ("Chiếc kệ đứng giữa họ", "Chiếc kệ đầy đồ vật tách hai người ra, cũng như ngăn họ với người xem.", b("BRANCH_2C")),
   ("Dáng đứng cứng cỏi", "Một người chống tay, một người tì tay lên sách: dáng đứng vững như tượng.", b("BRANCH_2A")),
   ("Nền tối phía sau", "Rèm xanh sẫm làm hai người như đứng trên sân khấu, xa thế giới bên ngoài.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem khoảng cách ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Một bức tranh như câu đố thường để lại những manh mối. Bạn muốn bắt đầu tìm manh mối ở đâu?", [
   ("Hình kéo dài trên sàn", "Đó là manh mối lớn nhất và cũng khó đọc nhất bức tranh.", b("BRANCH_2B")),
   ("Đồ vật trên kệ dưới", "Có một cây đàn, một cuốn sách mở, một quả địa cầu: mỗi thứ là một manh mối.", b("BRANCH_2D")),
   ("Đồ vật trên kệ trên", "Các dụng cụ đo đạc có thể đang chỉ cùng một thời điểm, mình cùng xem nhé.", b("BRANCH_2C")),
   ("Góc trên cùng bên trái", "Có một vật rất nhỏ nằm sau tấm rèm, gần như bị giấu kín.", b("BRANCH_2E")),
 ], fb="Đọc bức tranh này như giải một câu đố: mỗi chi tiết là một mảnh ghép.", condition="Q1 == C"),
 "Q1.1_D": Q("Thứ kỳ lạ trong tranh thường làm mắt mình vấp lại. Bạn thấy điều kỳ lạ ở đâu?", [
   ("Vệt xám xiên trên sàn", "Một hình dài, xám, xiên chéo, như bị kéo giãn: không giống bất cứ thứ gì quanh nó.", b("BRANCH_2B")),
   ("Hai người đứng như tượng", "Đứng bất động, nhìn thẳng: họ trông giống tượng hơn người đang sống.", b("BRANCH_2A")),
   ("Quá nhiều đồ vật", "Giữa hai người chất đầy đồ, như một tủ trưng bày hơn là một căn phòng.", b("BRANCH_2C")),
   ("Mình không chỉ ra được", "Mình cùng lùi lại nhìn tổng thể trước nhé.", b("BRANCH_2E")),
 ], fb="Điều kỳ lạ trong tranh thường là cánh cửa dẫn vào ý nghĩa của nó.", condition="Q1 == D"),
 "Q1.1_E": Q("Độ chi tiết như thật là thế mạnh lớn của bức tranh này. Chỗ nào khiến bạn bất ngờ nhất?", [
   ("Lông áo và vải vóc", "Từng sợi lông thú trên cổ áo và lớp lụa bóng đều như có thể chạm vào.", b("BRANCH_2A")),
   ("Các dụng cụ bằng đồng", "Vạch chia, con số, bóng sáng trên kim loại: chính xác như một bản vẽ kỹ thuật.", b("BRANCH_2C")),
   ("Cuốn sách nhạc và cây đàn", "Có thể đọc được nốt nhạc trên trang sách mở.", b("BRANCH_2D")),
   ("Hoa văn sàn nhà", "Sàn khảm hình học được vẽ tỉ mỉ đến từng mảnh nhỏ.", b("BRANCH_2E")),
 ], fb="Sự tỉ mỉ ấy có lý do, và mình sẽ thấy ở những phần sau.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác lạnh lẽo, nặng nề thường có nguồn gốc. Theo bạn, nó đến từ đâu?", [
   ("Hình xám trên sàn", "Màu xám nhợt của hình trên sàn khác hẳn mọi màu ấm quanh nó.", b("BRANCH_2B")),
   ("Gương mặt không cảm xúc", "Hai gương mặt nghiêm và lặng làm không khí trầm xuống.", b("BRANCH_2A")),
   ("Màu tối của rèm và áo", "Xanh sẫm, đen, nâu: bảng màu trầm phủ gần hết bức tranh.", b("BRANCH_2E"), CL),
   ("Cây đàn trông bị bỏ quên", "Cây đàn nằm im trên kệ dưới, như không ai còn chơi nữa.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Hai người đàn ông", "Mình cùng nhìn gần hai nhân vật nhé.", b("BRANCH_2A")),
   ("Vệt xám dưới chân họ", "Mình cùng nhìn cái hình kỳ lạ trên sàn nhé.", b("BRANCH_2B")),
   ("Kệ phía trên", "Mình cùng nhìn các dụng cụ trên kệ trên nhé.", b("BRANCH_2C")),
   ("Kệ phía dưới", "Mình cùng nhìn cây đàn và quả địa cầu nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh nhiều chi tiết.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn hai người đàn ông đứng hai bên chiếc kệ nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Trang phục rất khác nhau", "Một người khoác áo lông rộng và lụa hồng, người kia mặc áo dài tối màu kín cổ.", q("Q2A.2_A")),
   ("Ánh mắt nhìn thẳng", "Cả hai nhìn thẳng ra phía người xem, điềm tĩnh và khó đoán.", q("Q2A.2_B")),
   ("Dáng đứng và bàn tay", "Một người cầm bao dao, một người tì tay lên cuốn sách: những bàn tay có chủ ý.", q("Q2A.2_C")),
   ("Họ đứng như hai cột trụ", "Hai người đứng thẳng hai bên như hai cột đỡ một cánh cổng.", q("Q2A.2_D")),
 ], fb="Hai người đàn ông là chủ thể của bức chân dung, nhưng họ không phải là tất cả."),
 "Q2A.2_A": Q("Bạn thử so trang phục của hai người: bên trái lộng lẫy, bên phải kín đáo. Hai bộ trang phục gợi cho bạn điều gì về họ?", [
   ("Một người đời, một người tu", "Áo lông lụa là của giới quý tộc, áo dài kín đáo gợi giới tu sĩ.", None),
   ("Hai tính cách khác nhau", "Một người phô ra, một người thu lại: hai tính cách đối lập.", None),
   ("Cả hai đều giàu có", "Dù khác kiểu, cả hai bộ đều bằng chất liệu đắt tiền.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình nhìn tiếp nhé.", None),
 ], fb="Thời ấy, trang phục cho biết ngay người mặc thuộc tầng lớp và giới nào.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi hai người là ai, làm nghề gì", "C1")),
 "Q2A.3_A": Q("Nếu hai người đổi áo cho nhau, bạn nghĩ cách bạn nhìn họ sẽ thay đổi thế nào?", [
   ("Mình sẽ đoán sai về họ", "Trang phục là thứ đầu tiên ta dùng để đoán một người là ai.", None),
   ("Bức tranh mất cân bằng", "Mảng sáng lộng lẫy bên trái đang cân với mảng tối bên phải.", None),
   ("Không khác mấy", "Với bạn, gương mặt và dáng đứng quan trọng hơn bộ áo.", None),
 ], fb="Thử đổi một chi tiết giúp thấy chi tiết ấy đang gánh vác điều gì.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải tả mỗi người bằng một từ, bạn chọn từ gì cho người bên trái?", [
   ("Tự tin", "Dáng chống nạnh, áo khoác xòe rộng: một người rất chắc chắn về mình.", None),
   ("Phô trương", "Áo lông, dây chuyền vàng, bao dao: mọi thứ đều để người khác nhìn thấy.", None),
   ("Mệt mỏi", "Nhìn kỹ đôi mắt, có người thấy một chút mệt mỏi sau vẻ oai vệ.", None),
   ("Nghiêm khắc", "Gương mặt râu rậm và ánh mắt thẳng gợi một người nghiêm khắc.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn thật lâu vào ánh mắt của hai người. Họ đang nhìn bạn, hay nhìn xuyên qua bạn?", [
   ("Nhìn thẳng vào mình", "Ánh mắt hướng ra ngoài khiến người xem thấy mình đang bị quan sát lại.", None),
   ("Nhìn xuyên qua mình", "Ánh mắt như dừng ở một điểm xa phía sau người xem.", None),
   ("Mỗi người một kiểu", "Tinh mắt đấy: một người nhìn thẳng hơn, một người hơi trầm ngâm hơn.", None),
   ("Mình không chắc", "Thử che một người, chỉ nhìn người còn lại, rồi đổi lại nhé.", None),
 ], fb="Ánh mắt trong chân dung là cách nhân vật bắt chuyện với người xem qua nhiều thế kỷ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Hai người không nhìn nhau, cũng không nhìn những đồ vật quý giữa họ. Bạn nghĩ điều đó nói gì?", [
   ("Họ muốn được nhìn", "Đây là bức chân dung để người khác ngắm, nên họ hướng ra ngoài.", None),
   ("Đồ vật nói thay họ", "Họ không cần nhìn: những đồ vật đã kể về học vấn và địa vị của họ.", None),
   ("Có một khoảng cách giữa họ", "Hai người đứng cạnh nhau nhưng như ở hai thế giới riêng.", None),
 ], fb="Điều nhân vật không nhìn đôi khi cũng nói nhiều như điều họ nhìn.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Người bên trái cầm một bao dao có khắc chữ, người bên phải tì tay lên một cuốn sách đóng. Theo bạn, hai vật ấy nói gì về hai người?", [
   ("Một người hành động, một người suy nghĩ", "Dao và sách là hai biểu tượng rất khác: hành động và học vấn.", None),
   ("Cả hai đều quan trọng", "Bao dao chạm khắc và cuốn sách đều là đồ quý, cho thấy địa vị.", None),
   ("Mình chưa để ý những vật ấy", "Bao dao nằm trong tay phải người bên trái, cuốn sách dưới khuỷu tay người bên phải.", None),
 ], fb="Đồ vật cầm trong tay là cách họa sĩ giới thiệu nhân vật mà không cần chữ.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Trên chiếc mũ đen của người bên trái có một huy hiệu nhỏ. Bạn thử phóng to xem, nó có hình gì?", [
   ("Một chiếc đầu lâu nhỏ", "Một huy hiệu hình đầu lâu, rất nhỏ, ngay trên mũ của một người đang ở đỉnh cao.", None),
   ("Mình không nhìn rõ", "Huy hiệu rất nhỏ, thử phóng to phần mũ lên nhé.", None),
   ("Một món trang sức bình thường", "Nhìn lướt thì giống trang sức, nhưng phóng to sẽ thấy hình dạng đặc biệt.", None),
 ], fb="Có những chi tiết nhỏ đến mức phải đi tìm mới thấy, và chúng thường không tình cờ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về huy hiệu trên mũ", "C7")),
 "Q2A.2_D": Q("Hai người đứng hai bên, chiếc kệ ở giữa, như một cánh cổng. Bạn thấy bố cục này giống gì?", [
   ("Một sân khấu", "Hai người như hai diễn viên đứng hai bên một bày biện ở giữa.", None),
   ("Một bàn thờ", "Bố cục đối xứng có đồ vật ở giữa gợi đến một bàn thờ.", None),
   ("Một tủ trưng bày", "Chiếc kệ như tủ kính, hai người như người giữ tủ.", None),
 ], fb="Cách sắp xếp quen thuộc làm ta liên tưởng đến những nơi trang trọng.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Hai người đứng như cột trụ, còn trọng tâm bức tranh lại là những đồ vật ở giữa. Theo bạn, ai mới là nhân vật chính?", [
   ("Hai người đàn ông", "Đây là chân dung của họ, nên họ vẫn là nhân vật chính.", b("BRANCH_3A")),
   ("Những đồ vật", "Đồ vật chiếm trung tâm và kể nhiều nhất, có lẽ chúng mới là chính.", b("BRANCH_3C")),
   ("Mình muốn xem các dụng cụ trước", "Mình cùng nhìn các dụng cụ trên kệ trên nhé.", b("BRANCH_2C")),
 ], fb="Câu hỏi ai là chính trong bức tranh này không có câu trả lời đơn giản."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn xuống sàn, nơi có một hình màu xám kéo xiên giữa chân hai người nhé. Lần đầu nhìn, bạn nghĩ nó là gì?", [
   ("Một vật bị kéo giãn", "Hình như bị kéo dài ra theo một hướng, giống hình phản chiếu trên mặt cong.", q("Q2B.2_A")),
   ("Một cái bóng", "Nó có màu xám như bóng, nhưng không khớp với bất kỳ vật nào trong phòng.", q("Q2B.2_A")),
   ("Một khúc xương hay vỏ ốc", "Nhiều người cũng nghĩ thế ở lần nhìn đầu tiên: hình dạng thật khó đoán.", q("Q2B.2_B")),
   ("Mình không đoán được", "Đó có lẽ chính là phản ứng họa sĩ chờ đợi, mình cùng thử một cách nhìn khác nhé.", q("Q2B.2_A")),
 ], fb="Hình lạ trên sàn là chi tiết nổi tiếng nhất và cũng khó đọc nhất bức tranh."),
 "Q2B.2_A": Q("Mình thử một thí nghiệm: bạn nghiêng màn hình thật mạnh sang một bên, hoặc nhìn bức tranh từ sát mép phải lên. Hình xám ấy bây giờ trông thế nào?", [
   ("Thành một hộp sọ", "Nhìn nghiêng từ phía bên phải, hình xám hiện ra thành một hộp sọ người.", None),
   ("Gọn lại nhưng chưa rõ", "Thử nghiêng thêm nữa, gần như song song với màn hình nhé.", None),
   ("Mình không làm được", "Không sao, mình sẽ kể cho bạn biết người ta đã thấy gì.", None),
 ], fb="Đây là phép phối cảnh biến dạng: hình chỉ hiện ra đúng khi nhìn từ một góc rất lệch.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi hình lạ trên sàn là gì", "C3")),
 "Q2B.3_A": Q("Một hộp sọ ẩn giữa những đồ vật quý và hai người đàn ông quyền lực. Bạn cảm thấy thế nào khi phát hiện ra nó?", [
   ("Giật mình, rợn người", "Phát hiện cái chết nằm ngay dưới chân hai người đang ở đỉnh cao là một cú giật mình.", None),
   ("Thích thú như giải được đố", "Cảm giác 'à, ra là thế' chính là phần thưởng của câu đố này.", None),
   ("Buồn", "Một lời nhắc rằng mọi giàu sang rồi cũng qua đi có thể gợi nỗi buồn.", None),
   ("Khó hiểu", "Khó hiểu vì sao nó ở đó là thắc mắc của cả các nhà nghiên cứu.", None),
 ], fb="Cảm xúc khi phát hiện ra hộp sọ là một phần của trải nghiệm bức tranh muốn tạo ra.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nhìn thẳng thì thấy hai người và đồ vật rõ nét, nhưng hộp sọ méo mó. Nhìn nghiêng thì thấy hộp sọ, nhưng mọi thứ khác lại méo. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Không thể thấy cả hai cùng lúc", "Đời sống và cái chết như không thể nhìn rõ trong cùng một ánh mắt.", None),
   ("Phải đổi góc nhìn mới thấy sự thật", "Một bài học về cách nhìn: có những điều chỉ hiện ra khi ta đứng ở chỗ khác.", None),
   ("Chỉ là trò khoe tài", "Cũng có ý kiến cho rằng họa sĩ muốn khoe kỹ thuật để được đặt vẽ thêm.", None),
 ], fb="Một kỹ thuật thị giác có thể đồng thời là một câu hỏi về cách nhìn cuộc đời.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ màu sắc của hình trên sàn so với mọi thứ quanh nó. Bạn thấy khác thế nào?", [
   ("Xám nhợt, không có màu ấm", "Giữa những màu đỏ, xanh, vàng ấm áp, nó là mảng duy nhất xám lạnh.", None),
   ("Không có bóng đổ như vật khác", "Nó như không thuộc về căn phòng, không nằm trong cùng ánh sáng.", None),
   ("Nó trông như được vẽ chồng lên", "Cảm giác như hình được đặt chồng lên cảnh, từ một thế giới khác.", None),
 ], fb="Màu sắc và ánh sáng khác biệt là dấu hiệu vật ấy được vẽ theo một luật riêng.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Có người cho rằng bức tranh được treo cạnh một cửa ra vào hay cầu thang, để người đi ngang bỗng thấy hộp sọ hiện ra. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Một bức tranh 'bất ngờ' dành cho người đi ngang qua: rất táo bạo với thời ấy.", None),
   ("Khó tin", "Thật vậy, chưa ai tìm được một vị trí treo phù hợp như vậy ở lâu đài của Dinteville.", None),
   ("Mình muốn biết thêm các giả thuyết", "Mình cùng tìm hiểu thêm câu chuyện phía sau nhé.", None),
 ], fb="Các giả thuyết về cách xem hộp sọ cho thấy bức tranh này vẫn còn là một câu đố mở.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết thêm các giả thuyết về hộp sọ", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn kệ trên, nơi phủ tấm thảm hoa văn và đặt nhiều dụng cụ bằng đồng nhé. Thứ gì thu hút bạn đầu tiên?", [
   ("Quả cầu thiên văn", "Quả cầu có vẽ các chòm sao, ở góc trái kệ trên.", q("Q2C.2_A")),
   ("Những dụng cụ có vạch chia", "Có những dụng cụ hình trụ, hình bán nguyệt, nhiều mặt: đều có vạch chia nhỏ.", q("Q2C.2_B")),
   ("Tấm thảm hoa văn", "Tấm thảm đỏ với hoa văn hình học rủ xuống mép kệ.", q("Q2C.2_C")),
   ("Cách đồ vật được sắp xếp", "Đồ vật bày san sát nhưng gọn gàng, như một tủ trưng bày.", q("Q2C.2_B")),
 ], fb="Kệ trên là thế giới của bầu trời và thời gian."),
 "Q2C.2_A": Q("Quả cầu thiên văn mô tả bầu trời, không phải mặt đất. Bạn nghĩ người thời ấy muốn khoe điều gì khi đặt nó trong chân dung?", [
   ("Hiểu biết về vũ trụ", "Thời ấy, hiểu bầu trời là dấu hiệu của học vấn cao.", None),
   ("Sự giàu có", "Những dụng cụ như vậy rất đắt, chỉ người giàu mới có.", None),
   ("Sự tò mò về thế giới", "Đó là thời của những khám phá lớn, và họ muốn thuộc về thời ấy.", None),
 ], fb="Đồ vật trong chân dung là cách nhân vật tự giới thiệu với hậu thế.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi các dụng cụ là gì", "C5")),
 "Q2C.3_A": Q("Phần lớn dụng cụ trên kệ trên dùng để đo thời gian và bầu trời. Theo bạn, vì sao thời gian lại quan trọng trong bức tranh này?", [
   ("Vì đây là một khoảnh khắc cụ thể", "Có lẽ họ muốn ghi lại đúng một ngày, một giờ trong đời mình.", None),
   ("Vì thời gian trôi qua", "Đo thời gian cũng là nhắc rằng thời gian không đứng yên.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình để nó mở nhé.", None),
 ], fb="Thời gian là một sợi chỉ ngầm nối các đồ vật trong bức tranh.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử chọn một dụng cụ bất kỳ và nhìn thật gần: vạch chia, con số, bóng sáng trên kim loại. Bạn thấy họa sĩ vẽ chúng thế nào?", [
   ("Chính xác như thật", "Độ chính xác đến mức các nhà nghiên cứu nhận ra được từng loại dụng cụ.", None),
   ("Như đang khoe tài", "Vẽ được từng vạch chia trên đồng cũng là một cách khoe tay nghề.", None),
   ("Mình không hiểu chúng dùng làm gì", "Không sao, chính các dụng cụ này đã là một câu đố với người xem ngày nay.", None),
 ], fb="Sự tỉ mỉ trong từng vạch chia cho thấy họa sĩ học từ truyền thống vẽ chi tiết của Hà Lan.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi họa sĩ vẽ bằng kỹ thuật gì", "C10")),
 "Q2C.3_B": Q("Nếu thay tất cả dụng cụ bằng một bình hoa lớn, bạn nghĩ bức tranh sẽ nói gì khác về hai người?", [
   ("Họ chỉ còn giàu, không còn uyên bác", "Hoa nói về vẻ đẹp, còn dụng cụ nói về tri thức.", None),
   ("Bức tranh nhẹ nhàng hơn", "Một bình hoa làm không khí bớt nghiêm trang.", None),
   ("Mất đi câu đố", "Không còn dụng cụ thì cũng không còn nhiều manh mối để giải.", None),
 ], fb="Thay một nhóm đồ vật giúp thấy nhóm ấy đang kể gì về nhân vật.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Tấm thảm phủ kệ trên có hoa văn hình học đỏ và vàng. Bạn thấy nó làm gì cho phần trên của bức tranh?", [
   ("Thêm màu ấm", "Mảng đỏ ấm của thảm làm sáng lên vùng giữa tranh.", None),
   ("Nối hai người lại với nhau", "Tấm thảm trải ngang giữa hai người như một sợi dây nối.", None),
   ("Thể hiện sự giàu có", "Thảm phương Đông là món đồ quý trong các gia đình châu Âu thời ấy.", None),
 ], fb="Tấm thảm là một chi tiết trang trí, nhưng cũng là một lời kể về thương mại và giàu sang.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về tấm thảm", "C9")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn kệ dưới nhé, nơi có quả địa cầu, cây đàn, sách và sáo. Điều gì ở đây bạn thấy trước tiên?", [
   ("Quả địa cầu", "Quả địa cầu với các vùng đất và biển, ở góc trái kệ dưới.", q("Q2D.2_A")),
   ("Cây đàn luýt", "Một cây đàn gỗ bóng với cần đàn dài, nằm nghiêng trên kệ.", q("Q2D.2_B")),
   ("Cuốn sách nhạc mở", "Một cuốn sách mở có in nốt nhạc và chữ.", q("Q2D.2_C")),
   ("Hộp sáo bên dưới", "Dưới cây đàn có một hộp đựng mấy ống sáo.", q("Q2D.2_D")),
 ], fb="Kệ dưới là thế giới của mặt đất: học hành, âm nhạc, đời sống con người."),
 "Q2D.2_A": Q("Quả địa cầu ở kệ dưới, quả cầu thiên văn ở kệ trên. Bạn thấy sự sắp xếp này có ý nghĩa gì không?", [
   ("Trời ở trên, đất ở dưới", "Một trật tự rất tự nhiên: bầu trời phía trên, mặt đất phía dưới.", None),
   ("Như hai tầng của thế giới", "Hai quả cầu như hai tầng của một vũ trụ được thu nhỏ trên kệ.", None),
   ("Mình nghĩ chỉ là cách bày", "Với bạn, đó chỉ là cách sắp đồ cho gọn.", None),
 ], fb="Vị trí của đồ vật trên dưới có thể kể về một trật tự mà người thời ấy tin.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Bức tranh được vẽ vào thời của những chuyến đi biển và khám phá lớn. Bạn nghĩ quả địa cầu nói gì về thế giới của hai người?", [
   ("Thế giới đang mở rộng", "Bản đồ đang được vẽ lại liên tục, và họ là những người đi lại giữa các quốc gia.", None),
   ("Họ có tầm nhìn rộng", "Một nhà ngoại giao cần hiểu cả thế giới chứ không chỉ quê hương mình.", None),
   ("Mình không chắc", "Không chắc cũng không sao, quả địa cầu này vẫn còn nhiều điều chưa giải hết.", None),
 ], fb="Quả địa cầu trong tranh là một bức ảnh chụp về cách người thời ấy nhìn thế giới.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử nhìn thật kỹ phần dây của cây đàn luýt. Bạn có thấy điều gì bất thường không?", [
   ("Có một dây bị đứt", "Một dây đàn bị đứt, chi tiết nhỏ đến mức nhiều người không thấy.", None),
   ("Không thấy gì lạ", "Thử phóng to phần cần đàn và đếm các sợi dây nhé.", None),
   ("Cây đàn bị bỏ quên", "Nằm im trên kệ, cây đàn trông như lâu rồi không ai chơi.", None),
 ], fb="Một sợi dây đứt là chi tiết nhỏ nhưng mang một ý nghĩa rất lớn với người thời ấy.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Một cây đàn đứt dây thì không thể chơi hòa âm. Theo bạn, điều đó có thể là ẩn ý về điều gì?", [
   ("Sự bất hòa", "Đàn không còn hòa âm là hình ảnh quen thuộc của sự bất hòa.", None),
   ("Một mất mát", "Sợi dây đứt có thể là điều gì đó đã mất không thể lấy lại.", None),
   ("Chỉ là sự tình cờ", "Với bạn, có thể họa sĩ chỉ vẽ đúng cây đàn trước mặt mình.", None),
 ], fb="Đồ vật trong tranh thời ấy thường được chọn để gợi ý nghĩa, không chỉ để trang trí.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cây đàn đứt dây có ý nghĩa gì", "C6")),
 "Q2D.2_C": Q("Cuốn sách mở có in nốt nhạc và lời ca. Bạn nghĩ vì sao họa sĩ cho cuốn sách mở ra, chứ không đóng lại?", [
   ("Để người xem đọc được", "Một cuốn sách mở là lời mời đọc, như một lời nhắn gửi.", None),
   ("Để cho thấy họ đang dùng nó", "Sách mở là sách đang được đọc, đang được hát.", None),
   ("Để khoe kỹ thuật", "Vẽ được nốt nhạc rõ ràng trên trang sách cũng là một thử thách.", None),
 ], fb="Một trang sách mở trong tranh thường không phải là trang được chọn ngẫu nhiên.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Cuốn sách nhạc nằm ngay cạnh cây đàn đứt dây. Hai đồ vật nằm cạnh nhau khiến bạn nghĩ gì?", [
   ("Như một câu chuyện về âm nhạc tan vỡ", "Bài hát còn đó nhưng cây đàn không chơi được nữa.", None),
   ("Như hai ý trái ngược", "Một bên là bài ca, một bên là sự bất hòa: một cặp đối lập.", None),
   ("Mình muốn biết đó là sách gì", "Mình cùng tìm hiểu thêm câu chuyện phía sau nhé.", None),
 ], fb="Hai đồ vật đặt cạnh nhau có thể tạo nên một ý nghĩa mà mỗi thứ riêng lẻ không có.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết cuốn sách là sách gì", b("BRANCH_3D"))),
 "Q2D.2_D": Q("Bạn thử nhìn hộp sáo nằm dưới cây đàn: mấy ống sáo xếp trong hộp, có một chỗ dường như bị trống. Bạn thấy chi tiết ấy thế nào?", [
   ("Như thiếu mất một ống", "Một chỗ trống trong hộp sáo gợi cảm giác có thứ gì đã mất, giống sợi dây đàn đứt.", None),
   ("Chỉ là đồ vật bình thường", "Với bạn, hộp sáo chỉ đơn giản là một nhạc cụ khác trên kệ.", None),
   ("Mình không nhìn rõ", "Hộp sáo nằm khuất dưới cần đàn, thử phóng to góc ấy nhé.", None),
 ], fb="Những chỗ trống nhỏ trong tranh đôi khi cũng mang ý nghĩa như một vật được vẽ.", d=q("Q2D.3_D")),
 "Q2D.3_D": Q("Âm nhạc chiếm cả kệ dưới mà không ai đang chơi. Một căn phòng đầy nhạc cụ im lặng khiến bạn cảm thấy thế nào?", [
   ("Trống trải", "Nhạc cụ không ai chơi làm căn phòng sang trọng bỗng như vắng lặng.", None),
   ("Trang nghiêm", "Sự im lặng hợp với vẻ nghiêm trang của hai người.", None),
   ("Như đang chờ đợi", "Có lẽ âm nhạc chỉ đang tạm dừng, chờ người cầm lên.", None),
 ], fb="Sự im lặng của nhạc cụ là một kiểu âm thanh riêng trong bức tranh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục bức tranh thế nào?", [
   ("Đối xứng hai bên", "Hai người hai bên, kệ ở giữa: một bố cục rất cân xứng.", None),
   ("Chia thành ba tầng", "Kệ trên, kệ dưới và sàn nhà: như ba tầng chồng lên nhau.", None),
   ("Có một vệt xiên phá vỡ trật tự", "Hình xám trên sàn chạy xiên, phá vỡ sự ngay ngắn của mọi thứ khác.", None),
   ("Chật chội", "Hai người và đống đồ vật chiếm gần hết khung tranh.", None),
 ], fb="Trật tự của bố cục làm nổi bật cái phá vỡ trật tự.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về ý nghĩa ba tầng", "C12")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào chiếm nhiều nhất?", [
   ("Xanh lục của tấm rèm", "Tấm rèm gấm xanh lục làm nền cho cả bức tranh.", None),
   ("Hồng và đen của trang phục", "Lụa hồng và áo đen tạo nên hai mảng tương phản mạnh.", None),
   ("Đỏ của tấm thảm", "Mảng đỏ ở giữa kéo mắt người xem vào chiếc kệ.", None),
   ("Xám của hình trên sàn", "Mảng xám nhợt là màu lạc lõng nhất trong bảng màu ấm.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt hai người", "Hai gương mặt được chiếu sáng rõ trên nền rèm tối.", q("Q2E.3_A")),
   ("Các dụng cụ bằng đồng", "Kim loại bắt sáng, lấp lánh ở giữa tranh.", q("Q2E.3_B")),
   ("Tay áo lụa hồng", "Lụa hồng phản chiếu ánh sáng mạnh nhất bên trái.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn góc trên cùng nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu đều lên hai gương mặt, không có bóng tối sâu. Điều đó làm họ trông như thế nào?", [
   ("Rõ ràng, chân thực", "Như dưới ánh sáng ban ngày, không giấu giếm gì.", None),
   ("Lạnh lùng, như tượng", "Ánh sáng đều làm gương mặt bất động như được tạc.", None),
   ("Quan trọng", "Được chiếu sáng rõ là cách tôn vinh nhân vật.", None),
 ], fb="Cách chiếu sáng gương mặt cho thấy họa sĩ muốn ta nhìn nhân vật thế nào.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Các dụng cụ bằng đồng lấp lánh ánh sáng ở giữa tranh. Ánh sáng ấy làm chúng trông thế nào?", [
   ("Quý giá", "Kim loại sáng bóng là dấu hiệu của đồ đắt tiền, được chăm chút.", None),
   ("Như trung tâm của bức tranh", "Ánh sáng kéo mắt về giữa, nơi đồ vật được bày.", None),
   ("Lạnh lẽo", "Ánh kim loại sắc lạnh, khác hẳn hơi ấm của vải vóc.", None),
 ], fb="Ánh sáng trên đồ vật cũng là một cách kể về giá trị của chúng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Ở góc trên cùng bên trái, sau mép tấm rèm, có một vật rất nhỏ gần như bị che kín. Bạn thử phóng to xem, đó là gì?", [
   ("Một cây thánh giá", "Một tượng Chúa trên thánh giá, bị rèm che gần hết, rất dễ bị bỏ qua.", None),
   ("Mình không nhìn thấy", "Vật ấy nằm sát mép trên cùng bên trái, thử phóng to góc đó nhé.", None),
   ("Một món trang trí", "Nhìn lướt thì giống trang trí, nhưng phóng to sẽ thấy rõ hình dáng.", None),
 ], fb="Một vật bị che gần hết vẫn có mặt, và đôi khi chính vì bị che mà nó đáng chú ý.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về vật ở góc trên bên trái", "C7")),
 "Q2E.4": Q("Trong bức tranh có ba thứ liên quan đến cái chết hoặc đức tin nằm ở ba chỗ khó thấy: hộp sọ méo, huy hiệu trên mũ, cây thánh giá sau rèm. Bạn nghĩ vì sao họa sĩ giấu chúng?", [
   ("Để người xem phải tìm", "Những thứ phải tìm mới thấy thường đọng lại lâu hơn trong trí nhớ.", None),
   ("Vì đó là điều người ta không muốn nhìn", "Cái chết là điều ai cũng biết nhưng ít ai muốn nhìn thẳng.", None),
   ("Để không làm lu mờ hai người", "Họ vẫn là chủ thể, những lời nhắc kia chỉ ở rìa.", None),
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
   ("Kiêu hãnh", "Họ muốn được nhìn thấy cùng với những gì họ có và biết.", q("Q3A.2_B")),
   ("Trầm tư", "Có một chút suy tư trong ánh mắt, nhất là ở người bên phải.", q("Q3A.2_C")),
   ("Dè dặt", "Đứng xa nhau, không nhìn nhau, không cười: họ giữ kín cảm xúc.", q("Q3A.2_D")),
   ("Nhiều thái độ cùng lúc", "Mỗi người một vẻ, và mỗi vẻ lại có nhiều lớp.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự tự tin của họ dựa vào điều gì, theo bạn?", [
   ("Địa vị và quyền lực", "Họ là những người đại diện cho vua chúa và giáo hội.", None),
   ("Học vấn", "Những dụng cụ và sách vở cho thấy họ tự hào về hiểu biết của mình.", None),
   ("Tuổi trẻ", "Cả hai đều còn trẻ, đang ở thời đỉnh cao của cuộc đời.", None),
 ], fb="Sự tự tin trong chân dung luôn được dựng lên từ một điều gì đó cụ thể.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Hộp sọ dưới chân họ có làm sự tự tin ấy lung lay trong mắt bạn không?", [
   ("Có, rất nhiều", "Cái chết nằm ngay dưới chân khiến mọi tự tin trở nên mong manh.", None),
   ("Một chút", "Nó như một lời thì thầm nhỏ, không đủ để phá vỡ vẻ tự tin.", None),
   ("Không, họ vẫn rất vững", "Với bạn, hai người vẫn đứng vững dù hộp sọ có ở đó.", None),
 ], fb="Đặt cạnh nhau sự tự tin và cái chết là cách bức tranh đặt câu hỏi cho người xem.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Kiêu hãnh có thể là một điều tốt hoặc không. Bạn thấy sự kiêu hãnh của họ thế nào?", [
   ("Xứng đáng", "Với những gì họ đạt được, sự kiêu hãnh có thể là chính đáng.", None),
   ("Hơi quá", "Phô bày nhiều đồ quý như vậy có thể bị coi là khoe khoang.", None),
   ("Bị nhắc nhở bởi hộp sọ", "Hộp sọ như một lời nhắc rằng mọi kiêu hãnh đều có giới hạn.", None),
 ], fb="Đánh giá thái độ của nhân vật cũng là cách nhìn vào giá trị của chính mình.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Bạn thấy sự trầm tư rõ nhất ở ai?", [
   ("Người bên phải", "Người bên phải với áo dài tối màu trông kín đáo và suy tư hơn.", None),
   ("Người bên trái", "Dưới vẻ oai vệ, ánh mắt người bên trái cũng có một chút mệt mỏi.", None),
   ("Cả hai", "Cả hai đều có vẻ đang nghĩ về một điều gì không nói ra.", None),
 ], fb="Sự trầm tư thường ẩn sau vẻ ngoài nghiêm trang.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn nghĩ họ đang trầm tư về điều gì?", [
   ("Về những xung đột của thời mình", "Thời ấy đầy biến động về tôn giáo và chính trị.", q("Q3A.4")),
   ("Về cái chết", "Huy hiệu đầu lâu trên mũ cho thấy ý nghĩ ấy luôn gần họ.", q("Q3A.4")),
   ("Về công việc ngoại giao", "Những nhà ngoại giao luôn mang trên vai những điều bí mật.", q("Q3A.4")),
   ("Mình muốn nghĩ về không gian quanh họ", "Mình cùng nghĩ về ba tầng của bức tranh nhé.", b("BRANCH_3C")),
 ], fb="Đoán ý nghĩ của nhân vật là cách bước vào câu chuyện của họ."),
 "Q3A.2_D": Q("Sự dè dặt của họ có thể đến từ đâu, theo bạn?", [
   ("Từ nghề ngoại giao", "Người làm ngoại giao thường giữ kín cảm xúc.", None),
   ("Từ quy ước của tranh chân dung", "Thời ấy, chân dung trang trọng ít khi vẽ nụ cười.", None),
   ("Từ những điều họ biết mà không nói", "Có lẽ họ mang những bí mật mà người xem không biết.", None),
 ], fb="Sự dè dặt cũng có thể là một cách thể hiện quyền lực.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai người, bạn thấy thái độ của họ giống hay khác nhau nhiều?", [
   ("Khác nhau rõ", "Một người phô trương, một người kín đáo: hai thái độ bổ sung cho nhau.", None),
   ("Giống nhau nhiều", "Cả hai đều nghiêm trang, tự tin và kín đáo.", None),
   ("Mình chưa so sánh được", "Thử che người này rồi người kia, so từng gương mặt nhé.", None),
 ], fb="So sánh hai nhân vật là cách thấy mỗi người rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên thái độ cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai người đàn ông", "Mình cùng quay lại hai nhân vật nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Trời, đất và cái chết", "Mình cùng nghĩ về ba tầng của bức tranh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một gương mặt, cũng có thể giữ lại cả một thời đại. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Hai con người ở đỉnh cao", "Một khoảnh khắc khi họ trẻ, quyền lực và đầy hiểu biết.", None),
   ("Một thời đại nhiều biến động", "Những manh mối về xung đột tôn giáo và khám phá thế giới.", None),
   ("Một lời nhắc về cái chết", "Giữa mọi giàu sang, có một lời nhắc rằng tất cả rồi sẽ qua.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Những manh mối trong tranh đủ rõ để nhiều người cùng thấy.", None),
   ("Có lẽ khác", "Có người chỉ thấy hai người giàu, có người thấy cả một câu đố.", None),
   ("Tùy họ có phát hiện ra hộp sọ không", "Một nhận xét tinh: phát hiện hay không làm thay đổi cả bức tranh.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh này buộc người xem phải đổi chỗ đứng mới thấy hết. Bạn nghĩ điều đó biến người xem thành gì?", [
   ("Một người đi tìm", "Người xem phải chủ động di chuyển, như một người đi tìm bí mật.", q("Q3B.2_A")),
   ("Một người bị bất ngờ", "Đang đi ngang qua, bỗng thấy hộp sọ hiện ra: người xem bị bất ngờ.", q("Q3B.2_B")),
   ("Một người được thử thách", "Bức tranh như một bài kiểm tra xem người xem có tinh ý không.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này thì bắt người xem phải bước đi."),
 "Q3B.2_A": Q("Bạn có thích những tác phẩm bắt mình phải tìm tòi không, hay thích những tác phẩm nói thẳng?", [
   ("Thích phải tìm tòi", "Phần thưởng của việc tìm ra luôn ngọt ngào hơn việc được cho biết.", None),
   ("Thích nói thẳng", "Một tác phẩm rõ ràng cũng có sức mạnh riêng.", None),
   ("Tùy từng lúc", "Có lúc mình muốn giải đố, có lúc chỉ muốn ngắm.", None),
 ], fb="Cách mình thích xem tranh cũng nói lên cách mình nhìn thế giới.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Hãy tưởng tượng bạn đang bước ra khỏi phòng, ngoái lại và bỗng thấy hộp sọ hiện ra. Bạn sẽ cảm thấy thế nào?", [
   ("Rùng mình", "Cái chết bất ngờ hiện ra khi mình đang rời đi: một cảm giác rất mạnh.", None),
   ("Thích thú", "Như phát hiện ra một bí mật mà người khác chưa biết.", None),
   ("Muốn quay lại nhìn kỹ", "Đó có lẽ đúng là điều họa sĩ mong muốn.", None),
 ], fb="Một bức tranh có thể được thiết kế để tác động đúng vào lúc người xem không ngờ nhất.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn không biết trước về hộp sọ, bạn nghĩ mình có phát hiện ra nó không?", [
   ("Có, mình sẽ thấy nó lạ", "Hình xám ấy đủ lạ để làm mắt mình vấp lại.", None),
   ("Có lẽ không", "Nhiều người xem lướt qua mà không nhận ra đó là hộp sọ.", None),
   ("Mình sẽ thấy nhưng không hiểu", "Thấy mà chưa hiểu là bước đầu tiên của mọi khám phá.", None),
 ], fb="Thành thật với cách nhìn của mình là điểm khởi đầu tốt nhất.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng hai người đàn ông có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn xuống chân chúng tôi", "Một lời gợi ý về điều bí mật nằm trên sàn.", None),
   ("Hãy nhớ chúng tôi đã từng ở đây", "Một bức chân dung là cách để không bị quên.", None),
   ("Mình không đoán được", "Hai gương mặt kín đáo như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được vẽ theo cách thông thường, hộp sọ rõ ràng ở giữa sàn. Trải nghiệm của bạn khi xem sẽ thay đổi thế nào?", [
   ("Mất đi sự bất ngờ", "Không cần tìm, nên cũng không còn khoảnh khắc 'à, ra thế'.", None),
   ("Đáng sợ hơn", "Một hộp sọ rõ ràng dưới chân hai người sẽ rất nặng nề.", None),
   ("Dễ hiểu hơn", "Thông điệp sẽ rõ ràng, nhưng có lẽ kém sâu sắc.", None),
   ("Không thay đổi nhiều", "Với bạn, ý nghĩa vẫn vậy dù cách vẽ khác.", None),
 ], fb="Tưởng tượng một cách vẽ khác giúp thấy lựa chọn của họa sĩ quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Kệ trên là bầu trời, kệ dưới là đời sống, sàn nhà là cái chết. Bạn thấy ba tầng ấy cùng nói lên điều gì?", [
   ("Một bức tranh về toàn bộ thế giới", "Từ vũ trụ, qua con người, đến cái chết: cả một trật tự trong một khung tranh.", q("Q3C.2_A")),
   ("Mọi hiểu biết rồi cũng kết thúc", "Dù hiểu cả trời đất, con người vẫn phải đối diện với cái chết.", q("Q3C.2_B")),
   ("Con người đứng giữa trời và đất", "Hai người đứng nối từ sàn lên tới kệ trên, như cầu nối giữa các tầng.", q("Q3C.2_C")),
 ], fb="Đọc bức tranh theo tầng là một cách thấy cấu trúc ẩn của nó.",
    **trig("Người dùng hỏi về ý nghĩa của ba tầng", "C12")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn thấy mình nhỏ bé trước bầu trời hay trước thời gian, cảm giác ấy có giống điều bức tranh gợi ra không?", [
   ("Có, rất giống", "Bức tranh gom cả trời đất vào một kệ, rồi nhắc rằng con người hữu hạn.", None),
   ("Có, nhưng bức tranh lạnh lùng hơn", "Bức tranh nói điều ấy bằng đồ vật, không bằng cảm xúc.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu mọi hiểu biết rồi cũng kết thúc, bạn nghĩ bức tranh muốn người xem làm gì?", [
   ("Sống khiêm tốn hơn", "Biết giới hạn của mình là bước đầu của sự khiêm tốn.", None),
   ("Trân trọng hiện tại", "Biết thời gian có hạn thì mỗi khoảnh khắc trở nên quý hơn.", None),
   ("Tìm đến đức tin", "Cây thánh giá trong góc gợi một câu trả lời mà người thời ấy tin.", None),
 ], fb="Một bức tranh về cái chết thường cũng là một bức tranh về cách sống.", d=q("Q3C.3"),
    **trig("Người dùng hỏi về thánh giá, đức tin", "C7")),
 "Q3C.2_C": Q("Hai người đứng từ sàn nhà lên cao ngang kệ trên. Bạn nghĩ vị trí ấy nói gì về con người?", [
   ("Con người nối liền trời và đất", "Đứng giữa các tầng, con người như cầu nối của mọi thứ.", None),
   ("Con người đứng trên cái chết", "Họ đứng ngay trên hộp sọ, nhưng không nhìn thấy nó.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Vị trí của con người trong bố cục có thể là một tuyên bố về vị trí của con người trong thế giới.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như ba tầng của thế giới. Khi nghĩ về mối liên hệ ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Khi các phần nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó buồn hơn", "Biết về lời nhắc cái chết, vẻ lộng lẫy bỗng có một chút buồn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hình trên sàn", "Mình cùng quay lại hình méo trên sàn nhé.", b("BRANCH_2B")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một đại sứ và một giám mục, hai con người của hai thế giới khác nhau. Biết vậy, bạn nhìn lại họ có thấy khác không?", [
   ("Trang phục của họ rõ nghĩa hơn", "Áo lông của người đời và áo dài của người tu giờ đã có tên gọi.", S4),
   ("Mình muốn nhìn lại hai người", "Mình cùng quay lại hai nhân vật nhé.", b("BRANCH_2A")),
   ("Cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để hiểu họ.", S4),
 ], fb="Tên tuổi giúp ta hiểu, nhưng ánh mắt mới là điều ta nhớ."),
 "Q3D.2_B": Q("Đến nay người ta vẫn tranh luận phải xem hộp sọ thế nào cho đúng. Bạn thích cách giải thích nào hơn?", [
   ("Nhìn nghiêng từ một bên", "Cách quen thuộc nhất, ai cũng có thể thử.", S4),
   ("Nhìn qua một ống thủy tinh", "Một giả thuyết hợp lý nhưng chưa được chứng minh.", S4),
   ("Mình muốn thử lại", "Mình cùng quay lại hình trên sàn nhé.", b("BRANCH_2B")),
 ], fb="Một câu đố chưa có lời giải cuối cùng là một câu đố còn sống."),
 "Q3D.2_C": Q("Những dụng cụ ấy từng là công nghệ cao nhất thời đó. Nếu vẽ chân dung bạn hôm nay, bạn sẽ đặt đồ vật gì bên cạnh?", [
   ("Điện thoại, máy tính", "Công cụ của thời mình cũng sẽ kể về mình như những dụng cụ kia.", None),
   ("Sách vở", "Sách vẫn là biểu tượng của hiểu biết qua mọi thời đại.", None),
   ("Một món đồ kỷ niệm", "Đồ vật gắn với ký ức kể về con người hơn mọi thứ đắt tiền.", None),
 ], fb="Đồ vật ta chọn đặt bên mình nói lên ta muốn được nhớ đến như thế nào.", d=S4),
 "Q3D.2_D": Q("Cây đàn đứt dây có thể là bất hòa, cuốn thánh ca có thể là hòa hợp. Bạn nghiêng về cách hiểu nào?", [
   ("Bất hòa", "Một thời đại đầy xung đột được gói vào một sợi dây đứt.", S4),
   ("Hòa hợp", "Bài ca vẫn còn, dù cây đàn đã hỏng: một niềm hy vọng.", S4),
   ("Mình muốn nhìn lại kệ dưới", "Mình cùng quay lại cây đàn và cuốn sách nhé.", b("BRANCH_2D")),
 ], fb="Hai cách hiểu cùng tồn tại cho thấy bức tranh được vẽ để người xem suy ngẫm."),
 "Q3D.2_E": Q("Sàn nhà, cây thánh giá, huy hiệu trên mũ: bức tranh còn giấu nhiều thứ. Bạn có muốn tự mình đi tìm lại không?", [
   ("Có", "Mình cùng lùi lại nhìn tổng thể và các góc khuất nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tự tìm ra một bí mật bao giờ cũng thú vị hơn được kể lại."),
 "Q3D.2_F": Q("Họa sĩ học kỹ thuật vẽ chi tiết từ các bậc thầy Hà Lan. Bạn thấy sự chi tiết ấy làm bức tranh mạnh hơn hay rối hơn?", [
   ("Mạnh hơn", "Mỗi chi tiết là một manh mối, nên càng chi tiết càng nhiều điều để đọc.", S4),
   ("Rối hơn", "Nhiều đồ vật quá có thể làm người xem không biết nhìn vào đâu.", S4),
   ("Cả hai", "Sự chi tiết vừa làm bức tranh phong phú vừa thử thách người xem.", S4),
 ], fb="Sự chi tiết là một lựa chọn có giá của nó."),
 "Q3D.2_G": Q("Bức tranh ở London và từng được phục chế gây tranh cãi. Bạn có muốn được đứng trước bản gốc không?", [
   ("Có, để thử nhìn nghiêng", "Đứng trước bản gốc, bạn có thể tự đi tìm góc để thấy hộp sọ.", S4),
   ("Xem qua màn hình là đủ", "Nhìn chậm trên màn hình cũng đã giúp bạn thấy rất nhiều.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Mỗi cách xem tranh đều có điều thú vị riêng."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ đâu?", [
   ("Từ hộp sọ thay vì hai người", "Bắt đầu từ cái chết, hai người bỗng trở nên mong manh.", None),
   ("Từ cây thánh giá trong góc", "Bắt đầu từ đức tin, cả bức tranh là một lời cầu nguyện kín đáo.", None),
   ("Từ cây đàn đứt dây", "Bắt đầu từ sự bất hòa, bức tranh là một thời đại đầy xung đột.", None),
   ("Từ quả cầu thiên văn", "Bắt đầu từ bầu trời, bức tranh là niềm say mê hiểu biết.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một điểm bắt đầu khác đã cho bạn một bức tranh khác.", None),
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
  "Hai người đàn ông là chủ thể của bức chân dung, và bạn đã nhìn họ thật kỹ.",
  "Hình méo trên sàn là bí mật lớn nhất, và bạn đã dừng lại ở đó.",
  "Kệ trên với bầu trời và thời gian là chỗ nhiều người lướt qua.",
  "Cây đàn đứt dây là một chi tiết rất nhỏ mà bạn vẫn nhớ.",
  "Bạn nhớ cách bức tranh được dựng lên, như cách nhìn của người họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
