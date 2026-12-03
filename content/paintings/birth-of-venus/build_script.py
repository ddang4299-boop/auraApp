"""Kịch bản Socratic: Sự ra đời của thần Vệ Nữ (Botticelli). Chạy: python content/paintings/birth-of-venus/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Birth of Venus"
BRIEF = {
 "title_vi": "Sự ra đời của thần Vệ Nữ", "artist_vi": "Sandro Botticelli", "painting_type": "mythological",
 "figure_terms": "nữ thần / nàng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Nữ thần trên vỏ sò", "short": "Nữ thần trên vỏ sò",
   "keywords": ["nữ thần", "vệ nữ", "venus", "gương mặt", "mái tóc", "dáng đứng", "cơ thể"]},
  {"id": "BRANCH_2B", "title": "Những làn gió bên trái", "short": "Những làn gió bên trái",
   "keywords": ["gió", "thổi", "có cánh", "đôi cánh", "hoa hồng", "bay", "zephyr"]},
  {"id": "BRANCH_2C", "title": "Thiếu nữ trên bờ và tấm áo choàng", "short": "Thiếu nữ trên bờ",
   "keywords": ["thiếu nữ", "áo choàng", "váy hoa", "bên phải", "trên bờ", "khoác"]},
  {"id": "BRANCH_2D", "title": "Vỏ sò, sóng biển và bờ", "short": "Vỏ sò và sóng biển",
   "keywords": ["vỏ sò", "con sóng", "mặt biển", "bờ biển", "cây cối", "lau sậy"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "cảm xúc của nữ thần và của cả khoảnh khắc"},
                 "BRANCH_3B": {"title": "Vẻ đẹp và cách mình nhìn", "focus": "người xem và một vẻ đẹp lý tưởng"},
                 "BRANCH_3C": {"title": "Giữa biển và đất liền", "focus": "khoảnh khắc chuyển từ biển vào bờ"}},
 "facts": [
  {"code": "C1", "topic": "Các nhân vật trong tranh", "source": W, "keywords": ["là ai", "nhân vật", "người có cánh", "người bên phải", "zephyr", "hora"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Nữ thần ở giữa là Venus, vừa sinh ra từ biển và được đưa vào bờ khi đã trưởng thành. Bên trái là thần gió Zephyr ôm một nhân vật nữ, có thể là Aura (làn gió nhẹ) hoặc Chloris, nữ thần hoa. Thiếu nữ trên bờ thường được cho là một trong các Hora, nữ thần của các mùa; hoa văn trên váy gợi đến Hora mùa xuân."},
  {"code": "C2", "topic": "Niên đại và tên gọi", "source": W, "keywords": ["vẽ khi nào", "năm nào", "niên đại", "tên tranh", "tên gọi"],
   "trigger_condition": "Hỏi bức tranh được vẽ khi nào",
   "content": "Các nhà nghiên cứu gần đây thường xếp bức tranh vào khoảng 1484–1486, dựa trên sự phát triển phong cách của Botticelli. Cái tên 'Sự ra đời của thần Vệ Nữ' chỉ được đặt vào thế kỷ 19; đúng ra tranh vẽ cảnh nữ thần cập bờ sau khi sinh ra từ biển."},
  {"code": "C3", "topic": "Người đặt vẽ", "source": W, "certainty": "contested", "keywords": ["ai đặt vẽ", "medici", "đặt hàng", "vẽ cho ai"],
   "trigger_condition": "Hỏi ai đặt vẽ bức tranh",
   "content": "Từ lâu người ta cho rằng bức tranh được nhà Medici ở Florence đặt vẽ, có thể là Lorenzo di Pierfrancesco de' Medici, một người bảo trợ lớn của Botticelli. Tuy vậy, điều này hiện vẫn chưa chắc chắn."},
  {"code": "C4", "topic": "Chất liệu: vải canvas", "source": W, "keywords": ["chất liệu", "vẽ trên gì", "canvas", "vải"],
   "trigger_condition": "Hỏi bức tranh vẽ trên chất liệu gì",
   "content": "Bức tranh khổ lớn nhưng được vẽ trên vải canvas, chất liệu rẻ hơn gỗ. Thời ấy canvas đang được ưa chuộng hơn, nhất là cho những bức tranh không phải tôn giáo dùng trang trí biệt thự ở nông thôn."},
  {"code": "C5", "topic": "Dáng đứng và cơ thể", "source": W, "keywords": ["dáng đứng", "tư thế", "cổ dài", "đứng nghiêng", "pudica", "contrapposto"],
   "trigger_condition": "Người dùng nhắc tới dáng đứng, tỉ lệ cơ thể",
   "content": "Vị trí hai bàn tay mượn từ kiểu tượng Venus Pudica của Hy Lạp, La Mã. Nàng đứng theo dáng contrapposto cổ điển, nhưng trọng lượng dồn quá xa về chân trái nên thật ra không thể đứng được như thế; cổ và thân cũng dài hơn thực tế. Botticelli chuộng những đường cong mềm, liền mạch hơn là giải phẫu chính xác."},
  {"code": "C6", "topic": "Những nét vàng", "source": W, "keywords": ["màu vàng", "lấp lánh", "nhũ vàng", "vàng kim", "điểm sáng"],
   "trigger_condition": "Người dùng nhắc tới màu vàng, ánh lấp lánh",
   "content": "Botticelli dùng nhiều vàng thật làm màu để tạo điểm sáng trên tóc, đôi cánh, vải, vỏ sò và phong cảnh. Theo các nghiên cứu kỹ thuật, những nét vàng này có lẽ được thêm vào sau khi tranh đã đóng khung."},
  {"code": "C7", "topic": "Câu chuyện thần thoại", "source": W, "keywords": ["thần thoại", "câu chuyện", "sinh ra từ biển", "bọt biển", "truyền thuyết"],
   "trigger_condition": "Hỏi câu chuyện thần thoại phía sau",
   "content": "Một bài thánh ca Hy Lạp cổ kể rằng hơi thở của gió Zephyros đưa Venus qua những con sóng trên lớp bọt biển mềm, và các nữ thần Horae vui mừng đón nàng, khoác cho nàng áo đẹp. Bài thơ này có lẽ đã được những người Florence cùng thời với Botticelli biết đến."},
  {"code": "C8", "topic": "Cảm hứng từ một kiệt tác đã mất", "source": W, "keywords": ["apelles", "cổ đại", "hy lạp cổ", "cảm hứng"],
   "trigger_condition": "Hỏi Botticelli lấy cảm hứng từ đâu",
   "content": "Các học giả cố vấn cho Botticelli hẳn biết rằng nhà văn La Mã Pliny từng nhắc tới một kiệt tác đã mất của họa sĩ Hy Lạp nổi tiếng Apelles, vẽ Venus trồi lên từ biển. Vẽ lại đề tài này là một cách thi tài với các họa sĩ cổ đại."},
  {"code": "C9", "topic": "Các cách diễn giải", "source": W, "certainty": "contested", "keywords": ["ý nghĩa", "tân platon", "diễn giải", "biểu tượng"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì",
   "content": "Bức tranh được phân tích rất nhiều. Nhiều nhà nghiên cứu thời Phục Hưng Ý dùng triết học Tân Platon để giải thích, với hai cách diễn giải khác nhau do Edgar Wind và Ernst Gombrich đưa ra. Không có cách hiểu nào được tất cả đồng ý."},
  {"code": "C10", "topic": "Người mẫu theo truyền thuyết", "source": W, "certainty": "contested", "keywords": ["người mẫu", "simonetta", "ai làm mẫu", "vespucci"],
   "trigger_condition": "Hỏi ai là người mẫu cho nữ thần",
   "content": "Một truyền thuyết quen thuộc gắn gương mặt Venus với người đẹp nổi tiếng Simonetta Cattaneo Vespucci ở Florence. Đây là truyền thuyết dân gian, không có tài liệu chắc chắn."},
  {"code": "C11", "topic": "Nơi lưu giữ và bức Primavera", "source": W, "keywords": ["ở đâu", "bảo tàng", "uffizi", "primavera", "florence"],
   "trigger_condition": "Hỏi bức tranh ở đâu",
   "content": "Bức tranh ở Phòng trưng bày Uffizi, Florence. Nó thường được bàn cùng bức Primavera, một bức tranh thần thoại rất lớn khác của Botticelli, dù hai bức không phải là một cặp."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Người phụ nữ trên vỏ sò là ai?",
                     "Hai nhân vật bay bên trái đang làm gì?", "Vì sao bức tranh này nổi tiếng?"],
}

S1 = {
 "Q1": Q("Hãy dành vài giây nhìn toàn bộ bức tranh, từ những làn gió bên trái, qua vỏ sò ở giữa, tới bờ biển bên phải. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Nhẹ nhàng, thanh thoát", "Bạn cảm được sự nhẹ nhàng ấy: nữ thần như không có trọng lượng, chỉ khẽ chạm chân vào mép vỏ sò.", q("Q1.1_A")),
   ("Đẹp và trong trẻo", "Bảng màu nhạt, xanh và hồng, khiến cả bức tranh như được rửa bằng ánh sáng buổi sớm.", q("Q1.1_B")),
   ("Chuyển động, như có gió", "Bạn bắt được nhịp của bức tranh: tóc, vải, hoa và sóng đều đang bị cuốn đi theo cùng một làn gió.", q("Q1.1_C")),
   ("Mơ màng, hơi buồn", "Nhiều người cũng thấy vậy: gương mặt nữ thần không cười, ánh mắt như đang nhìn vào một nơi rất xa.", q("Q1.1_D")),
   ("Như một giấc mơ, không thật", "Bạn để ý điều khác thường: biển, sóng và cây cối được vẽ như hoa văn hơn là như cảnh ngoài đời.", q("Q1.1_E")),
   ("Trang trọng, như một nghi lễ", "Hai bên đều có người hướng về nữ thần ở giữa, như đang chào đón một vị khách quý.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần của bức tranh nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác nhẹ nhàng thường đến từ những chi tiết rất nhỏ. Bạn thử nhìn lại một lượt nhé: điều gì khiến bạn thấy bức tranh nhẹ nhàng?", [
   ("Dáng đứng của nữ thần", "Nàng đứng hơi nghiêng, như vừa chạm vào vỏ sò, chưa dồn hết sức nặng xuống.", b("BRANCH_2A")),
   ("Những làn gió đang bay", "Bạn để ý hai nhân vật có cánh như trôi giữa trời, tà áo xanh nhạt bay về phía sau, không có gì đỡ họ.", b("BRANCH_2B")),
   ("Vỏ sò nổi trên mặt nước", "Vỏ sò lướt trên những con sóng nhỏ, như một chiếc thuyền không có người chèo.", b("BRANCH_2D")),
   ("Màu sắc nhạt và sáng", "Bạn thấy màu sắc làm nên sự nhẹ: những mảng xanh, hồng, vàng nhạt khiến cả bức tranh như mỏng và trong.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem cảm giác nhẹ nhàng ấy nằm ở đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ đẹp trong trẻo ấy rất đáng để mình nhìn kỹ hơn. Theo bạn, điều gì tạo nên nó rõ nhất?", [
   ("Gương mặt và mái tóc của nữ thần", "Gương mặt trái xoan và mái tóc dài màu đồng là chỗ mắt người xem dừng lâu nhất.", b("BRANCH_2A")),
   ("Chiếc váy hoa của thiếu nữ bên phải", "Chiếc váy trắng điểm hoa nhỏ là một trong những chỗ được vẽ tỉ mỉ nhất tranh.", b("BRANCH_2C")),
   ("Những bông hoa hồng bay", "Bạn để ý những bông hoa hồng rơi quanh hai làn gió, như những đốm sáng nhỏ rắc trên nền trời nhạt.", b("BRANCH_2B")),
   ("Màu sắc và ánh sáng", "Bạn thấy ánh sáng đều, không có góc tối gắt, nên mọi thứ trong tranh trông sạch và sáng như buổi sớm.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi vẻ đẹp ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Chuyển động là thứ rất khó vẽ trên một mặt phẳng đứng yên. Bạn thấy chuyển động rõ nhất ở chỗ nào?", [
   ("Hai nhân vật đang thổi gió", "Bạn nhìn ra gió được vẽ thành người: má phồng lên, môi chu lại, đôi cánh dang rộng giữa trời.", b("BRANCH_2B")),
   ("Mái tóc của nữ thần", "Bạn dõi theo mái tóc dài tung bay sang một bên, cùng hướng với làn gió thổi tới từ phía trái.", b("BRANCH_2A")),
   ("Tấm áo choàng đang mở ra", "Bạn để ý tấm áo hồng phồng lên như cánh buồm trong tay thiếu nữ trên bờ, như cũng đang đón gió.", b("BRANCH_2C")),
   ("Những con sóng nhỏ", "Bạn thấy những con sóng hình chữ V lặp đi lặp lại, như đang lăn đều về phía bờ.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo đường đi của gió trên tranh nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Đôi khi một bức tranh rất đẹp vẫn khiến mình chùng lòng mà chưa rõ vì sao. Bạn thử lần theo cảm giác ấy nhé: nó đến từ đâu?", [
   ("Gương mặt và ánh mắt xa xăm", "Bạn lần tới đôi mắt hơi xa xăm, không nhìn vào ai trong tranh, như đang nghĩ về một nơi khác.", b("BRANCH_2A")),
   ("Nàng đứng một mình ở giữa", "Bạn để ý nữ thần đứng tách riêng trên vỏ sò: hai bên đều có người, mà nàng vẫn như ở một mình.", b("BRANCH_2A")),
   ("Biển rộng và trời nhạt", "Bạn cảm thấy khoảng biển và trời phía sau trống trải, gần như không có gì để mắt dừng lại.", b("BRANCH_2D")),
   ("Tổng thể bức tranh", "Có khi nỗi buồn nằm ở cách mọi thứ được sắp xếp, mình cùng lùi lại nhìn nhé.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác không thật thường xuất hiện khi mắt mình nhận ra điều gì đó khác với đời thường. Với bạn, điều ấy nằm ở đâu?", [
   ("Những con sóng như hoa văn", "Sóng biển được vẽ thành những nét chữ V đều nhau, giống họa tiết trang trí.", b("BRANCH_2D")),
   ("Dáng người kéo dài của nữ thần", "Bạn để ý cổ và thân nàng dài hơn người thật, vậy mà mắt mình vẫn thấy dáng ấy rất tự nhiên.", b("BRANCH_2A")),
   ("Những nhân vật đang bay", "Bạn chú ý hai người có cánh lơ lửng giữa trời, ôm chặt lấy nhau, không có gì nâng đỡ họ cả.", b("BRANCH_2B")),
   ("Ánh sáng không có bóng", "Bạn thấy mọi thứ sáng đều, gần như không có bóng đổ, nên thế giới trong tranh không giống đời thường.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn kỹ những chỗ 'không giống đời thường' ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác trang trọng có thể đến từ cách các nhân vật hướng về nhau. Với bạn, điều gì tạo ra cảm giác ấy?", [
   ("Nữ thần đứng chính giữa", "Đứng ở trung tâm, cao hơn mặt biển, nàng như nhân vật chính của một nghi lễ.", b("BRANCH_2A")),
   ("Tấm áo choàng đang chờ khoác", "Bạn thấy tấm áo choàng đưa ra như một nghi thức: có người chờ sẵn trên bờ, tay cầm áo đón khách.", b("BRANCH_2C")),
   ("Hai làn gió đưa nàng vào bờ", "Bạn đọc hai làn gió như những người hộ tống, đưa nàng từ ngoài biển khơi vào tới mép bờ.", b("BRANCH_2B")),
   ("Cách sắp xếp cân đối", "Bạn để ý bố cục cân đối: hai nhóm người hai bên, một nhân vật ở giữa, như một cảnh được dàn dựng trang trọng.", b("BRANCH_2E")),
 ], fb="Mình cùng xem nghi lễ ấy được dựng lên thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người đứng giữa", "Bạn chọn bắt đầu từ người đứng giữa, mình cùng nhìn gần vào nữ thần trên vỏ sò nhé.", b("BRANCH_2A")),
   ("Hai người có cánh", "Bạn chọn hai người có cánh, mình cùng nhìn những làn gió ở góc trái nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Bạn chọn người bên phải, mình cùng nhìn thiếu nữ trên bờ và tấm áo choàng nhé.", b("BRANCH_2C")),
   ("Biển và vỏ sò", "Bạn chọn phần dưới, mình cùng nhìn vỏ sò và những con sóng nhỏ nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn muốn lùi lại một bước, mình cùng nhìn cách mọi thứ được sắp xếp và chiếu sáng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần vào nữ thần đứng trên vỏ sò nhé. Ở nàng, điều gì giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt và ánh mắt", "Bạn dừng ở gương mặt, nơi mắt người xem thường ở lại lâu nhất: đôi mắt, khóe miệng, dáng đầu hơi nghiêng.", q("Q2A.2_A")),
   ("Mái tóc dài", "Mái tóc màu đồng dài gần chạm gối là một trong những chi tiết đẹp nhất tranh.", q("Q2A.2_B")),
   ("Dáng đứng nghiêng", "Bạn để ý dáng đứng nghiêng của nàng, một dáng có điều rất lạ mà mình sẽ cùng nhìn kỹ.", q("Q2A.2_C")),
   ("Đôi bàn tay", "Bạn chú ý đôi bàn tay: một tay đặt trước ngực, một tay giữ lọn tóc, như đang che chở cho chính mình.", q("Q2A.2_D")),
 ], fb="Nữ thần là trung tâm của bức tranh, nhưng mỗi phần của nàng lại kể một điều khác."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt nữ thần, nhất là đôi mắt và khóe miệng. Gương mặt ấy gợi cho bạn cảm giác gì?", [
   ("Dịu dàng", "Bạn thấy sự dịu dàng từ những đường nét mềm: gò má tròn, cằm nhỏ, không có góc cạnh nào.", None),
   ("Mơ màng, xa xăm", "Bạn để ý ánh mắt không dừng ở ai trong tranh, như nàng đang nghĩ về một nơi rất xa.", None),
   ("Hơi buồn", "Bạn thấy khóe miệng không cong lên, nên dù rất đẹp, gương mặt vẫn mang một chút buồn.", None),
   ("Bình thản, không cảm xúc", "Bạn đọc gương mặt yên lặng như một bức tượng cổ, không để lộ điều gì đang diễn ra bên trong.", None),
   ("Khó nói", "Khó gọi tên cũng là một cách thấy: gương mặt này có thể đang giữ nhiều lớp cảm xúc cùng lúc.", None),
 ], fb="Gương mặt nữ thần được nhiều người đọc theo những cách rất khác nhau.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bạn thử đặt mình vào chỗ nàng: vừa đến từ biển, sắp bước lên một vùng đất lạ. Ánh mắt ấy có hợp với khoảnh khắc này không?", [
   ("Có, nàng đang bỡ ngỡ", "Một người vừa đến nơi lạ thường có ánh mắt như vậy: chưa biết nhìn vào đâu.", None),
   ("Có, nàng đang nghĩ về điều sắp tới", "Bạn đọc ánh mắt hướng ra xa như đang nghĩ tới những gì phía trước, ở vùng đất nàng sắp bước lên.", None),
   ("Không, nàng có vẻ quá bình thản", "Một khoảnh khắc lớn như vậy mà gương mặt lại rất yên: đó cũng là điều khiến tranh bí ẩn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình thử nhìn thêm một chi tiết nữa rồi quay lại với ánh mắt ấy nhé.", None),
 ], fb="Đặt mình vào chỗ nhân vật là cách tốt để hiểu ánh mắt của họ.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che mái tóc bay và hai bên tranh, chỉ để lại gương mặt nàng trên màn hình rồi đó. Chỉ nhìn gương mặt thôi, cảm giác của bạn có còn như cũ không?", [
   ("Vẫn như cũ", "Bạn thấy gương mặt tự nó đã giữ phần lớn cảm xúc: không cần mái tóc hay gió, nét lặng ấy vẫn còn đó.", q("Q2A.5_A")),
   ("Khác đi", "Bạn nhận ra những gì quanh gương mặt cũng góp vào cảm xúc: thiếu mái tóc bay, gương mặt bớt đi một điều.", q("Q2A.5_A")),
   ("Không chắc", "Không chắc cũng không sao, có khi cảm xúc đến từ cả bức tranh chứ không riêng một gương mặt.", q("Q2A.5_A")),
 ], fb="Che bớt một phần là cách để biết mỗi phần của bức tranh đang nói gì."),
 "Q2A.5_A": Q("Nếu phải đặt cho gương mặt nữ thần một từ, bạn chọn từ nào?", [
   ("Ngây thơ", "Bạn chọn “ngây thơ”, một từ hợp với người vừa bước vào thế giới, ánh mắt còn chưa biết dừng ở đâu.", None),
   ("Kiêu sa", "Bạn chọn “kiêu sa”, một từ hợp với dáng đầu hơi nghiêng và vẻ xa cách không nhìn ai.", None),
   ("Mơ hồ", "Bạn chọn “mơ hồ”, một từ hợp với ánh mắt lơ đãng và nét mặt không nói rõ điều gì.", None),
   ("Yên tĩnh", "Bạn chọn “yên tĩnh”, một từ hợp với gương mặt không một nét căng giữa bao nhiêu chuyển động.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử đưa mắt theo mái tóc của nữ thần, từ đỉnh đầu xuống tới gần đầu gối. Mái tóc ấy đang làm gì?", [
   ("Bay theo gió", "Bạn thấy một phần tóc bay sang phải, cùng hướng với hơi gió thổi tới từ góc trái bức tranh.", None),
   ("Che lấy cơ thể", "Bạn để ý một lọn tóc dài được nàng giữ lại bằng tay, kéo xuống để che mình.", None),
   ("Uốn lượn như sóng", "Bạn thấy những lọn tóc cuộn lại như những con sóng nhỏ dưới chân, như tóc và biển cùng một nhịp.", None),
   ("Lấp lánh", "Bạn nhìn gần và thấy những nét sáng như ánh kim chạy dọc mái tóc, như tóc đang bắt nắng.", None),
 ], fb="Mái tóc là một trong những chỗ Botticelli vẽ kỹ và đẹp nhất.", d=q("Q2A.3_B"),
    **trig("Người dùng nhắc tới ánh vàng, lấp lánh trên tóc", "C6")),
 "Q2A.3_B": Q("Mái tóc vừa bay theo gió, vừa được nàng giữ lại. Theo bạn, hai điều ấy cùng lúc tạo cảm giác gì?", [
   ("Vừa tự do vừa e dè", "Bạn thấy cả hai cảm giác cùng có mặt: một nửa mái tóc buông theo gió, một nửa được nàng giữ lại.", None),
   ("Một khoảnh khắc đang diễn ra", "Bạn cảm được một khoảnh khắc đang diễn ra: mái tóc chưa yên vị chỗ nào, như mọi thứ vẫn còn chuyển động.", None),
   ("Chỉ là để trang trí", "Bạn nhìn mái tóc như phần làm bức tranh đẹp hơn, những đường cuộn ấy như một đường viền hoa văn.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ nó lại; có thể khi nhìn tiếp, mái tóc sẽ nói thêm với bạn điều gì đó.", None),
 ], fb="Một chi tiết như mái tóc đôi khi chứa cả hai cảm xúc trái ngược.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử nhìn dáng đứng của nàng: đầu nghiêng một bên, hông lệch sang bên kia. Trọng lượng cơ thể dồn vào chân nào?", [
   ("Chân trái của nàng", "Bạn để ý sức nặng như dồn về một chân, còn chân kia chỉ khẽ chạm vào mép vỏ sò.", None),
   ("Cả hai chân", "Bạn thấy cả hai chân cùng chạm vỏ sò; nhìn kỹ thì một chân thẳng, một chân hơi chùng, không đều nhau.", None),
   ("Không chân nào, nàng như lơ lửng", "Bạn cảm thấy nàng như lơ lửng, chân chạm vỏ sò mà gần như không có trọng lượng.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu, vì dáng đứng này rất khó đoán; bạn thử so hai đầu gối của nàng nhé.", None),
 ], fb="Dáng đứng là một chỗ rất đáng nhìn kỹ ở bức tranh này.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Mình thử một thí nghiệm: bạn đứng lên và thử đứng y như nàng, đầu nghiêng, hông lệch, sức nặng dồn hết sang một bên. Bạn có giữ được lâu không?", [
   ("Không, rất khó giữ", "Dáng đứng này gần như không thể giữ được ngoài đời, dù trong tranh trông rất tự nhiên.", q("Q2A.4_C")),
   ("Được một lúc", "Bạn giữ được một lúc, nhưng có lẽ phải gồng người lên; trong tranh, nàng lại đứng như chẳng tốn chút sức.", q("Q2A.4_C")),
   ("Mình chỉ tưởng tượng thôi", "Tưởng tượng thôi cũng đủ thấy dáng này hơi lạ: đầu nghiêng một bên, hông lệch hẳn sang bên kia.", q("Q2A.4_C")),
 ], fb="Thử bằng chính cơ thể mình là một cách xem tranh rất hiệu quả.", **trig("Người dùng hỏi về tư thế, dáng đứng, tỉ lệ cơ thể", "C5")),
 "Q2A.4_C": Q("Một dáng đứng không thể có ngoài đời mà trong tranh lại trông rất tự nhiên. Theo bạn, họa sĩ muốn đạt được điều gì?", [
   ("Vẻ duyên dáng", "Bạn thấy vẻ duyên dáng từ những đường cong liền mạch, đi từ dáng đầu nghiêng xuống tới hông lệch.", None),
   ("Vẻ nhẹ bẫng, không thuộc về mặt đất", "Bạn đọc ra vẻ nhẹ bẫng: một người không cần đứng vững như người thường, như không thuộc về mặt đất.", None),
   ("Cảm giác chuyển động", "Bạn thấy dáng nghiêng làm nàng như đang bước, như đang được gió đẩy dần vào bờ.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại; khi nhìn thêm các phần khác, bạn có thể thấy thêm gợi ý.", None),
 ], fb="Đôi khi họa sĩ chọn cái đẹp của đường nét hơn là sự chính xác của giải phẫu.", d=b("BRANCH_3B")),
 "Q2A.2_D": Q("Bạn thử nhìn hai bàn tay của nàng nhé: một tay đặt trước ngực, một tay giữ lọn tóc. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("E thẹn", "Bạn đọc thấy sự e thẹn trong cử chỉ khép lại: tay trước ngực, tay giữ tóc, cả người như thu mình.", None),
   ("Tự che chở", "Bạn thấy hai bàn tay như đang che chở cho chính nàng trước ánh nhìn của những người xung quanh.", None),
   ("Duyên dáng", "Bạn để ý những ngón tay mảnh và nhẹ, chạm hờ vào người, làm cử chỉ trở nên rất duyên.", None),
   ("Tự nhiên, không có gì đặc biệt", "Bạn nhìn đó như một dáng tay tự nhiên, kiểu cử chỉ người ta làm mà không cần nghĩ.", None),
 ], fb="Bàn tay thường nói ra điều mà gương mặt giữ lại.", d=q("Q2A.3_D"),
    **trig("Người dùng hỏi về tư thế tay, kiểu tượng cổ", "C5")),
 "Q2A.3_D": Q("Gương mặt thì bình thản, còn đôi tay lại khép lại che chở. Bạn nghĩ hai điều ấy có nói cùng một điều không?", [
   ("Có, cả hai đều kín đáo", "Bạn thấy hai điều nói cùng một ý: gương mặt yên lặng và đôi tay khép lại cùng tạo nên vẻ kín đáo.", b("BRANCH_3A")),
   ("Chúng hơi trái nhau", "Bạn để ý sự trái ngược: gương mặt bình thản mà đôi tay lại che chở, như hai phần của nàng nói hai điều.", b("BRANCH_3A")),
   ("Mình muốn nhìn lại gương mặt", "Mình cùng nhìn gần gương mặt nàng nhé.", q("Q2A.2_A")),
 ], fb="So gương mặt và đôi tay giúp mình thấy những lớp cảm xúc khác nhau."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn sang góc trên bên trái, nơi có hai nhân vật có cánh đang bay nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Đôi má phồng lên đang thổi", "Bạn để ý đôi má phồng và đôi môi chu lại: gió ở đây được vẽ thành hơi thở của một người.", q("Q2B.2_A")),
   ("Hai người ôm chặt nhau", "Bạn thấy hai thân hình quấn vào nhau, đôi cánh và tà áo hòa làm một khối đang bay.", q("Q2B.2_B")),
   ("Những bông hoa hồng rơi", "Bạn chú ý những bông hoa hồng rơi quanh hai nhân vật, như được gió mang theo trên đường bay.", q("Q2B.2_C")),
   ("Đôi cánh và tà áo bay", "Bạn để ý đôi cánh sẫm màu và tà áo xanh nhạt cùng bay về phía sau, như đang lao về phía trước.", q("Q2B.2_D")),
 ], fb="Hai nhân vật bên trái là cách Botticelli vẽ một thứ vô hình: gió."),
 "Q2B.2_A": Q("Bạn thử nhìn kỹ đôi má phồng và đôi môi chu lại của người đàn ông có cánh. Hơi thổi ấy mạnh hay nhẹ?", [
   ("Rất mạnh", "Bạn thấy đôi má phồng to như vậy hẳn là một hơi thổi rất mạnh, đủ đẩy cả vỏ sò lẫn mái tóc nữ thần.", None),
   ("Vừa phải, đủ đưa vỏ sò vào bờ", "Bạn hình dung một hơi gió vừa đủ: đẩy được vỏ sò vào bờ mà mặt biển vẫn không nổi sóng lớn.", None),
   ("Nhẹ nhàng", "Bạn nhìn xuống mặt biển và thấy sóng vẫn nhỏ và đều, nên hơi gió có lẽ khá nhẹ.", None),
   ("Khó nói", "Gió vốn vô hình, nên khó đoán cũng dễ hiểu; bạn thử nhìn mái tóc nữ thần xem nó bị thổi mạnh tới đâu nhé.", None),
 ], fb="Đoán sức gió qua hình dáng một gương mặt là một trò chơi thị giác thú vị.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Bạn thử lần theo đường gió: từ miệng người thổi, qua mái tóc nữ thần, tới tấm áo choàng bên phải. Bạn có thấy mọi thứ cùng nghiêng về một hướng không?", [
   ("Có, tất cả bay sang phải", "Bạn lần ra cả một đường gió: tóc, hoa, tà áo, cả tấm áo choàng đều nghiêng về cùng một hướng.", None),
   ("Có, nhưng tấm áo choàng hơi khác", "Bạn để ý tấm áo choàng bên phải phồng lên theo cách riêng, như có một làn gió khác ở phía bờ.", None),
   ("Mình chưa thấy rõ", "Không sao, bạn thử nhìn mái tóc nữ thần trước, rồi đưa mắt sang tấm áo choàng bên phải nhé.", None),
 ], fb="Một hướng gió chung là thứ nối ba phần của bức tranh với nhau.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Mình thử tưởng tượng xóa hai nhân vật có cánh đi. Nữ thần trên vỏ sò khi ấy sẽ trông thế nào?", [
   ("Đứng yên, mất chuyển động", "Bạn hình dung mọi thứ đứng yên: không có gió, tóc buông xuống, vỏ sò dừng lại như một bức tượng.", None),
   ("Cô đơn hơn", "Bạn thấy nàng sẽ lẻ loi hơn: thiếu những người đưa nàng tới, chỉ còn một người đón ở phía bờ.", None),
   ("Không khác mấy", "Bạn thấy nữ thần tự nó đã đủ là trung tâm, dù không có ai thổi gió đưa nàng tới.", None),
   ("Bức tranh bị lệch sang phải", "Bạn để ý bố cục: mất nhóm bên trái, cả bức tranh sẽ nghiêng hẳn về phía bờ biển bên phải.", None),
 ], fb="Thử bỏ đi một phần là cách để thấy phần ấy làm được gì.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Hai nhân vật ôm chặt lấy nhau, đôi cánh và tà áo cùng bay. Bạn nghĩ mối quan hệ giữa họ là gì?", [
   ("Một đôi tình nhân", "Bạn đọc cái ôm chặt như vậy như của một đôi đang yêu, hai thân hình gần như không tách rời.", None),
   ("Hai làn gió khác nhau", "Bạn đọc ra hai làn gió khác nhau, một mạnh một nhẹ, cùng bay bên nhau và cùng đưa nàng vào bờ.", None),
   ("Người này đang mang người kia đi", "Bạn thấy người đàn ông như đang đưa người phụ nữ cùng bay, hai tay ôm lấy nàng giữa không trung.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, cặp nhân vật này vốn để ngỏ nhiều cách hiểu; mình có thể tìm hiểu ở phần sau.", None),
 ], fb="Mỗi cách hiểu về hai nhân vật này kể một câu chuyện khác.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi hai nhân vật có cánh là ai", "C1")),
 "Q2B.3_B": Q("Bạn thử so người đàn ông và người phụ nữ trong cặp có cánh nhé. Ai trông mạnh mẽ hơn, ai trông mềm mại hơn?", [
   ("Người đàn ông mạnh hơn", "Bạn thấy người đàn ông mạnh mẽ hơn: má phồng, đôi cánh lớn, cả người dồn sức vào hơi thổi.", None),
   ("Người phụ nữ mềm mại hơn", "Bạn để ý người phụ nữ nhắm mắt, nép vào, như một làn gió dịu đi bên cạnh làn gió mạnh.", None),
   ("Cả hai như nhau", "Bạn thấy hai người hòa vào nhau thành một khối, khó tách đâu là sức mạnh, đâu là sự mềm mại.", None),
 ], fb="Sự khác nhau giữa hai người có thể là sự khác nhau giữa hai loại gió.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử đếm những bông hoa hồng đang rơi quanh hai làn gió. Chúng rơi thế nào?", [
   ("Rải rác, nhẹ nhàng", "Bạn thấy những bông hoa cách nhau khá đều, rơi chậm như trong một giấc mơ.", None),
   ("Như đang bị gió cuốn", "Bạn để ý hoa xoay nhiều hướng, như vừa bị luồng gió thổi tung ra từ miệng người bay.", None),
   ("Giống những ngôi sao nhỏ", "Bạn thấy trên nền trời nhạt, những bông hoa giống những đốm sáng nhỏ, như sao giữa ban ngày.", None),
   ("Mình không để ý trước đó", "Không sao, hoa khá nhỏ nên rất dễ bị bỏ qua; bạn thử phóng to vùng quanh hai người có cánh nhé.", None),
 ], fb="Những bông hoa nhỏ làm khoảng trời trống trở nên sống động.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Hoa hồng xuất hiện ở bên trái, nơi có gió, chứ không ở bên phải. Bạn nghĩ hoa đến từ đâu?", [
   ("Gió mang theo", "Bạn đoán hoa được gió mang theo cùng nữ thần, vì chúng chỉ xuất hiện ở phía gió thổi tới.", None),
   ("Từ người phụ nữ trong vòng tay", "Bạn để ý người phụ nữ trong vòng tay, và đoán hoa có thể đến từ nàng; đó là một hướng đáng giữ lại.", None),
   ("Rơi từ trời xuống chào đón", "Bạn hình dung một cơn mưa hoa chào đón nữ thần, rơi từ trời xuống khi nàng vừa tới.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này để ngỏ nhiều cách hiểu, mình cứ giữ nó lại; những bông hoa có thể sẽ nói thêm khi bạn nhìn tiếp.", None),
 ], fb="Hoa hồng là một chi tiết nhỏ mà có thể mở ra cả một câu chuyện.", d=b("BRANCH_3A"),
    **cond("Người dùng hỏi về thần thoại, ý nghĩa hoa hồng", b("BRANCH_3D"))),
 "Q2B.2_D": Q("Bạn thử nhìn đôi cánh sẫm màu và tà áo xanh nhạt đang bay phía sau hai nhân vật. Chúng cho bạn cảm giác về tốc độ thế nào?", [
   ("Đang lao rất nhanh", "Bạn để ý tà áo bị kéo căng về phía sau, như khi người ta lao đi rất nhanh trong gió.", None),
   ("Đang lượn chậm", "Bạn thấy đôi cánh dang rộng mà không vỗ, như hai người đang lượn theo luồng gió của chính mình.", None),
   ("Như dừng lại giữa không trung", "Bạn cảm thấy bức tranh như chụp lại đúng một khoảnh khắc trong chuyến bay, mọi thứ dừng giữa trời.", None),
   ("Khó nói", "Khó đoán cũng dễ hiểu, vì gió và chuyển động không có hình dạng cố định; bạn thử nhìn mép tà áo nhé.", None),
 ], fb="Đôi cánh và tà áo là cách họa sĩ cho ta thấy chuyển động mà không cần mũi tên nào.", d=q("Q2B.3_D")),
 "Q2B.3_D": Q("Đôi cánh có màu sẫm, gần như tối nhất trong cả bức tranh sáng sủa này. Bạn nghĩ vì sao họa sĩ chọn màu ấy?", [
   ("Để tách hai nhân vật khỏi bầu trời", "Bạn thấy mảng tối làm nhóm bên trái nổi rõ trên nền trời nhạt, như một hình in đậm.", None),
   ("Để cân lại với hàng cây bên phải", "Bạn để ý một mảng tối mỗi bên: đôi cánh bên trái, hàng cây bên phải, giữ bức tranh không bị lệch.", None),
   ("Để gợi sức mạnh của gió", "Bạn thấy màu sẫm làm đôi cánh trông nặng và mạnh hơn, như mang theo sức của cơn gió.", None),
   ("Mình không để ý trước đó", "Giờ để ý rồi, bạn thử xem mắt mình có bị kéo lên góc trái mỗi khi nhìn lại bức tranh không nhé.", None),
 ], fb="Một mảng màu tối giữa bức tranh sáng luôn là một lựa chọn có chủ ý.", d=q("Q2B.4_D")),
 "Q2B.4_D": Q("Nếu đôi cánh được vẽ màu trắng như mây, bạn nghĩ hai làn gió sẽ trông thế nào?", [
   ("Nhẹ nhàng hơn, như thiên thần", "Bạn hình dung cánh trắng làm hai người giống những thiên thần hơn là những làn gió đang thổi.", None),
   ("Chìm vào bầu trời", "Bạn thấy không có mảng tối, hai người có thể lẫn vào nền trời nhạt và mất đi sức nặng.", None),
   ("Không khác mấy", "Bạn thấy má phồng và dáng bay đã đủ để nhận ra gió, dù đôi cánh mang màu gì.", None),
 ], fb="Thử đổi màu một chi tiết giúp mình thấy lựa chọn của họa sĩ.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang bên phải, nơi thiếu nữ trên bờ đang đưa tấm áo choàng ra nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm áo choàng hồng đang mở", "Bạn để ý tấm áo hồng phồng lên như cánh buồm, đưa ra phía nữ thần như sẵn sàng khoác lên.", q("Q2C.2_A")),
   ("Chiếc váy trắng điểm hoa", "Bạn chú ý chiếc váy trắng điểm hoa nhỏ, một trong những chỗ được vẽ kỹ nhất của bức tranh.", q("Q2C.2_B")),
   ("Dáng chạy của thiếu nữ", "Bạn thấy thiếu nữ như vừa chạy ra tới mép bờ, váy còn cuốn theo bước chân.", q("Q2C.2_C")),
   ("Hàng cây phía sau", "Bạn để ý hàng cây thẳng tắp phía sau, đứng như một bức vách làm nền cho phần đất liền.", q("Q2C.2_D")),
 ], fb="Thiếu nữ bên phải là người đầu tiên đón nữ thần lên đất liền."),
 "Q2C.2_A": Q("Bạn thử nhìn tấm áo choàng hồng có hoa văn nhỏ. Nó đang được đưa ra để làm gì?", [
   ("Để che cho nữ thần", "Bạn thấy tấm áo đưa về phía nàng như sắp khoác lên vai, che lấy người vừa từ biển lên.", None),
   ("Để chào đón", "Bạn đọc đó là một cử chỉ chào đón: đưa áo cho người mới đến, như mời họ vào nhà.", None),
   ("Để giữ ấm", "Bạn nghĩ tới hơi lạnh của biển: vừa lên bờ, có lẽ nàng sẽ cần được ủ ấm.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn hướng tay thiếu nữ đưa ra và hướng tấm áo đang bay nhé.", None),
 ], fb="Tấm áo choàng là chi tiết nối phần biển với phần đất liền.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người đưa áo là ai", "C1")),
 "Q2C.3_A": Q("Mình thử tưởng tượng tấm áo đã khoác lên người nữ thần. Bức tranh lúc ấy sẽ kể một câu chuyện khác thế nào?", [
   ("Nàng đã thuộc về đất liền", "Bạn thấy tấm áo như một ranh giới: mặc vào là nàng đã thuộc về đất liền, rời hẳn biển khơi.", None),
   ("Khoảnh khắc đặc biệt đã qua", "Bạn nhận ra bức tranh đang giữ đúng một khoảnh khắc trước khi điều ấy xảy ra, khi áo còn chưa chạm vai.", None),
   ("Nàng trông bình thường hơn", "Bạn hình dung nàng sẽ giống một người hơn là một nữ thần, khi đã được khoác áo như mọi người.", None),
   ("Không khác mấy", "Bạn thấy câu chuyện vẫn là về sự xuất hiện của nàng, dù tấm áo đã khoác lên hay chưa.", None),
 ], fb="Tưởng tượng khoảnh khắc tiếp theo giúp mình hiểu vì sao họa sĩ dừng ở khoảnh khắc này.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử phóng to chiếc váy trắng của thiếu nữ: có những bông hoa nhỏ, một vòng hoa quanh cổ và thắt lưng. Bạn thấy chiếc váy thế nào?", [
   ("Như được làm từ hoa", "Bạn thấy hoa trên váy dày tới mức chiếc váy như mọc ra từ một khu vườn.", None),
   ("Rất tỉ mỉ", "Bạn để ý từng bông hoa nhỏ được vẽ riêng, khác hẳn với vẻ đơn giản của mặt biển bên cạnh.", None),
   ("Tươi mới, như mùa xuân", "Bạn thấy váy hoa, vòng hoa quanh cổ và thắt lưng rất dễ gợi đến một mùa đầy hoa lá.", None),
   ("Mình chưa để ý", "Không sao, bạn thử phóng to phần váy lên, sẽ thấy rất nhiều bông hoa nhỏ rải đều trên vải trắng.", None),
 ], fb="Chiếc váy là chỗ mắt người xem thường phát hiện thêm điều mới mỗi lần nhìn.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Váy hoa, vòng hoa, cây cối phía sau: phần bên phải đầy những thứ của đất liền. Theo bạn, thiếu nữ ấy có thể là ai?", [
   ("Một người hầu của nữ thần", "Bạn đọc nàng như người hầu của nữ thần: người chuẩn bị áo và chờ sẵn để đón tiếp.", None),
   ("Mùa xuân được vẽ thành người", "Bạn đọc ra một mùa được vẽ thành người, và quả thật hoa trên váy, trên cổ rất gợi đến mùa xuân.", None),
   ("Một nữ thần khác", "Bạn để ý nàng cũng trôi nhẹ trên mặt đất, như một nhân vật thần thoại khác chứ không phải người thường.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình có thể tìm hiểu thiếu nữ ấy là ai ở phần sau.", None),
 ], fb="Đoán danh tính từ trang phục là một cách đọc tranh rất hay.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết thiếu nữ là ai", b("BRANCH_3D"))),
 "Q2C.2_C": Q("Bạn thử nhìn đôi chân của thiếu nữ: một chân trước, một chân sau, váy cuốn theo. Nàng đang làm gì?", [
   ("Vừa chạy tới", "Bạn thấy váy còn cuốn theo bước chân, như nàng vừa vội vàng chạy ra mép bờ.", None),
   ("Đang dừng lại", "Bạn để ý một chân trụ lại, như nàng vừa kịp dừng trước khi chạm nước.", None),
   ("Đang bay nhẹ trên mặt đất", "Bạn thấy chân nàng gần như không chạm đất, như cũng nhẹ bẫng giống nữ thần trên vỏ sò.", None),
 ], fb="Một bước chân có thể cho biết nhân vật vừa đi đâu tới.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nữ thần trên biển thì như trôi tới, thiếu nữ trên bờ thì như chạy tới. Hai chuyển động ấy gặp nhau ở đâu trong bức tranh?", [
   ("Ở tấm áo choàng", "Bạn thấy tấm áo choàng ở giữa hai người là nơi hai chuyển động gặp nhau, trôi tới và chạy tới.", None),
   ("Ở mép bờ", "Bạn đặt điểm gặp ở mép bờ, đường ranh giới mà cả hai cùng đang tiến đến.", None),
   ("Chưa gặp nhau", "Bạn để ý họ chưa chạm nhau: bức tranh dừng ngay trước khoảnh khắc gặp gỡ ấy.", None),
 ], fb="Điểm gặp nhau của các chuyển động thường là tâm điểm của câu chuyện.", d=q("Q2C.4_C")),
 "Q2C.4_C": Q("Mình đã phóng to khoảng giữa tấm áo choàng và vai nữ thần trên màn hình rồi đó. Nhìn gần, bạn thấy khoảng cách giữa hai người còn xa hay đã rất gần?", [
   ("Chỉ còn một chút nữa", "Bạn thấy mép tấm áo gần như chạm tới mái tóc nàng, chỉ còn một khoảng hẹp giữa trời.", None),
   ("Vẫn còn một khoảng nước", "Bạn để ý dải nước xanh còn chen giữa hai người, như một ranh giới chưa vượt qua.", None),
   ("Tấm áo như đang với tới", "Bạn thấy tấm áo phồng lên và vươn ra, như chính nó đang cố chạm tới nữ thần.", None),
   ("Mình khó đoán", "Không sao, bạn thử nhìn bàn tay thiếu nữ rồi nhìn sang mái tóc nữ thần, xem mắt mình đi bao xa nhé.", None),
 ], fb="Khoảng trống giữa hai nhân vật có thể giữ cả một khoảnh khắc chờ đợi.", d=b("BRANCH_3C")),
 "Q2C.2_D": Q("Bạn thử nhìn hàng cây phía sau thiếu nữ: thân cây thẳng, lá sẫm màu. Hàng cây ấy khác gì với biển và trời bên trái?", [
   ("Tối và đậm hơn", "Bạn thấy lá cây sẫm màu làm nửa bên phải đậm hơn hẳn nửa bên trái đầy trời và biển.", None),
   ("Đứng yên, vững chãi", "Bạn để ý những thân cây đứng thẳng, không hề nghiêng theo gió như mọi thứ khác trong tranh.", None),
   ("Như một bức tường", "Bạn thấy hàng cây khép phía bên phải lại như một bức vách, chặn tầm mắt không cho đi xa hơn.", None),
   ("Mình không để ý trước đó", "Không sao, hàng cây nằm sát mép nên rất dễ bị bỏ qua; bạn thử nhìn từ vai thiếu nữ ra phía sau nhé.", None),
 ], fb="Sự khác nhau giữa hai bên tranh thường có lý do.", d=q("Q2C.3_D")),
 "Q2C.3_D": Q("Nếu bên trái là biển và trời rộng mở, bên phải là đất liền và cây cối, bạn có muốn nhìn kỹ mép biển nơi hai thế giới gặp nhau không?", [
   ("Có", "Bạn muốn xem nơi hai thế giới gặp nhau, mình cùng nhìn vỏ sò, sóng và bờ biển nhé.", b("BRANCH_2D")),
   ("Mình muốn đi tiếp", "Bạn muốn đi tiếp, mình cùng nghĩ về khoảnh khắc nàng ở giữa biển và đất liền nhé.", b("BRANCH_3C")),
 ], fb="Các phần của bức tranh thường dẫn sang nhau."),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn xuống dưới chân nữ thần, nơi có vỏ sò, mặt biển và bờ nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Vỏ sò nổi trên mặt nước", "Bạn nhìn vỏ sò, bệ đứng của nữ thần, chiếm cả phần dưới chính giữa bức tranh.", q("Q2D.2_A")),
   ("Những con sóng nhỏ", "Bạn để ý những con sóng hình chữ V đều đặn, một chi tiết lạ khi đặt cạnh nữ thần được vẽ rất mềm.", q("Q2D.2_B")),
   ("Đường bờ biển bên phải", "Bạn chú ý bờ biển uốn lượn bên phải, với những mỏm đất nhỏ nhô ra mặt nước.", q("Q2D.2_C")),
   ("Mấy cây lau sậy góc trái", "Bạn tìm thấy vài cây lau sậy nhỏ ở góc dưới bên trái, một chi tiết rất dễ bị bỏ qua.", q("Q2D.2_B")),
 ], fb="Phần biển và vỏ sò là sân khấu cho cả câu chuyện."),
 "Q2D.2_A": Q("Bạn thử nhìn vỏ sò: những đường gân xòe ra, mép vỏ cong lên. Vỏ sò gợi cho bạn liên tưởng gì?", [
   ("Một chiếc thuyền", "Bạn thấy vỏ sò như một chiếc thuyền nhỏ, đang chở nữ thần lướt dần vào bờ.", None),
   ("Một cái bệ tượng", "Bạn thấy nàng đứng trên vỏ sò như một bức tượng đặt trên bệ, được nâng lên khỏi mặt nước.", None),
   ("Một bông hoa đang nở", "Bạn để ý những đường gân xòe ra như cánh hoa đang mở, và nàng đứng ở giữa bông hoa ấy.", None),
   ("Một chiếc nôi", "Bạn hình dung một chiếc nôi: nàng vừa đến với thế giới và được nâng trong lòng vỏ sò.", None),
 ], fb="Một hình dạng đơn giản có thể gợi nhiều liên tưởng khác nhau.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Vỏ sò rất lớn mà nổi nhẹ trên mặt nước, nữ thần đứng ở mép mà vỏ không hề nghiêng. Bạn có thấy điều đó lạ không?", [
   ("Có, vô lý mà vẫn đẹp", "Một chiếc vỏ sò ngoài đời không nổi được như vậy, nhưng trong tranh ta vẫn tin.", None),
   ("Không, đây là thần thoại", "Bạn nhìn cảnh này như thần thoại, nơi mọi thứ không cần theo luật lệ của đời thường.", None),
   ("Mình không để ý", "Giờ để ý rồi, bạn thử nhìn mép vỏ sò dưới chân nàng, xem nó có lún xuống nước chút nào không nhé.", None),
 ], fb="Những điều 'vô lý mà đẹp' là một phần của thế giới thần thoại trong tranh.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi câu chuyện thần thoại, sinh ra từ biển", "C7")),
 "Q2D.4_A": Q("Mình đã phóng to đôi bàn chân nữ thần trên mép vỏ sò trên màn hình rồi đó. Nhìn gần, bạn thấy nàng đứng vững hay chỉ khẽ chạm vào vỏ?", [
   ("Chỉ khẽ chạm", "Bạn để ý bàn chân như vừa đặt xuống, ngón chân hơi co, chưa dồn sức nặng vào vỏ sò.", None),
   ("Đứng khá vững", "Bạn thấy một bàn chân đặt phẳng trên mép vỏ, đủ để giữ cả dáng người nghiêng phía trên.", None),
   ("Như đang bước đi", "Bạn đọc hai bàn chân như hai nhịp của một bước: một chân trụ, một chân sắp nhấc lên khỏi vỏ.", None),
   ("Mình chưa nhìn rõ", "Không sao, bạn thử tìm chỗ gót chân chạm vào những đường gân của vỏ sò nhé.", None),
 ], fb="Một bàn chân nhỏ có thể cho biết cả dáng người đang nhẹ hay nặng.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Mình đã phóng to một góc mặt biển trên màn hình rồi đó. Bạn thử nhìn những con sóng nhỏ: những nét chữ V lặp lại đều đặn. Chúng trông giống sóng thật không?", [
   ("Không, giống họa tiết hơn", "Bạn thấy sóng được vẽ như một hoa văn trang trí, những nét chữ V lặp lại hơn là nước thật.", None),
   ("Có, sóng lăn tăn nhẹ", "Bạn đọc đó là những con sóng lăn tăn của một ngày lặng gió, nhỏ và đều trên mặt biển.", None),
   ("Giống những con chim bay", "Bạn có một liên tưởng thú vị: những nét chữ V nhìn từ xa giống cả đàn chim đang bay.", None),
 ], fb="Cách vẽ sóng cho thấy Botticelli quan tâm tới nhịp điệu hơn là sự giống thật.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Nếu biển được vẽ thật như ảnh chụp, với bọt nước và sóng lớn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mạnh mẽ hơn nhưng bớt thơ mộng", "Bạn hình dung một biển dữ dội: mạnh hơn, nhưng cảnh đón nữ thần sẽ mất đi sự êm ả.", None),
   ("Giống đời thật hơn", "Bạn thấy bức tranh sẽ giống đời thật hơn, và có lẽ bớt đi vẻ như một giấc mơ.", None),
   ("Không khác mấy", "Bạn thấy nữ thần vẫn là trung tâm dù biển có ra sao, mắt người xem vẫn tìm về nàng.", None),
   ("Khó hình dung", "Bạn thấy biển cách điệu đã gắn với bức tranh tới mức khó tưởng tượng khác đi.", None),
 ], fb="Thử thay đổi một chi tiết giúp mình thấy lựa chọn của họa sĩ.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bạn thử nhìn đường bờ biển bên phải: những mỏm đất nhỏ nhô ra nước, cây cối sát mép. Bờ biển ấy cho bạn cảm giác gì?", [
   ("Bình yên", "Bạn thấy một vịnh nhỏ êm ả, nơi lý tưởng để cập bờ sau một chuyến đi trên biển.", None),
   ("Chờ đợi", "Bạn cảm thấy bờ biển như đang chờ, những mỏm đất nhô ra như những bàn tay đón nàng.", None),
   ("Xa lạ", "Bạn cảm thấy sự xa lạ của một vùng đất mới, nơi nàng chưa từng đặt chân.", None),
   ("Không có gì đặc biệt", "Bạn nhìn bờ biển như một phông nền yên lặng, để mắt mình dành cho các nhân vật.", None),
 ], fb="Phong cảnh nhỏ ở rìa tranh đôi khi mang tâm trạng của cả câu chuyện.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Vỏ sò đang ở giữa biển, bờ ở phía bên phải. Bạn nghĩ nữ thần còn cách bờ bao xa?", [
   ("Chỉ vài bước", "Bạn thấy nàng đã rất gần, chỉ vài bước nữa, và thiếu nữ trên bờ đã kịp đưa áo ra.", None),
   ("Còn khá xa", "Bạn thấy nàng vẫn còn phải trôi thêm một đoạn, mép vỏ sò chưa chạm tới bờ.", None),
   ("Không rõ, như đứng yên", "Bạn cảm thấy thời gian như dừng lại, không biết bao lâu nữa vỏ sò mới cập bờ.", None),
 ], fb="Khoảng cách tới bờ cũng là khoảng cách giữa hai thế giới.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại một bước và nhìn cách mọi thứ được sắp xếp trong khung tranh nhé. Bạn cảm thấy bố cục bức tranh thế nào?", [
   ("Cân đối, hai bên như nhau", "Bạn thấy bố cục khá cân: hai nhóm người hai bên, nữ thần đứng ở giữa.", None),
   ("Có một hướng từ trái sang phải", "Bạn nhìn ra một hướng đi: gió thổi từ trái sang, và mọi thứ như trôi dần về phía bên phải.", None),
   ("Nữ thần hơi lệch khỏi chính giữa", "Bạn để ý nàng không đứng thật đúng chính giữa, mà hơi lệch, như vừa được gió đẩy đi một chút.", None),
   ("Rộng và thoáng", "Bạn thấy những khoảng trời và biển trống làm bức tranh rất thoáng, có chỗ cho mắt nghỉ.", None),
 ], fb="Cách sắp xếp khung tranh ảnh hưởng tới cảm giác trước khi mình kịp nhận ra.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào chiếm nhiều nhất?", [
   ("Xanh nhạt của biển và trời", "Bạn thấy xanh nhạt của biển và trời trải rộng, làm nền cho mọi thứ khác nổi lên.", None),
   ("Hồng và trắng ngà", "Bạn để ý nhóm màu ấm nhẹ: màu da, áo choàng hồng, váy trắng ngà gần nhau thành một dải.", None),
   ("Xanh lục sẫm của cây cối", "Bạn thấy mảng xanh sẫm của hàng cây bên phải cân lại với khoảng trời sáng bên trái.", None),
   ("Vàng của tóc và vỏ sò", "Bạn để ý những mảng vàng ấm nối mái tóc nữ thần với vỏ sò ngay dưới chân.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hai bên tranh, chỉ để lại dải giữa có nữ thần và vỏ sò trên màn hình. Khi không còn gió và người đón, bức tranh còn cảm giác chuyển động không?", [
   ("Vẫn còn, nhờ mái tóc bay", "Bạn thấy mái tóc vẫn mang gió vào dải giữa: dù không thấy người thổi, tóc vẫn bay sang một bên.", None),
   ("Yên hơn hẳn", "Bạn nhận ra phần lớn chuyển động đến từ hai bên: thiếu chúng, nàng đứng lặng như một bức tượng.", None),
   ("Nàng trông cô đơn hơn", "Bạn để ý không còn ai hướng về nàng, chỉ còn một người đứng giữa biển trống.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mái tóc rồi nhìn mép vỏ sò, xem chỗ nào trong dải giữa còn đang chuyển động nhé.", None),
 ], fb="Che bớt một phần là cách để biết mỗi phần của bức tranh đang góp điều gì.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Cơ thể nữ thần", "Bạn thấy làn da nữ thần là mảng sáng nhất giữa tranh, nơi mắt dừng lại trước tiên.", q("Q2E.3_A")),
   ("Bầu trời phía sau", "Bạn để ý khoảng trời nhạt phía sau làm nền sáng cho cả nhóm nhân vật đứng trước.", q("Q2E.3_B")),
   ("Mái tóc lấp lánh", "Bạn thấy những nét sáng trên tóc như bắt ánh nắng, lấp lánh giữa màu đồng.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn lại, xem mảng nào còn sáng nhất nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Làn da nữ thần sáng gần như phát quang, rất ít bóng đổ. Điều đó làm nàng trông như thế nào?", [
   ("Như một bức tượng cẩm thạch", "Bạn thấy làn da trắng mịn, ít bóng khiến nàng giống một bức tượng đá được tạc từ ánh sáng.", None),
   ("Như không thuộc về thế giới này", "Bạn cảm thấy ánh sáng như phát ra từ chính nàng, khiến nàng không thuộc về thế giới này.", None),
   ("Phẳng, giống tranh trang trí", "Bạn để ý ít bóng đổ làm cơ thể trông phẳng hơn, gần với những đường nét vẽ hơn là khối tròn.", None),
 ], fb="Cách xử lý ánh sáng trên cơ thể nói nhiều về tính cách nhân vật.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Bầu trời rất nhạt, gần như không có mây, không có mặt trời. Bạn nghĩ đây là lúc nào trong ngày?", [
   ("Sáng sớm", "Bạn thấy ánh sáng dịu và trong rất hợp với buổi sáng sớm, lúc một điều mới bắt đầu.", None),
   ("Giữa trưa", "Bạn đọc ánh sáng đều khắp như giữa ngày, khi mặt trời ở cao và bóng đổ rất ngắn.", None),
   ("Không phải lúc nào cả", "Bạn cảm thấy thời gian đứng yên, như trong một thế giới không có sáng hay chiều.", None),
 ], fb="Ánh sáng của bầu trời tạo nên không khí của cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nhìn gần, có những nét sáng như ánh kim trên tóc, trên cánh, trên vỏ sò. Bạn có thấy chúng không?", [
   ("Có, rất lấp lánh", "Bạn thấy những nét ánh kim làm bức tranh như được thắp sáng từ bên trong.", None),
   ("Có, nhưng rất mờ", "Bạn thấy những nét sáng đã mờ, nhưng vẫn còn đủ để bắt ánh sáng khi nhìn gần.", None),
   ("Mình chưa thấy", "Không sao, bạn thử phóng to mái tóc của nữ thần, sẽ thấy những sợi sáng chạy dọc theo lọn tóc.", None),
 ], fb="Những nét sáng nhỏ là một bí mật kỹ thuật của bức tranh.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu vàng, ánh kim", "C6")),
 "Q2E.4": Q("Ánh sáng đều khắp, gần như không có bóng tối ở đâu cả. Không có bóng tối khiến bức tranh tạo cảm giác gì?", [
   ("Trong trẻo, nhẹ nhõm", "Bạn cảm thấy sự trong trẻo, nhẹ nhõm: không có góc tối nào để mắt phải dè chừng.", None),
   ("Không thật, như giấc mơ", "Bạn thấy thiếu bóng đổ, thế giới trong tranh trông không giống đời thường, như một giấc mơ.", None),
   ("Phẳng, như hoa văn", "Bạn để ý ít bóng làm mọi thứ dàn ra phẳng như một tấm thảm trang trí.", None),
   ("Không cảm thấy gì đặc biệt", "Bạn thấy ánh sáng chỉ đơn giản là sáng, để mắt mình dành cho các nhân vật và câu chuyện.", None),
 ], fb="Bóng tối, hay sự vắng mặt của nó, là một lựa chọn của họa sĩ.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bạn đã nhìn cả nữ thần lẫn những làn gió bên trái. Bạn nghĩ gió đang đẩy nàng đi hay đang đưa nàng tới?",
   "Nếu gió thổi mạnh hơn nhiều, bạn nghĩ gương mặt bình thản của nữ thần có còn hợp nữa không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Bạn đã nhìn nữ thần và thiếu nữ đưa áo choàng. Hai người phụ nữ ấy giống và khác nhau ở điểm nào?",
   "Nếu nữ thần quay sang nhìn thiếu nữ trên bờ, bạn nghĩ bức tranh sẽ ấm áp hơn hay mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Bên trái là gió và biển, bên phải là đất liền và cây cối. Bạn thấy hai bên đối lập hay bổ sung cho nhau?",
   "Nếu hai nhóm bên trái và bên phải đổi chỗ cho nhau, câu chuyện có còn hợp lý không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Bạn đã nhìn nữ thần và vỏ sò dưới chân nàng. Vỏ sò làm nàng trông nhẹ hơn hay vững chãi hơn?",
   "Nếu nữ thần đứng thẳng trên bãi cát thay vì trên vỏ sò, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Sóng được vẽ như hoa văn và ánh sáng gần như không có bóng. Hai điều ấy cùng tạo nên không khí gì?",
   "Nếu biển có bóng tối và sóng thật, bạn nghĩ bầu trời nhạt phía trên có còn hợp không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Nữ thần là chỗ sáng nhất tranh. Ánh sáng ấy có làm thay đổi cảm xúc bạn đọc được trên gương mặt nàng không?",
   "Nếu nữ thần đứng trong bóng râm của hàng cây, bạn nghĩ nàng sẽ trông thế nào?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại với nhau nhé. Dựa trên đó, bạn nghĩ nữ thần đang cảm thấy gì trong khoảnh khắc này?", [
   ("Bỡ ngỡ", "Bạn đọc ra sự bỡ ngỡ, và đôi tay khép lại cùng ánh mắt chưa biết dừng ở đâu là chỗ dựa cho cảm nhận ấy.", q("Q3A.2_A")),
   ("Bình thản", "Bạn thấy sự bình thản: không một nét căng trên gương mặt, giữa bao nhiêu gió và chuyển động quanh nàng.", q("Q3A.2_B")),
   ("Hơi buồn", "Bạn cảm được một nỗi buồn nhẹ, từ gương mặt không cười và ánh mắt xa xăm không nhìn ai.", q("Q3A.2_C")),
   ("E thẹn", "Bạn đọc ra sự e thẹn trong đôi tay che chở và dáng đầu hơi nghiêng của nàng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc, và gương mặt này quả thật không dễ gói vào một chữ.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những gương mặt cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Mình cùng nghĩ về sự bỡ ngỡ một chút nhé. Theo bạn, điều gì khiến nàng bỡ ngỡ nhất?", [
   ("Vùng đất mới", "Bạn nghĩ tới vùng đất mới: bước lên một bờ biển lạ là điều ai cũng thấy bỡ ngỡ.", None),
   ("Có người đang nhìn mình", "Bạn để ý những ánh nhìn quanh nàng, gió bên trái, người đón bên phải, ai cũng hướng về nàng.", None),
   ("Mọi thứ đến quá nhanh", "Bạn thấy mọi thứ đến quá nhanh: vừa xuất hiện đã cập bờ, một khởi đầu quá đột ngột.", None),
   ("Mình không chắc", "Không chắc cũng không sao, sự bỡ ngỡ thường không cần một lý do rõ ràng.", None),
 ], fb="Đặt tên cho nguyên nhân của cảm xúc giúp mình hiểu nhân vật hơn.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Bạn thử nhìn lại bức tranh với cảm giác bỡ ngỡ ấy trong đầu. Chi tiết nào làm nó rõ hơn?", [
   ("Đôi tay khép lại", "Bạn chọn đôi tay khép lại, dấu hiệu rõ nhất của một người còn đang lúng túng trước điều mới.", None),
   ("Ánh mắt không nhìn ai", "Bạn chọn ánh mắt không nhìn ai, như nàng chưa biết nên nhìn vào đâu ở nơi xa lạ này.", None),
   ("Tấm áo đang chờ", "Bạn chọn tấm áo đang chờ: người khác đã chuẩn bị đón nàng, còn nàng thì có vẻ chưa sẵn sàng.", None),
 ], fb="Tìm lại chi tiết trên tranh giúp cảm nhận của bạn có chỗ dựa.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bình thản giữa một khoảnh khắc lớn là điều đáng để ý. Bạn nghĩ sự bình thản ấy đến từ đâu?", [
   ("Vì nàng là nữ thần", "Bạn nghĩ sự bình thản đến từ chỗ nàng là một vị thần, không cần lo lắng như con người.", None),
   ("Vì họa sĩ muốn vẻ đẹp lý tưởng", "Bạn thấy họa sĩ có thể muốn một vẻ đẹp lý tưởng, thứ thường được vẽ thật yên lặng.", None),
   ("Vì nàng tin mọi thứ sẽ ổn", "Bạn thấy gió đã đưa đi, có người đã đón: có lẽ nàng tin mọi thứ sẽ ổn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, sự bình thản đôi khi không cần lý do.", None),
 ], fb="Sự bình thản là một cảm xúc khó vẽ, vì nó gần như không có dấu hiệu nào.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Theo bạn, sự bình thản và sự lạnh lùng có dễ bị nhầm với nhau không?", [
   ("Có, rất dễ", "Bạn thấy một gương mặt không biểu lộ có thể được đọc theo cả hai cách, ấm hay lạnh tùy người nhìn.", None),
   ("Không, chúng khác hẳn", "Bạn phân biệt rõ: bình thản có hơi ấm, còn lạnh lùng thì đẩy người ta ra xa.", None),
   ("Tùy người nhìn", "Bạn để ý cảm xúc mình đọc được trên tranh luôn có một phần là của chính mình.", None),
 ], fb="Phân biệt các cảm xúc gần nhau là cách nhìn gương mặt tinh hơn.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Có những nỗi buồn rất nhẹ, không thành nước mắt. Bạn nghĩ điều gì có thể khiến một nữ thần vừa ra đời lại buồn?", [
   ("Rời xa biển, nơi mình sinh ra", "Bạn thấy mỗi lần bắt đầu cũng là một lần rời xa: nàng sắp rời biển, nơi mình đến.", None),
   ("Biết rằng mình sẽ bị ngắm nhìn", "Bạn nghĩ tới gánh nặng của việc là vẻ đẹp mà ai cũng nhìn, không có chỗ nào để tránh ánh mắt.", None),
   ("Cô đơn giữa mọi người", "Bạn thấy nàng cô đơn giữa mọi người, đứng một mình ở giữa, tách khỏi cả hai nhóm.", None),
   ("Mình không đoán được", "Một nỗi buồn không rõ lý do cũng là một nỗi buồn thật, và gương mặt này có thể đang giữ nó.", None),
 ], fb="Đoán nguồn gốc một nỗi buồn là cách mình đồng cảm với nhân vật.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Khóe miệng không cười", "Bạn chọn khóe miệng không cười, chỗ nỗi buồn hiện rõ nhất trên gương mặt yên lặng.", q("Q3A.4")),
   ("Đầu hơi nghiêng", "Bạn chọn dáng đầu hơi nghiêng, như nàng đang chìm vào suy nghĩ của riêng mình.", q("Q3A.4")),
   ("Khoảng biển trống phía sau", "Bạn chọn khoảng biển trống phía sau, thứ khiến nàng thêm lẻ loi; mình cùng nghĩ thêm về nó nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("E thẹn là cảm xúc của một người ý thức được mình đang bị nhìn. Theo bạn, ai đang nhìn nàng?", [
   ("Những nhân vật trong tranh", "Bạn thấy những người trong tranh đều hướng về nàng: hai làn gió bên trái, thiếu nữ bên phải.", None),
   ("Chính người xem là mình", "Bạn nhận ra chính người xem cũng đang nhìn: nàng đứng hướng ra phía ta, như biết có người đang ngắm.", None),
   ("Không ai cả, nàng tự e thẹn", "Bạn thấy e thẹn đôi khi chỉ là cách một người ở cùng chính mình, không cần ai nhìn.", None),
 ], fb="Câu hỏi 'ai đang nhìn' mở ra một lớp nghĩa mới của bức tranh.", d=b("BRANCH_3B")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc, như những lớp màu chồng lên nhau. Bạn nghĩ đó là những cảm xúc nào?", [
   ("Bình thản và buồn", "Bạn thấy bình thản và buồn cùng nằm trên một gương mặt lặng im, như hai lớp màu chồng nhau.", None),
   ("Ngây thơ và kiêu sa", "Bạn đọc ra sự pha trộn giữa ngây thơ và kiêu sa: vừa trong trẻo, vừa xa cách.", None),
   ("E thẹn và tự tin", "Bạn thấy e thẹn và tự tin cùng có mặt: đôi tay khép lại mà dáng đứng vẫn thẳng.", None),
   ("Mình chưa gọi tên được", "Chưa gọi tên được cũng là thấy gương mặt này có nhiều lớp, mình không cần vội.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại nữ thần thêm lần nữa", "Bạn muốn nhìn lại nữ thần, mình cùng quay lại gương mặt và dáng đứng của nàng nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu một gương mặt khó đoán như vậy.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Vẻ đẹp và cách mình nhìn", "Mình cùng nghĩ về vẻ đẹp và ánh nhìn nhé.", b("BRANCH_3B")),
   ("Khoảnh khắc giữa biển và đất liền", "Mình cùng nghĩ về khoảnh khắc chuyển giao nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một câu chuyện. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một khoảnh khắc chào đời", "Bạn thấy bức tranh giữ lại một khoảnh khắc chào đời, khi một điều mới vừa xuất hiện trên thế gian.", None),
   ("Một khoảnh khắc trước khi mọi thứ thay đổi", "Bạn để ý tấm áo chưa kịp khoác lên: bức tranh giữ lại lúc ngay trước khi mọi thứ thay đổi.", None),
   ("Một vẻ đẹp lý tưởng", "Bạn thấy điều được giữ lại là chính vẻ đẹp ấy, không gắn với một thời khắc nào.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn nữ thần này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì có những cảm xúc trên gương mặt này khá rõ.", None),
   ("Có lẽ khác", "Bạn nghĩ một gương mặt khó đoán như vậy sẽ được mỗi người đọc theo một kiểu.", None),
   ("Mỗi người sẽ thấy một kiểu", "Bạn thấy mỗi người sẽ thấy một kiểu, và đó là điều khiến xem tranh cùng người khác thú vị.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Mình thử nghĩ về chính bạn, người đang đứng trước bức tranh nhé. Khi nhìn nữ thần, bạn thấy mình đang ở vị trí nào?", [
   ("Một người ngắm một vẻ đẹp", "Bạn đứng như một người ngắm một vẻ đẹp, điều mà rất nhiều người làm khi đứng trước bức tranh này.", q("Q3B.2_A")),
   ("Một người chứng kiến một sự kiện", "Bạn thấy mình như người chứng kiến, có mặt đúng lúc nữ thần sắp cập bờ.", q("Q3B.2_B")),
   ("Một người hơi ngại ngùng", "Bạn để ý đôi tay che chở của nàng khiến người xem cũng thấy ngại, như mình vừa nhìn vào điều riêng tư.", q("Q3B.2_C")),
   ("Không cảm thấy mối quan hệ cụ thể", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể ngắm nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Theo bạn, vẻ đẹp trong bức tranh này là vẻ đẹp của một người thật hay một vẻ đẹp lý tưởng?", [
   ("Một vẻ đẹp lý tưởng", "Bạn thấy đây là vẻ đẹp được sáng tạo ra: cổ dài, dáng đứng không thể có ngoài đời.", None),
   ("Một người thật được tô đẹp", "Bạn nghĩ có một người thật phía sau gương mặt ấy, rồi được tô cho đẹp hơn.", None),
   ("Cả hai", "Bạn thấy cả hai: có lẽ người vẽ bắt đầu từ một người thật rồi làm cho hoàn hảo hơn.", None),
 ], fb="Câu hỏi về vẻ đẹp lý tưởng là câu hỏi lớn của nghệ thuật Phục Hưng.", d=q("Q3B.3_A"),
    **trig("Người dùng hỏi ai là người mẫu", "C10")),
 "Q3B.3_A": Q("Mình hỏi một câu rộng hơn nhé: theo bạn, vẻ đẹp lý tưởng trong tranh có giống tiêu chuẩn đẹp của ngày nay không?", [
   ("Giống ở một vài điểm", "Bạn thấy vài điểm vẫn giống: mái tóc dài, làn da sáng vẫn được nhiều người ngày nay thấy đẹp.", None),
   ("Khác khá nhiều", "Bạn thấy khác khá nhiều, vì mỗi thời có một hình mẫu đẹp riêng.", None),
   ("Vẻ đẹp không có tiêu chuẩn", "Bạn tin vẻ đẹp nằm ở cách mỗi người nhìn, không có một khuôn chung cho mọi thời.", None),
 ], fb="Nhìn tranh xưa đôi khi giúp mình thấy những chuẩn mực của chính thời mình.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Như thể bạn đang đứng trên bờ, chứng kiến nữ thần cập bờ. Bạn sẽ làm gì nếu có mặt ở đó?", [
   ("Đứng nhìn từ xa", "Bạn chọn đứng từ xa, để khoảnh khắc nàng cập bờ được trọn vẹn và yên lặng.", None),
   ("Chạy tới giúp thiếu nữ đưa áo", "Bạn muốn chạy tới giúp thiếu nữ đưa áo, trở thành một phần của cảnh chào đón.", None),
   ("Quay đi để nàng đỡ ngại", "Bạn chọn quay đi để nàng đỡ ngại, một cử chỉ rất tế nhị và tôn trọng.", None),
   ("Mình không biết", "Đứng trước một điều phi thường, không biết làm gì cũng là bình thường.", None),
 ], fb="Tưởng tượng mình trong tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cảm giác ngại ngùng của người xem đáng để ý. Bạn nghĩ cảm giác ấy đến từ đâu?", [
   ("Từ việc nàng đang được nhìn", "Bạn thấy cảm giác ngại đến từ chỗ mình đang nhìn một người không được che chắn.", None),
   ("Từ cử chỉ che chở của nàng", "Bạn để ý đôi tay khép lại như nhắc người xem nên giữ một khoảng cách.", None),
   ("Từ cách mình quen nhìn tranh", "Bạn nhận ra mỗi người mang theo cách nhìn riêng khi đứng trước tranh, và cảm giác ấy là của chính mình.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng nữ thần có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Mình vừa mới đến", "Bạn nghe nàng nói “mình vừa mới đến”, một câu hợp với khoảnh khắc vỏ sò sắp cập bờ.", None),
   ("Đừng nhìn mình như vậy", "Bạn nghe nàng nói “đừng nhìn mình như vậy”, một câu hợp với đôi tay che chở.", None),
   ("Mọi thứ mới bắt đầu", "Bạn nghe nàng nói “mọi thứ mới bắt đầu”, một câu hợp với ánh sáng buổi sớm của bức tranh.", None),
   ("Mình không đoán được", "Một gương mặt bình thản như vậy quả thật khó đoán lời, và có lẽ nàng để điều ấy cho người xem tự nghĩ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng nữ thần nhìn thẳng vào bạn và mỉm cười. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Gần gũi hơn", "Bạn thấy một nụ cười nhìn thẳng sẽ kéo người xem lại gần, như được chào hỏi.", None),
   ("Mất đi vẻ bí ẩn", "Bạn thấy sự xa xăm hiện tại có thể chính là điều khiến bức tranh giữ chân người xem lâu như vậy.", None),
   ("Giống người thường hơn", "Bạn nghĩ một nụ cười sẽ làm nàng giống người thường hơn, bớt đi vẻ không thuộc về thế giới này.", None),
   ("Không thay đổi nhiều", "Bạn thấy vẻ đẹp của bức tranh không nằm ở nét mặt, mà ở dáng đứng, gió và ánh sáng quanh nàng.", None),
 ], fb="Tưởng tượng một nét mặt khác giúp thấy nét mặt hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nữ thần đứng giữa biển và đất liền, giữa gió và tấm áo choàng. Bạn nghĩ khoảnh khắc này là gì?", [
   ("Một sự chuyển giao", "Bạn đọc ra một sự chuyển giao: từ biển sang đất liền, từ một thế giới sang một thế giới khác.", q("Q3C.2_A")),
   ("Một lời chào đón", "Bạn thấy một lời chào đón: hai bên đều hướng về nàng, như đón một vị khách quý.", q("Q3C.2_B")),
   ("Một sự ra đời", "Bạn đọc ra một sự ra đời, khi một điều mới vừa xuất hiện trên đời.", q("Q3C.2_C")),
 ], fb="Không gian quanh nhân vật thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Nghĩ về một lần bạn rời nơi quen thuộc để đến một nơi mới, cảm giác lúc ấy có giống khoảnh khắc trong tranh không?", [
   ("Có, cũng vừa háo hức vừa lo", "Bạn nhận ra cảm giác vừa háo hức vừa lo, thứ thường có mặt trong mọi khoảnh khắc chuyển giao.", None),
   ("Có, nhưng không yên bình như vậy", "Bạn thấy ngoài đời chuyển giao thường xáo trộn hơn, không êm ả như cảnh trong tranh.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm bức tranh xưa trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bên trái là gió đưa tới, bên phải là người đón. Bạn thấy mình gần với bên nào hơn?", [
   ("Bên đưa tới", "Bạn thấy mình gần với bên đưa tới, như người tiễn một điều quý đi xa.", None),
   ("Bên đón nhận", "Bạn thấy mình gần với bên đón nhận, như người chờ đợi, sẵn sàng đón một điều mới.", None),
   ("Không bên nào", "Bạn chọn đứng ngoài, như người chứng kiến cả hai phía.", None),
 ], fb="Mỗi bên của bức tranh có một vai trò riêng trong nghi lễ chào đón.", d=q("Q3C.6")),
 "Q3C.2_C": Q("Nếu bức tranh nói về một sự ra đời, bạn nghĩ đó chỉ là sự ra đời của một nữ thần hay còn có thể là gì khác?", [
   ("Sự ra đời của cái đẹp", "Bạn đọc ra sự ra đời của cái đẹp, và nữ thần trong tranh vốn là nữ thần của tình yêu và cái đẹp.", None),
   ("Sự ra đời của một thời đại mới", "Bạn mở rộng câu chuyện thành sự khởi đầu của một thời mới, một cách hiểu rất rộng.", None),
   ("Chỉ là một câu chuyện thần thoại", "Bạn thấy câu chuyện thần thoại tự nó đã đủ đẹp, không cần thêm lớp nghĩa nào.", None),
 ], fb="Một câu chuyện thần thoại có thể được đọc ở nhiều tầng nghĩa.", d=q("Q3C.3"),
    **trig("Người dùng hỏi ý nghĩa sâu xa, triết học", "C9")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn liên tưởng tới điều đó?",
   fb="Mình ghi lại liên tưởng của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nhìn nữ thần cùng với biển, gió và đất liền quanh nàng. Khi nghĩ về mối liên hệ ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Bạn thấy khi biển, gió và đất liền nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Bức tranh vẫn chủ yếu là cái đẹp", "Bạn thấy vẻ đẹp đã đủ là ý nghĩa, và mọi thứ quanh nàng chỉ làm vẻ đẹp ấy rõ hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại phần biển", "Bạn muốn quay lại phần biển, mình cùng nhìn lại vỏ sò và những con sóng nhé.", b("BRANCH_2D")),
 ], fb="Nhìn nhân vật cùng không gian quanh họ thường làm bức tranh trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Các nhân vật trong tranh là ai?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Bức tranh kể câu chuyện thần thoại nào?", "", q("Q3D.2_B"), {"context": ["C7", "C8"]}),
   ("Bức tranh được vẽ khi nào, cho ai?", "", q("Q3D.2_C"), {"context": ["C2", "C3"]}),
   ("Vì sao dáng đứng của nữ thần lạ vậy?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Botticelli đã dùng chất liệu gì?", "", q("Q3D.2_E"), {"context": ["C4", "C6"]}),
   ("Bức tranh có ý nghĩa gì sâu xa?", "", q("Q3D.2_F"), {"context": ["C9", "C10"]}),
   ("Bức tranh hiện ở đâu?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết tên các nhân vật rồi, bạn nhìn lại bức tranh có thấy khác đi không?", [
   ("Có, câu chuyện rõ ràng hơn", "Bạn thấy biết ai là ai giúp mình đọc được mối quan hệ giữa các nhân vật rõ hơn.", S4),
   ("Có, mình tò mò về thần thoại", "Bạn tò mò về thần thoại, mình cùng xem câu chuyện phía sau các nhân vật nhé.", q("Q3D.1")),
   ("Không, cảm nhận vẫn như trước", "Bạn thấy những gì mình thấy bằng mắt đã đủ để cảm nhận bức tranh, tên gọi chỉ là thêm vào.", S4),
 ], fb="Tên gọi đôi khi mở ra cả một câu chuyện."),
 "Q3D.2_B": Q("Biết câu chuyện gió đưa nữ thần qua sóng biển và các nữ thần mùa đón nàng, bạn thấy bức tranh có kể đúng câu chuyện ấy không?", [
   ("Có, rất sát", "Bạn thấy bức tranh kể rất sát: gió, sóng, người đón và tấm áo, mọi phần đều có mặt.", S4),
   ("Có, nhưng tranh còn kể thêm điều khác", "Bạn thấy tranh còn kể thêm điều khác, những cảm xúc mà câu chuyện không nói tới.", S4),
   ("Mình muốn nhìn lại những làn gió", "Bạn muốn nhìn lại những làn gió, mình cùng quay lại góc trái nhé.", b("BRANCH_2B")),
 ], fb="So tranh với câu chuyện gốc giúp thấy họa sĩ đã chọn giữ lại điều gì."),
 "Q3D.2_C": Q("Một bức tranh lớn như vậy, vẽ cho một gia đình quyền lực. Điều đó khiến bạn nghĩ gì về vị trí của bức tranh thời ấy?", [
   ("Nó hẳn rất quý", "Bạn nghĩ bức tranh hẳn rất quý, niềm tự hào của gia đình sở hữu nó.", S4),
   ("Nó để trang trí một nơi sang trọng", "Bạn hình dung bức tranh treo ở một nơi sang trọng, để chủ nhân và khách ngắm nhìn.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết bức tranh được vẽ cho ai giúp mình hình dung nó từng sống ở đâu."),
 "Q3D.2_D": Q("Đọc về dáng đứng xong, bạn có muốn nhìn lại nữ thần để tự mình kiểm tra không?", [
   ("Có", "Mình cùng quay lại nữ thần nhé.", b("BRANCH_2A")),
   ("Không, mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một điều vừa đọc làm mình nhớ nó lâu hơn."),
 "Q3D.2_E": Q("Một bức tranh lớn vẽ trên vải rẻ hơn gỗ, lại điểm vàng thật. Bạn thấy hai lựa chọn ấy có mâu thuẫn không?", [
   ("Có, vừa tiết kiệm vừa xa xỉ", "Bạn thấy sự pha trộn thú vị: nền vải tiện dụng, còn những nét vàng thật lại rất xa xỉ.", S4),
   ("Không, mỗi thứ có lý do riêng", "Bạn thấy mỗi lựa chọn có lý do riêng: chất liệu nền và màu vẽ phục vụ những mục đích khác nhau.", S4),
   ("Mình muốn nhìn lại những nét vàng", "Bạn muốn tìm lại những nét vàng, mình cùng nhìn lại ánh sáng trong tranh nhé.", b("BRANCH_2E")),
 ], fb="Chất liệu của bức tranh cũng kể về cách nó được làm ra."),
 "Q3D.2_F": Q("Mình muốn nghe suy nghĩ của riêng bạn. Theo bạn, một bức tranh cần có 'ý nghĩa sâu xa' thì mới hay không?", [
   ("Có, ý nghĩa làm tranh sâu hơn", "Bạn thấy những lớp nghĩa làm bức tranh đáng nhìn lâu hơn.", None),
   ("Không, cái đẹp đã đủ", "Bạn thấy một bức tranh đẹp tự nó đã có giá trị, không cần được giải mã.", None),
   ("Tùy từng bức tranh", "Bạn thấy tùy bức: có bức cần được giải mã, có bức chỉ cần được ngắm.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Bức tranh ở Florence, gần bức Primavera của cùng họa sĩ. Bạn có muốn được đứng trước bức tranh thật không?", [
   ("Có, rất muốn", "Bạn muốn đứng trước bản gốc khổ lớn, nơi kích thước và ánh sáng sẽ khác hẳn màn hình.", S4),
   ("Xem qua màn hình là đủ", "Bạn thấy nhìn chậm trên màn hình cũng đã giúp mình thấy rất nhiều điều.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Mỗi cách xem tranh đều có điều thú vị riêng."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ chi tiết nào?", [
   ("Từ những làn gió thay vì nữ thần", "Bạn bắt đầu từ gió, và bức tranh thành câu chuyện của một chuyến đi từ biển khơi.", None),
   ("Từ thiếu nữ trên bờ", "Bạn bắt đầu từ người đón, và bức tranh thành câu chuyện của sự chờ đợi trên bờ.", None),
   ("Từ những con sóng", "Bạn bắt đầu từ những con sóng, và bức tranh thành câu chuyện của nơi nàng rời đi.", None),
   ("Từ những bông hoa hồng", "Bạn bắt đầu từ những bông hoa, và bức tranh có thể trở thành một ngày hội.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn về nữ thần có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một điểm bắt đầu khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc của mình, một nguồn hiểu tranh rất thật trước một gương mặt khó đoán như vậy.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã dừng lâu ở nữ thần: gương mặt, mái tóc và dáng đứng nhẹ như không có trọng lượng.",
  "Bạn đã nhớ những làn gió, những nhân vật vô hình được vẽ thành người ở góc trái.",
  "Bạn đã để ý thiếu nữ trên bờ, người đầu tiên đưa áo ra đón nàng.",
  "Bạn đã nhìn vỏ sò và những con sóng như hoa văn, những chi tiết nhiều người lướt qua.",
  "Bạn nhớ cách bức tranh được sắp xếp và chiếu sáng, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
