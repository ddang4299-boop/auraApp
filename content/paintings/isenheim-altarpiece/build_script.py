"""Kịch bản Socratic: Bàn thờ Isenheim (Matthias Grünewald).
Chạy: python content/paintings/isenheim-altarpiece/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Isenheim Altarpiece"
M = "Musée Unterlinden: Le Retable d'Issenheim"
BRIEF = {
 "title_vi": "Bàn thờ Isenheim", "artist_vi": "Matthias Grünewald", "painting_type": "figure",
 "figure_terms": "Thánh Gioan Tẩy Giả, Đức Mẹ ngã gục, Maria Mađalêna và Thánh Antôn",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Thánh Gioan Tẩy Giả", "short": "Gioan Tẩy Giả",
   "keywords": ["gioan tẩy giả", "ngón tay", "cuốn sách", "chú chiên", "chỉ về", "dòng chữ"]},
  {"id": "BRANCH_2B", "title": "Đức Mẹ ngã gục", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "áo trắng", "ngã gục", "thánh gioan", "áo đỏ", "vòng tay"]},
  {"id": "BRANCH_2C", "title": "Maria Mađalêna", "short": "Mađalêna",
   "keywords": ["mađalêna", "tóc vàng", "quỳ", "hai tay đan", "bình dầu", "ngước lên"]},
  {"id": "BRANCH_2D", "title": "Thánh Antôn", "short": "Thánh Antôn",
   "keywords": ["thánh antôn", "cánh phải", "con quỷ", "râu trắng", "điềm tĩnh", "thánh sebastian"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "nỗi đau dữ dội và niềm an ủi trong bóng tối"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người bệnh đứng trước bàn thờ trong nhà thờ của bệnh viện"},
                 "BRANCH_3C": {"title": "Nỗi đau và sự chữa lành", "focus": "hình ảnh nỗi đau có thể an ủi người đang đau"}},
 "facts": [
  {"code": "C1", "topic": "Bàn thờ: ai làm, khi nào, ở đâu", "source": W + "; " + M,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "grünewald", "hagenauer", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bàn thờ ở đâu, lớn cỡ nào",
   "content": "Matthias Grünewald vẽ và Nikolaus Hagenauer chạm phần tượng gỗ của bàn thờ trong những năm 1512–1516. Đây là tác phẩm lớn nhất và được xem là kiệt tác của Grünewald. Riêng tấm Đóng đinh ở giữa, sơn dầu trên gỗ, cao 269 cm, rộng 307 cm. Bàn thờ nay ở Bảo tàng Unterlinden, Colmar, vùng Alsace, Pháp."},
  {"code": "C2", "topic": "Bàn thờ cho một bệnh viện", "source": W,
   "keywords": ["bệnh viện", "tu sĩ", "thánh antôn", "dịch hạch", "lửa thánh antôn", "vết lở"],
   "trigger_condition": "Hỏi bàn thờ được làm cho ai, vì sao Chúa đầy vết thương",
   "content": "Bàn thờ được làm cho tu viện Thánh Antôn ở Isenheim gần Colmar, nơi chuyên chăm sóc người bệnh. Các tu sĩ dòng Thánh Antôn nổi tiếng vì chăm người mắc dịch hạch và những bệnh ngoài da như ngộ độc nấm cựa gà, gọi là 'lửa Thánh Antôn'. Thân thể Chúa đầy những vết lở như dịch hạch, cho người bệnh thấy Ngài hiểu và chia sẻ nỗi đau của họ. Việc vẽ bệnh tật chân thực như vậy là điều hiếm có trong nghệ thuật châu Âu."},
  {"code": "C3", "topic": "Cảnh Đóng đinh", "source": W,
   "keywords": ["đóng đinh", "nỗi đau", "gầy guộc", "an ủi", "trời đen", "ngón tay co"],
   "trigger_condition": "Hỏi về cảnh Chúa chịu đóng đinh",
   "content": "Cảnh Đóng đinh của Grünewald là một trong những hình ảnh xúc động nhất của nghệ thuật phương Tây, vì nỗi đau được vẽ không che giấu: thân thể gầy guộc quằn quại dưới những chiếc đinh. Hình ảnh ấy hẳn khiến người bệnh sợ hãi, nhưng cũng không để họ nghi ngờ rằng Chúa đã chịu đau, và an ủi họ vì được chia sẻ nỗi đau với Ngài."},
  {"code": "C4", "topic": "Đức Mẹ, Thánh Gioan và Mađalêna", "source": W,
   "keywords": ["đức mẹ", "thánh gioan tông đồ", "áo trắng", "mađalêna", "chắp tay", "bình dầu"],
   "trigger_condition": "Hỏi những người bên trái là ai",
   "content": "Bên phải của Chúa (bên trái người xem), Đức Mẹ khoác tấm vải trắng lớn, gục xuống vì đau đớn trong vòng tay Thánh Gioan tông đồ. Cũng ở bên ấy, Maria Mađalêna quỳ, hai tay chắp lại cầu nguyện; cạnh bà là bình dầu thơm, vật thường đi cùng hình ảnh Mađalêna."},
  {"code": "C5", "topic": "Thánh Gioan Tẩy Giả: một người không thể có mặt", "source": W,
   "keywords": ["gioan tẩy giả", "không thể có mặt", "hêrôđê", "chú chiên", "ngài phải lớn lên", "ngôn sứ"],
   "trigger_condition": "Hỏi vì sao Thánh Gioan Tẩy Giả có mặt",
   "content": "Bên trái Chúa (bên phải người xem), Thánh Gioan Tẩy Giả đứng cùng một chú chiên, biểu tượng sự hy sinh của Chúa. Sự có mặt của ông là 'sai thời gian': ông đã bị vua Hêrôđê xử chém trước đó, không thể chứng kiến cái chết của Chúa. Ông có mặt như một biểu tượng, vị ngôn sứ cuối cùng loan báo Đấng Cứu Thế; sau lưng ông là câu Latinh: 'Ngài phải lớn lên, còn tôi phải nhỏ lại'."},
  {"code": "C6", "topic": "Hai vị thánh chữa bệnh và tấm than khóc", "source": W,
   "keywords": ["thánh sebastian", "thánh antôn", "con quỷ", "dịch hạch", "than khóc", "tấm dưới"],
   "trigger_condition": "Hỏi hai cánh và tấm dưới vẽ gì",
   "content": "Khi đóng, cảnh Đóng đinh có hai cánh: bên trái là Thánh Sebastian bị tên bắn, người được cầu khấn để tránh dịch hạch; bên phải là Thánh Antôn, bổn mạng của người mắc 'lửa Thánh Antôn', vẫn điềm tĩnh dù bị một con quỷ đáng sợ trêu chọc. Hai vị thánh che chở và chữa lành người bệnh. Tấm dài bên dưới vẽ cảnh than khóc: Mađalêna, Đức Mẹ và Thánh Gioan quỳ quanh thi hài Chúa bên ngôi mộ mở."},
  {"code": "C7", "topic": "Mở lớp cánh ngoài", "source": W,
   "keywords": ["mở ra", "truyền tin", "hòa nhạc thiên thần", "giáng sinh", "phục sinh", "ánh sáng"],
   "trigger_condition": "Hỏi bàn thờ mở ra thì thấy gì",
   "content": "Bàn thờ có hai lớp cánh, ba cách mở. Ngày thường để đóng. Vào các lễ lớn, nhất là lễ kính Đức Mẹ, lớp cánh ngoài được mở ra: bên trái là Truyền tin, ở giữa là Hòa nhạc của các thiên thần và cảnh Giáng Sinh, bên phải là Chúa Phục Sinh bay lên khỏi mộ, tắm trong ánh sáng, gương mặt người chịu nạn biến thành gương mặt Thiên Chúa."},
  {"code": "C8", "topic": "Mở lớp cánh trong: Thánh Antôn", "source": W,
   "keywords": ["tượng gỗ", "hagenauer", "con heo", "guy guers", "cám dỗ", "thánh phaolô ẩn sĩ"],
   "trigger_condition": "Hỏi lớp trong cùng có gì",
   "content": "Mở lớp cánh trong, ta thấy các tượng gỗ của Hagenauer: Thánh Antôn ngồi ở chỗ danh dự, bên cạnh là con heo, biểu tượng của dòng tu; hai người mang lễ vật; Thánh Augustinô và Thánh Giêrônimô; người đặt làm bàn thờ, Guy Guers, quỳ dưới chân Thánh Augustinô. Hai cánh vẽ Thánh Antôn thăm ẩn sĩ Phaolô giữa sa mạc, với những cây thuốc mọc dưới chân, và Thánh Antôn bị quỷ hành hạ; một sinh vật bụng phình, chân có màng ở góc dưới như hiện thân của căn bệnh."},
  {"code": "C9", "topic": "Thị kiến của Thánh Bridget", "source": W,
   "keywords": ["thánh bridget", "thị kiến", "khác thường", "hình tượng"],
   "trigger_condition": "Hỏi vì sao có những chi tiết khác thường",
   "content": "Nhiều chi tiết khác thường của bàn thờ bắt nguồn từ việc theo sát những ghi chép về thị kiến thần bí của Thánh Bridget xứ Thụy Điển. Các thị kiến này từ lâu đã có ảnh hưởng lớn đến nghệ thuật, nhất là tranh về Chúa Giáng Sinh."},
  {"code": "C10", "topic": "Giữa Đức và Pháp, và các họa sĩ hiện đại", "source": W,
   "keywords": ["đức", "pháp", "biểu hiện", "otto dix", "hindemith", "trùng tu"],
   "trigger_condition": "Hỏi bàn thờ ảnh hưởng ra sao",
   "content": "Vì Alsace đổi chủ giữa Đức và Pháp theo các cuộc chiến, bàn thờ từng bị coi là biểu tượng của tinh thần Đức, được tôn sùng ở München thời Thế chiến I. Sau chiến tranh, cảm xúc dữ dội của nó truyền cảm hứng cho các họa sĩ trường phái Biểu hiện như George Grosz, Otto Dix, và cho vở opera 'Mathis der Maler' của Paul Hindemith. Từ 2018 đến tháng 6/2022, bàn thờ được làm sạch và trùng tu lớn."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao Chúa đầy vết thương?",
                     "Vì sao Thánh Gioan Tẩy Giả có mặt?", "Bàn thờ mở ra thì thấy gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bàn thờ một lượt: ở giữa là cảnh Chúa chịu đóng đinh trên nền trời đen, những người thân bên trái, Thánh Gioan Tẩy Giả bên phải, hai vị thánh ở hai cánh. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Đau đớn", "Bạn thấy nỗi đau đớn.", q("Q1.1_A")),
   ("U tối", "Bạn thấy sự u tối.", q("Q1.1_B")),
   ("Mạnh mẽ", "Bạn thấy sức mạnh dữ dội.", q("Q1.1_C")),
   ("Khó nhìn", "Bạn thấy khó nhìn lâu.", q("Q1.1_D")),
   ("Xúc động", "Bạn thấy xúc động.", q("Q1.1_E")),
   ("Tò mò", "Bạn tò mò về các nhân vật.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Nỗi đau đớn ấy hiện rõ nhất ở đâu ngoài nhân vật ở giữa, theo bạn?", [
   ("Đức Mẹ ngã", "Bạn thấy nó ở Đức Mẹ ngã gục.", b("BRANCH_2B")),
   ("Đôi tay đan chặt", "Bạn thấy nó ở đôi tay Mađalêna.", b("BRANCH_2C")),
   ("Trời đen", "Bạn thấy nó ở bầu trời đen kịt.", b("BRANCH_2E"), CL),
   ("Thánh Sebastian", "Bạn thấy nó ở Thánh Sebastian bị tên bắn bên cánh trái.", b("BRANCH_2D")),
 ], fb="Mình cùng nhìn nỗi đau ấy, chậm và nhẹ nhàng thôi nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự u tối ấy đến từ đâu, theo bạn?", [
   ("Nền trời đen", "Bạn thấy nó từ nền trời đen.", b("BRANCH_2E"), CL),
   ("Áo trắng nổi lên", "Bạn thấy nó rõ hơn nhờ tấm áo trắng nổi lên.", b("BRANCH_2B")),
   ("Con quỷ", "Bạn thấy nó ở con quỷ bên cánh phải.", b("BRANCH_2D")),
   ("Ngón tay chỉ", "Bạn thấy nó ở ngón tay chỉ vào bóng tối.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm nguồn của bóng tối ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sức mạnh ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ngón tay dài", "Bạn thấy nó ở ngón tay dài của Thánh Gioan Tẩy Giả.", b("BRANCH_2A")),
   ("Màu đỏ", "Bạn thấy nó ở những mảng đỏ rực.", b("BRANCH_2E"), CL),
   ("Hai tay giơ cao", "Bạn thấy nó ở đôi tay giơ cao của Mađalêna.", b("BRANCH_2C")),
   ("Thánh Antôn đứng vững", "Bạn thấy nó ở Thánh Antôn đứng vững.", b("BRANCH_2D")),
 ], fb="Mình cùng nhìn gần sức mạnh ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Khó nhìn lâu là cảm giác rất thật. Bạn muốn nhìn phần nào trước để dễ chịu hơn?", [
   ("Chú chiên trắng", "Bạn chọn chú chiên trắng dưới chân Thánh Gioan.", b("BRANCH_2A")),
   ("Đức Mẹ và Thánh Gioan", "Bạn chọn Đức Mẹ và Thánh Gioan.", b("BRANCH_2B")),
   ("Thánh Antôn", "Bạn chọn Thánh Antôn bên cánh phải.", b("BRANCH_2D")),
   ("Lùi lại nhìn tổng thể", "Bạn chọn lùi lại nhìn tổng thể.", b("BRANCH_2E"), CL),
 ], fb="Không cần nhìn thẳng vào nỗi đau ngay, mình đi từ bên cạnh vào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Chi tiết nào làm bạn xúc động nhất?", [
   ("Đức Mẹ được đỡ", "Bạn xúc động trước Đức Mẹ được Thánh Gioan đỡ.", b("BRANCH_2B")),
   ("Mađalêna quỳ", "Bạn xúc động trước Mađalêna quỳ.", b("BRANCH_2C")),
   ("Chú chiên", "Bạn xúc động trước chú chiên ôm thập giá.", b("BRANCH_2A")),
   ("Hai vị thánh chữa bệnh", "Bạn xúc động khi biết hai vị thánh là người che chở người bệnh.", b("BRANCH_2D")),
 ], fb="Mình cùng ở lại với chi tiết ấy một chút nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Bạn tò mò về nhân vật nào trước?", [
   ("Người chỉ tay", "Bạn tò mò về người đang chỉ tay.", b("BRANCH_2A")),
   ("Người áo trắng", "Bạn tò mò về người phụ nữ áo trắng.", b("BRANCH_2B")),
   ("Người tóc vàng", "Bạn tò mò về người phụ nữ tóc vàng đang quỳ.", b("BRANCH_2C")),
   ("Ông già râu trắng", "Bạn tò mò về ông già râu trắng bên cánh phải.", b("BRANCH_2D")),
 ], fb="Mỗi nhân vật đều có câu chuyện riêng, mình cùng bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một nhân vật để nhìn kỹ, bạn chọn ai?", [
   ("Gioan Tẩy Giả", "Bạn chọn Thánh Gioan Tẩy Giả, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Đức Mẹ", "Bạn chọn Đức Mẹ, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Mađalêna", "Bạn chọn Mađalêna, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Thánh Antôn", "Bạn chọn Thánh Antôn, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bàn thờ và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một nhân vật là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người đàn ông áo đỏ bên phải tấm giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngón trỏ dài", "Bạn để ý ngón tay trỏ dài.", q("Q2A.2_A")),
   ("Cuốn sách mở", "Bạn để ý cuốn sách mở trong tay.", q("Q2A.2_A")),
   ("Chú chiên", "Bạn để ý chú chiên dưới chân.", q("Q2A.2_B")),
   ("Dòng chữ đỏ", "Bạn để ý dòng chữ đỏ nhỏ sau lưng.", q("Q2A.2_C")),
 ], fb="Đây là Thánh Gioan Tẩy Giả."),
 "Q2A.2_A": Q("Mình đã phóng to Thánh Gioan rồi đó: Thánh Gioan Tẩy Giả áo choàng đỏ, chân trần, một tay ôm cuốn sách mở, tay kia giơ ngón trỏ dài bất thường chỉ về phía Chúa; sau lưng là dòng chữ Latinh đỏ nhỏ, dưới chân là chú chiên trắng. Bạn thấy ông thế nào?", [
   ("Quả quyết", "Bạn thấy quả quyết.", None),
   ("Bình tĩnh", "Bạn thấy bình tĩnh giữa nỗi đau.", None),
   ("Như người dẫn đường", "Bạn thấy như một người dẫn đường.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ngón tay ông nhé.", None),
 ], fb="Ông là người duy nhất trong cảnh không khóc.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Ngón tay trỏ của ông dài hơn bình thường, chỉ thẳng về phía Chúa. Bạn nghĩ vì sao họa sĩ kéo dài nó?", [
   ("Để dẫn mắt người xem", "Bạn nghĩ để dẫn mắt người xem.", None),
   ("Để nhấn mạnh lời ông", "Bạn nghĩ để nhấn mạnh lời ông nói.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Ngón tay như một mũi tên chỉ đường cho người xem.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu ông quay sang nói với bạn một câu, bạn nghĩ đó là câu gì?", [
   ("Hãy nhìn Ngài", "Bạn nghe ông bảo hãy nhìn Ngài.", None),
   ("Đừng sợ", "Bạn nghe ông bảo đừng sợ.", None),
   ("Ngài vì các con", "Bạn nghe ông nói Ngài chịu vì mọi người.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ngón tay ông có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Dưới chân ông là chú chiên trắng ôm cây thập giá nhỏ. Bạn thấy chú chiên ấy giữa cảnh tối tăm thế nào?", [
   ("Hiền lành", "Bạn thấy hiền lành.", None),
   ("Nổi bật", "Bạn thấy nổi bật nhờ màu trắng.", None),
   ("Lạ", "Bạn thấy lạ.", None),
 ], fb="Chú chiên tượng trưng cho sự hy sinh của Chúa.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Chú chiên là biểu tượng của sự hy sinh. Bạn thấy đặt một biểu tượng nhỏ cạnh hình ảnh lớn ở giữa có tác dụng gì?", [
   ("Giải thích ý nghĩa", "Bạn thấy nó giải thích ý nghĩa.", None),
   ("Làm dịu nỗi đau", "Bạn thấy nó làm dịu nỗi đau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để chú chiên ấy lại đó.", None),
 ], fb="Một biểu tượng nhỏ có thể nói lên ý nghĩa của cả bức tranh.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Sau lưng ông là một dòng chữ Latinh đỏ nhỏ. Bạn đoán dòng chữ ấy là gì?", [
   ("Lời ông đang nói", "Bạn đoán đó là lời ông đang nói.", None),
   ("Tên của ông", "Bạn đoán đó là tên ông.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn giữa đầu ông và thập giá nhé.", None),
 ], fb="Đó là câu: 'Ngài phải lớn lên, còn tôi phải nhỏ lại'.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Câu chữ nói: 'Ngài phải lớn lên, còn tôi phải nhỏ lại'. Bạn thấy kích thước các nhân vật trong tranh có hợp với câu ấy không?", [
   ("Có, Chúa to nhất", "Bạn thấy Chúa được vẽ to nhất.", None),
   ("Không để ý", "Bạn chưa để ý kích thước.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử so Chúa với người đứng quanh nhé.", None),
 ], fb="Thánh Gioan Tẩy Giả là vị ngôn sứ cuối cùng loan báo Đấng Cứu Thế.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao Thánh Gioan Tẩy Giả có mặt", "C5")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn hai người bên trái tấm giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm áo trắng", "Bạn để ý tấm áo trắng phủ kín người.", q("Q2B.2_A")),
   ("Người ngã ra sau", "Bạn để ý người phụ nữ ngã ra sau.", q("Q2B.2_A")),
   ("Người áo đỏ đỡ", "Bạn để ý người áo đỏ đang đỡ.", q("Q2B.2_B")),
   ("Đôi tay đan", "Bạn để ý đôi tay đan vào nhau.", q("Q2B.2_C")),
 ], fb="Đây là Đức Mẹ và Thánh Gioan tông đồ."),
 "Q2B.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: Đức Mẹ khoác tấm áo trắng lớn phủ từ đầu tới chân, mắt nhắm, ngả người ra sau; Thánh Gioan áo đỏ, tóc vàng, ôm lấy Đức Mẹ, mặt cúi xuống đau đớn. Bạn thấy cảnh ấy thế nào?", [
   ("Kiệt sức", "Bạn thấy sự kiệt sức.", None),
   ("Che chở", "Bạn thấy sự che chở.", None),
   ("Tuyệt vọng", "Bạn thấy sự tuyệt vọng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt Đức Mẹ nhé.", None),
 ], fb="Đức Mẹ gục xuống vì đau đớn trong vòng tay Thánh Gioan.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi những người bên trái là ai", "C4")),
 "Q2B.3_A": Q("Tấm áo trắng của Đức Mẹ là mảng sáng nhất bên trái, giữa nền đen. Bạn thấy màu trắng ấy gợi gì?", [
   ("Tang tóc", "Bạn thấy nó gợi tang tóc.", None),
   ("Sự thanh khiết", "Bạn thấy nó gợi sự thanh khiết.", None),
   ("Như tấm vải liệm", "Bạn thấy nó như một tấm vải liệm.", None),
 ], fb="Tấm áo trắng lớn bao lấy Đức Mẹ như một lớp vỏ.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn là Thánh Gioan, đang đỡ Đức Mẹ, bạn nghĩ mình sẽ nói gì với bà?", [
   ("Có con đây", "Bạn sẽ nói có con ở đây.", None),
   ("Không nói gì", "Bạn sẽ chỉ ôm lấy bà.", None),
   ("Hãy dựa vào con", "Bạn sẽ bảo bà hãy dựa vào mình.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào nhân vật là cách cảm được nỗi đau ấy.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Thánh Gioan áo đỏ cúi đầu, vòng tay ôm Đức Mẹ. Bạn thấy ông đang làm gì nhiều hơn: khóc hay đỡ?", [
   ("Đỡ", "Bạn thấy ông đang đỡ.", None),
   ("Khóc", "Bạn thấy ông đang khóc.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
 ], fb="Ông vừa đau buồn vừa phải làm chỗ dựa.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Áo đỏ của Thánh Gioan ôm lấy áo trắng của Đức Mẹ. Bạn thấy hai màu ấy đặt cạnh nhau tạo cảm giác gì?", [
   ("Ấm và lạnh", "Bạn thấy một bên ấm, một bên lạnh.", None),
   ("Sống và kiệt", "Bạn thấy một bên còn sức, một bên kiệt sức.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn mép hai tấm áo nhé.", None),
 ], fb="Màu sắc cũng kể câu chuyện của hai người.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Đức Mẹ đan hai bàn tay vào nhau trước ngực. Bạn thấy đôi tay ấy nói gì?", [
   ("Cầu nguyện", "Bạn thấy đó là cầu nguyện.", None),
   ("Chịu đựng", "Bạn thấy đó là chịu đựng.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn trước ngực Đức Mẹ nhé.", None),
 ], fb="Đôi tay ở đây nói thay lời.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Cả Đức Mẹ và Mađalêna đều đan chặt tay. Bạn thấy cử chỉ ấy giống nhau hay khác nhau ở hai người?", [
   ("Giống: đều cầu nguyện", "Bạn thấy giống: đều cầu nguyện.", None),
   ("Khác: một người lặng, một người gào", "Bạn thấy khác: một người lặng lẽ, một người như gào lên.", None),
   ("Mình chưa so", "Chưa so cũng không sao, bạn thử nhìn lại hai đôi tay nhé.", None),
 ], fb="Cùng một cử chỉ có thể mang hai sắc thái.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người phụ nữ quỳ dưới chân thập giá nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mái tóc vàng", "Bạn để ý mái tóc vàng dài.", q("Q2C.2_A")),
   ("Hai tay giơ cao", "Bạn để ý hai bàn tay đan chặt giơ cao.", q("Q2C.2_A")),
   ("Bình dầu", "Bạn để ý chiếc bình nhỏ bên cạnh.", q("Q2C.2_B")),
   ("Áo hồng cam", "Bạn để ý tấm áo hồng cam trải rộng.", q("Q2C.2_C")),
 ], fb="Đây là Maria Mađalêna."),
 "Q2C.2_A": Q("Mình đã phóng to Mađalêna rồi đó: bà quỳ, mái tóc vàng dài xõa xuống lưng, áo hồng cam trải rộng; hai bàn tay đan chặt giơ lên, các ngón tay vặn vào nhau; bên phải là một bình dầu thơm nhỏ. Bạn thấy bà thế nào?", [
   ("Tuyệt vọng", "Bạn thấy tuyệt vọng.", None),
   ("Van xin", "Bạn thấy như đang van xin.", None),
   ("Không kìm được", "Bạn thấy bà không kìm được nỗi đau.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn các ngón tay bà nhé.", None),
 ], fb="Bà quỳ, hai tay chắp lại cầu nguyện.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Các ngón tay vặn vào nhau như không chịu nổi. Bạn thấy đôi tay ấy nói được điều gì mà gương mặt không nói?", [
   ("Sự bất lực", "Bạn thấy sự bất lực.", None),
   ("Lời cầu xin", "Bạn thấy một lời cầu xin.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử đan tay lại như bà xem nhé.", None),
 ], fb="Đôi tay ở đây cũng biết khóc.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn quỳ cạnh Mađalêna lúc ấy, bạn nghĩ mình sẽ làm gì?", [
   ("Quỳ cùng", "Bạn sẽ quỳ cùng bà.", None),
   ("Đặt tay lên vai bà", "Bạn sẽ đặt tay lên vai bà.", None),
   ("Nhìn lên thập giá", "Bạn sẽ nhìn lên thập giá như bà.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào cảnh là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Cạnh Mađalêna là một bình dầu thơm nhỏ. Bạn đoán chiếc bình ấy để làm gì?", [
   ("Xức cho Chúa", "Bạn đoán để xức cho Chúa.", None),
   ("Để nhận ra bà", "Bạn đoán để người xem nhận ra bà.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bên phải bà, gần chân thập giá nhé.", None),
 ], fb="Bình dầu thơm là vật thường đi cùng hình ảnh Mađalêna.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Mỗi vị thánh trong tranh có một vật riêng: Gioan Tẩy Giả có chú chiên, Mađalêna có bình dầu. Bạn thấy những vật ấy giúp gì cho người xem thời ấy?", [
   ("Nhận ra nhân vật", "Bạn thấy chúng giúp nhận ra nhân vật.", None),
   ("Nhớ câu chuyện", "Bạn thấy chúng giúp nhớ câu chuyện.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó là cách người xưa đọc tranh.", None),
 ], fb="Những vật nhỏ là chìa khóa để đọc tranh tôn giáo.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Tấm áo hồng cam của Mađalêna trải rộng trên đất. Bạn thấy màu áo ấy làm gì cho góc dưới của tranh?", [
   ("Làm ấm lên", "Bạn thấy nó làm góc ấy ấm lên.", None),
   ("Kéo mắt xuống", "Bạn thấy nó kéo mắt xuống dưới.", None),
   ("Như ngọn lửa", "Bạn thấy nó như một ngọn lửa.", None),
 ], fb="Những mảng đỏ, hồng nổi bật giữa bóng tối.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Mađalêna được vẽ nhỏ hơn nhiều so với nhân vật ở giữa. Bạn thấy sự chênh lệch ấy tạo cảm giác gì?", [
   ("Con người nhỏ bé", "Bạn thấy con người nhỏ bé trước nỗi đau lớn.", None),
   ("Chúa lớn lao", "Bạn thấy Chúa lớn lao hơn hết.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử so kích thước bàn tay hai người nhé.", None),
 ], fb="Kích thước ở đây không theo khoảng cách mà theo ý nghĩa.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn cánh phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Râu tóc bạc", "Bạn để ý ông già râu tóc bạc.", q("Q2D.2_A")),
   ("Áo choàng đỏ xanh", "Bạn để ý áo choàng đỏ và xanh.", q("Q2D.2_A")),
   ("Con quỷ", "Bạn để ý con quỷ phá cửa kính phía trên.", q("Q2D.2_B")),
   ("Cánh trái", "Bạn để ý cánh trái có người bị tên bắn.", q("Q2D.2_C")),
 ], fb="Đây là Thánh Antôn, bổn mạng của tu viện."),
 "Q2D.2_A": Q("Mình đã phóng to cánh phải rồi đó: Thánh Antôn râu tóc bạc, đội mũ đỏ, áo choàng đỏ hồng và xanh đậm, tay cầm gậy; sau lưng, phía trên, một con quỷ nhỏ phá vỡ ô cửa kính. Bạn thấy ông thế nào?", [
   ("Điềm tĩnh", "Bạn thấy điềm tĩnh.", None),
   ("Nghiêm nghị", "Bạn thấy nghiêm nghị.", None),
   ("Vững vàng", "Bạn thấy vững vàng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt ông nhé.", None),
 ], fb="Thánh Antôn là bổn mạng của người mắc 'lửa Thánh Antôn'.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi hai cánh và tấm dưới vẽ gì", "C6")),
 "Q2D.3_A": Q("Bàn thờ được làm cho tu viện mang tên ông, nơi chăm sóc người bệnh. Bạn thấy đặt ông ngay bên cạnh cảnh chịu nạn có ý gì?", [
   ("Để che chở người bệnh", "Bạn thấy để ông che chở người bệnh.", None),
   ("Để nhắc tên tu viện", "Bạn thấy để nhắc tên tu viện.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Hai vị thánh ở hai cánh là những người che chở và chữa lành.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi bàn thờ được làm cho ai", "C2")),
 "Q2D.4_A": Q("Nếu bạn là người bệnh, đứng trước Thánh Antôn điềm tĩnh như vậy, bạn nghĩ mình sẽ cảm thấy gì?", [
   ("Được an ủi", "Bạn sẽ thấy được an ủi.", None),
   ("Có thêm sức", "Bạn sẽ thấy có thêm sức.", None),
   ("Vẫn sợ", "Bạn vẫn sẽ thấy sợ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Bàn thờ được làm để người bệnh nhìn vào.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Phía trên, sau lưng Thánh Antôn, một con quỷ phá vỡ ô cửa kính. Vậy mà ông vẫn điềm tĩnh. Bạn thấy điều đó nói gì?", [
   ("Ông không sợ", "Bạn thấy ông không sợ.", None),
   ("Đức tin mạnh hơn", "Bạn thấy đức tin mạnh hơn nỗi sợ.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc trên cánh phải nhé.", None),
 ], fb="Ông vẫn bình thản dù bị con quỷ trêu chọc.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Khi bàn thờ mở hết ra, có một cánh vẽ Thánh Antôn bị cả bầy quỷ hành hạ. Bạn thấy con quỷ nhỏ ở đây như một lời báo trước không?", [
   ("Có", "Bạn thấy như một lời báo trước.", None),
   ("Không", "Bạn thấy nó chỉ là một chi tiết.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bàn thờ có tới ba cách mở.", None),
 ], fb="Bàn thờ có hai lớp cánh, ba cách mở.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi lớp trong cùng có gì", "C8")),
 "Q2D.2_C": Q("Cánh trái là Thánh Sebastian bị tên bắn, áo choàng đỏ, vẫn đứng thẳng. Bạn thấy ông khác Thánh Antôn thế nào?", [
   ("Trẻ hơn", "Bạn thấy ông trẻ hơn.", None),
   ("Cũng chịu đau", "Bạn thấy ông cũng đang chịu đau.", None),
   ("Cũng điềm tĩnh", "Bạn thấy ông cũng điềm tĩnh.", None),
 ], fb="Thánh Sebastian được cầu khấn để tránh dịch hạch.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Một vị chống dịch hạch, một vị chữa 'lửa Thánh Antôn': hai cánh như hai người gác cửa. Bạn thấy họ đang canh giữ điều gì?", [
   ("Người bệnh", "Bạn thấy họ canh giữ người bệnh.", None),
   ("Cảnh ở giữa", "Bạn thấy họ canh giữ cảnh ở giữa.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn hai cánh cùng lúc nhé.", None),
 ], fb="Hai vị thánh che chở và chữa lành người bệnh.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bàn thờ nhé. Bạn thấy kích thước các nhân vật thế nào?", [
   ("Chúa to nhất", "Bạn thấy Chúa to hơn hẳn mọi người.", None),
   ("Không đều", "Bạn thấy to nhỏ không đều.", None),
   ("Mađalêna nhỏ nhất", "Bạn thấy Mađalêna nhỏ nhất.", None),
   ("Mình không chắc", "Không sao, bạn thử so bàn tay Chúa với bàn tay Mađalêna nhé.", None),
 ], fb="Kích thước ở đây theo ý nghĩa nhiều hơn theo khoảng cách.", d=q("Q2E.2")),
 "Q2E.2": Q("Bàn thờ thường để đóng như thế này; chỉ vào các lễ lớn mới mở ra những cảnh rực rỡ bên trong. Bạn thấy người bệnh ngày thường nhìn thấy gì?", [
   ("Nỗi đau giống mình", "Bạn thấy họ nhìn thấy nỗi đau giống mình.", None),
   ("Những người che chở", "Bạn thấy họ nhìn thấy những người che chở.", None),
   ("Bóng tối", "Bạn thấy họ nhìn thấy bóng tối.", None),
 ], fb="Khi mở ra vào ngày lễ, bàn thờ cho thấy Giáng Sinh và Phục Sinh.", d=q("Q2E.5"),
    **trig("Người dùng hỏi bàn thờ mở ra thì thấy gì", "C7")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng nền trời đen được thay bằng trời xanh. Bạn thấy cảnh ở giữa sẽ khác đi thế nào?", [
   ("Bớt nặng nề", "Bạn thấy bớt nặng nề.", None),
   ("Mất đi sức mạnh", "Bạn thấy mất đi sức mạnh.", None),
   ("Lạ lùng", "Bạn thấy lạ lùng.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại nền trời nhé.", None),
 ], fb="Nền trời đen làm mọi màu sắc nổi lên dữ dội.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Áo trắng Đức Mẹ", "Bạn thấy áo trắng Đức Mẹ sáng nhất.", q("Q2E.3_A")),
   ("Thân thể ở giữa", "Bạn thấy thân thể ở giữa sáng nhất.", q("Q2E.3_B")),
   ("Chú chiên", "Bạn thấy chú chiên trắng sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ở đây rọi lên các nhân vật từ bóng tối.", _light_entry=True),
 "Q2E.3_A": Q("Áo trắng Đức Mẹ là mảng trắng lớn nhất. Bạn thấy nó làm mắt bạn dừng lại hay đi tiếp?", [
   ("Dừng lại", "Bạn thấy mắt dừng lại.", None),
   ("Đi tiếp", "Bạn thấy mắt đi tiếp sang giữa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại một lần nhé.", None),
 ], fb="Mảng trắng là điểm dừng đầu tiên bên trái.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Thân thể ở giữa sáng lên trên nền đen, như được rọi đèn. Bạn thấy ánh sáng ấy làm gì cho người xem?", [
   ("Không thể né", "Bạn thấy người xem không thể né nỗi đau.", None),
   ("Tập trung", "Bạn thấy người xem phải tập trung vào giữa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Nỗi đau được vẽ không che giấu.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về cảnh Chúa chịu đóng đinh", "C3")),
 "Q2E.3_C": Q("Chú chiên trắng sáng lên ở góc dưới bên phải. Bạn thấy nó như một điểm gì trong tranh?", [
   ("Điểm dịu", "Bạn thấy như một điểm dịu.", None),
   ("Điểm hy vọng", "Bạn thấy như một điểm hy vọng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn dưới chân Thánh Gioan nhé.", None),
 ], fb="Một sinh vật nhỏ mang cả ý nghĩa hy sinh.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to dưới chân Thánh Gioan rồi đó: một chú chiên trắng đứng trên mặt đất tối, ôm một cây thập giá mảnh; từ ngực chú, một dòng máu nhỏ chảy vào chiếc chén vàng. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Ý nghĩa hy sinh", "Bạn thấy nó thêm ý nghĩa hy sinh.", None),
   ("Sự dịu dàng", "Bạn thấy nó thêm sự dịu dàng.", None),
   ("Một lời giải thích", "Bạn thấy nó như một lời giải thích.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc dưới tấm giữa, bên phải nhé.", None),
 ], fb="Chú chiên tượng trưng cho sự hy sinh của Chúa.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao Thánh Gioan Tẩy Giả có mặt", "C5")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bên trái mọi người gục xuống, bên phải Thánh Gioan Tẩy Giả đứng thẳng chỉ tay. Bạn thấy hai bên đối nhau thế nào?",
   "Nếu Thánh Gioan Tẩy Giả cũng khóc như những người kia, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Đức Mẹ lặng đi, Mađalêna giơ tay lên. Bạn thấy hai cách đau buồn ấy khác nhau thế nào?",
   "Nếu chỉ có một trong hai người phụ nữ, bạn nghĩ bên trái tranh sẽ ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Thánh Gioan Tẩy Giả chỉ tay, Thánh Antôn đứng điềm tĩnh. Bạn thấy họ cùng nói với người bệnh điều gì?",
   "Nếu Thánh Antôn không có mặt ở cánh phải, bạn nghĩ người bệnh ở tu viện sẽ cảm thấy thiếu gì?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Mađalêna quỳ vật vã, Thánh Antôn đứng yên trước con quỷ. Bạn thấy đó là hai cách đối diện nỗi khổ thế nào?",
   "Nếu đổi chỗ hai nhân vật cho nhau, bạn nghĩ cảm giác của bàn thờ có đổi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Áo trắng của Đức Mẹ là mảng sáng lớn nhất bên trái. Bạn thấy nó cân với mảng sáng nào bên phải?",
   "Nếu áo Đức Mẹ màu xanh đậm như thường thấy, bạn nghĩ bên trái tranh có còn nổi bật không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Ngón tay Thánh Gioan, chú chiên và chiếc chén cùng ở bên phải. Bạn thấy chúng như một lời giải thích cho cảnh ở giữa không?",
   "Nếu bỏ chú chiên đi, bạn có còn hiểu ý nghĩa hy sinh không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bàn thờ là gì?", [
   ("Đau thương", "Bạn thấy sự đau thương.", q("Q3A.2_A")),
   ("An ủi", "Bạn thấy sự an ủi.", q("Q3A.2_B")),
   ("Dữ dội", "Bạn thấy sự dữ dội.", q("Q3A.2_C")),
   ("Hy vọng", "Bạn thấy một tia hy vọng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy đau thương, an ủi, hy vọng cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự đau thương hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở cảnh giữa", "Bạn thấy nó ở cảnh giữa.", None),
   ("Ở những người thân", "Bạn thấy nó ở những người thân bên trái.", None),
   ("Ở tấm than khóc bên dưới", "Bạn thấy nó ở tấm than khóc bên dưới.", None),
 ], fb="Nỗi đau ở đây được vẽ không che giấu.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự an ủi ấy làm bạn thấy thế nào?", [
   ("Nhẹ lòng", "Bạn thấy nhẹ lòng.", None),
   ("Bất ngờ", "Bạn thấy bất ngờ vì tìm được an ủi ở đây.", None),
   ("Được chia sẻ", "Bạn thấy như được chia sẻ.", None),
 ], fb="Bàn thờ được làm để an ủi người bệnh.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự an ủi rõ hơn. Đó là chi tiết nào?", [
   ("Thánh Gioan đỡ Đức Mẹ", "Bạn chọn Thánh Gioan đỡ Đức Mẹ.", q("Q3A.4")),
   ("Hai vị thánh hai bên", "Bạn chọn hai vị thánh chữa bệnh.", q("Q3A.4")),
   ("Nỗi đau được chia sẻ", "Bạn chọn ý nghĩ nỗi đau được chia sẻ; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự dữ dội đến từ đâu, theo bạn?", [
   ("Từ nền đen", "Bạn thấy nó từ nền đen.", None),
   ("Từ màu đỏ", "Bạn thấy nó từ những mảng đỏ.", None),
   ("Từ những bàn tay", "Bạn thấy nó từ những bàn tay co, đan, chỉ.", None),
 ], fb="Cảm xúc dữ dội ấy về sau truyền cảm hứng cho nhiều họa sĩ hiện đại.", d=q("Q3A.4"),
    **trig("Người dùng hỏi bàn thờ ảnh hưởng ra sao", "C10")),
 "Q3A.2_D": Q("Tia hy vọng ấy đến từ đâu, theo bạn?", [
   ("Từ chú chiên", "Bạn thấy nó từ chú chiên trắng.", None),
   ("Từ ngón tay chỉ", "Bạn thấy nó từ ngón tay chỉ của Thánh Gioan.", None),
   ("Từ những gì bên trong", "Bạn thấy nó từ những cảnh Phục Sinh bên trong bàn thờ.", None),
 ], fb="Mở bàn thờ ra là thấy Giáng Sinh và Phục Sinh.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ gục ngã đến đứng vững", "Bạn thấy từ gục ngã đến đứng vững.", None),
   ("Từ khóc đến chỉ đường", "Bạn thấy từ khóc đến chỉ đường.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải nhé.", None),
 ], fb="Bên trái là nỗi đau, bên phải là ý nghĩa của nó.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Thánh Gioan", "Bạn muốn nhìn lại Thánh Gioan Tẩy Giả, mình cùng quay về bên phải nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về người bệnh đứng trước bàn thờ.", b("BRANCH_3B")),
   ("Nỗi đau và chữa lành", "Bạn chọn nghĩ về cách hình ảnh nỗi đau an ủi người đau.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Hình ảnh nỗi đau ở đây vừa khiến người ta sợ, vừa an ủi người bệnh. Bạn thấy điều nào mạnh hơn với bạn?", [
   ("Nỗi sợ", "Bạn thấy nỗi sợ mạnh hơn.", None),
   ("Sự an ủi", "Bạn thấy sự an ủi mạnh hơn.", None),
   ("Ngang nhau", "Bạn thấy hai điều ngang nhau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có lẽ người bệnh thời ấy cũng thấy cả hai.", None),
 ], fb="Bàn thờ không che giấu nỗi đau để người đau thấy mình được hiểu.", d=q("Q3A.6"),
    **trig("Người dùng hỏi về cảnh Chúa chịu đóng đinh", "C3")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bàn thờ này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy nỗi đau.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng ốm nặng sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý Đức Mẹ, người để ý ngón tay, người để ý chú chiên.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn là một người bệnh trong tu viện, đứng trước bàn thờ đang đóng vào một ngày thường. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như được hiểu", "Bạn thấy mình như được hiểu.", q("Q3B.2_A")),
   ("Như người cầu xin", "Bạn thấy mình như người đang cầu xin chữa lành.", q("Q3B.2_B")),
   ("Như người đứng cùng", "Bạn thấy mình như đứng cùng những người thân bên trái.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người bệnh, thấy những vết thương giống mình trên thân thể Chúa, bạn sẽ nghĩ gì?", [
   ("Mình không cô đơn", "Bạn sẽ nghĩ mình không cô đơn.", None),
   ("Ngài hiểu mình", "Bạn sẽ nghĩ Ngài hiểu mình.", None),
   ("Mình sợ", "Bạn sẽ thấy sợ.", None),
 ], fb="Bàn thờ cho người bệnh thấy Chúa hiểu và chia sẻ nỗi đau của họ.", d=q("Q3B.5"),
    **trig("Người dùng hỏi vì sao Chúa đầy vết thương", "C2")),
 "Q3B.2_B": Q("Nếu bạn cầu xin chữa lành, bạn sẽ hướng về vị thánh nào?", [
   ("Thánh Antôn", "Bạn sẽ hướng về Thánh Antôn.", None),
   ("Thánh Sebastian", "Bạn sẽ hướng về Thánh Sebastian.", None),
   ("Cả hai", "Bạn sẽ hướng về cả hai.", None),
 ], fb="Mỗi vị thánh che chở cho một loại bệnh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn đứng cùng Đức Mẹ và Thánh Gioan, bạn sẽ làm gì?", [
   ("Đỡ Đức Mẹ", "Bạn sẽ cùng đỡ Đức Mẹ.", None),
   ("Nhìn lên", "Bạn sẽ nhìn lên thập giá.", None),
   ("Cúi đầu", "Bạn sẽ cúi đầu.", None),
 ], fb="Bức tranh mời người xem đứng vào nỗi đau chung.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chú chiên trắng ngẩng lên nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đừng sợ", "Bạn nghe chú bảo đừng sợ.", None),
   ("Hãy nhìn lên", "Bạn nghe chú bảo hãy nhìn lên.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, một chú chiên thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một con vật cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Vào các ngày lễ lớn, cánh bàn thờ được mở ra, lộ cảnh Giáng Sinh và Phục Sinh đầy ánh sáng. Bạn nghĩ người bệnh sẽ cảm thấy gì vào ngày ấy?", [
   ("Vui mừng", "Bạn nghĩ họ vui mừng.", None),
   ("Hy vọng", "Bạn nghĩ họ thấy hy vọng.", None),
   ("Ngỡ ngàng", "Bạn nghĩ họ ngỡ ngàng.", None),
 ], fb="Chúa Phục Sinh tắm trong ánh sáng, đối lập với bóng tối của ngày thường.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bàn thờ mở ra thì thấy gì", "C7")),
}

B3C = {
 "Q3C.1": Q("Một hình ảnh đầy đau đớn lại được làm để an ủi người đang đau. Bạn thấy điều đó có lý không?", [
   ("Có, vì được chia sẻ", "Bạn thấy có lý, vì nỗi đau được chia sẻ thì nhẹ đi.", q("Q3C.2_A")),
   ("Có, vì được hiểu", "Bạn thấy có lý, vì người đau cần được hiểu.", q("Q3C.2_B")),
   ("Không hẳn", "Bạn thấy không hẳn, vì nó có thể làm sợ hơn.", q("Q3C.2_C")),
 ], fb="Bàn thờ có thể được làm để an ủi và xoa dịu người bệnh.",
    **trig("Người dùng hỏi vì sao Chúa đầy vết thương", "C2")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn đang buồn và gặp một người hiểu nỗi buồn ấy. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra được hiểu là một cách được an ủi.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, bệnh viện vẫn treo tranh, đặt tượng để người bệnh nhìn. Bạn thấy bàn thờ có còn nói được với thời nay không?", [
   ("Có, rất hợp", "Bạn thấy rất hợp với thời nay.", None),
   ("Một phần", "Bạn thấy hợp một phần.", None),
   ("Không", "Bạn thấy không còn hợp.", None),
 ], fb="Nghệ thuật vẫn đi cùng việc chăm sóc người bệnh.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người nghĩ hình ảnh quá đau đớn sẽ làm người bệnh sợ thêm. Bạn thấy họa sĩ có nên vẽ nhẹ đi không?", [
   ("Nên", "Bạn thấy nên vẽ nhẹ đi.", None),
   ("Không nên", "Bạn thấy không nên, vì sự thật mới an ủi được.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó là một câu hỏi khó.", None),
 ], fb="Nỗi đau thật, theo nhiều người, chính là điều làm bàn thờ an ủi được người bệnh.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bàn thờ như câu chuyện về nỗi đau và sự chữa lành. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bàn thờ như câu chuyện về nỗi đau và sự chữa lành. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bàn thờ có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bàn thờ gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại Thánh Antôn", "Bạn muốn nhìn lại Thánh Antôn, mình cùng quay về cánh phải nhé.", b("BRANCH_2D")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai làm, khi nào?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Bàn thờ cho ai?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Những người quanh thập giá?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Hai vị thánh ở hai cánh?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Mở bàn thờ ra?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Những chi tiết khác thường?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Ảnh hưởng về sau?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Grünewald vẽ, Hagenauer chạm tượng, trong những năm 1512–1516; riêng tấm giữa cao 269 cm, rộng 307 cm. Biết vậy, bạn nhìn bàn thờ khác đi không?", [
   ("Có, thấy nó đồ sộ", "Bạn thấy bàn thờ đồ sộ hơn.", S4),
   ("Có, thấy hai người cùng làm", "Bạn thấy công sức của hai người.", S4),
   ("Không khác lắm", "Bạn thấy bàn thờ vẫn đứng vững một mình.", S4),
 ], fb="Biết ai làm ra giúp mình hiểu công sức phía sau."),
 "Q3D.2_B": Q("Bàn thờ làm cho tu viện chăm người mắc dịch hạch và 'lửa Thánh Antôn'; Chúa mang vết lở giống bệnh của họ. Bạn có muốn nhìn lại Thánh Antôn, bổn mạng của tu viện, không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về cánh phải nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Đức Mẹ gục trong tay Thánh Gioan, Mađalêna quỳ cầu nguyện; Thánh Gioan Tẩy Giả 'không thể' có mặt nhưng vẫn đứng đó như một biểu tượng. Bạn có muốn nhìn lại Thánh Gioan Tẩy Giả không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Thánh Gioan Tẩy Giả nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một nhân vật 'sai thời gian' lại mang ý nghĩa sâu nhất."),
 "Q3D.2_D": Q("Thánh Sebastian chống dịch hạch, Thánh Antôn chữa 'lửa Thánh Antôn'; tấm dưới là cảnh than khóc bên mộ. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Hai vị thánh chữa bệnh", "Bạn thấy hai vị thánh đáng nhớ nhất.", S4),
   ("Con quỷ sau cửa kính", "Bạn thấy con quỷ sau cửa kính đáng nhớ nhất.", S4),
   ("Tấm than khóc", "Bạn thấy tấm than khóc đáng nhớ nhất.", S4),
 ], fb="Cả bàn thờ được nghĩ cho người bệnh."),
 "Q3D.2_E": Q("Mở lớp ngoài: Truyền tin, Hòa nhạc thiên thần, Giáng Sinh, Phục Sinh đầy ánh sáng. Mở lớp trong: tượng Thánh Antôn với con heo, và cảnh ông bị quỷ hành hạ. Bạn thấy lớp nào hấp dẫn nhất?", [
   ("Lớp ngoài, ngày thường", "Bạn thấy lớp ngày thường hấp dẫn nhất.", None),
   ("Lớp giữa, Phục Sinh", "Bạn thấy lớp Phục Sinh hấp dẫn nhất.", None),
   ("Lớp trong, Thánh Antôn", "Bạn thấy lớp Thánh Antôn hấp dẫn nhất.", None),
 ], fb="Một bàn thờ, ba khuôn mặt cho ba dịp khác nhau.", d=S4),
 "Q3D.2_F": Q("Nhiều chi tiết khác thường bắt nguồn từ thị kiến của Thánh Bridget xứ Thụy Điển. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Ảnh hưởng của thị kiến", "Bạn thấy ảnh hưởng của thị kiến đáng nhớ nhất.", S4),
   ("Những chi tiết lạ", "Bạn thấy những chi tiết lạ đáng nhớ nhất.", S4),
   ("Cả hai", "Bạn thấy cả hai.", S4),
 ], fb="Họa sĩ không chỉ vẽ theo Phúc Âm mà còn theo những thị kiến được kể lại."),
 "Q3D.2_G": Q("Bàn thờ từng bị Đức và Pháp giành nhau, truyền cảm hứng cho họa sĩ Biểu hiện và một vở opera, rồi được trùng tu đến năm 2022. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Cuộc giành giật", "Bạn thấy cuộc giành giật đáng nhớ nhất.", S4),
   ("Họa sĩ hiện đại học theo", "Bạn thấy việc họa sĩ hiện đại học theo đáng nhớ nhất.", S4),
   ("Lần trùng tu", "Bạn thấy lần trùng tu đáng nhớ nhất.", S4),
 ], fb="Năm trăm năm sau, bàn thờ vẫn làm người ta xúc động."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bàn thờ. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bàn thờ qua mắt ai?", [
   ("Qua mắt một tu sĩ", "Bạn nhìn từ một tu sĩ chăm bệnh: bàn thờ là chỗ dựa mỗi ngày.", None),
   ("Qua mắt một người bệnh", "Bạn nhìn từ người bệnh: thấy nỗi đau của mình trên tranh.", None),
   ("Qua mắt Thánh Gioan Tẩy Giả", "Bạn nhìn từ vị ngôn sứ: chỉ đường cho người xem.", None),
   ("Qua mắt một họa sĩ hiện đại", "Bạn nhìn từ một họa sĩ Biểu hiện: học cách vẽ cảm xúc dữ dội.", None),
 ], fb="Đổi người nhìn thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bàn thờ qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người nhìn khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước nỗi đau ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Thánh Gioan Tẩy Giả với ngón tay dài chỉ về phía Chúa.",
  "Bạn đã để ý Đức Mẹ áo trắng ngã gục trong vòng tay Thánh Gioan áo đỏ.",
  "Bạn nhớ Mađalêna tóc vàng quỳ, hai bàn tay đan chặt giơ cao, bình dầu bên cạnh.",
  "Bạn đã nhìn Thánh Antôn điềm tĩnh ở cánh phải, người che chở cho người bệnh.",
  "Bạn nhớ chú chiên trắng ôm thập giá và chiếc chén vàng dưới chân Thánh Gioan.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
