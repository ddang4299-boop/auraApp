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
   ("Nhẹ nhàng, thanh thoát", "Cảm giác nhẹ nhàng ấy có cơ sở: nữ thần như không có trọng lượng, chỉ khẽ chạm vào mép vỏ sò.", q("Q1.1_A")),
   ("Đẹp và trong trẻo", "Bảng màu nhạt, xanh và hồng, khiến cả bức tranh như được rửa bằng ánh sáng buổi sớm.", q("Q1.1_B")),
   ("Chuyển động, như có gió", "Bạn bắt đúng nhịp của bức tranh: tóc, vải, hoa và sóng đều đang bị gió cuốn.", q("Q1.1_C")),
   ("Mơ màng, hơi buồn", "Nhiều người cũng thấy vậy: gương mặt nữ thần không cười, ánh mắt như đang nhìn vào một nơi rất xa.", q("Q1.1_D")),
   ("Như một giấc mơ, không thật", "Cảm giác ấy có lý do: biển, sóng, cây cối đều được vẽ cách điệu như hoa văn hơn là như ảnh chụp.", q("Q1.1_E")),
   ("Trang trọng, như một nghi lễ", "Hai bên đều có người hướng về nữ thần ở giữa, như đang chào đón một vị khách quý.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác nhẹ nhàng thường đến từ những chi tiết rất nhỏ. Bạn thử nhìn lại một lượt nhé: điều gì khiến bạn thấy bức tranh nhẹ nhàng?", [
   ("Dáng đứng của nữ thần", "Nàng đứng hơi nghiêng, như vừa chạm vào vỏ sò, chưa dồn hết sức nặng xuống.", b("BRANCH_2A")),
   ("Những làn gió đang bay", "Hai nhân vật có cánh như trôi trên không, áo bay về phía sau.", b("BRANCH_2B")),
   ("Vỏ sò nổi trên mặt nước", "Vỏ sò lướt trên những con sóng nhỏ, như một chiếc thuyền không có người chèo.", b("BRANCH_2D")),
   ("Màu sắc nhạt và sáng", "Những mảng xanh, hồng, vàng nhạt làm cả bức tranh như mỏng và trong.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem cảm giác nhẹ nhàng ấy nằm ở đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ đẹp trong trẻo ấy rất đáng để mình nhìn kỹ hơn. Theo bạn, điều gì tạo nên nó rõ nhất?", [
   ("Gương mặt và mái tóc của nữ thần", "Gương mặt trái xoan và mái tóc dài màu đồng là chỗ mắt người xem dừng lâu nhất.", b("BRANCH_2A")),
   ("Chiếc váy hoa của thiếu nữ bên phải", "Chiếc váy trắng điểm hoa nhỏ là một trong những chỗ được vẽ tỉ mỉ nhất tranh.", b("BRANCH_2C")),
   ("Những bông hoa hồng bay", "Hoa hồng rơi quanh hai làn gió như những đốm sáng nhỏ trên nền trời.", b("BRANCH_2B")),
   ("Màu sắc và ánh sáng", "Ánh sáng đều, không có bóng tối gắt, nên mọi thứ trông sạch và sáng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi vẻ đẹp ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Chuyển động là thứ rất khó vẽ trên một mặt phẳng đứng yên. Bạn thấy chuyển động rõ nhất ở chỗ nào?", [
   ("Hai nhân vật đang thổi gió", "Má phồng lên, đôi cánh dang rộng: gió được vẽ thành người thật.", b("BRANCH_2B")),
   ("Mái tóc của nữ thần", "Mái tóc dài tung bay sang một bên, theo đúng hướng gió từ bên trái.", b("BRANCH_2A")),
   ("Tấm áo choàng đang mở ra", "Tấm áo hồng phồng lên như cánh buồm trong tay thiếu nữ trên bờ.", b("BRANCH_2C")),
   ("Những con sóng nhỏ", "Những con sóng hình chữ V lặp đi lặp lại như đang trôi về phía bờ.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo đường đi của gió trên tranh nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Đôi khi một bức tranh rất đẹp vẫn khiến mình chùng lòng mà chưa rõ vì sao. Bạn thử lần theo cảm giác ấy nhé: nó đến từ đâu?", [
   ("Gương mặt và ánh mắt xa xăm", "Đôi mắt nàng hơi xa xăm, không nhìn vào ai trong tranh cả.", b("BRANCH_2A")),
   ("Nàng đứng một mình ở giữa", "Hai bên đều có người, nhưng nữ thần đứng tách riêng trên vỏ sò.", b("BRANCH_2A")),
   ("Biển rộng và trời nhạt", "Khoảng biển và trời phía sau trống trải, gần như không có gì.", b("BRANCH_2D")),
   ("Tổng thể bức tranh", "Có khi nỗi buồn nằm ở cách mọi thứ được sắp xếp, mình cùng lùi lại nhìn nhé.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác không thật thường xuất hiện khi mắt mình nhận ra điều gì đó khác với đời thường. Với bạn, điều ấy nằm ở đâu?", [
   ("Những con sóng như hoa văn", "Sóng biển được vẽ thành những nét chữ V đều nhau, giống họa tiết trang trí.", b("BRANCH_2D")),
   ("Dáng người kéo dài của nữ thần", "Cổ và thân nàng dài hơn người thật, nhưng mắt mình lại thấy rất tự nhiên.", b("BRANCH_2A")),
   ("Những nhân vật đang bay", "Hai người có cánh lơ lửng giữa trời, ôm chặt lấy nhau.", b("BRANCH_2B")),
   ("Ánh sáng không có bóng", "Mọi thứ đều sáng đều, gần như không thấy bóng đổ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn kỹ những chỗ 'không giống đời thường' ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác trang trọng có thể đến từ cách các nhân vật hướng về nhau. Với bạn, điều gì tạo ra cảm giác ấy?", [
   ("Nữ thần đứng chính giữa", "Đứng ở trung tâm, cao hơn mặt biển, nàng như nhân vật chính của một nghi lễ.", b("BRANCH_2A")),
   ("Tấm áo choàng đang chờ khoác", "Tấm áo choàng đưa ra như một nghi thức đón tiếp.", b("BRANCH_2C")),
   ("Hai làn gió đưa nàng vào bờ", "Gió như những người hộ tống, đưa nàng từ biển vào.", b("BRANCH_2B")),
   ("Cách sắp xếp cân đối", "Hai nhóm hai bên, một người ở giữa: bố cục giống một bức tranh thờ.", b("BRANCH_2E")),
 ], fb="Mình cùng xem nghi lễ ấy được dựng lên thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người đứng giữa", "Mình cùng nhìn gần vào nữ thần nhé.", b("BRANCH_2A")),
   ("Hai người có cánh", "Mình cùng nhìn những làn gió bên trái nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Mình cùng nhìn thiếu nữ trên bờ nhé.", b("BRANCH_2C")),
   ("Biển và vỏ sò", "Mình cùng nhìn vỏ sò và những con sóng nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần vào nữ thần đứng trên vỏ sò nhé. Ở nàng, điều gì giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt và ánh mắt", "Gương mặt là nơi người xem thường dừng lại lâu nhất ở bức tranh này.", q("Q2A.2_A")),
   ("Mái tóc dài", "Mái tóc màu đồng dài gần chạm gối là một trong những chi tiết đẹp nhất tranh.", q("Q2A.2_B")),
   ("Dáng đứng nghiêng", "Dáng đứng của nàng có một điều rất lạ mà mình sẽ cùng phát hiện.", q("Q2A.2_C")),
   ("Đôi bàn tay", "Hai bàn tay đặt rất có chủ ý, như đang che chở cho chính mình.", q("Q2A.2_D")),
 ], fb="Nữ thần là trung tâm của bức tranh, nhưng mỗi phần của nàng lại kể một điều khác."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt nữ thần, nhất là đôi mắt và khóe miệng. Gương mặt ấy gợi cho bạn cảm giác gì?", [
   ("Dịu dàng", "Những đường nét mềm, không góc cạnh làm gương mặt rất dịu.", None),
   ("Mơ màng, xa xăm", "Ánh mắt không dừng ở ai trong tranh, như đang nghĩ về một nơi khác.", None),
   ("Hơi buồn", "Khóe miệng không cong lên, nên dù rất đẹp, gương mặt vẫn có chút buồn.", None),
   ("Bình thản, không cảm xúc", "Gương mặt yên lặng như một bức tượng cổ, không để lộ điều gì.", None),
   ("Khó nói", "Khó gọi tên cũng là một cách thấy gương mặt này có nhiều lớp.", None),
 ], fb="Gương mặt nữ thần được nhiều người đọc theo những cách rất khác nhau.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bạn thử đặt mình vào chỗ nàng: vừa đến từ biển, sắp bước lên một vùng đất lạ. Ánh mắt ấy có hợp với khoảnh khắc này không?", [
   ("Có, nàng đang bỡ ngỡ", "Một người vừa đến nơi lạ thường có ánh mắt như vậy: chưa biết nhìn vào đâu.", None),
   ("Có, nàng đang nghĩ về điều sắp tới", "Ánh mắt hướng ra xa như đang nghĩ tới những gì phía trước.", None),
   ("Không, nàng có vẻ quá bình thản", "Một khoảnh khắc lớn như vậy mà gương mặt lại rất yên: đó cũng là điều khiến tranh bí ẩn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình thử nhìn thêm một chi tiết nữa nhé.", None),
 ], fb="Đặt mình vào chỗ nhân vật là cách tốt để hiểu ánh mắt của họ.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Mình thử một thí nghiệm nhỏ: che mái tóc bay và hai bên tranh, chỉ để lại gương mặt. Chỉ nhìn gương mặt thôi, cảm giác của bạn có còn như cũ không?", [
   ("Vẫn như cũ", "Vậy là gương mặt tự nó đã giữ phần lớn cảm xúc của bức tranh.", q("Q2A.5_A")),
   ("Khác đi", "Những gì quanh gương mặt, như mái tóc bay, cũng đang góp vào cảm xúc ấy.", q("Q2A.5_A")),
   ("Không chắc", "Không chắc cũng không sao, có khi cảm xúc đến từ cả bức tranh.", q("Q2A.5_A")),
 ], fb="Che bớt một phần là cách để biết mỗi phần của bức tranh đang nói gì."),
 "Q2A.5_A": Q("Nếu phải đặt cho gương mặt nữ thần một từ, bạn chọn từ nào?", [
   ("Ngây thơ", "Ngây thơ hợp với một người vừa mới bước vào thế giới.", None),
   ("Kiêu sa", "Kiêu sa hợp với dáng đầu hơi nghiêng và vẻ xa cách.", None),
   ("Mơ hồ", "Mơ hồ hợp với ánh mắt không dừng lại ở đâu.", None),
   ("Yên tĩnh", "Yên tĩnh hợp với gương mặt không một nét căng nào.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử đưa mắt theo mái tóc của nữ thần, từ đỉnh đầu xuống tới gần đầu gối. Mái tóc ấy đang làm gì?", [
   ("Bay theo gió", "Một phần tóc bay sang phải, theo đúng hướng gió thổi từ bên trái.", None),
   ("Che lấy cơ thể", "Một lọn tóc dài được nàng giữ lại để che mình.", None),
   ("Uốn lượn như sóng", "Những lọn tóc cuộn lại giống những con sóng nhỏ dưới chân.", None),
   ("Lấp lánh", "Nhìn gần, mái tóc có những nét sáng như ánh kim.", None),
 ], fb="Mái tóc là một trong những chỗ Botticelli vẽ kỹ và đẹp nhất.", d=q("Q2A.3_B"),
    **trig("Người dùng nhắc tới ánh vàng, lấp lánh trên tóc", "C6")),
 "Q2A.3_B": Q("Mái tóc vừa bay theo gió, vừa được nàng giữ lại. Theo bạn, hai điều ấy cùng lúc tạo cảm giác gì?", [
   ("Vừa tự do vừa e dè", "Một nửa buông theo gió, một nửa được giữ lại: hai cảm giác cùng có mặt.", None),
   ("Một khoảnh khắc đang diễn ra", "Tóc chưa yên vị chỗ nào, như mọi thứ vẫn đang chuyển động.", None),
   ("Chỉ là để trang trí", "Với bạn, mái tóc chủ yếu làm bức tranh đẹp hơn.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ để nó ở lại trong đầu nhé.", None),
 ], fb="Một chi tiết như mái tóc đôi khi chứa cả hai cảm xúc trái ngược.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử nhìn dáng đứng của nàng: đầu nghiêng một bên, hông lệch sang bên kia. Trọng lượng cơ thể dồn vào chân nào?", [
   ("Chân trái của nàng", "Phần lớn sức nặng như dồn về một chân, chân kia chỉ khẽ chạm vào vỏ sò.", None),
   ("Cả hai chân", "Nhìn kỹ thì một chân thẳng, một chân hơi chùng: không đều nhau.", None),
   ("Không chân nào, nàng như lơ lửng", "Cảm giác lơ lửng ấy rất thật: nàng gần như không có trọng lượng.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý, vì dáng đứng này rất khó đoán.", None),
 ], fb="Dáng đứng là một chỗ rất đáng nhìn kỹ ở bức tranh này.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Mình thử một thí nghiệm: bạn đứng lên và thử đứng y như nàng, đầu nghiêng, hông lệch, sức nặng dồn hết sang một bên. Bạn có giữ được lâu không?", [
   ("Không, rất khó giữ", "Dáng đứng này gần như không thể giữ được ngoài đời, dù trong tranh trông rất tự nhiên.", q("Q2A.4_C")),
   ("Được một lúc", "Được một lúc nhưng chắc là không thoải mái, phải không?", q("Q2A.4_C")),
   ("Mình chỉ tưởng tượng thôi", "Tưởng tượng thôi cũng đủ thấy dáng này hơi lạ.", q("Q2A.4_C")),
 ], fb="Thử bằng chính cơ thể mình là một cách xem tranh rất hiệu quả.", **trig("Người dùng hỏi về tư thế, dáng đứng, tỉ lệ cơ thể", "C5")),
 "Q2A.4_C": Q("Một dáng đứng không thể có ngoài đời mà trong tranh lại trông rất tự nhiên. Theo bạn, họa sĩ muốn đạt được điều gì?", [
   ("Vẻ duyên dáng", "Những đường cong liền mạch từ đầu tới chân làm nàng trông rất duyên dáng.", None),
   ("Vẻ nhẹ bẫng, không thuộc về mặt đất", "Một nữ thần không cần đứng vững như người thường.", None),
   ("Cảm giác chuyển động", "Dáng nghiêng làm nàng như đang bước, đang được đẩy vào bờ.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Đôi khi họa sĩ chọn cái đẹp của đường nét hơn là sự chính xác của giải phẫu.", d=b("BRANCH_3B")),
 "Q2A.2_D": Q("Bạn thử nhìn hai bàn tay của nàng nhé: một tay đặt trước ngực, một tay giữ lọn tóc. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("E thẹn", "Cử chỉ khép lại như vậy thường gợi cảm giác e thẹn.", None),
   ("Tự che chở", "Hai bàn tay như đang che chở cho chính mình trước ánh nhìn của người khác.", None),
   ("Duyên dáng", "Các ngón tay mảnh và nhẹ làm cử chỉ rất duyên.", None),
   ("Tự nhiên, không có gì đặc biệt", "Với bạn, đó chỉ là một dáng tay tự nhiên.", None),
 ], fb="Bàn tay thường nói ra điều mà gương mặt giữ lại.", d=q("Q2A.3_D"),
    **trig("Người dùng hỏi về tư thế tay, kiểu tượng cổ", "C5")),
 "Q2A.3_D": Q("Gương mặt thì bình thản, còn đôi tay lại khép lại che chở. Bạn nghĩ hai điều ấy có nói cùng một điều không?", [
   ("Có, cả hai đều kín đáo", "Gương mặt yên lặng và đôi tay khép lại cùng tạo nên vẻ kín đáo.", b("BRANCH_3A")),
   ("Chúng hơi trái nhau", "Một gương mặt bình thản với đôi tay che chở là sự trái ngược đáng để ý.", b("BRANCH_3A")),
   ("Mình muốn nhìn lại gương mặt", "Mình cùng nhìn gần gương mặt nàng nhé.", q("Q2A.2_A")),
 ], fb="So gương mặt và đôi tay giúp mình thấy những lớp cảm xúc khác nhau."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn sang góc trên bên trái, nơi có hai nhân vật có cánh đang bay nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Đôi má phồng lên đang thổi", "Má phồng, môi chu lại: gió được vẽ thành hơi thở của một người.", q("Q2B.2_A")),
   ("Hai người ôm chặt nhau", "Hai thân hình quấn vào nhau như chỉ là một khối đang bay.", q("Q2B.2_B")),
   ("Những bông hoa hồng rơi", "Hoa hồng rơi quanh họ như được gió mang theo.", q("Q2B.2_C")),
   ("Đôi cánh và tà áo bay", "Đôi cánh sẫm màu và tà áo xanh nhạt bay về phía sau.", q("Q2B.2_D")),
 ], fb="Hai nhân vật bên trái là cách Botticelli vẽ một thứ vô hình: gió."),
 "Q2B.2_A": Q("Bạn thử nhìn kỹ đôi má phồng và đôi môi chu lại của người đàn ông có cánh. Hơi thổi ấy mạnh hay nhẹ?", [
   ("Rất mạnh", "Má phồng to như vậy hẳn là một hơi thổi rất mạnh.", None),
   ("Vừa phải, đủ đưa vỏ sò vào bờ", "Đủ để đẩy vỏ sò mà không làm biển nổi sóng lớn.", None),
   ("Nhẹ nhàng", "Sóng dưới chân vẫn nhỏ và đều, nên hơi gió có lẽ khá nhẹ.", None),
   ("Khó nói", "Gió vốn vô hình, nên khó đoán cũng hợp lý.", None),
 ], fb="Đoán sức gió qua hình dáng một gương mặt là một trò chơi thị giác thú vị.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Bạn thử lần theo đường gió: từ miệng người thổi, qua mái tóc nữ thần, tới tấm áo choàng bên phải. Bạn có thấy mọi thứ cùng nghiêng về một hướng không?", [
   ("Có, tất cả bay sang phải", "Tóc, hoa, tà áo, thậm chí cả tấm áo choàng đều theo cùng một hướng gió.", None),
   ("Có, nhưng tấm áo choàng hơi khác", "Tinh mắt đấy: tấm áo bên phải phồng lên theo cách riêng của nó.", None),
   ("Mình chưa thấy rõ", "Thử nhìn mái tóc nữ thần trước, rồi nhìn sang tấm áo choàng nhé.", None),
 ], fb="Một hướng gió chung là thứ nối ba phần của bức tranh với nhau.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Mình thử tưởng tượng xóa hai nhân vật có cánh đi. Nữ thần trên vỏ sò khi ấy sẽ trông thế nào?", [
   ("Đứng yên, mất chuyển động", "Không có gió, mọi thứ có lẽ sẽ đứng yên như một bức tượng.", None),
   ("Cô đơn hơn", "Thiếu một bên đón đưa, nàng sẽ trông lẻ loi giữa biển.", None),
   ("Không khác mấy", "Với bạn, nữ thần tự nó đã đủ là trung tâm.", None),
   ("Bức tranh bị lệch sang phải", "Mất một nhóm bên trái, bố cục sẽ nghiêng hẳn về một phía.", None),
 ], fb="Thử bỏ đi một phần là cách để thấy phần ấy làm được gì.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Hai nhân vật ôm chặt lấy nhau, đôi cánh và tà áo cùng bay. Bạn nghĩ mối quan hệ giữa họ là gì?", [
   ("Một đôi tình nhân", "Cái ôm chặt như vậy dễ gợi một đôi đang yêu.", None),
   ("Hai làn gió khác nhau", "Một làn gió mạnh và một làn gió nhẹ cùng bay bên nhau là một cách hiểu rất hay.", None),
   ("Người này đang mang người kia đi", "Người đàn ông như đang đưa người phụ nữ cùng bay.", None),
   ("Mình không đoán được", "Không đoán được cũng hợp lý, chính các nhà nghiên cứu cũng chưa thống nhất.", None),
 ], fb="Mỗi cách hiểu về hai nhân vật này kể một câu chuyện khác.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi hai nhân vật có cánh là ai", "C1")),
 "Q2B.3_B": Q("Bạn thử so người đàn ông và người phụ nữ trong cặp có cánh nhé. Ai trông mạnh mẽ hơn, ai trông mềm mại hơn?", [
   ("Người đàn ông mạnh hơn", "Đôi má phồng và đôi cánh lớn làm anh trông mạnh mẽ.", None),
   ("Người phụ nữ mềm mại hơn", "Người phụ nữ nhắm mắt, nép vào, như một làn gió dịu.", None),
   ("Cả hai như nhau", "Với bạn, họ hòa vào nhau thành một khối.", None),
 ], fb="Sự khác nhau giữa hai người có thể là sự khác nhau giữa hai loại gió.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử đếm những bông hoa hồng đang rơi quanh hai làn gió. Chúng rơi thế nào?", [
   ("Rải rác, nhẹ nhàng", "Những bông hoa cách nhau đều, rơi chậm như trong một giấc mơ.", None),
   ("Như đang bị gió cuốn", "Hoa xoay nhiều hướng như vừa bị gió thổi tung.", None),
   ("Giống những ngôi sao nhỏ", "Trên nền trời nhạt, những bông hoa giống những đốm sáng.", None),
   ("Mình không để ý trước đó", "Hoa khá nhỏ, nhiều người bỏ qua ở lần nhìn đầu.", None),
 ], fb="Những bông hoa nhỏ làm khoảng trời trống trở nên sống động.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Hoa hồng xuất hiện ở bên trái, nơi có gió, chứ không ở bên phải. Bạn nghĩ hoa đến từ đâu?", [
   ("Gió mang theo", "Có lẽ hoa được gió thổi tới cùng nữ thần.", None),
   ("Từ người phụ nữ trong vòng tay", "Một số nhà nghiên cứu cũng nghĩ tới một nữ thần hoa ở đó.", None),
   ("Rơi từ trời xuống chào đón", "Như một cơn mưa hoa mừng nữ thần đến.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không có đáp án chắc chắn, mình để nó mở nhé.", None),
 ], fb="Hoa hồng là một chi tiết nhỏ mà có thể mở ra cả một câu chuyện.", d=b("BRANCH_3A"),
    **cond("Người dùng hỏi về thần thoại, ý nghĩa hoa hồng", b("BRANCH_3D"))),
 "Q2B.2_D": Q("Bạn thử nhìn đôi cánh sẫm màu và tà áo xanh nhạt đang bay phía sau hai nhân vật. Chúng cho bạn cảm giác về tốc độ thế nào?", [
   ("Đang lao rất nhanh", "Tà áo bị kéo căng về phía sau như khi người ta lao đi rất nhanh.", None),
   ("Đang lượn chậm", "Đôi cánh dang rộng mà không vỗ, như đang lượn theo gió.", None),
   ("Như dừng lại giữa không trung", "Bức tranh như chụp lại đúng một khoảnh khắc trong chuyến bay.", None),
   ("Khó nói", "Khó đoán cũng hợp lý, vì gió và chuyển động không có hình dạng cố định.", None),
 ], fb="Đôi cánh và tà áo là cách họa sĩ cho ta thấy chuyển động mà không cần mũi tên nào.", d=q("Q2B.3_D")),
 "Q2B.3_D": Q("Đôi cánh có màu sẫm, gần như tối nhất trong cả bức tranh sáng sủa này. Bạn nghĩ vì sao họa sĩ chọn màu ấy?", [
   ("Để tách hai nhân vật khỏi bầu trời", "Mảng tối làm nhóm bên trái nổi rõ trên nền trời nhạt.", None),
   ("Để cân lại với hàng cây bên phải", "Một mảng tối mỗi bên giúp bức tranh không bị lệch.", None),
   ("Để gợi sức mạnh của gió", "Màu sẫm làm đôi cánh trông nặng và mạnh hơn.", None),
   ("Mình không để ý trước đó", "Giờ để ý rồi, bạn có thấy mắt mình bị kéo lên góc trái không?", None),
 ], fb="Một mảng màu tối giữa bức tranh sáng luôn là một lựa chọn có chủ ý.", d=q("Q2B.4_D")),
 "Q2B.4_D": Q("Nếu đôi cánh được vẽ màu trắng như mây, bạn nghĩ hai làn gió sẽ trông thế nào?", [
   ("Nhẹ nhàng hơn, như thiên thần", "Cánh trắng có lẽ sẽ làm họ giống thiên thần hơn là gió.", None),
   ("Chìm vào bầu trời", "Không có mảng tối, họ có thể lẫn vào nền trời nhạt.", None),
   ("Không khác mấy", "Với bạn, má phồng và dáng bay đã đủ để nhận ra gió.", None),
 ], fb="Thử đổi màu một chi tiết giúp mình thấy lựa chọn của họa sĩ.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang bên phải, nơi thiếu nữ trên bờ đang đưa tấm áo choàng ra nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm áo choàng hồng đang mở", "Tấm áo phồng lên như cánh buồm, sẵn sàng khoác cho nữ thần.", q("Q2C.2_A")),
   ("Chiếc váy trắng điểm hoa", "Chiếc váy có những bông hoa nhỏ là một trong những chỗ được vẽ kỹ nhất.", q("Q2C.2_B")),
   ("Dáng chạy của thiếu nữ", "Nàng như vừa chạy ra tới mép bờ, chân còn chưa đứng vững.", q("Q2C.2_C")),
   ("Hàng cây phía sau", "Hàng cây thẳng tắp đứng làm nền cho cả phần đất liền.", q("Q2C.2_D")),
 ], fb="Thiếu nữ bên phải là người đầu tiên đón nữ thần lên đất liền."),
 "Q2C.2_A": Q("Bạn thử nhìn tấm áo choàng hồng có hoa văn nhỏ. Nó đang được đưa ra để làm gì?", [
   ("Để che cho nữ thần", "Tấm áo đưa về phía nàng, như sắp khoác lên vai.", None),
   ("Để chào đón", "Đưa áo cho một vị khách cũng là một cử chỉ chào đón.", None),
   ("Để giữ ấm", "Vừa từ biển lên, có lẽ nàng sẽ cần được ủ ấm.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình nhìn kỹ hơn chút nhé.", None),
 ], fb="Tấm áo choàng là chi tiết nối phần biển với phần đất liền.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người đưa áo là ai", "C1")),
 "Q2C.3_A": Q("Mình thử tưởng tượng tấm áo đã khoác lên người nữ thần. Bức tranh lúc ấy sẽ kể một câu chuyện khác thế nào?", [
   ("Nàng đã thuộc về đất liền", "Mặc áo vào là bước sang một thế giới mới.", None),
   ("Khoảnh khắc đặc biệt đã qua", "Bức tranh hiện giờ giữ đúng một khoảnh khắc trước khi điều đó xảy ra.", None),
   ("Nàng trông bình thường hơn", "Có lẽ nàng sẽ giống một người hơn là một nữ thần.", None),
   ("Không khác mấy", "Với bạn, câu chuyện vẫn là về sự xuất hiện của nàng.", None),
 ], fb="Tưởng tượng khoảnh khắc tiếp theo giúp mình hiểu vì sao họa sĩ dừng ở khoảnh khắc này.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử phóng to chiếc váy trắng của thiếu nữ: có những bông hoa nhỏ, một vòng hoa quanh cổ và thắt lưng. Bạn thấy chiếc váy thế nào?", [
   ("Như được làm từ hoa", "Hoa trên váy dày đến mức chiếc váy như mọc ra từ một khu vườn.", None),
   ("Rất tỉ mỉ", "Từng bông hoa nhỏ được vẽ riêng, khác với vẻ đơn giản của biển.", None),
   ("Tươi mới, như mùa xuân", "Váy hoa và vòng hoa rất dễ gợi đến mùa xuân.", None),
   ("Mình chưa để ý", "Thử phóng to phần váy lên, bạn sẽ thấy rất nhiều bông hoa nhỏ.", None),
 ], fb="Chiếc váy là chỗ mắt người xem thường phát hiện thêm điều mới mỗi lần nhìn.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Váy hoa, vòng hoa, cây cối phía sau: phần bên phải đầy những thứ của đất liền. Theo bạn, thiếu nữ ấy có thể là ai?", [
   ("Một người hầu của nữ thần", "Người đón tiếp và chuẩn bị áo cho một vị thần là một cách hiểu hợp lý.", None),
   ("Mùa xuân được vẽ thành người", "Hoa trên váy đúng là rất gợi đến mùa xuân.", None),
   ("Một nữ thần khác", "Nàng cũng trôi nhẹ trên mặt đất như một nhân vật thần thoại.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình có thể tìm hiểu ở phần sau.", None),
 ], fb="Đoán danh tính từ trang phục là một cách đọc tranh rất hay.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết thiếu nữ là ai", b("BRANCH_3D"))),
 "Q2C.2_C": Q("Bạn thử nhìn đôi chân của thiếu nữ: một chân trước, một chân sau, váy cuốn theo. Nàng đang làm gì?", [
   ("Vừa chạy tới", "Váy còn cuốn theo bước chân, như nàng vừa vội vàng chạy ra bờ.", None),
   ("Đang dừng lại", "Một chân trụ lại như vừa kịp dừng ở mép bờ.", None),
   ("Đang bay nhẹ trên mặt đất", "Chân nàng gần như không chạm đất, như cũng nhẹ bẫng.", None),
 ], fb="Một bước chân có thể cho biết nhân vật vừa đi đâu tới.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nữ thần trên biển thì như trôi tới, thiếu nữ trên bờ thì như chạy tới. Hai chuyển động ấy gặp nhau ở đâu trong bức tranh?", [
   ("Ở tấm áo choàng", "Tấm áo ở giữa hai người là chỗ hai chuyển động gặp nhau.", None),
   ("Ở mép bờ", "Đường bờ biển là ranh giới mà cả hai cùng tiến đến.", None),
   ("Chưa gặp nhau", "Họ chưa chạm nhau: bức tranh dừng ngay trước khoảnh khắc gặp gỡ ấy.", None),
 ], fb="Điểm gặp nhau của các chuyển động thường là tâm điểm của câu chuyện.", d=b("BRANCH_3C")),
 "Q2C.2_D": Q("Bạn thử nhìn hàng cây phía sau thiếu nữ: thân cây thẳng, lá sẫm màu. Hàng cây ấy khác gì với biển và trời bên trái?", [
   ("Tối và đậm hơn", "Lá cây sẫm màu làm nửa bên phải đậm hơn hẳn nửa bên trái.", None),
   ("Đứng yên, vững chãi", "Những thân cây thẳng đứng không hề bị gió làm nghiêng.", None),
   ("Như một bức tường", "Hàng cây khép lại phía bên phải như một bức vách.", None),
   ("Mình không để ý trước đó", "Hàng cây nằm ở rìa nên rất dễ bị bỏ qua.", None),
 ], fb="Sự khác nhau giữa hai bên tranh thường có lý do.", d=q("Q2C.3_D")),
 "Q2C.3_D": Q("Nếu bên trái là biển và trời rộng mở, bên phải là đất liền và cây cối, bạn có muốn nhìn kỹ mép biển nơi hai thế giới gặp nhau không?", [
   ("Có", "Mình cùng nhìn vỏ sò, sóng và bờ biển nhé.", b("BRANCH_2D")),
   ("Mình muốn đi tiếp", "Được, mình cùng nghĩ về khoảnh khắc giữa biển và đất liền nhé.", b("BRANCH_3C")),
 ], fb="Các phần của bức tranh thường dẫn sang nhau."),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn xuống dưới chân nữ thần, nơi có vỏ sò, mặt biển và bờ nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Vỏ sò nổi trên mặt nước", "Vỏ sò là bệ đứng của nữ thần, chiếm cả phần dưới giữa tranh.", q("Q2D.2_A")),
   ("Những con sóng nhỏ", "Những con sóng hình chữ V đều đặn là một chi tiết rất lạ.", q("Q2D.2_B")),
   ("Đường bờ biển bên phải", "Bờ biển uốn lượn với những mỏm đất nhô ra mặt nước.", q("Q2D.2_C")),
   ("Mấy cây lau sậy góc trái", "Vài cây lau sậy nhỏ ở góc dưới bên trái rất dễ bị bỏ qua.", q("Q2D.2_B")),
 ], fb="Phần biển và vỏ sò là sân khấu cho cả câu chuyện."),
 "Q2D.2_A": Q("Bạn thử nhìn vỏ sò: những đường gân xòe ra, mép vỏ cong lên. Vỏ sò gợi cho bạn liên tưởng gì?", [
   ("Một chiếc thuyền", "Vỏ sò đang chở nữ thần vào bờ, đúng như một chiếc thuyền nhỏ.", None),
   ("Một cái bệ tượng", "Đứng trên vỏ sò, nàng như một bức tượng đặt trên bệ.", None),
   ("Một bông hoa đang nở", "Những đường gân xòe ra như cánh hoa mở.", None),
   ("Một chiếc nôi", "Vừa ra đời, nàng như đang được nâng trong một chiếc nôi.", None),
 ], fb="Một hình dạng đơn giản có thể gợi nhiều liên tưởng khác nhau.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Vỏ sò rất lớn mà nổi nhẹ trên mặt nước, nữ thần đứng ở mép mà vỏ không hề nghiêng. Bạn có thấy điều đó lạ không?", [
   ("Có, vô lý mà vẫn đẹp", "Một chiếc vỏ sò ngoài đời không nổi được như vậy, nhưng trong tranh ta vẫn tin.", None),
   ("Không, đây là thần thoại", "Trong thần thoại, mọi thứ không cần tuân theo luật lệ đời thường.", None),
   ("Mình không để ý", "Giờ để ý rồi, bạn có thấy nữ thần nhẹ như không có trọng lượng?", None),
 ], fb="Những điều 'vô lý mà đẹp' là một phần của thế giới thần thoại trong tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi câu chuyện thần thoại, sinh ra từ biển", "C7")),
 "Q2D.2_B": Q("Bạn thử nhìn những con sóng nhỏ trên mặt biển: những nét chữ V lặp lại đều đặn. Chúng trông giống sóng thật không?", [
   ("Không, giống họa tiết hơn", "Sóng ở đây được vẽ như một hoa văn trang trí hơn là như nước thật.", None),
   ("Có, sóng lăn tăn nhẹ", "Với bạn, đó là cách vẽ những con sóng rất nhỏ của một ngày lặng gió.", None),
   ("Giống những con chim bay", "Một liên tưởng rất thú vị, những chữ V đúng là giống chim từ xa.", None),
 ], fb="Cách vẽ sóng cho thấy Botticelli quan tâm tới nhịp điệu hơn là sự giống thật.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Nếu biển được vẽ thật như ảnh chụp, với bọt nước và sóng lớn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mạnh mẽ hơn nhưng bớt thơ mộng", "Một biển dữ dội sẽ làm cảnh đón nữ thần kém êm ả.", None),
   ("Giống đời thật hơn", "Có lẽ bức tranh sẽ bớt vẻ như một giấc mơ.", None),
   ("Không khác mấy", "Với bạn, nữ thần vẫn là trung tâm dù biển ra sao.", None),
   ("Khó hình dung", "Biển cách điệu đã gắn với bức tranh tới mức khó tưởng tượng khác đi.", None),
 ], fb="Thử thay đổi một chi tiết giúp mình thấy lựa chọn của họa sĩ.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bạn thử nhìn đường bờ biển bên phải: những mỏm đất nhỏ nhô ra nước, cây cối sát mép. Bờ biển ấy cho bạn cảm giác gì?", [
   ("Bình yên", "Một vịnh nhỏ êm ả là nơi lý tưởng để cập bờ.", None),
   ("Chờ đợi", "Bờ biển như đang chờ nữ thần bước lên.", None),
   ("Xa lạ", "Một vùng đất mới, chưa từng đặt chân, có thể rất xa lạ.", None),
   ("Không có gì đặc biệt", "Với bạn, bờ biển chỉ là phông nền.", None),
 ], fb="Phong cảnh nhỏ ở rìa tranh đôi khi mang tâm trạng của cả câu chuyện.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Vỏ sò đang ở giữa biển, bờ ở phía bên phải. Bạn nghĩ nữ thần còn cách bờ bao xa?", [
   ("Chỉ vài bước", "Rất gần, thiếu nữ trên bờ đã kịp đưa áo ra.", None),
   ("Còn khá xa", "Có lẽ nàng vẫn còn phải trôi thêm một đoạn.", None),
   ("Không rõ, như đứng yên", "Bức tranh như dừng thời gian lại, không biết bao lâu nữa.", None),
 ], fb="Khoảng cách tới bờ cũng là khoảng cách giữa hai thế giới.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại một bước và nhìn cách mọi thứ được sắp xếp trong khung tranh nhé. Bạn cảm thấy bố cục bức tranh thế nào?", [
   ("Cân đối, hai bên như nhau", "Hai nhóm hai bên, nữ thần ở giữa: bố cục khá cân xứng.", None),
   ("Có một hướng từ trái sang phải", "Gió từ trái thổi sang, mọi thứ như trôi về bên phải.", None),
   ("Nữ thần hơi lệch khỏi chính giữa", "Tinh mắt đấy: nàng không đứng thật đúng giữa tranh.", None),
   ("Rộng và thoáng", "Nhiều khoảng trời và biển trống làm bức tranh rất thoáng.", None),
 ], fb="Cách sắp xếp khung tranh ảnh hưởng tới cảm giác trước khi mình kịp nhận ra.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào chiếm nhiều nhất?", [
   ("Xanh nhạt của biển và trời", "Xanh nhạt trải rộng làm nền cho mọi thứ.", None),
   ("Hồng và trắng ngà", "Màu da, áo choàng hồng, váy trắng tạo nên một nhóm màu ấm nhẹ.", None),
   ("Xanh lục sẫm của cây cối", "Mảng xanh sẫm ở bên phải cân lại với khoảng trời sáng bên trái.", None),
   ("Vàng của tóc và vỏ sò", "Những mảng vàng ấm nối mái tóc với vỏ sò ở giữa.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Cơ thể nữ thần", "Làn da sáng của nữ thần là mảng sáng nhất giữa tranh.", q("Q2E.3_A")),
   ("Bầu trời phía sau", "Khoảng trời nhạt làm nền sáng cho cả nhóm nhân vật.", q("Q2E.3_B")),
   ("Mái tóc lấp lánh", "Những nét sáng trên tóc như bắt ánh nắng.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn gần nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Làn da nữ thần sáng gần như phát quang, rất ít bóng đổ. Điều đó làm nàng trông như thế nào?", [
   ("Như một bức tượng cẩm thạch", "Làn da trắng mịn, ít bóng khiến nàng giống tượng đá cổ.", None),
   ("Như không thuộc về thế giới này", "Ánh sáng đều khắp như phát ra từ chính nàng.", None),
   ("Phẳng, giống tranh trang trí", "Ít bóng đổ làm cơ thể trông phẳng hơn, giống đường nét vẽ.", None),
 ], fb="Cách xử lý ánh sáng trên cơ thể nói nhiều về tính cách nhân vật.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Bầu trời rất nhạt, gần như không có mây, không có mặt trời. Bạn nghĩ đây là lúc nào trong ngày?", [
   ("Sáng sớm", "Ánh sáng dịu và trong rất hợp với buổi sáng sớm, lúc một điều mới bắt đầu.", None),
   ("Giữa trưa", "Ánh sáng đều khắp cũng có thể là giữa ngày.", None),
   ("Không phải lúc nào cả", "Thời gian như đứng yên trong một thế giới thần thoại.", None),
 ], fb="Ánh sáng của bầu trời tạo nên không khí của cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nhìn gần, có những nét sáng như ánh kim trên tóc, trên cánh, trên vỏ sò. Bạn có thấy chúng không?", [
   ("Có, rất lấp lánh", "Những nét ánh kim ấy làm bức tranh như được thắp sáng từ bên trong.", None),
   ("Có, nhưng rất mờ", "Qua nhiều thế kỷ, những nét sáng ấy đã mờ đi phần nào.", None),
   ("Mình chưa thấy", "Thử phóng to mái tóc của nữ thần, bạn sẽ thấy những sợi sáng.", None),
 ], fb="Những nét sáng nhỏ là một bí mật kỹ thuật của bức tranh.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu vàng, ánh kim", "C6")),
 "Q2E.4": Q("Ánh sáng đều khắp, gần như không có bóng tối ở đâu cả. Không có bóng tối khiến bức tranh tạo cảm giác gì?", [
   ("Trong trẻo, nhẹ nhõm", "Không có góc tối nào, mọi thứ đều sáng và nhẹ.", None),
   ("Không thật, như giấc mơ", "Thiếu bóng đổ, thế giới trong tranh trông không giống đời thường.", None),
   ("Phẳng, như hoa văn", "Ít bóng làm mọi thứ dàn ra như một tấm thảm trang trí.", None),
   ("Không cảm thấy gì đặc biệt", "Với bạn, ánh sáng chỉ đơn giản là sáng.", None),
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
   ("Bỡ ngỡ", "Một người vừa đến nơi xa lạ thường có ánh mắt và đôi tay khép lại như vậy.", q("Q3A.2_A")),
   ("Bình thản", "Không một nét căng nào trên gương mặt, nên vẻ bình thản có chỗ dựa.", q("Q3A.2_B")),
   ("Hơi buồn", "Gương mặt không cười và ánh mắt xa xăm có thể cùng gợi một nỗi buồn nhẹ.", q("Q3A.2_C")),
   ("E thẹn", "Đôi tay che chở và đầu hơi nghiêng đúng là dáng của sự e thẹn.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Gương mặt này không dễ gói vào một cảm xúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Mình cùng nghĩ về sự bỡ ngỡ một chút nhé. Theo bạn, điều gì khiến nàng bỡ ngỡ nhất?", [
   ("Vùng đất mới", "Bước lên một bờ biển lạ là điều ai cũng thấy bỡ ngỡ.", None),
   ("Có người đang nhìn mình", "Đứng giữa ánh nhìn của người khác dễ làm ta lúng túng.", None),
   ("Mọi thứ đến quá nhanh", "Vừa ra đời đã trưởng thành, đã cập bờ: một khởi đầu quá đột ngột.", None),
   ("Mình không chắc", "Không chắc cũng không sao, sự bỡ ngỡ thường không có lý do rõ ràng.", None),
 ], fb="Đặt tên cho nguyên nhân của cảm xúc giúp mình hiểu nhân vật hơn.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Bạn thử nhìn lại bức tranh với cảm giác bỡ ngỡ ấy trong đầu. Chi tiết nào làm nó rõ hơn?", [
   ("Đôi tay khép lại", "Đôi tay che chở là dấu hiệu rõ nhất của sự lúng túng.", None),
   ("Ánh mắt không nhìn ai", "Ánh mắt chưa biết nhìn vào đâu cũng là dấu hiệu bỡ ngỡ.", None),
   ("Tấm áo đang chờ", "Người khác đã chuẩn bị đón nàng, còn nàng thì chưa sẵn sàng.", None),
 ], fb="Tìm lại chi tiết trên tranh giúp cảm nhận của bạn có chỗ dựa.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bình thản giữa một khoảnh khắc lớn là điều đáng để ý. Bạn nghĩ sự bình thản ấy đến từ đâu?", [
   ("Vì nàng là nữ thần", "Một vị thần có thể không cần lo lắng như con người.", None),
   ("Vì họa sĩ muốn vẻ đẹp lý tưởng", "Một vẻ đẹp hoàn hảo thường được vẽ thật yên lặng.", None),
   ("Vì nàng tin mọi thứ sẽ ổn", "Gió đưa đi, có người đón: có lẽ nàng không cần lo.", None),
   ("Mình không chắc", "Không chắc cũng không sao, sự bình thản đôi khi không cần lý do.", None),
 ], fb="Sự bình thản là một cảm xúc khó vẽ, vì nó gần như không có dấu hiệu nào.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Theo bạn, sự bình thản và sự lạnh lùng có dễ bị nhầm với nhau không?", [
   ("Có, rất dễ", "Một gương mặt không biểu lộ có thể được đọc theo cả hai cách.", None),
   ("Không, chúng khác hẳn", "Với bạn, bình thản có hơi ấm còn lạnh lùng thì không.", None),
   ("Tùy người nhìn", "Cảm xúc mình đọc được trên tranh luôn có một phần là của chính mình.", None),
 ], fb="Phân biệt các cảm xúc gần nhau là cách nhìn gương mặt tinh hơn.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Có những nỗi buồn rất nhẹ, không thành nước mắt. Bạn nghĩ điều gì có thể khiến một nữ thần vừa ra đời lại buồn?", [
   ("Rời xa biển, nơi mình sinh ra", "Mỗi lần bắt đầu cũng là một lần rời xa điều gì đó.", None),
   ("Biết rằng mình sẽ bị ngắm nhìn", "Là vẻ đẹp mà ai cũng nhìn có thể là một gánh nặng.", None),
   ("Cô đơn giữa mọi người", "Nàng đứng một mình ở giữa, tách khỏi cả hai nhóm.", None),
   ("Mình không đoán được", "Một nỗi buồn không rõ lý do cũng là một nỗi buồn thật.", None),
 ], fb="Đoán nguồn gốc một nỗi buồn là cách mình đồng cảm với nhân vật.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Khóe miệng không cười", "Khóe miệng hơi trễ xuống là chỗ nỗi buồn hiện rõ nhất.", q("Q3A.4")),
   ("Đầu hơi nghiêng", "Đầu nghiêng như đang chìm trong suy nghĩ.", q("Q3A.4")),
   ("Khoảng biển trống phía sau", "Biển rộng không có gì khiến nàng thêm lẻ loi, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("E thẹn là cảm xúc của một người ý thức được mình đang bị nhìn. Theo bạn, ai đang nhìn nàng?", [
   ("Những nhân vật trong tranh", "Hai làn gió và thiếu nữ trên bờ đều hướng về nàng.", None),
   ("Chính người xem là mình", "Nàng đứng hướng về phía người xem, như ý thức được ánh nhìn của ta.", None),
   ("Không ai cả, nàng tự e thẹn", "E thẹn đôi khi chỉ là cách một người ở cùng chính mình.", None),
 ], fb="Câu hỏi 'ai đang nhìn' mở ra một lớp nghĩa mới của bức tranh.", d=b("BRANCH_3B")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc, như những lớp màu chồng lên nhau. Bạn nghĩ đó là những cảm xúc nào?", [
   ("Bình thản và buồn", "Hai cảm xúc này có thể cùng nằm trên một gương mặt lặng im.", None),
   ("Ngây thơ và kiêu sa", "Vừa trong trẻo vừa xa cách, một sự pha trộn rất đặc biệt.", None),
   ("E thẹn và tự tin", "Đôi tay khép mà dáng đứng vẫn thẳng: hai cảm xúc cùng có mặt.", None),
   ("Mình chưa gọi tên được", "Chưa gọi tên được cũng là thấy gương mặt này có nhiều lớp.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại nữ thần thêm lần nữa", "Mình cùng quay lại nữ thần nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Vẻ đẹp và cách mình nhìn", "Mình cùng nghĩ về vẻ đẹp và ánh nhìn nhé.", b("BRANCH_3B")),
   ("Khoảnh khắc giữa biển và đất liền", "Mình cùng nghĩ về khoảnh khắc chuyển giao nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một câu chuyện. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một khoảnh khắc chào đời", "Khoảnh khắc một điều mới vừa xuất hiện trên thế gian.", None),
   ("Một khoảnh khắc trước khi mọi thứ thay đổi", "Ngay trước khi tấm áo được khoác lên, mọi thứ còn đang lơ lửng.", None),
   ("Một vẻ đẹp lý tưởng", "Có lẽ điều được giữ lại là chính vẻ đẹp ấy, không gắn với thời gian.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn nữ thần này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Có những cảm xúc trên gương mặt này đủ rõ để nhiều người cùng thấy.", None),
   ("Có lẽ khác", "Một gương mặt khó đoán sẽ được mỗi người đọc một kiểu.", None),
   ("Mỗi người sẽ thấy một kiểu", "Đó cũng là điều khiến xem tranh cùng người khác thú vị.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Mình thử nghĩ về chính bạn, người đang đứng trước bức tranh nhé. Khi nhìn nữ thần, bạn thấy mình đang ở vị trí nào?", [
   ("Một người ngắm một vẻ đẹp", "Nhiều người đứng trước bức tranh này chỉ đơn giản là ngắm nhìn.", q("Q3B.2_A")),
   ("Một người chứng kiến một sự kiện", "Như thể bạn đang có mặt đúng lúc nữ thần cập bờ.", q("Q3B.2_B")),
   ("Một người hơi ngại ngùng", "Đôi tay che chở của nàng có thể khiến người xem cũng thấy ngại.", q("Q3B.2_C")),
   ("Không cảm thấy mối quan hệ cụ thể", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Theo bạn, vẻ đẹp trong bức tranh này là vẻ đẹp của một người thật hay một vẻ đẹp lý tưởng?", [
   ("Một vẻ đẹp lý tưởng", "Cổ dài, dáng đứng không thể có ngoài đời: đây là vẻ đẹp được 'sáng tạo' ra.", None),
   ("Một người thật được tô đẹp", "Có truyền thuyết cho rằng gương mặt ấy lấy từ một người thật.", None),
   ("Cả hai", "Có lẽ họa sĩ bắt đầu từ người thật rồi làm cho hoàn hảo hơn.", None),
 ], fb="Câu hỏi về vẻ đẹp lý tưởng là câu hỏi lớn của nghệ thuật Phục Hưng.", d=q("Q3B.3_A"),
    **trig("Người dùng hỏi ai là người mẫu", "C10")),
 "Q3B.3_A": Q("Mình hỏi một câu rộng hơn nhé: theo bạn, vẻ đẹp lý tưởng trong tranh có giống tiêu chuẩn đẹp của ngày nay không?", [
   ("Giống ở một vài điểm", "Mái tóc dài, làn da sáng vẫn được nhiều người ngày nay thấy đẹp.", None),
   ("Khác khá nhiều", "Mỗi thời đại có một hình mẫu đẹp riêng.", None),
   ("Vẻ đẹp không có tiêu chuẩn", "Với bạn, vẻ đẹp nằm ở cách mỗi người nhìn.", None),
 ], fb="Nhìn tranh xưa đôi khi giúp mình thấy những chuẩn mực của chính thời mình.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Như thể bạn đang đứng trên bờ, chứng kiến nữ thần cập bờ. Bạn sẽ làm gì nếu có mặt ở đó?", [
   ("Đứng nhìn từ xa", "Đứng từ xa để giữ cho khoảnh khắc ấy được yên.", None),
   ("Chạy tới giúp thiếu nữ đưa áo", "Bạn sẽ thành một phần của nghi lễ chào đón.", None),
   ("Quay đi để nàng đỡ ngại", "Một cử chỉ rất tế nhị và tôn trọng.", None),
   ("Mình không biết", "Đứng trước một điều phi thường, không biết làm gì cũng là bình thường.", None),
 ], fb="Tưởng tượng mình trong tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cảm giác ngại ngùng của người xem đáng để ý. Bạn nghĩ cảm giác ấy đến từ đâu?", [
   ("Từ việc nàng đang được nhìn", "Biết mình đang nhìn một người không được che chắn khiến ta ngại.", None),
   ("Từ cử chỉ che chở của nàng", "Đôi tay khép lại như nhắc người xem nên giữ khoảng cách.", None),
   ("Từ cách mình quen nhìn tranh", "Mỗi người mang theo cách nhìn riêng khi đứng trước tranh.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng nữ thần có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Mình vừa mới đến", "Câu ấy hợp với khoảnh khắc nàng vừa cập bờ.", None),
   ("Đừng nhìn mình như vậy", "Câu ấy hợp với đôi tay che chở của nàng.", None),
   ("Mọi thứ mới bắt đầu", "Câu ấy hợp với không khí buổi sớm của bức tranh.", None),
   ("Mình không đoán được", "Một gương mặt bình thản như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng nữ thần nhìn thẳng vào bạn và mỉm cười. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Gần gũi hơn", "Một nụ cười nhìn thẳng sẽ kéo người xem lại gần.", None),
   ("Mất đi vẻ bí ẩn", "Sự xa xăm hiện tại có lẽ là điều khiến bức tranh hấp dẫn.", None),
   ("Giống người thường hơn", "Một nụ cười sẽ làm nàng bớt vẻ thần thánh.", None),
   ("Không thay đổi nhiều", "Với bạn, vẻ đẹp của bức tranh không nằm ở nét mặt.", None),
 ], fb="Tưởng tượng một nét mặt khác giúp thấy nét mặt hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nữ thần đứng giữa biển và đất liền, giữa gió và tấm áo choàng. Bạn nghĩ khoảnh khắc này là gì?", [
   ("Một sự chuyển giao", "Từ biển sang đất liền, từ một thế giới sang một thế giới khác.", q("Q3C.2_A")),
   ("Một lời chào đón", "Hai bên đều đang đón nàng, như chào một vị khách.", q("Q3C.2_B")),
   ("Một sự ra đời", "Một điều mới vừa xuất hiện trên đời.", q("Q3C.2_C")),
 ], fb="Không gian quanh nhân vật thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Nghĩ về một lần bạn rời nơi quen thuộc để đến một nơi mới, cảm giác lúc ấy có giống khoảnh khắc trong tranh không?", [
   ("Có, cũng vừa háo hức vừa lo", "Một khoảnh khắc chuyển giao thường mang cả hai cảm xúc.", None),
   ("Có, nhưng không yên bình như vậy", "Ngoài đời, chuyển giao thường xáo trộn hơn trong tranh.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm bức tranh xưa trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bên trái là gió đưa tới, bên phải là người đón. Bạn thấy mình gần với bên nào hơn?", [
   ("Bên đưa tới", "Bạn như một người tiễn, đưa một điều quý đi xa.", None),
   ("Bên đón nhận", "Bạn như người chờ đợi, sẵn sàng đón một điều mới.", None),
   ("Không bên nào", "Bạn đứng ngoài, như người chứng kiến.", None),
 ], fb="Mỗi bên của bức tranh có một vai trò riêng trong nghi lễ chào đón.", d=q("Q3C.6")),
 "Q3C.2_C": Q("Nếu bức tranh nói về một sự ra đời, bạn nghĩ đó chỉ là sự ra đời của một nữ thần hay còn có thể là gì khác?", [
   ("Sự ra đời của cái đẹp", "Venus là nữ thần của tình yêu và cái đẹp, nên cách hiểu này rất hợp.", None),
   ("Sự ra đời của một thời đại mới", "Một cách hiểu rộng: một thời kỳ mới bắt đầu.", None),
   ("Chỉ là một câu chuyện thần thoại", "Với bạn, câu chuyện tự nó đã đủ đẹp.", None),
 ], fb="Một câu chuyện thần thoại có thể được đọc ở nhiều tầng nghĩa.", d=q("Q3C.3"),
    **trig("Người dùng hỏi ý nghĩa sâu xa, triết học", "C9")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn liên tưởng tới điều đó?",
   fb="Mình ghi lại liên tưởng của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nhìn nữ thần cùng với biển, gió và đất liền quanh nàng. Khi nghĩ về mối liên hệ ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Khi các phần nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Bức tranh vẫn chủ yếu là cái đẹp", "Với bạn, vẻ đẹp đã đủ là ý nghĩa.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại phần biển", "Mình cùng quay lại vỏ sò và sóng biển nhé.", b("BRANCH_2D")),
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
   ("Có, câu chuyện rõ ràng hơn", "Biết ai là ai giúp mình đọc được mối quan hệ giữa các nhân vật.", S4),
   ("Có, mình tò mò về thần thoại", "Mình cùng xem câu chuyện thần thoại nhé.", q("Q3D.1")),
   ("Không, cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để cảm nhận bức tranh.", S4),
 ], fb="Tên gọi đôi khi mở ra cả một câu chuyện."),
 "Q3D.2_B": Q("Biết câu chuyện gió đưa nữ thần qua sóng biển và các nữ thần mùa đón nàng, bạn thấy bức tranh có kể đúng câu chuyện ấy không?", [
   ("Có, rất sát", "Gió, sóng, người đón và tấm áo: mọi phần của câu chuyện đều có mặt.", S4),
   ("Có, nhưng tranh còn kể thêm điều khác", "Bức tranh có những cảm xúc mà câu chuyện không nói tới.", S4),
   ("Mình muốn nhìn lại những làn gió", "Mình cùng quay lại những làn gió nhé.", b("BRANCH_2B")),
 ], fb="So tranh với câu chuyện gốc giúp thấy họa sĩ đã chọn giữ lại điều gì."),
 "Q3D.2_C": Q("Một bức tranh lớn như vậy, vẽ cho một gia đình quyền lực. Điều đó khiến bạn nghĩ gì về vị trí của bức tranh thời ấy?", [
   ("Nó hẳn rất quý", "Một tác phẩm như vậy chắc chắn là niềm tự hào của người sở hữu.", S4),
   ("Nó để trang trí một nơi sang trọng", "Có thể bức tranh được treo ở một biệt thự để ngắm nhìn.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết bức tranh được vẽ cho ai giúp mình hình dung nó từng sống ở đâu."),
 "Q3D.2_D": Q("Đọc về dáng đứng xong, bạn có muốn nhìn lại nữ thần để tự mình kiểm tra không?", [
   ("Có", "Mình cùng quay lại nữ thần nhé.", b("BRANCH_2A")),
   ("Không, mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một điều vừa đọc làm mình nhớ nó lâu hơn."),
 "Q3D.2_E": Q("Một bức tranh lớn vẽ trên vải rẻ hơn gỗ, lại điểm vàng thật. Bạn thấy hai lựa chọn ấy có mâu thuẫn không?", [
   ("Có, vừa tiết kiệm vừa xa xỉ", "Một sự pha trộn thú vị giữa tiện dụng và quý giá trong cùng một bức tranh.", S4),
   ("Không, mỗi thứ có lý do riêng", "Chất liệu nền và màu vẽ phục vụ những mục đích khác nhau.", S4),
   ("Mình muốn nhìn lại những nét vàng", "Mình cùng nhìn lại ánh sáng trong tranh nhé.", b("BRANCH_2E")),
 ], fb="Chất liệu của bức tranh cũng kể về cách nó được làm ra."),
 "Q3D.2_F": Q("Mình muốn nghe suy nghĩ của riêng bạn. Theo bạn, một bức tranh cần có 'ý nghĩa sâu xa' thì mới hay không?", [
   ("Có, ý nghĩa làm tranh sâu hơn", "Với bạn, những lớp nghĩa làm bức tranh đáng nhìn lâu hơn.", None),
   ("Không, cái đẹp đã đủ", "Với bạn, một bức tranh đẹp tự nó đã có giá trị.", None),
   ("Tùy từng bức tranh", "Có bức cần được giải mã, có bức chỉ cần được ngắm.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Bức tranh ở Florence, gần bức Primavera của cùng họa sĩ. Bạn có muốn được đứng trước bức tranh thật không?", [
   ("Có, rất muốn", "Đứng trước bản gốc khổ lớn chắc chắn là một trải nghiệm khác hẳn màn hình.", S4),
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
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ chi tiết nào?", [
   ("Từ những làn gió thay vì nữ thần", "Bắt đầu từ gió, bức tranh thành câu chuyện của một chuyến đi.", None),
   ("Từ thiếu nữ trên bờ", "Bắt đầu từ người đón, bức tranh thành câu chuyện của sự chờ đợi.", None),
   ("Từ những con sóng", "Bắt đầu từ biển, bức tranh thành câu chuyện của nơi nàng rời đi.", None),
   ("Từ những bông hoa hồng", "Bắt đầu từ hoa, bức tranh có thể là một lễ hội.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn về nữ thần có thay đổi không?", [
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
  "Nữ thần là nơi giữ chân người xem lâu nhất, và với bạn cũng vậy.",
  "Những làn gió vô hình mà bạn lại nhớ, một lựa chọn rất tinh.",
  "Thiếu nữ trên bờ là người đầu tiên đón nàng, và bạn đã để ý đến nàng.",
  "Vỏ sò và những con sóng như hoa văn là chi tiết nhiều người lướt qua.",
  "Bạn nhớ cách bức tranh được dựng lên, như cách nhìn của người họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
