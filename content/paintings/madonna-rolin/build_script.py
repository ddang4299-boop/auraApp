"""Kịch bản Socratic: Đức Mẹ và Thủ tướng Rolin (Jan van Eyck). Chạy: python content/paintings/madonna-rolin/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Madonna of Chancellor Rolin"
BRIEF = {
 "title_vi": "Đức Mẹ và Thủ tướng Rolin", "artist_vi": "Jan van Eyck", "painting_type": "religious",
 "figure_terms": "người đàn ông quỳ / người mẹ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người đàn ông quỳ", "short": "Người đàn ông quỳ",
   "keywords": ["người đàn ông", "quỳ", "áo gấm", "chắp tay", "bên trái", "rolin"]},
  {"id": "BRANCH_2B", "title": "Người mẹ và em bé", "short": "Người mẹ và em bé",
   "keywords": ["người mẹ", "em bé", "áo đỏ", "ban phép lành", "quả cầu", "bên phải"]},
  {"id": "BRANCH_2C", "title": "Thiên thần và vương miện", "short": "Thiên thần và vương miện",
   "keywords": ["thiên thần", "vương miện", "đôi cánh", "bay", "đội vương miện"]},
  {"id": "BRANCH_2D", "title": "Phong cảnh qua vòm cửa", "short": "Phong cảnh qua vòm cửa",
   "keywords": ["phong cảnh", "dòng sông", "cây cầu", "thành phố", "khu vườn", "hai người nhỏ"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích thái độ", "focus": "vẻ tự tin của người quỳ trước sự thiêng liêng"},
                 "BRANCH_3B": {"title": "Người quỳ và người xem", "focus": "người xem đứng ở vị trí nào trong cuộc gặp gỡ"},
                 "BRANCH_3C": {"title": "Hai bên một dòng sông", "focus": "bên trần thế và bên thiêng liêng"}},
 "facts": [
  {"code": "C1", "topic": "Ai đặt vẽ, ở đâu", "source": W, "keywords": ["ai đặt", "rolin là ai", "vẽ khi nào", "louvre", "autun"],
   "trigger_condition": "Hỏi người đàn ông là ai, ai đặt vẽ",
   "content": "Jan van Eyck vẽ bức tranh khoảng năm 1435. Người đặt vẽ là Nicolas Rolin, thủ tướng của Công quốc Burgundy, khi ấy khoảng 60 tuổi; chân dung ông chiếm nửa trái bức tranh. Tranh được treo ở nhà thờ giáo xứ của ông tại Autun cho tới khi nhà thờ cháy năm 1793, rồi về Bảo tàng Louvre ở Paris năm 1800."},
  {"code": "C2", "topic": "Cảnh trong tranh", "source": W, "keywords": ["vẽ gì", "cảnh gì", "đức mẹ", "dâng", "vương miện"],
   "trigger_condition": "Hỏi bức tranh vẽ cảnh gì",
   "content": "Đức Mẹ được một thiên thần bay phía trên đội vương miện, và bà đang giới thiệu Chúa Hài Đồng với Rolin. Cảnh diễn ra trong một hành lang rộng có cột, trang trí nhiều phù điêu."},
  {"code": "C3", "topic": "Ngang hàng với Đức Mẹ", "source": W, "keywords": ["to bằng", "ngang hàng", "kích thước", "táo bạo", "cùng cỡ"],
   "trigger_condition": "Hỏi vì sao người quỳ to bằng Đức Mẹ",
   "content": "Đức Mẹ được vẽ cùng kích thước với Rolin, một điều khá mới mẻ so với truyền thống hội họa Gothic, nơi các nhân vật thánh thường lớn hơn người thường."},
  {"code": "C4", "topic": "Em bé ban phép lành", "source": W, "keywords": ["em bé", "quả cầu", "ban phép lành", "giơ tay"],
   "trigger_condition": "Hỏi em bé đang cầm gì, làm gì",
   "content": "Chúa Hài Đồng cầm trong tay trái một quả cầu có thánh giá, tay phải giơ lên ban phép lành. Ảnh chụp hồng ngoại cho thấy ban đầu em bé được vẽ đang chỉ xuống sàn."},
  {"code": "C5", "topic": "Cái túi tiền bị xóa", "source": W, "keywords": ["túi tiền", "vẽ lại", "thay đổi", "hồng ngoại", "giàu có"],
   "trigger_condition": "Hỏi bức tranh có bị sửa không",
   "content": "Ảnh hồng ngoại cho thấy bản phác ban đầu có một túi tiền lớn treo ở thắt lưng Rolin. Ông đã giàu lên rất nhiều nhờ chức vụ, nên có lẽ thấy chi tiết ấy không nên có và cho xóa đi."},
  {"code": "C6", "topic": "Thành phố bên sông", "source": W, "certainty": "contested", "keywords": ["thành phố", "dòng sông", "cây cầu", "phong cảnh", "autun"],
   "trigger_condition": "Hỏi phong cảnh phía sau là đâu",
   "content": "Phía xa là một thành phố bên sông, có lẽ là Autun, quê của Rolin, với cung điện, nhà thờ, một hòn đảo, cây cầu có tháp, đồi và ruộng; xa hơn là dãy núi chìm trong sương. Đồi núi được vẽ dốc hơn thực tế để tạo hiệu quả kịch tính, như nhiều tranh Hà Lan sơ kỳ."},
  {"code": "C7", "topic": "Khu vườn và hai người nhỏ", "source": W, "certainty": "contested", "keywords": ["khu vườn", "hoa", "hai người nhỏ", "con công", "chim"],
   "trigger_condition": "Hỏi về khu vườn và hai người đứng ở hàng rào",
   "content": "Khu vườn nhỏ có hoa huệ, diên vĩ, mẫu đơn, hoa hồng tượng trưng cho đức hạnh của Đức Mẹ. Xa hơn, hai người đàn ông đội mũ khăn nhìn qua lỗ châu mai; có giả thuyết họ là van Eyck và một người phụ việc. Gần đó có hai con chim ác là và hai con công, những con chim thường được đặt đối lập nhau như thiện và ác."},
  {"code": "C8", "topic": "Không gian nhỏ hơn mình tưởng", "source": W, "keywords": ["không gian", "căn phòng", "khoảng cách", "sàn nhà", "chật"],
   "trigger_condition": "Hỏi căn phòng lớn hay nhỏ",
   "content": "So các ô gạch lát sàn với những chi tiết khác, người ta thấy các nhân vật chỉ cách hàng cột khoảng sáu bước chân (chưa tới 2 mét); Rolin có lẽ phải lách người mới ra được. Van Eyck khéo léo làm một không gian thật ra rất nhỏ mà vẫn thân mật, không ngột ngạt."},
  {"code": "C9", "topic": "Bảy mối tội đầu ẩn trong chi tiết", "source": W, "certainty": "contested", "keywords": ["phù điêu", "tội", "đầu sư tử", "con thỏ", "trên đầu rolin"],
   "trigger_condition": "Hỏi về những phù điêu phía trên người đàn ông",
   "content": "Có vẻ bảy mối tội đầu được rải trong các chi tiết. Phù điêu ngay trên đầu Rolin kể chuyện Adam và Eva bị đuổi khỏi Thiên Đàng (kiêu ngạo), Cain giết Abel (ghen tị), Noah say rượu (tham ăn); đầu sư tử trên đầu cột có thể là giận dữ, những con thỏ nhỏ dưới chân cột là dâm dục. Tất cả đều nằm ở phía Rolin, không có ở phía Đức Mẹ."},
  {"code": "C10", "topic": "Cuốn sách trước mặt Rolin", "source": W, "keywords": ["cuốn sách", "sách kinh", "chữ d", "cầu nguyện"],
   "trigger_condition": "Hỏi về cuốn sách trước mặt người đàn ông",
   "content": "Cuốn sách chép tay mở trước mặt Rolin có chữ D lớn, có lẽ là câu mở đầu giờ kinh sáng 'Lạy Chúa, xin mở môi con'. Đó là một cuốn Sách Giờ, loại sách kinh của giới quý tộc."},
  {"code": "C11", "topic": "Kiến trúc và hai thế giới", "source": W, "certainty": "contested", "keywords": ["kiến trúc", "romanesque", "jerusalem", "hai thế giới", "nhà thờ lớn"],
   "trigger_condition": "Hỏi về kiến trúc, ý nghĩa không gian",
   "content": "Hành lang được vẽ theo phong cách Romanesque cầu kỳ, khác với kiến trúc Gothic thời van Eyck. Nơi ấy có lẽ vừa là một tòa nhà tưởng tượng ở Autun, vừa là 'thành Jerusalem trên trời': hai nhân vật của hai thế giới, trong một không gian ghép cả hai. Bức tranh có thể liên quan tới việc con trai Rolin làm giám mục Autun năm 1436; bên phía Đức Mẹ có một nhà thờ lớn."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Người đàn ông quỳ là ai?",
                     "Phong cảnh phía xa là ở đâu?", "Có chi tiết nào bị giấu trong tranh không?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người đàn ông quỳ bên trái, người mẹ bế con bên phải, thiên thần trên cao, và phong cảnh xa qua vòm cửa. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Lộng lẫy, sang trọng", "Bạn thấy sự lộng lẫy ở khắp nơi: áo gấm, cột đá chạm trổ, sàn gạch hoa văn, thứ gì cũng quý giá.", q("Q1.1_A")),
   ("Chi tiết đến kinh ngạc", "Bạn bị cuốn vào độ chi tiết: từng viên gạch, từng cánh hoa, cả những người bé xíu ngoài xa đều được vẽ kỹ.", q("Q1.1_B")),
   ("Trang nghiêm", "Bạn cảm được vẻ trang nghiêm của một cuộc gặp: người quỳ chắp tay, người mẹ ngồi lặng, thiên thần trên cao.", q("Q1.1_C")),
   ("Muốn nhìn ra phong cảnh xa", "Bạn để mắt bị phong cảnh kéo đi: qua ba vòm cửa là dòng sông, thành phố và dãy núi xa tít.", q("Q1.1_D")),
   ("Hơi lạ vì hai người ngang hàng", "Bạn để ý người quỳ và người mẹ to ngang nhau, ngồi đối diện như hai người cùng một tầm.", q("Q1.1_E")),
   ("Yên tĩnh", "Bạn cảm thấy sự yên tĩnh: không ai nói, không ai cử động mạnh, cả căn phòng như nín lặng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự lộng lẫy hiện ra qua nhiều chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Áo gấm của người quỳ", "Bạn để ý áo gấm hoa văn vàng viền lông thú của người quỳ, một bộ đồ rất đắt tiền.", b("BRANCH_2A")),
   ("Vương miện thiên thần đội", "Bạn để ý chiếc vương miện vàng nạm ngọc trong tay thiên thần, lấp lánh trên đầu người mẹ.", b("BRANCH_2C")),
   ("Cột đá và sàn gạch", "Bạn thấy cột chạm trổ và sàn gạch hoa văn biến căn phòng thành một cung điện nhỏ.", b("BRANCH_2E"), CL),
   ("Áo choàng đỏ của người mẹ", "Bạn để ý tấm áo choàng đỏ của người mẹ trải rộng trên sàn thành nhiều nếp lớn.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm xem sự lộng lẫy ấy được dựng từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự chi tiết là dấu ấn của bức tranh này. Chỗ nào khiến bạn bất ngờ nhất?", [
   ("Thành phố xa xăm", "Bạn bất ngờ với thành phố xa xăm: có cầu, nhà thờ, thuyền và người đi lại bé xíu.", b("BRANCH_2D")),
   ("Đôi cánh thiên thần", "Bạn để ý đôi cánh thiên thần nhiều màu, từng sợi lông như của một con chim thật.", b("BRANCH_2C")),
   ("Gương mặt người quỳ", "Bạn để ý gương mặt người quỳ: từng nếp nhăn, cả chân râu lún phún được vẽ lại.", b("BRANCH_2A")),
   ("Hoa văn trên cột và sàn", "Bạn để ý những phù điêu nhỏ xíu trên đầu cột và từng viên gạch lát nhiều màu.", b("BRANCH_2E"), CL),
 ], fb="Sự tỉ mỉ ấy có lý do, và mình sẽ thấy ở những phần sau.", condition="Q1 == B"),
 "Q1.1_C": Q("Vẻ trang nghiêm thường đến từ dáng người và không gian. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người quỳ chắp tay", "Bạn thấy sự trang nghiêm ở người đàn ông quỳ, hai tay chắp trước một cuốn sách mở.", b("BRANCH_2A")),
   ("Em bé giơ tay ban phép", "Bạn thấy sự trang nghiêm ở em bé: một bàn tay nhỏ giơ lên ban phép, cử chỉ bé xíu mà như một nghi lễ.", b("BRANCH_2B")),
   ("Thiên thần đội vương miện", "Bạn thấy thiên thần đặt vương miện như một nghi thức đăng quang trên cao.", b("BRANCH_2C")),
   ("Không gian cột đá", "Bạn thấy hàng cột đá đứng như trong một nhà thờ, làm cả căn phòng trang trọng.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Phong cảnh qua vòm cửa kéo mắt ra rất xa. Bạn muốn nhìn kỹ phần nào?", [
   ("Dòng sông và cây cầu", "Bạn chọn dòng sông uốn lượn và cây cầu nối hai bờ, mình cùng nhìn ra xa nhé.", b("BRANCH_2D")),
   ("Khu vườn hoa gần", "Bạn chọn khu vườn nhỏ ngay ngoài hàng cột, nơi đầy hoa, mình cùng nhìn kỹ nhé.", b("BRANCH_2D")),
   ("Hai người nhỏ ở hàng rào", "Bạn chọn hai người bé xíu đứng ở bức tường thấp, quay lưng nhìn ra xa.", b("BRANCH_2D")),
   ("Dãy núi xa trong sương", "Bạn chọn dãy núi mờ trong sương ở cuối tầm mắt, nơi phong cảnh tan dần vào trời.", b("BRANCH_2E"), CL),
 ], fb="Phong cảnh xa là một thế giới riêng trong bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Người quỳ và người mẹ to ngang nhau, điều hiếm thấy thời ấy. Bạn muốn nhìn kỹ ai trước?", [
   ("Người quỳ", "Bạn chọn người quỳ, mình cùng nhìn người đàn ông ngồi ngang tầm với người mẹ nhé.", b("BRANCH_2A")),
   ("Người mẹ", "Bạn chọn người mẹ: mình cùng nhìn gần bà, tấm áo choàng đỏ và em bé đang ngồi trên đùi nhé.", b("BRANCH_2B")),
   ("Khoảng cách giữa hai người", "Bạn để ý khoảng giữa hai người: đúng chỗ ấy là vòm cửa giữa, mở ra dòng sông và thành phố xa.", b("BRANCH_2D")),
   ("Cách họ được sắp xếp", "Bạn muốn xem họ được sắp xếp thế nào, mình cùng lùi lại nhìn cả căn phòng nhé.", b("BRANCH_2E")),
 ], fb="Sự ngang hàng ấy là một trong những điều táo bạo nhất của bức tranh.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự yên tĩnh thường đến từ những điều rất nhỏ. Bạn thấy nó ở đâu?", [
   ("Người quỳ lặng im", "Bạn thấy sự yên tĩnh ở người quỳ: không nói, không cử động, chỉ chắp tay và nhìn về phía trước.", b("BRANCH_2A")),
   ("Người mẹ cúi mắt", "Bạn thấy sự yên tĩnh ở người mẹ: mắt cúi xuống, gương mặt dịu, như không nghe thấy gì ngoài kia.", b("BRANCH_2B")),
   ("Phong cảnh xa", "Bạn thấy thành phố xa xôi yên ả dưới ánh sáng đều, không có gì vội vã.", b("BRANCH_2D")),
   ("Ánh sáng dịu", "Bạn thấy ánh sáng nhẹ nhàng chiếu vào từ nhiều phía, không chỗ nào gắt.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người bên trái", "Bạn chọn người bên trái: mình cùng nhìn gần người đàn ông quỳ, áo gấm và đôi tay chắp của ông nhé.", b("BRANCH_2A")),
   ("Người bên phải", "Bạn chọn người bên phải: mình cùng nhìn gần người mẹ, áo choàng đỏ và em bé trên đùi nhé.", b("BRANCH_2B")),
   ("Phía trên cao", "Bạn chọn phía trên cao, mình cùng nhìn thiên thần và chiếc vương miện nhé.", b("BRANCH_2C")),
   ("Phía xa qua cửa", "Bạn chọn phía xa: mình cùng nhìn qua ba vòm cửa, ra khu vườn, dòng sông và thành phố nhé.", b("BRANCH_2D")),
   ("Không gian và ánh sáng", "Bạn muốn lùi lại một bước, mình cùng nhìn cả căn phòng và ánh sáng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người đàn ông quỳ bên trái nhé. Điều gì ở ông giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt cứng cỏi", "Bạn để ý gương mặt nhiều nếp nhăn, cằm vuông, ánh mắt kiên định không chớp.", q("Q2A.2_A")),
   ("Áo gấm lộng lẫy", "Bạn để ý áo gấm hoa văn vàng, viền lông thú dày, như khoác cả sự giàu có lên người.", q("Q2A.2_B")),
   ("Đôi tay chắp lại", "Bạn để ý hai bàn tay chắp trước ngực, đặt ngay trên chiếc bàn có cuốn sách.", q("Q2A.2_C")),
   ("Cuốn sách mở trước mặt", "Bạn để ý cuốn sách chép tay mở trên tấm vải, ngay trước mặt người quỳ.", q("Q2A.2_C")),
 ], fb="Người đàn ông quỳ là người đặt vẽ bức tranh."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt người đàn ông: nếp nhăn, cằm vuông, ánh mắt nhìn thẳng. Ông là người thế nào, theo bạn?", [
   ("Mạnh mẽ, quyết đoán", "Bạn thấy một gương mặt mạnh mẽ, quyết đoán, của người quen ra quyết định.", None),
   ("Nghiêm khắc", "Bạn thấy sự nghiêm khắc: đôi môi mím chặt, cằm vuông, những nếp nhăn sâu, không một nét mềm.", None),
   ("Thành kính", "Bạn thấy sự thành kính: ánh mắt chăm chú, đôi tay chắp trước ngực, như ông đang cầu nguyện.", None),
   ("Kiêu hãnh", "Bạn thấy vẻ kiêu hãnh của một người biết rõ giá trị và địa vị của mình.", None),
 ], fb="Van Eyck nổi tiếng với những gương mặt như thật, kể cả những nét không đẹp.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi người đàn ông là ai", "C1")),
 "Q2A.3_A": Q("Bạn thấy ánh mắt người đàn ông hướng về đâu?", [
   ("Nhìn thẳng vào người mẹ", "Bạn thấy ông nhìn thẳng vào người mẹ, một cái nhìn trực diện, không e dè.", None),
   ("Nhìn vào em bé", "Bạn thấy ông nhìn vào em bé: như đang chờ cử chỉ giơ tay của em hướng về phía mình.", None),
   ("Nhìn xa, như đang suy nghĩ", "Bạn thấy ông nhìn xa: ánh mắt như vượt qua người mẹ, chìm trong lời cầu nguyện của riêng ông.", None),
   ("Không nhìn ai cả", "Bạn thấy ánh mắt không dừng ở ai: như hướng vào bên trong, vào chính suy nghĩ của ông.", None),
 ], fb="Ánh mắt của người quỳ là chìa khóa để hiểu thái độ của ông.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho người đàn ông một từ, bạn chọn từ nào?", [
   ("Quyền lực", "Bạn chọn “quyền lực”, vì ông có dáng của người đã quen đứng trên người khác.", None),
   ("Sùng đạo", "Bạn chọn “sùng đạo”, vì đôi tay chắp và cuốn sách mở như một lời cầu nguyện thành tâm.", None),
   ("Tự tin", "Bạn chọn \"tự tin\": ông quỳ ngang tầm người mẹ, cùng một căn phòng, không cúi đầu né tránh.", None),
   ("Già dặn", "Bạn chọn “già dặn”, vì gương mặt ấy mang dấu vết của nhiều năm tháng.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn kỹ áo gấm của người đàn ông: hoa văn vàng, viền lông thú. Bộ áo ấy nói gì về ông?", [
   ("Ông rất giàu", "Bạn thấy sự giàu có: vải gấm dệt hoa văn vàng, viền lông thú dày, một bộ áo hẳn rất đắt.", None),
   ("Ông có địa vị cao", "Bạn thấy địa vị: áo gấm, viền lông, dáng quỳ thẳng, chỉ người rất có quyền mới mặc như vậy.", None),
   ("Ông muốn được nhìn thấy", "Bạn thấy ông mặc đẹp nhất để xuất hiện trong tranh, như muốn được nhìn thấy.", None),
 ], fb="Trang phục trong chân dung luôn là một lời tự giới thiệu.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Một người giàu có quỳ trước người mẹ và em bé. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Giàu mà vẫn khiêm nhường", "Bạn thấy giàu mà vẫn khiêm nhường: quyền lực cũng phải quỳ trước điều thiêng liêng.", None),
   ("Muốn khoe lòng mộ đạo", "Bạn thấy một mong muốn được nhìn thấy: quỳ cầu nguyện trong bộ áo đẹp nhất, để ai cũng biết lòng mộ đạo.", None),
   ("Một sự đối lập thú vị", "Bạn thấy một sự đối lập thú vị: sự sang trọng trần thế và điều thiêng liêng trong cùng một khung.", None),
 ], fb="Sự kết hợp giữa quyền lực và lòng mộ đạo là câu hỏi lớn của bức tranh.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết bức tranh có bị sửa không", b("BRANCH_3D"))),
 "Q2A.2_C": Q("Mình đã phóng to cuốn sách mở trước mặt ông trên màn hình rồi đó: chữ viết tay, có một chữ cái lớn trang trí. Bạn nghĩ đó là sách gì?", [
   ("Sách kinh", "Bạn đoán sách kinh: một cuốn sách mở trên bàn quỳ, hợp với đôi tay chắp lại của ông.", None),
   ("Sách quý", "Bạn đoán một cuốn sách quý: chữ chép tay, có chữ cái lớn tô màu, trang trí rất công phu.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao; giờ phóng to rồi, bạn thử tìm chữ cái lớn đầu trang nhé.", None),
 ], fb="Cuốn sách mở là manh mối về việc ông đang làm.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi về cuốn sách", "C10")),
 "Q2A.3_C": Q("Ông chắp tay, sách mở, nhưng mắt không nhìn sách. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Ông đang thấy một thị kiến", "Bạn đọc ra một thị kiến: như trong lúc cầu nguyện, người mẹ hiện ra ngay trước mắt ông.", b("BRANCH_3C")),
   ("Ông đã thuộc lời kinh", "Bạn nghĩ ông đã thuộc lời kinh: sách mở trước mặt, mà mắt ông đã hướng về phía người mẹ.", b("BRANCH_3A")),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ lại; bạn thử nhìn lại hướng mắt ông khi đi tiếp nhé.", b("BRANCH_3B")),
 ], fb="Có lẽ người mẹ không ngồi đó thật, mà hiện ra trong lời cầu nguyện."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người mẹ và em bé bên phải nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Em bé giơ tay", "Bạn để ý em bé: một bàn tay nhỏ giơ lên, hướng về phía người đàn ông đang quỳ đối diện.", q("Q2B.2_A")),
   ("Quả cầu trong tay em", "Bạn để ý quả cầu nhỏ có cây thánh giá trong tay em bé, lấp lánh như thủy tinh.", q("Q2B.2_A")),
   ("Áo choàng đỏ", "Bạn để ý tấm áo choàng đỏ: trải rộng xuống sàn thành nhiều nếp gấp, che kín chân người mẹ.", q("Q2B.2_B")),
   ("Gương mặt người mẹ", "Bạn để ý gương mặt người mẹ: mắt cúi xuống dịu dàng, tóc xõa dài trên vai.", q("Q2B.2_C")),
 ], fb="Người mẹ và em bé là nửa thiêng liêng của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn em bé: một tay giơ lên ban phép, một tay cầm quả cầu có thánh giá. Em bé trông thế nào?", [
   ("Như một vị vua nhỏ", "Bạn thấy một vị vua nhỏ: một tay cầm quả cầu có thánh giá, một tay giơ lên như ban lệnh.", None),
   ("Như một em bé bình thường", "Bạn thấy một em bé bình thường: thân hình mũm mĩm, ngồi trên đùi mẹ như mọi em bé khác.", None),
   ("Nghiêm trang lạ lùng", "Bạn thấy em bé nghiêm trang lạ lùng, ánh mắt và cử chỉ như của người lớn.", None),
 ], fb="Em bé vừa là trẻ con, vừa mang những dấu hiệu của quyền năng.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi em bé cầm gì", "C4")),
 "Q2B.3_A": Q("Em bé giơ tay về phía người đàn ông quỳ. Bạn cảm thấy cử chỉ ấy thế nào?", [
   ("Như ban phúc cho ông", "Bạn thấy một lời ban phúc: bàn tay nhỏ giơ lên hướng thẳng về người đang quỳ cầu nguyện.", None),
   ("Như đáp lại lời cầu nguyện", "Bạn thấy một lời đáp: người quỳ chắp tay cầu xin, em bé giơ tay như trả lời lại ông.", None),
   ("Như một nghi lễ", "Bạn thấy một nghi lễ: cử chỉ giơ tay trang trọng như trong nhà thờ, giữa một căn phòng tĩnh lặng.", None),
 ], fb="Cử chỉ của em bé nối hai nửa bức tranh với nhau.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Mình đã phóng to em bé và quả cầu trong tay em trên màn hình rồi đó. Nhìn gần, bạn thấy quả cầu được vẽ thế nào?", [
   ("Trong suốt như pha lê", "Bạn để ý ánh sáng xuyên qua quả cầu, như một khối pha lê trong lòng bàn tay nhỏ.", None),
   ("Có gì đó phản chiếu bên trong", "Bạn thấy những đốm sáng nhỏ trên mặt cầu, như có ô cửa hay ánh trời in vào đó.", None),
   ("Nặng so với tay em bé", "Bạn thấy quả cầu với cây thánh giá trên đỉnh như một vật quý quá lớn so với bàn tay mũm mĩm.", None),
   ("Mình chưa nhìn rõ", "Không sao, bạn thử nhìn chỗ quả cầu nằm trong lòng bàn tay trái của em bé nhé.", None),
 ], fb="Một vật nhỏ trong tay nhân vật có thể được vẽ kỹ tới mức tự nó thành một bức tranh.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Tấm áo choàng đỏ trải rộng trên sàn với nhiều nếp gấp. Bạn thấy họa sĩ vẽ tấm áo thế nào?", [
   ("Như thật", "Bạn thấy tấm áo như thật: từng nếp gấp có chỗ sáng chỗ tối, như có thể đưa tay chạm vào.", None),
   ("Như điêu khắc", "Bạn thấy tấm áo như điêu khắc: những nếp gấp cứng và sắc cạnh như được tạc từ đá.", None),
   ("Rất nặng", "Bạn thấy tấm áo rất nặng: dày, rộng, trải kín chân người mẹ và lan cả ra mặt sàn.", None),
 ], fb="Nếp gấp của áo là nơi họa sĩ khoe tài vẽ sáng tối.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Áo đỏ của người mẹ và áo gấm của người đàn ông, hai mảng màu lớn hai bên. Bạn thấy chúng cân nhau không?", [
   ("Cân nhau", "Bạn thấy hai bên cân nhau: mảng đỏ bên phải, mảng gấm tối bên trái giữ cho bức tranh không lệch.", None),
   ("Bên đỏ nổi hơn", "Bạn thấy bên đỏ nổi hơn: màu đỏ rộng và ấm kéo mắt mạnh hơn, nên người mẹ nổi bật hơn.", None),
   ("Bên gấm nổi hơn", "Bạn thấy bên gấm nổi hơn: hoa văn vàng lấp lánh làm người quỳ bên trái hút mắt hơn.", None),
 ], fb="Màu sắc hai bên làm hai nhân vật cân bằng như hai đĩa cân.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử nhìn gương mặt người mẹ: mắt cúi xuống, nét mặt dịu dàng. Bà đang nhìn ai?", [
   ("Nhìn em bé", "Bạn thấy bà nhìn em bé: mi mắt cúi xuống, ánh nhìn dừng ở đứa con đang ngồi trên đùi.", None),
   ("Không nhìn ai", "Bạn thấy bà không nhìn ai: mắt cúi mà không dừng ở đâu, như đang chìm trong suy nghĩ.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mí mắt bà rồi lần theo hướng nó cúi xuống nhé.", None),
   ("Nhìn cuốn sách của người đàn ông", "Bạn có một cách đọc thú vị: ánh mắt bà hướng xuống phía trước, về cuốn sách của người quỳ.", None),
 ], fb="Người mẹ không nhìn người đàn ông, một chi tiết đáng để ý.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Người đàn ông nhìn người mẹ, nhưng người mẹ không nhìn lại ông. Bạn thấy điều ấy nói gì?", [
   ("Bà ở một thế giới khác", "Bạn thấy bà như ở một thế giới khác: ngồi rất gần người quỳ mà không hề nhìn lại ông.", None),
   ("Bà khiêm nhường", "Bạn thấy sự khiêm nhường: được ngắm nhìn, được đội vương miện, mà bà vẫn cúi mắt xuống.", None),
   ("Ông là người đang nhìn thấy thị kiến", "Bạn đọc ra một thị kiến: có lẽ chỉ ông thấy bà, còn bà không thấy ông.", None),
 ], fb="Một ánh nhìn không được đáp lại có thể kể cả một câu chuyện.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn lên thiên thần đang bay phía trên người mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Vật vàng trong tay thiên thần", "Bạn để ý thiên thần đang nâng một chiếc vương miện vàng phía trên đầu người mẹ.", q("Q2C.2_A")),
   ("Đôi cánh nhiều màu", "Bạn để ý đôi cánh: nhiều màu, có những đốm tròn như lông đuôi chim công.", q("Q2C.2_B")),
   ("Thiên thần lơ lửng", "Bạn để ý thiên thần không có chỗ đứng, chỉ lơ lửng giữa không trung.", q("Q2C.2_B")),
   ("Gương mặt thiên thần", "Bạn để ý gương mặt thiên thần: trẻ, tóc xoăn, cúi nhìn xuống người mẹ ngay bên dưới.", q("Q2C.2_C")),
 ], fb="Thiên thần là người nối người mẹ với thế giới trên cao."),
 "Q2C.2_A": Q("Mình đã phóng to chiếc vương miện trên màn hình rồi đó: vàng, ngọc, những đường chạm nhỏ. Bạn thấy họa sĩ vẽ nó thế nào?", [
   ("Như thật", "Bạn thấy độ bóng của vàng như có thật, phản chiếu ánh sáng từ căn phòng.", None),
   ("Lộng lẫy", "Bạn thấy sự lộng lẫy: vàng, ngọc, những đường chạm nhỏ, một chiếc vương miện xứng với nữ hoàng.", None),
   ("Mình chưa phóng to", "Không sao, giờ đã phóng to trên màn hình, bạn thử nhìn những viên ngọc trên vành vương miện nhé.", None),
 ], fb="Chiếc vương miện là một trong những chi tiết tỉ mỉ nhất bức tranh.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Thiên thần đặt vương miện lên đầu người mẹ. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Bà được tôn làm nữ hoàng", "Bạn đọc ra một lễ đăng quang: thiên thần nâng vương miện ngay trên đầu người mẹ.", None),
   ("Bà được tôn vinh", "Bạn đọc ra một sự tôn vinh: vương miện đến từ trên cao, do một sinh vật có cánh mang tới.", None),
   ("Người quỳ được chứng kiến", "Bạn thấy người quỳ được chứng kiến: ông ngồi ngay đó, nhìn thấy khoảnh khắc vương miện hạ xuống.", None),
 ], fb="Cử chỉ đội vương miện biến khoảnh khắc thành một nghi lễ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi thiên thần đang làm gì", "C2")),
 "Q2C.2_B": Q("Thiên thần lơ lửng không có chỗ đứng, đôi cánh nhiều màu. Bạn thấy hình ảnh ấy thế nào?", [
   ("Nhẹ nhàng", "Bạn thấy sự nhẹ nhàng: thiên thần lơ lửng không chỗ đứng, như không có trọng lượng.", None),
   ("Kỳ diệu", "Bạn thấy điều kỳ diệu: một sinh vật có cánh nhiều màu, đến từ một thế giới khác.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ: một nhân vật bay lơ lửng giữa một căn phòng có sàn gạch, cột đá rất thật.", None),
 ], fb="Thiên thần là chi tiết siêu nhiên duy nhất trong một căn phòng rất thật.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Mọi thứ trong phòng đều rất thật, chỉ có thiên thần là bay. Bạn thấy điều ấy làm gì cho bức tranh?", [
   ("Nhắc rằng đây không phải cảnh thường", "Bạn thấy thiên thần bay là dấu hiệu đây không phải cảnh thường, mà như một thị kiến.", None),
   ("Thêm phép màu", "Bạn thấy thiên thần thêm phép màu: giữa sàn gạch, cột đá, cửa sổ rất thật, có một sinh vật đang bay.", None),
   ("Không thay đổi nhiều", "Bạn thấy thiên thần hòa vào không gian: bay trên đầu người mẹ tự nhiên như mọi thứ khác trong phòng.", None),
 ], fb="Một chi tiết siêu nhiên giữa cảnh thật là cách nói đây là khoảnh khắc đặc biệt.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Thiên thần bay rất gần người mẹ nhưng xa người đàn ông. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Thiên thần thuộc về phía thiêng liêng", "Bạn thấy thiên thần thuộc về phía thiêng liêng, đứng về phía người mẹ.", None),
   ("Người đàn ông vẫn ở thế giới trần tục", "Bạn thấy người quỳ vẫn ở thế giới trần tục, không có thiên thần nào bên ông.", None),
   ("Chỉ là bố cục", "Bạn thấy đó là cách sắp xếp cho cân: thiên thần lấp khoảng trống phía trên bên phải.", None),
   ("Mình chưa để ý khoảng cách ấy", "Chưa để ý cũng không sao: bạn thử so khoảng cách từ thiên thần tới người mẹ và tới người quỳ nhé.", None),
 ], fb="Vị trí của thiên thần chia bức tranh thành hai phía rõ rệt.", d=q("Q2C.3_C"),
    **cond("Người dùng muốn biết ý nghĩa hai phía", b("BRANCH_3D"))),
 "Q2C.3_C": Q("Mình đã phóng to đôi cánh thiên thần trên màn hình rồi đó. Nhìn gần, bạn thấy những màu nào trên đôi cánh?", [
   ("Đỏ, vàng và xanh như cầu vồng", "Bạn thấy đôi cánh chuyển màu từ đỏ sang vàng rồi xanh, rực rỡ nhất căn phòng.", None),
   ("Những đốm tròn như lông công", "Bạn để ý những đốm tròn trên lông cánh, như những con mắt trên đuôi chim công.", None),
   ("Màu sẫm dần về phía mép", "Bạn để ý màu cánh sẫm dần ra phía ngoài, làm đôi cánh như có chiều dày.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn từ chỗ cánh mọc ở vai ra tới mép lông ngoài cùng nhé.", None),
 ], fb="Đôi cánh là chỗ màu sắc rực rỡ nhất, như đến từ một thế giới khác căn phòng đá.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn qua ba vòm cửa ra phong cảnh phía xa nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Khu vườn hoa gần", "Bạn để ý khu vườn: một vườn nhỏ đầy hoa ngay ngoài hàng cột, sau lưng người mẹ.", q("Q2D.2_A")),
   ("Hai người nhỏ ở bức tường", "Bạn để ý hai người bé xíu đứng nhìn ra qua bức tường thấp có lỗ châu mai.", q("Q2D.2_B")),
   ("Dòng sông và cây cầu", "Bạn để ý dòng sông: chảy xa giữa hai bờ nhà cửa, có cây cầu với tháp nối hai bên.", q("Q2D.2_C")),
   ("Những con chim", "Bạn để ý những con chim: vài con trong vườn, có cả những con công đi giữa hoa.", q("Q2D.2_A")),
 ], fb="Phong cảnh qua vòm cửa là một thế giới thu nhỏ đầy chi tiết."),
 "Q2D.2_A": Q("Bạn thử nhìn khu vườn nhỏ ngay ngoài hàng cột: có hoa huệ, hoa hồng, và vài con chim. Khu vườn cho bạn cảm giác gì?", [
   ("Bình yên", "Bạn thấy một góc vườn yên tĩnh, kín đáo, nằm giữa căn phòng và thế giới bên ngoài.", None),
   ("Thuần khiết", "Bạn thấy sự thuần khiết: những bông hoa trắng, những luống hoa gọn gàng, rất trong sạch.", None),
   ("Như thiên đường", "Bạn thấy một thiên đường nhỏ: hoa, chim công, lối đi, một khu vườn hoàn hảo sau hàng cột.", None),
 ], fb="Khu vườn là cầu nối giữa căn phòng và thế giới bên ngoài.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về hoa và chim trong vườn", "C7")),
 "Q2D.3_A": Q("Khu vườn nằm ngay sau người mẹ hơn là sau người đàn ông. Bạn thấy điều ấy có ý nghĩa không?", [
   ("Khu vườn thuộc về người mẹ", "Bạn thấy khu vườn như thuộc về người mẹ, những bông hoa như kể về bà.", None),
   ("Chỉ là tình cờ", "Bạn thấy đó là tình cờ: khu vườn trải ngang phía sau, không thuộc riêng về người nào.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao: bạn thử nhìn lại phía sau lưng người mẹ, rồi phía sau lưng người quỳ nhé.", None),
   ("Khu vườn nối cả hai người", "Bạn có một cách nhìn hay: khu vườn là chỗ hai thế giới gần nhau nhất.", None),
 ], fb="Vị trí của từng chi tiết thường được tính toán rất kỹ.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử tìm hai người nhỏ đứng ở bức tường thấp, quay lưng lại phía mình. Họ đang làm gì?", [
   ("Ngắm phong cảnh", "Bạn thấy hai người như đang ngắm dòng sông, quay lưng lại với căn phòng.", None),
   ("Canh gác", "Bạn thấy hai người như những người lính đang canh gác bên bức tường.", None),
   ("Mình không tìm thấy", "Không sao, hai người rất nhỏ: bạn thử nhìn ngay sau khu vườn, giữa hai cột ở giữa nhé.", None),
 ], fb="Hai người nhỏ là một bí ẩn được bàn luận nhiều.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Có người cho rằng một trong hai người nhỏ chính là họa sĩ. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Bạn thấy thú vị khi người vẽ có thể tự đặt mình vào tranh như một người ngắm cảnh.", None),
   ("Khó tin", "Bạn giữ sự thận trọng: ý tưởng thú vị, nhưng trên tranh không có gì cho biết chắc người ấy là ai.", None),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm: mình cùng giữ câu hỏi ấy, phần câu chuyện phía sau sẽ quay lại nhé.", None),
 ], fb="Họa sĩ tự giấu mình trong tranh là một trò chơi thú vị thời ấy.", d=q("Q2D.4_B"),
    **cond("Người dùng muốn biết thêm về hai người nhỏ", b("BRANCH_3D"))),
 "Q2D.4_B": Q("Mình đã phóng to hai người nhỏ đứng ở bức tường thấp trên màn hình rồi đó. Nhìn gần, bạn thấy hai người ấy giống hay khác nhau thế nào?", [
   ("Một người đội mũ đỏ nổi bật", "Bạn để ý chiếc khăn đỏ trên đầu một người, mảng màu nhỏ mà rất dễ thấy giữa phong cảnh.", None),
   ("Một người ghé nhìn qua tường", "Bạn thấy một người cúi về phía bức tường, như đang nhìn xuống dòng sông bên dưới.", None),
   ("Giống hai người bạn đi dạo", "Bạn đọc họ như hai người đứng cạnh nhau ngắm cảnh, thong thả và tò mò.", None),
   ("Mình không chắc", "Không sao, hai người rất nhỏ: bạn thử nhìn màu áo, chiếc mũ và dáng đứng của từng người nhé.", None),
 ], fb="Hai nhân vật bé xíu quay lưng cũng có thể mang một câu chuyện riêng.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Mình đã phóng to dòng sông phía xa trên màn hình rồi đó: có cây cầu, thuyền, nhà cửa, người đi lại bé xíu. Bạn thấy họa sĩ vẽ thế nào?", [
   ("Tỉ mỉ như kính lúp", "Bạn thấy sự tỉ mỉ: thuyền, người, nhà cửa bé xíu mà vẫn rõ ràng, như nhìn qua kính lúp.", None),
   ("Như một thế giới thật", "Bạn thấy một thế giới thật: người qua cầu, thuyền trên sông, cả một thành phố đang sống ở xa.", None),
   ("Mình chưa phóng to", "Không sao, giờ đã phóng to trên màn hình, bạn thử tìm cây cầu và những chiếc thuyền nhé.", None),
 ], fb="Phong cảnh xa là nơi van Eyck khoe độ chi tiết đáng kinh ngạc của mình.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi thành phố là đâu", "C6")),
 "Q2D.3_C": Q("Dòng sông chia thành phố thành hai bờ: một bờ phía người đàn ông, một bờ phía người mẹ. Bạn thấy điều đó gợi gì?", [
   ("Hai thế giới", "Bạn đọc ra hai thế giới: một bờ phía người quỳ, một bờ phía người mẹ.", None),
   ("Cây cầu nối hai bờ", "Bạn thấy cây cầu nối hai bờ: một sợi dây nối bờ phía người quỳ với bờ phía người mẹ.", None),
   ("Chỉ là phong cảnh", "Bạn nhìn đó như một thành phố bên sông bình thường, rất đẹp và yên bình.", None),
 ], fb="Dòng sông ở giữa tranh có thể là một đường ranh giới.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn không gian căn phòng nhé. Bạn thấy căn phòng rộng hay hẹp?", [
   ("Rộng, vì nhìn ra rất xa", "Bạn thấy căn phòng rộng: qua vòm cửa mắt đi rất xa, nên căn phòng như mở ra vô tận.", None),
   ("Hẹp, mọi người ngồi sát cột", "Bạn để ý các nhân vật ngồi rất gần hàng cột, căn phòng hẹp hơn mình tưởng.", None),
   ("Vừa phải, ấm cúng", "Bạn thấy căn phòng vừa phải: hai người ngồi gần nhau, hàng cột sát sau lưng, một không gian thân mật.", None),
   ("Mình không chắc", "Không chắc cũng không sao: bạn thử đếm các ô gạch giữa người quỳ và hàng cột phía sau nhé.", None),
 ], fb="Không gian trong tranh van Eyck thường nhỏ hơn mình tưởng.", d=q("Q2E.2"),
    **trig("Người dùng hỏi căn phòng lớn hay nhỏ", "C8")),
 "Q2E.2": Q("Mình đã phóng to phần đầu cột và dải chạm khắc phía trên người đàn ông trên màn hình rồi đó. Bạn thấy những hình chạm nhỏ ấy kể chuyện gì?", [
   ("Những câu chuyện trong Kinh Thánh", "Bạn đoán đó là những câu chuyện trong sách thánh, những cảnh nhỏ như trong sách cổ.", None),
   ("Những cảnh không vui", "Bạn thấy những cảnh nhỏ ấy có vẻ không vui, như kể về những lỗi lầm.", None),
   ("Mình không nhìn rõ", "Không sao, phù điêu rất nhỏ; bạn thử phóng to phía trên đầu người đàn ông nhé.", None),
 ], fb="Phù điêu nhỏ trên đầu người đàn ông có thể là một lời nhắc kín đáo.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về phù điêu", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hai nhân vật hai bên, chỉ để lại ba vòm cửa và phong cảnh ở giữa trên màn hình. Khi không còn người, căn phòng có vẻ rộng hay hẹp?", [
   ("Rộng hơn hẳn", "Bạn thấy không còn hai khối người to lớn, ba vòm cửa mở rộng ra như một hành lang thoáng.", None),
   ("Vẫn hẹp, cột rất gần", "Bạn để ý những cây cột vẫn đứng sát nhau: dù không còn người, căn phòng thật ra khá nhỏ.", None),
   ("Mắt chỉ muốn nhìn ra xa", "Bạn thấy không còn ai giữ mắt lại, phong cảnh kéo ánh nhìn đi thẳng ra dòng sông.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn khoảng sàn giữa các cột rồi nhìn ra phong cảnh, so khoảng cách nhé.", None),
 ], fb="Che hai nhân vật đi giúp mình thấy căn phòng và phong cảnh được dựng như thế nào.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi ánh sáng chiếu vào căn phòng. Theo bạn, ánh sáng từ đâu tới?", [
   ("Từ các vòm cửa phía sau", "Bạn thấy ánh sáng từ phía sau: ánh ngày tràn vào qua ba vòm cửa, làm phong cảnh sáng lên.", q("Q2E.3_A")),
   ("Từ cửa sổ hai bên", "Bạn thấy ánh sáng từ hai bên: những cửa sổ hai bên căn phòng rọi lên áo gấm và áo đỏ.", q("Q2E.3_A")),
   ("Từ nhiều phía cùng lúc", "Bạn để ý ánh sáng như đến từ nhiều nguồn cùng lúc, trước, sau và hai bên.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nhìn sàn nhà xem chỗ nào sáng nhất nhé.", q("Q2E.3_C")),
 ], fb="Tìm nguồn sáng giúp hiểu không gian được dựng thế nào.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu vào từ phía sau làm phong cảnh xa sáng hơn căn phòng. Bạn thấy điều đó gợi gì?", [
   ("Thế giới ngoài kia rộng mở", "Bạn thấy thế giới ngoài kia rộng mở: sáng sủa, xa tít, khác hẳn căn phòng bên trong.", None),
   ("Căn phòng ấm cúng", "Bạn thấy căn phòng ấm cúng: bên trong mờ hơn, kín đáo hơn so với phong cảnh sáng ngoài kia.", None),
   ("Mắt bị kéo ra ngoài", "Bạn thấy mắt bị kéo ra ngoài: khoảng sáng xa qua vòm cửa giữa hút ánh nhìn ra phong cảnh.", None),
 ], fb="Ánh sáng phía sau là lời mời nhìn ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Ánh sáng từ nhiều phía làm mọi chi tiết đều rõ. Bạn thấy điều đó giúp gì cho bức tranh?", [
   ("Mọi thứ đều rõ ràng", "Bạn thấy mọi thứ đều rõ: không chỗ nào chìm hẳn trong bóng, từ hoa văn áo tới gạch lát sàn.", None),
   ("Rất thật", "Bạn thấy rất thật: ánh sáng như ban ngày rọi vào một căn phòng có thật.", None),
   ("Hơi phẳng", "Bạn thấy hơi phẳng: ít bóng sâu, mọi thứ rõ đều nhau nên có vẻ phẳng hơn.", None),
 ], fb="Ánh sáng nhiều nguồn là một kỹ thuật đặc trưng của van Eyck.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn sàn nhà: gạch lát hoa văn nhiều màu, nhỏ dần về phía xa. Bạn thấy sàn nhà làm gì cho căn phòng?", [
   ("Tạo chiều sâu", "Bạn thấy chiều sâu: những ô gạch nhỏ dần về phía hàng cột làm căn phòng như sâu hơn.", None),
   ("Tạo sự sang trọng", "Bạn thấy sự sang trọng: gạch lát hoa văn nhiều màu như sàn trong một cung điện.", None),
   ("Giúp đo khoảng cách", "Bạn thấy một thước đo: đếm các ô gạch có thể biết các nhân vật đứng xa gần thế nào.", None),
 ], fb="Sàn gạch là một công cụ thầm lặng của phối cảnh.", d=q("Q2E.4")),
 "Q2E.4": Q("Từ căn phòng gần, qua khu vườn, tới thành phố và dãy núi xa trong sương. Bạn thấy mắt mình đi bao xa trong bức tranh?", [
   ("Rất xa, như vô tận", "Bạn thấy mắt đi rất xa: từ căn phòng qua vườn tới dãy núi, như một cửa sổ mở ra cả thế giới.", None),
   ("Xa nhưng vẫn có điểm dừng", "Bạn thấy mắt có điểm dừng: dãy núi mờ trong sương ở cuối cùng là nơi ánh nhìn dừng lại.", None),
   ("Mình thích ở lại căn phòng hơn", "Bạn thích ở lại căn phòng: áo gấm, sàn gạch, những con người gần gũi hơn phong cảnh xa.", None),
 ], fb="Chiều sâu ấy là một trong những thành tựu nổi bật của hội họa Hà Lan sơ kỳ.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người đàn ông nhìn người mẹ, người mẹ không nhìn lại. Bạn thấy hai người có thật sự gặp nhau không?",
   "Nếu người đàn ông nhỏ hơn hẳn người mẹ như trong nhiều tranh cũ, bạn nghĩ cảm giác bức tranh sẽ thay đổi ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Sau lưng người đàn ông là một bờ thành phố, sau lưng người mẹ là bờ kia. Bạn thấy mỗi người thuộc về bờ nào?",
   "Nếu phía sau người đàn ông là một bức tường kín thay vì phong cảnh, bạn nghĩ ông sẽ trông thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Thiên thần đội vương miện cho người mẹ, em bé ban phép cho người đàn ông. Bạn thấy hai cử chỉ ấy nối nhau thế nào?",
   "Nếu không có thiên thần, bạn nghĩ người mẹ có còn trông như một nữ hoàng không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Thiên thần bay trên cao, hai người nhỏ đứng ở bức tường xa. Bạn thấy bức tranh có mấy tầng không gian?",
   "Nếu hai người nhỏ quay lại nhìn vào căn phòng, bạn nghĩ họ sẽ thấy gì?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Những phù điêu nhỏ nằm ngay trên đầu người đàn ông. Bạn thấy chúng như một lời nhắc dành cho ai?",
   "Nếu các phù điêu ấy nằm phía trên người mẹ, bạn nghĩ ý nghĩa có thay đổi không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Căn phòng nhỏ mà phong cảnh lại rộng mênh mông. Bạn thấy sự đối lập ấy làm gì cho người xem?",
   "Nếu các vòm cửa bị đóng lại, bạn nghĩ căn phòng sẽ trở nên thế nào?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, người đàn ông quỳ đang mang thái độ gì?", [
   ("Thành kính", "Bạn thấy sự thành kính: ông chắp tay, quỳ gối, sách kinh mở trước mặt, chăm chú cầu nguyện.", q("Q3A.2_A")),
   ("Tự tin", "Bạn thấy sự tự tin: ông quỳ ngang tầm với người mẹ trong cùng một căn phòng, không cúi đầu.", q("Q3A.2_B")),
   ("Kiêu hãnh", "Bạn thấy sự kiêu hãnh: ông khoác bộ áo đẹp nhất, nhìn thẳng, chiếm trọn một nửa bức tranh.", q("Q3A.2_C")),
   ("Mong được tha thứ", "Bạn thấy một lời xin tha thứ: dáng quỳ, đôi tay chắp, như ông đang cầu xin điều gì cho mình.", q("Q3A.2_D")),
   ("Nhiều thái độ cùng lúc", "Bạn thấy nhiều thái độ cùng lúc: tay chắp thành kính mà dáng quỳ vẫn thẳng và đầy tự tin.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những con người cần thời gian để đọc ra.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự thành kính hiện rõ nhất ở đâu?", [
   ("Ở đôi tay chắp", "Bạn chọn đôi tay chắp: cử chỉ cầu nguyện rõ nhất, đặt ngay trước ngực ông.", None),
   ("Ở cuốn sách kinh", "Bạn chọn cuốn sách kinh: mở sẵn trên bàn quỳ, như ông vừa đọc xong một lời cầu.", None),
   ("Ở dáng quỳ", "Bạn chọn dáng quỳ: hai đầu gối chạm đất trước người mẹ, dấu hiệu của sự khiêm nhường.", None),
 ], fb="Sự thành kính có thể đọc qua đôi tay, đồ vật và dáng người.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tự tin của ông đến từ đâu, theo bạn?", [
   ("Từ quyền lực", "Bạn thấy sự tự tin đến từ quyền lực của một người quen đứng trên người khác.", None),
   ("Từ sự giàu có", "Bạn thấy sự tự tin đến từ sự giàu có, đủ để đặt vẽ một bức tranh như vậy.", None),
   ("Từ đức tin", "Bạn thấy sự tự tin đến từ đức tin: như ông tin chắc mình đang được em bé chúc phúc.", None),
 ], fb="Sự tự tin trước điều thiêng liêng là điều khiến bức tranh táo bạo.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao ông ngang hàng Đức Mẹ", "C3")),
 "Q3A.2_C": Q("Sự kiêu hãnh của ông có thể là một điều tốt hay không, theo bạn?", [
   ("Có thể là lòng tự trọng", "Bạn thấy đó có thể là lòng tự trọng: biết giá trị của mình không phải là xấu.", None),
   ("Có thể là kiêu ngạo", "Bạn thấy đó có thể là kiêu ngạo: ngồi ngang tầm người thánh có thể là quá đà.", None),
   ("Bức tranh đã nhắc ông", "Bạn để ý những chi tiết nhỏ quanh ông như một lời nhắc về sự khiêm nhường.", None),
 ], fb="Bức tranh có thể vừa tôn vinh vừa nhắc nhở người đặt vẽ.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự kiêu hãnh ấy rõ hơn. Đó là chi tiết nào?", [
   ("Áo gấm lộng lẫy", "Bạn chọn áo gấm: hoa văn vàng, viền lông dày, một bộ áo được chọn để khoe sự giàu có.", q("Q3A.4")),
   ("Ánh mắt nhìn thẳng", "Bạn chọn ánh mắt nhìn thẳng: ông không cúi xuống trước người mẹ, mà nhìn ngang tầm.", q("Q3A.4")),
   ("Những phù điêu trên đầu ông", "Bạn chọn những phù điêu trên đầu ông, như đang nói điều gì về ông; mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một thái độ thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu ông đang cầu xin, bạn nghĩ ông cầu xin điều gì?", [
   ("Sự tha thứ", "Bạn nghĩ ông cầu xin sự tha thứ, vì một người quyền lực hẳn có nhiều điều cần được tha thứ.", None),
   ("Sự che chở", "Bạn nghĩ ông cầu sự che chở: cho gia đình và cho thành phố trải dài bên dòng sông phía sau.", None),
   ("Một chỗ ở thiên đường", "Bạn nghĩ ông cầu một chỗ cho linh hồn mình: một mong ước của người đã có hết mọi thứ trên đời.", None),
 ], fb="Đoán lời cầu nguyện là cách bước vào nội tâm nhân vật.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Vừa thành kính vừa tự tin, bạn thấy hai thái độ ấy có mâu thuẫn không?", [
   ("Có, hơi mâu thuẫn", "Bạn thấy hai thái độ hơi mâu thuẫn, vì khiêm nhường và tự tin khó ở chung.", None),
   ("Không, chúng bổ sung nhau", "Bạn thấy chúng bổ sung nhau: một người có thể tự tin mà vẫn sùng đạo.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao: thành kính và tự tin có thể cùng nằm trên một người, câu hỏi còn mở.", None),
 ], fb="Những thái độ trái ngược trong một người làm chân dung trở nên sâu sắc.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên thái độ cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người đàn ông", "Bạn muốn nhìn lại người đàn ông: gương mặt và đôi tay chắp của ông vẫn còn nhiều điều để nhìn.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu một con người phức tạp như vậy.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người quỳ và người xem", "Bạn chọn người quỳ và người xem: mình cùng nghĩ xem bạn đang đứng ở đâu trong căn phòng ấy nhé.", b("BRANCH_3B")),
   ("Hai bên một dòng sông", "Bạn chọn hai bên một dòng sông: mình cùng nghĩ về hai thế giới ở hai nửa bức tranh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một mong ước. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Mong ước được chúc phúc", "Bạn thấy một mong ước được chúc phúc: người quỳ cầu nguyện, em bé giơ tay, khoảnh khắc được giữ lại.", None),
   ("Quyền lực của một người", "Bạn thấy bức tranh giữ lại quyền lực của một người muốn được nhớ tới.", None),
   ("Một thế giới hoàn hảo", "Bạn thấy bức tranh giữ lại một thế giới hoàn hảo, nơi trần thế và thiêng liêng gặp nhau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người đặt vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì sự sang trọng và trang nghiêm khá rõ.", None),
   ("Có lẽ khác", "Bạn nghĩ mỗi người sẽ thấy khác: người thấy lòng mộ đạo, người thấy sự khoe khoang.", None),
   ("Tùy họ có thấy các chi tiết nhỏ", "Bạn để ý những chi tiết nhỏ có thể thay đổi cả cách hiểu, tùy người xem có thấy chúng không.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người đàn ông quỳ bên trái, người mẹ bên phải, và bạn đứng phía trước. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một nhân chứng", "Bạn thấy mình là nhân chứng: đứng phía trước, xem cuộc gặp giữa người quỳ và người mẹ diễn ra.", q("Q3B.2_A")),
   ("Người đứng sau lưng người quỳ", "Bạn thấy mình đứng sau lưng người quỳ: như cũng đang quỳ cùng ông, nhìn về phía người mẹ.", q("Q3B.2_B")),
   ("Người ngoài cuộc", "Bạn thấy mình là người ngoài cuộc: không ai trong phòng quay ra nhìn về phía mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là nhân chứng, bạn nghĩ mình được phép thấy điều mà người khác không thấy không?", [
   ("Có, như một thị kiến được chia sẻ", "Bạn thấy người xem được nhìn thấy điều mà chỉ người quỳ thấy, như một thị kiến được chia sẻ.", None),
   ("Không, mình chỉ là người xem tranh", "Bạn thấy mình chỉ là người xem tranh: đứng trước một căn phòng đẹp, không được mời bước vào.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử nhớ lại ánh mắt của người quỳ nhé.", None),
 ], fb="Được làm nhân chứng của một khoảnh khắc riêng tư là một trải nghiệm đặc biệt.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bức tranh có lẽ được treo cạnh chỗ ngồi của chính người đàn ông trong nhà nguyện. Bạn nghĩ ông cảm thấy thế nào khi nhìn bức tranh?", [
   ("Như được thấy mình bên Đức Mẹ", "Bạn nghĩ ông như được thấy chính mình bên người mẹ, trong một khoảnh khắc thiêng liêng.", None),
   ("Như được nhắc phải cầu nguyện", "Bạn nghĩ bức tranh nhắc ông cầu nguyện: mỗi lần nhìn, ông lại thấy chính mình đang quỳ.", None),
   ("Hài lòng", "Bạn nghĩ ông hài lòng: một bức tranh đẹp có hình ông quỳ ngang hàng với người mẹ.", None),
 ], fb="Nghĩ về người đặt vẽ nhìn bức tranh giúp hiểu nó được làm ra để làm gì.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Không ai trong tranh nhìn ra phía bạn. Bạn cảm thấy thế nào?", [
   ("Tự do quan sát", "Bạn thấy mình được tự do quan sát: không bị ai nhìn lại, mình ngắm từng chi tiết bao lâu cũng được.", None),
   ("Hơi xa cách", "Bạn thấy hơi xa cách: mọi người trong phòng đều hướng vào nhau, như mình không được mời vào.", None),
   ("Như đang nhìn trộm", "Bạn thấy như đang nhìn trộm: một khoảnh khắc cầu nguyện riêng tư mà mình vô tình thấy.", None),
   ("Bình thường", "Bạn thấy điều ấy tự nhiên: trong một cảnh cầu nguyện, không ai cần quay ra nhìn người ngoài.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người đàn ông có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn tôi được chúc phúc", "Bạn nghe ông nói “hãy nhìn tôi được chúc phúc”, một lời khoe kín đáo.", None),
   ("Hãy cầu nguyện cùng tôi", "Bạn nghe ông nói “hãy cầu nguyện cùng tôi”, một lời mời người xem cùng quỳ.", None),
   ("Mình không đoán được", "Một gương mặt cứng cỏi như vậy quả thật khó đoán lời, và có lẽ ông không quen nói nhiều.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng chính bạn quỳ ở chỗ của người đàn ông. Bức tranh khi ấy sẽ có ý nghĩa thế nào với bạn?", [
   ("Một khoảnh khắc rất riêng", "Bạn thấy đó sẽ là một khoảnh khắc rất riêng, như được gặp điều thiêng liêng nhất.", None),
   ("Hơi ngại", "Bạn thấy hơi ngại, vì ngồi ngang tầm với người thánh là điều khó tưởng tượng.", None),
   ("Mình sẽ cầu xin điều khác", "Bạn thấy mình sẽ mang theo một lời cầu riêng, khác với lời cầu của ông.", None),
 ], fb="Đặt mình vào chỗ nhân vật là cách hiểu bức tranh từ bên trong.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía người đàn ông có những phù điêu về lỗi lầm, phía người mẹ có thiên thần và khu vườn. Bạn thấy bức tranh chia làm hai thế giới thế nào?", [
   ("Trần thế và thiêng liêng", "Bạn thấy hai thế giới: bên trái là con người, bên phải là thánh thần.", q("Q3C.2_A")),
   ("Lỗi lầm và ân sủng", "Bạn thấy lỗi lầm và ân sủng: phía người quỳ là những phù điêu nhắc lỗi lầm, phía người mẹ là sự chúc phúc.", q("Q3C.2_B")),
   ("Hai bờ của một dòng sông", "Bạn thấy hai bờ một dòng sông: dòng sông xa chạy ngay giữa, như đường ranh chia hai bên.", q("Q3C.2_C")),
 ], fb="Bức tranh như một cán cân với hai đĩa cân rất khác nhau.", **trig("Người dùng hỏi về hai thế giới", "C11")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn đứng trước một điều lớn lao hơn mình, như một nơi thiêng liêng, cảm giác ấy có giống người đàn ông trong tranh không?", [
   ("Có, cũng thấy mình nhỏ bé", "Bạn nhận ra cảm giác thấy mình nhỏ lại trước điều thiêng liêng, như dáng quỳ của người đàn ông.", None),
   ("Có, nhưng không tự tin như ông", "Bạn thấy ông có một sự tự tin mà không phải ai cũng có: quỳ mà vẫn ngang tầm, vẫn nhìn thẳng.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu những lời nhắc về lỗi lầm nằm ngay trên đầu người đặt vẽ, bạn nghĩ ông có biết không?", [
   ("Có, ông muốn được nhắc", "Bạn nghĩ ông biết: một người sùng đạo có thể muốn những lời nhắc ấy ngay trên đầu mình.", None),
   ("Không, họa sĩ giấu kín", "Bạn nghĩ đó là lời nhắn riêng của người vẽ: giấu kín trong những phù điêu nhỏ trên đầu cột.", None),
   ("Mình không chắc", "Không chắc cũng không sao, câu hỏi này vốn chưa có câu trả lời chắc chắn.", None),
 ], fb="Câu hỏi ai muốn nói điều gì trong bức tranh mở ra nhiều cách hiểu.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Cây cầu bắc qua dòng sông nối hai bờ. Nếu hai bờ là hai thế giới, bạn nghĩ cây cầu là gì?", [
   ("Lời cầu nguyện", "Bạn thấy cây cầu như lời cầu nguyện nối con người với điều thiêng liêng.", None),
   ("Đức tin", "Bạn thấy cây cầu như đức tin, cách vượt qua khoảng cách giữa hai bờ.", None),
   ("Chỉ là một cây cầu", "Bạn thấy đó chỉ là một cây cầu: một chi tiết phong cảnh đẹp, không cần thêm nghĩa.", None),
 ], fb="Một chi tiết phong cảnh có thể trở thành một hình ảnh ẩn dụ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như hai thế giới. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Bạn thấy khi các chi tiết nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình nhìn người đàn ông khác đi", "Bạn nhìn người đàn ông khác đi: vừa đáng kính, vừa như đang được nhắc nhở.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại phong cảnh", "Bạn muốn nhìn lại phong cảnh: mình cùng quay về ba vòm cửa, khu vườn và dòng sông nhé.", b("BRANCH_2D")),
 ], fb="Nhìn một bức tranh như hai thế giới thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Người đàn ông là ai?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Bức tranh vẽ cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2", "C4"]}),
   ("Bức tranh có bị sửa không?", "", q("Q3D.2_C"), {"context": ["C5"]}),
   ("Phong cảnh và khu vườn là gì?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Những chi tiết nào được giấu?", "", q("Q3D.2_E"), {"context": ["C9", "C10"]}),
   ("Không gian được dựng thế nào?", "", q("Q3D.2_F"), {"context": ["C8", "C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một thủ tướng quyền lực tự đặt mình ngang hàng Đức Mẹ. Bạn thấy điều đó thế nào?", [
   ("Táo bạo", "Bạn thấy sự táo bạo: một người đặt vẽ quỳ ngang hàng người mẹ, rất mới so với tranh cùng thời.", S4),
   ("Kiêu ngạo", "Bạn thấy sự kiêu ngạo: có lẽ ông đã quá tin vào địa vị của mình khi tự đặt mình ở đó.", S4),
   ("Mình muốn nhìn lại ông", "Bạn muốn nhìn lại ông: mình cùng quay về người đàn ông quỳ với những gì vừa biết nhé.", b("BRANCH_2A")),
 ], fb="Biết người trong tranh là ai giúp đọc thái độ của họ rõ hơn."),
 "Q3D.2_B": Q("Ban đầu em bé được vẽ chỉ xuống sàn, sau đổi thành ban phép lành. Bạn thấy sự thay đổi ấy thế nào?", [
   ("Hợp lý hơn", "Bạn thấy hợp lý hơn: giơ tay về phía người quỳ làm câu chuyện rõ ràng.", S4),
   ("Thú vị", "Bạn thấy thú vị khi nhìn ra được suy nghĩ của người vẽ thay đổi trong lúc vẽ.", S4),
   ("Mình muốn nhìn lại em bé", "Bạn muốn nhìn lại em bé: mình cùng quay về người mẹ và bàn tay nhỏ đang giơ lên nhé.", b("BRANCH_2B")),
 ], fb="Những thay đổi trong lúc vẽ cho thấy họa sĩ cũng suy nghĩ như người xem."),
 "Q3D.2_C": Q("Cái túi tiền lớn bị xóa khỏi thắt lưng người đàn ông. Bạn nghĩ vì sao?", [
   ("Ông không muốn bị coi là tham", "Bạn nghĩ ông không muốn bị coi là tham lam trong một cảnh cầu nguyện.", S4),
   ("Để bức tranh trang nghiêm hơn", "Bạn nghĩ tiền bạc không hợp với cảnh thiêng, xóa đi làm bức tranh trang nghiêm hơn.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Điều bị xóa khỏi tranh đôi khi nói nhiều như điều được vẽ."),
 "Q3D.2_D": Q("Thành phố có thể là quê của người đàn ông, khu vườn là phẩm chất của người mẹ. Bạn có muốn nhìn lại phong cảnh không?", [
   ("Có", "Bạn muốn nhìn lại phong cảnh: mình cùng quay về khu vườn, dòng sông và thành phố qua vòm cửa nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Phong cảnh trong tranh thường không chỉ là phong cảnh."),
 "Q3D.2_E": Q("Bảy mối tội đầu có thể được giấu trong phù điêu và đầu cột phía người đàn ông. Bạn thấy cách giấu ấy thế nào?", [
   ("Rất tinh tế", "Bạn thấy rất tinh tế: một lời nhắc mà chỉ người nhìn thật kỹ mới thấy.", None),
   ("Hơi khó tin", "Bạn giữ sự thận trọng: những phù điêu ấy có thể đọc như vậy, nhưng đó vẫn chỉ là một cách đọc.", None),
   ("Mình muốn tự đi tìm", "Bạn muốn tự đi tìm, ý hay đấy: phóng to những phù điêu ngay trên đầu người đàn ông nhé.", None),
   ("Mình thấy nó hơi đáng sợ", "Bạn thấy những lời nhắc về lỗi lầm treo ngay trên đầu quả là có chút nặng nề.", None),
 ], fb="Giấu ý nghĩa trong chi tiết nhỏ là một nghệ thuật của thời ấy.", d=S4),
 "Q3D.2_F": Q("Căn phòng thật ra rất nhỏ, mọi người chỉ cách hàng cột vài bước. Bạn có thấy vậy khi nhìn tranh không?", [
   ("Không, mình tưởng rộng hơn", "Bạn tưởng căn phòng rộng hơn: phong cảnh mở ra xa phía sau khiến mắt không nhận ra các cột ở rất gần.", S4),
   ("Có, mình thấy hơi chật", "Bạn thấy hơi chật: các nhân vật ngồi rất sát hàng cột, chỉ cách vài ô gạch.", S4),
   ("Mình muốn nhìn lại căn phòng", "Bạn muốn nhìn lại căn phòng: mình cùng lùi lại, đếm gạch và nhìn hàng cột nhé.", b("BRANCH_2E")),
 ], fb="Một không gian nhỏ mà không ngột ngạt là một thành tựu của phối cảnh."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác trong tranh để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt thiên thần", "Bạn nhìn từ thiên thần: trên cao nhìn xuống, người quỳ trông bé nhỏ trước điều thiêng liêng.", None),
   ("Qua mắt em bé", "Bạn nhìn từ em bé: người đàn ông quỳ trước mặt là người đang cần được mình chúc phúc.", None),
   ("Qua mắt hai người nhỏ ở xa", "Bạn nhìn từ hai người nhỏ ở xa: căn phòng là một thế giới mình không bước vào.", None),
   ("Qua mắt người họa sĩ", "Bạn nhìn qua mắt người vẽ: căn phòng, phong cảnh, từng viên ngọc là nơi khoe hết tay nghề.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi đứng trước căn phòng tĩnh lặng ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn thật kỹ người đàn ông quỳ, từ gương mặt cứng cỏi tới tấm áo gấm.",
  "Bạn nhớ em bé: một tay cầm quả cầu, một tay giơ lên hướng về người đàn ông đang quỳ.",
  "Bạn nhớ chiếc vương miện: những viên ngọc nhỏ và đường vàng được vẽ tỉ mỉ trên tay thiên thần.",
  "Bạn nhớ phong cảnh xa: dòng sông, cây cầu, thành phố và hai người nhỏ đứng bên lan can.",
  "Bạn nhớ cách căn phòng được dựng lên và chiếu sáng, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
