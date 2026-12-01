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
   "content": "Jan van Eyck vẽ bức tranh khoảng năm 1435. Người đặt vẽ là Nicolas Rolin, thủ tướng của Công quốc Burgundy, khi ấy khoảng 60 tuổi; chân dung ông chiếm nửa trái bức tranh. Tranh được treo ở nhà thờ giáo xứ của ông tại Autun cho tới khi nhà thờ cháy năm 1793, rồi về Bảo tàng Louvre ở Paris năm 1805."},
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
   ("Lộng lẫy, sang trọng", "Áo gấm, cột đá chạm trổ, sàn gạch hoa văn: mọi thứ đều quý giá.", q("Q1.1_A")),
   ("Chi tiết đến kinh ngạc", "Cảm giác ấy có cơ sở: từng viên gạch, từng cánh hoa đều được vẽ kỹ.", q("Q1.1_B")),
   ("Trang nghiêm", "Một cuộc gặp gỡ trang trọng giữa người trần và người thánh.", q("Q1.1_C")),
   ("Muốn nhìn ra phong cảnh xa", "Nhiều người cũng thấy vậy: phong cảnh qua vòm cửa kéo mắt ra rất xa.", q("Q1.1_D")),
   ("Hơi lạ vì hai người ngang hàng", "Bạn để ý tinh: người quỳ và người mẹ to ngang nhau.", q("Q1.1_E")),
   ("Yên tĩnh", "Không ai nói, không ai cử động mạnh: một sự tĩnh lặng sâu.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự lộng lẫy hiện ra qua nhiều chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Áo gấm của người quỳ", "Áo gấm hoa văn vàng, viền lông thú: một bộ đồ rất đắt tiền.", b("BRANCH_2A")),
   ("Vương miện thiên thần đội", "Chiếc vương miện vàng nạm ngọc lấp lánh.", b("BRANCH_2C")),
   ("Cột đá và sàn gạch", "Cột chạm trổ, sàn gạch hoa văn như một cung điện.", b("BRANCH_2E"), CL),
   ("Áo choàng đỏ của người mẹ", "Tấm áo choàng đỏ trải rộng trên sàn.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm xem sự lộng lẫy ấy được dựng từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự chi tiết là dấu ấn của bức tranh này. Chỗ nào khiến bạn bất ngờ nhất?", [
   ("Thành phố xa xăm", "Có cả cầu, nhà thờ, thuyền và người đi lại bé xíu.", b("BRANCH_2D")),
   ("Đôi cánh thiên thần", "Đôi cánh nhiều màu như lông chim thật.", b("BRANCH_2C")),
   ("Gương mặt người quỳ", "Từng nếp nhăn, từng sợi râu lún phún.", b("BRANCH_2A")),
   ("Hoa văn trên cột và sàn", "Phù điêu nhỏ xíu trên đầu cột, gạch lát nhiều màu.", b("BRANCH_2E"), CL),
 ], fb="Sự tỉ mỉ ấy có lý do, và mình sẽ thấy ở những phần sau.", condition="Q1 == B"),
 "Q1.1_C": Q("Vẻ trang nghiêm thường đến từ dáng người và không gian. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người quỳ chắp tay", "Người đàn ông quỳ, chắp tay cầu nguyện.", b("BRANCH_2A")),
   ("Em bé giơ tay ban phép", "Em bé giơ tay như một nghi lễ.", b("BRANCH_2B")),
   ("Thiên thần đội vương miện", "Thiên thần đang làm một nghi thức đăng quang.", b("BRANCH_2C")),
   ("Không gian cột đá", "Hàng cột đá trang nghiêm như trong nhà thờ.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Phong cảnh qua vòm cửa kéo mắt ra rất xa. Bạn muốn nhìn kỹ phần nào?", [
   ("Dòng sông và cây cầu", "Dòng sông uốn lượn, cây cầu có tháp nối hai bờ.", b("BRANCH_2D")),
   ("Khu vườn hoa gần", "Ngay ngoài hàng cột là một khu vườn nhỏ đầy hoa.", b("BRANCH_2D")),
   ("Hai người nhỏ ở hàng rào", "Hai người bé xíu đang nhìn ra ngoài qua bức tường thấp.", b("BRANCH_2D")),
   ("Dãy núi xa trong sương", "Xa tít là dãy núi mờ trong sương.", b("BRANCH_2E"), CL),
 ], fb="Phong cảnh xa là một thế giới riêng trong bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Người quỳ và người mẹ to ngang nhau, điều hiếm thấy thời ấy. Bạn muốn nhìn kỹ ai trước?", [
   ("Người quỳ", "Mình cùng nhìn người đàn ông dám ngồi ngang hàng nhé.", b("BRANCH_2A")),
   ("Người mẹ", "Mình cùng nhìn người mẹ và em bé nhé.", b("BRANCH_2B")),
   ("Khoảng cách giữa hai người", "Giữa họ là một vòm cửa mở ra phong cảnh.", b("BRANCH_2D")),
   ("Cách họ được sắp xếp", "Mình cùng lùi lại nhìn bố cục nhé.", b("BRANCH_2E")),
 ], fb="Sự ngang hàng ấy là một trong những điều táo bạo nhất của bức tranh.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự yên tĩnh thường đến từ những điều rất nhỏ. Bạn thấy nó ở đâu?", [
   ("Người quỳ lặng im", "Người quỳ không nói, chỉ chắp tay và nhìn.", b("BRANCH_2A")),
   ("Người mẹ cúi mắt", "Người mẹ nhìn xuống, dịu dàng.", b("BRANCH_2B")),
   ("Phong cảnh xa", "Thành phố xa xôi yên ả dưới ánh sáng đều.", b("BRANCH_2D")),
   ("Ánh sáng dịu", "Ánh sáng nhẹ nhàng chiếu vào từ nhiều phía.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người bên trái", "Mình cùng nhìn người đàn ông quỳ nhé.", b("BRANCH_2A")),
   ("Người bên phải", "Mình cùng nhìn người mẹ và em bé nhé.", b("BRANCH_2B")),
   ("Phía trên cao", "Mình cùng nhìn thiên thần và vương miện nhé.", b("BRANCH_2C")),
   ("Phía xa qua cửa", "Mình cùng nhìn phong cảnh nhé.", b("BRANCH_2D")),
   ("Không gian và ánh sáng", "Mình cùng lùi lại nhìn cả căn phòng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người đàn ông quỳ bên trái nhé. Điều gì ở ông giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt cứng cỏi", "Gương mặt nhiều nếp nhăn, cằm vuông, ánh mắt kiên định.", q("Q2A.2_A")),
   ("Áo gấm lộng lẫy", "Áo gấm hoa văn vàng, viền lông thú dày.", q("Q2A.2_B")),
   ("Đôi tay chắp lại", "Hai bàn tay chắp trước ngực, đặt trên bàn có sách.", q("Q2A.2_C")),
   ("Cuốn sách mở trước mặt", "Một cuốn sách chép tay mở trên tấm vải.", q("Q2A.2_C")),
 ], fb="Người đàn ông quỳ là người đặt vẽ bức tranh."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt người đàn ông: nếp nhăn, cằm vuông, ánh mắt nhìn thẳng. Ông là người thế nào, theo bạn?", [
   ("Mạnh mẽ, quyết đoán", "Một gương mặt của người quen ra quyết định.", None),
   ("Nghiêm khắc", "Đôi môi mím chặt, không một nét mềm.", None),
   ("Thành kính", "Ánh mắt chăm chú như đang cầu nguyện.", None),
   ("Kiêu hãnh", "Một người biết rõ giá trị và địa vị của mình.", None),
 ], fb="Van Eyck nổi tiếng với những gương mặt như thật, kể cả những nét không đẹp.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi người đàn ông là ai", "C1")),
 "Q2A.3_A": Q("Bạn thấy ánh mắt người đàn ông hướng về đâu?", [
   ("Nhìn thẳng vào người mẹ", "Một cái nhìn trực diện, không e dè.", None),
   ("Nhìn vào em bé", "Như ông đang chờ cử chỉ ban phép của em bé.", None),
   ("Nhìn xa, như đang suy nghĩ", "Như ông đang chìm trong lời cầu nguyện.", None),
   ("Không nhìn ai cả", "Ánh mắt như hướng vào bên trong.", None),
 ], fb="Ánh mắt của người quỳ là chìa khóa để hiểu thái độ của ông.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho người đàn ông một từ, bạn chọn từ nào?", [
   ("Quyền lực", "Một người đã quen đứng trên người khác.", None),
   ("Sùng đạo", "Một người đang cầu nguyện thành tâm.", None),
   ("Tự tin", "Một người không ngại đứng ngang hàng với người thánh.", None),
   ("Già dặn", "Một người đã trải qua nhiều năm tháng.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn kỹ áo gấm của người đàn ông: hoa văn vàng, viền lông thú. Bộ áo ấy nói gì về ông?", [
   ("Ông rất giàu", "Một bộ áo như vậy hẳn rất đắt.", None),
   ("Ông có địa vị cao", "Chỉ người quyền thế mới mặc như vậy.", None),
   ("Ông muốn được nhìn thấy", "Mặc đẹp nhất để xuất hiện trong tranh.", None),
 ], fb="Trang phục trong chân dung luôn là một lời tự giới thiệu.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Một người giàu có quỳ trước người mẹ và em bé. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Giàu mà vẫn khiêm nhường", "Quyền lực cũng phải quỳ trước điều thiêng liêng.", None),
   ("Muốn khoe lòng mộ đạo", "Một cách cho mọi người thấy mình sùng đạo.", None),
   ("Một sự đối lập thú vị", "Sang trọng trần thế và thiêng liêng cùng một khung.", None),
 ], fb="Sự kết hợp giữa quyền lực và lòng mộ đạo là câu hỏi lớn của bức tranh.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết bức tranh có bị sửa không", b("BRANCH_3D"))),
 "Q2A.2_C": Q("Bạn thử nhìn cuốn sách mở trước mặt ông: chữ viết tay, có một chữ cái lớn trang trí. Bạn nghĩ đó là sách gì?", [
   ("Sách kinh", "Một cuốn sách cầu nguyện, hợp với dáng chắp tay.", None),
   ("Sách quý", "Một cuốn sách chép tay thời ấy rất đắt.", None),
   ("Mình không đoán được", "Thử phóng to trang sách, bạn sẽ thấy chữ cái lớn đầu trang.", None),
 ], fb="Cuốn sách mở là manh mối về việc ông đang làm.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi về cuốn sách", "C10")),
 "Q2A.3_C": Q("Ông chắp tay, sách mở, nhưng mắt không nhìn sách. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Ông đang thấy một thị kiến", "Như trong lúc cầu nguyện, người mẹ hiện ra trước mắt ông.", b("BRANCH_3C")),
   ("Ông đã thuộc lời kinh", "Không cần nhìn sách vì đã thuộc lòng.", b("BRANCH_3A")),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cùng nghĩ thêm nhé.", b("BRANCH_3B")),
 ], fb="Có lẽ người mẹ không ngồi đó thật, mà hiện ra trong lời cầu nguyện."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người mẹ và em bé bên phải nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Em bé giơ tay", "Em bé giơ tay phải lên như ban phép lành.", q("Q2B.2_A")),
   ("Quả cầu trong tay em", "Em bé cầm một quả cầu nhỏ có cây thánh giá.", q("Q2B.2_A")),
   ("Áo choàng đỏ", "Tấm áo choàng đỏ trải rộng thành nhiều nếp gấp.", q("Q2B.2_B")),
   ("Gương mặt người mẹ", "Người mẹ cúi mắt dịu dàng, tóc xõa dài.", q("Q2B.2_C")),
 ], fb="Người mẹ và em bé là nửa thiêng liêng của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn em bé: một tay giơ lên ban phép, một tay cầm quả cầu có thánh giá. Em bé trông thế nào?", [
   ("Như một vị vua nhỏ", "Quả cầu và cử chỉ ban phép rất giống một vị vua.", None),
   ("Như một em bé bình thường", "Thân hình mũm mĩm như mọi em bé.", None),
   ("Nghiêm trang lạ lùng", "Ánh mắt và cử chỉ nghiêm như người lớn.", None),
 ], fb="Em bé vừa là trẻ con, vừa mang những dấu hiệu của quyền năng.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi em bé cầm gì", "C4")),
 "Q2B.3_A": Q("Em bé giơ tay về phía người đàn ông quỳ. Bạn cảm thấy cử chỉ ấy thế nào?", [
   ("Như ban phúc cho ông", "Như ông được chúc phúc.", None),
   ("Như đáp lại lời cầu nguyện", "Như lời cầu nguyện của ông đã được nghe.", None),
   ("Như một nghi lễ", "Một cử chỉ trang trọng như trong nhà thờ.", None),
 ], fb="Cử chỉ của em bé nối hai nửa bức tranh với nhau.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Tấm áo choàng đỏ trải rộng trên sàn với nhiều nếp gấp. Bạn thấy họa sĩ vẽ tấm áo thế nào?", [
   ("Như thật", "Từng nếp gấp có sáng có tối như có thể chạm vào.", None),
   ("Như điêu khắc", "Những nếp gấp cứng và sắc như được tạc.", None),
   ("Rất nặng", "Một tấm áo dày, rộng, trải kín chân người mẹ.", None),
 ], fb="Nếp gấp của áo là nơi họa sĩ khoe tài vẽ sáng tối.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Áo đỏ của người mẹ và áo gấm của người đàn ông, hai mảng màu lớn hai bên. Bạn thấy chúng cân nhau không?", [
   ("Cân nhau", "Hai mảng màu đậm giữ cho bức tranh không lệch.", None),
   ("Bên đỏ nổi hơn", "Màu đỏ thu hút mắt mạnh hơn.", None),
   ("Bên gấm nổi hơn", "Hoa văn vàng lấp lánh làm bên trái nổi hơn.", None),
 ], fb="Màu sắc hai bên làm hai nhân vật cân bằng như hai đĩa cân.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Bạn thử nhìn gương mặt người mẹ: mắt cúi xuống, nét mặt dịu dàng. Bà đang nhìn ai?", [
   ("Nhìn em bé", "Ánh mắt hướng xuống em bé trên đùi.", None),
   ("Không nhìn ai", "Như đang trầm tư.", None),
   ("Mình không chắc", "Thử phóng to gương mặt bà nhé.", None),
   ("Nhìn cuốn sách của người đàn ông", "Một cách đọc thú vị: ánh mắt bà hướng xuống phía trước.", None),
 ], fb="Người mẹ không nhìn người đàn ông, một chi tiết đáng để ý.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Người đàn ông nhìn người mẹ, nhưng người mẹ không nhìn lại ông. Bạn thấy điều ấy nói gì?", [
   ("Bà ở một thế giới khác", "Bà như không thuộc cùng thế giới với ông.", None),
   ("Bà khiêm nhường", "Cúi mắt là cử chỉ khiêm nhường.", None),
   ("Ông là người đang nhìn thấy thị kiến", "Có lẽ chỉ ông thấy bà, bà không thấy ông.", None),
 ], fb="Một ánh nhìn không được đáp lại có thể kể cả một câu chuyện.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn lên thiên thần đang bay phía trên người mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Vật vàng trong tay thiên thần", "Thiên thần đang đặt một chiếc vương miện vàng lên đầu người mẹ.", q("Q2C.2_A")),
   ("Đôi cánh nhiều màu", "Đôi cánh có nhiều màu như lông chim công.", q("Q2C.2_B")),
   ("Thiên thần lơ lửng", "Thiên thần không có chỗ đứng, chỉ bay.", q("Q2C.2_B")),
   ("Gương mặt thiên thần", "Một gương mặt trẻ, tóc xoăn.", q("Q2C.2_C")),
 ], fb="Thiên thần là người nối người mẹ với thế giới trên cao."),
 "Q2C.2_A": Q("Bạn thử phóng to chiếc vương miện: vàng, ngọc, những đường chạm nhỏ. Bạn thấy họa sĩ vẽ thế nào?", [
   ("Như thật", "Như có thể thấy được độ bóng của vàng.", None),
   ("Lộng lẫy", "Một chiếc vương miện xứng với nữ hoàng.", None),
   ("Mình chưa phóng to", "Thử phóng to phía trên đầu người mẹ nhé.", None),
 ], fb="Chiếc vương miện là một trong những chi tiết tỉ mỉ nhất bức tranh.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Thiên thần đặt vương miện lên đầu người mẹ. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Bà được tôn làm nữ hoàng", "Như một lễ đăng quang.", None),
   ("Bà được tôn vinh", "Một sự tôn vinh từ trên cao.", None),
   ("Người quỳ được chứng kiến", "Ông được thấy một khoảnh khắc thiêng liêng.", None),
 ], fb="Cử chỉ đội vương miện biến khoảnh khắc thành một nghi lễ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi thiên thần đang làm gì", "C2")),
 "Q2C.2_B": Q("Thiên thần lơ lửng không có chỗ đứng, đôi cánh nhiều màu. Bạn thấy hình ảnh ấy thế nào?", [
   ("Nhẹ nhàng", "Như không có trọng lượng.", None),
   ("Kỳ diệu", "Một sinh vật từ thế giới khác.", None),
   ("Hơi lạ", "Một nhân vật bay giữa một căn phòng rất thật.", None),
 ], fb="Thiên thần là chi tiết siêu nhiên duy nhất trong một căn phòng rất thật.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Mọi thứ trong phòng đều rất thật, chỉ có thiên thần là bay. Bạn thấy điều ấy làm gì cho bức tranh?", [
   ("Nhắc rằng đây không phải cảnh thường", "Một dấu hiệu rằng đây là một thị kiến.", None),
   ("Thêm phép màu", "Một chút kỳ diệu giữa sự chính xác.", None),
   ("Không thay đổi nhiều", "Với bạn, thiên thần hòa vào không gian tự nhiên.", None),
 ], fb="Một chi tiết siêu nhiên giữa cảnh thật là cách nói đây là khoảnh khắc đặc biệt.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Thiên thần bay rất gần người mẹ nhưng xa người đàn ông. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Thiên thần thuộc về phía thiêng liêng", "Thiên thần đứng về phía người mẹ.", None),
   ("Người đàn ông vẫn ở thế giới trần tục", "Không có thiên thần nào bên ông.", None),
   ("Chỉ là bố cục", "Với bạn, đó là cách sắp xếp cho cân.", None),
   ("Mình chưa để ý khoảng cách ấy", "Thử so khoảng cách từ thiên thần tới mỗi người nhé.", None),
 ], fb="Vị trí của thiên thần chia bức tranh thành hai phía rõ rệt.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết ý nghĩa hai phía", b("BRANCH_3D"))),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn qua ba vòm cửa ra phong cảnh phía xa nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Khu vườn hoa gần", "Ngay ngoài hàng cột là một khu vườn nhỏ đầy hoa.", q("Q2D.2_A")),
   ("Hai người nhỏ ở bức tường", "Hai người đứng nhìn ra qua một bức tường thấp có lỗ châu mai.", q("Q2D.2_B")),
   ("Dòng sông và cây cầu", "Một dòng sông chảy xa, một cây cầu có tháp nối hai bờ.", q("Q2D.2_C")),
   ("Những con chim", "Có vài con chim, trong đó có những con công.", q("Q2D.2_A")),
 ], fb="Phong cảnh qua vòm cửa là một thế giới thu nhỏ đầy chi tiết."),
 "Q2D.2_A": Q("Bạn thử nhìn khu vườn nhỏ ngay ngoài hàng cột: có hoa huệ, hoa hồng, và vài con chim. Khu vườn cho bạn cảm giác gì?", [
   ("Bình yên", "Một góc vườn yên tĩnh, kín đáo.", None),
   ("Thuần khiết", "Những bông hoa trắng như biểu tượng của sự trong sạch.", None),
   ("Như thiên đường", "Một khu vườn hoàn hảo như ở thiên đường.", None),
 ], fb="Khu vườn là cầu nối giữa căn phòng và thế giới bên ngoài.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về hoa và chim trong vườn", "C7")),
 "Q2D.3_A": Q("Khu vườn nằm ngay sau người mẹ hơn là sau người đàn ông. Bạn thấy điều ấy có ý nghĩa không?", [
   ("Khu vườn thuộc về người mẹ", "Hoa như kể về những phẩm chất của bà.", None),
   ("Chỉ là tình cờ", "Với bạn, khu vườn trải đều phía sau.", None),
   ("Mình chưa để ý", "Thử nhìn lại phía sau mỗi nhân vật nhé.", None),
   ("Khu vườn nối cả hai người", "Một cách nhìn hay: khu vườn là chỗ hai thế giới gần nhau nhất.", None),
 ], fb="Vị trí của từng chi tiết thường được tính toán rất kỹ.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử tìm hai người nhỏ đứng ở bức tường thấp, quay lưng lại phía mình. Họ đang làm gì?", [
   ("Ngắm phong cảnh", "Như hai người đang ngắm dòng sông.", None),
   ("Canh gác", "Như hai người lính đang canh.", None),
   ("Mình không tìm thấy", "Thử nhìn ngay sau khu vườn, giữa hai cột ở giữa nhé.", None),
 ], fb="Hai người nhỏ là một bí ẩn được bàn luận nhiều.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Có người cho rằng một trong hai người nhỏ chính là họa sĩ. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Họa sĩ tự đặt mình vào tranh như một người ngắm cảnh.", None),
   ("Khó tin", "Không có gì chắc chắn, chỉ là giả thuyết.", None),
   ("Mình muốn biết thêm", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", None),
 ], fb="Họa sĩ tự giấu mình trong tranh là một trò chơi thú vị thời ấy.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết thêm về hai người nhỏ", b("BRANCH_3D"))),
 "Q2D.2_C": Q("Bạn thử phóng to dòng sông: có cây cầu, thuyền, nhà thờ, người đi lại bé xíu. Bạn thấy họa sĩ vẽ thế nào?", [
   ("Tỉ mỉ như kính lúp", "Những thứ bé xíu mà vẫn rõ ràng.", None),
   ("Như một thế giới thật", "Như có thể nhìn thấy cuộc sống đang diễn ra.", None),
   ("Mình chưa phóng to", "Thử phóng to vùng giữa phía xa nhé.", None),
 ], fb="Phong cảnh xa là nơi van Eyck khoe độ chi tiết đáng kinh ngạc của mình.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi thành phố là đâu", "C6")),
 "Q2D.3_C": Q("Dòng sông chia thành phố thành hai bờ: một bờ phía người đàn ông, một bờ phía người mẹ. Bạn thấy điều đó gợi gì?", [
   ("Hai thế giới", "Một bờ trần thế, một bờ thiêng liêng.", None),
   ("Cây cầu nối hai bờ", "Cây cầu như sợi dây nối hai thế giới.", None),
   ("Chỉ là phong cảnh", "Với bạn, đó là một thành phố bên sông bình thường.", None),
 ], fb="Dòng sông ở giữa tranh có thể là một đường ranh giới.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn không gian căn phòng nhé. Bạn thấy căn phòng rộng hay hẹp?", [
   ("Rộng, vì nhìn ra rất xa", "Phong cảnh xa làm căn phòng như mở ra vô tận.", None),
   ("Hẹp, mọi người ngồi sát cột", "Nhìn kỹ, các nhân vật rất gần hàng cột.", None),
   ("Vừa phải, ấm cúng", "Một không gian thân mật, không quá rộng.", None),
   ("Mình không chắc", "Thử đếm các ô gạch giữa người quỳ và hàng cột nhé.", None),
 ], fb="Không gian trong tranh van Eyck thường nhỏ hơn mình tưởng.", d=q("Q2E.2"),
    **trig("Người dùng hỏi căn phòng lớn hay nhỏ", "C8")),
 "Q2E.2": Q("Bạn thử nhìn những phù điêu nhỏ trên đầu cột, phía trên người đàn ông. Bạn thấy chúng kể chuyện gì?", [
   ("Những câu chuyện trong Kinh Thánh", "Những cảnh nhỏ như trong sách cổ.", None),
   ("Những cảnh không vui", "Có vẻ là những câu chuyện về lỗi lầm.", None),
   ("Mình không nhìn rõ", "Phù điêu rất nhỏ, thử phóng to phía trên đầu người đàn ông nhé.", None),
 ], fb="Phù điêu nhỏ trên đầu người đàn ông có thể là một lời nhắc kín đáo.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về phù điêu", "C9")),
 "Q2E.3": Q("Bạn thử tìm nơi ánh sáng chiếu vào căn phòng. Theo bạn, ánh sáng từ đâu tới?", [
   ("Từ các vòm cửa phía sau", "Ánh sáng ban ngày tràn vào từ ba vòm cửa.", q("Q2E.3_A")),
   ("Từ cửa sổ hai bên", "Có ánh sáng từ những cửa sổ bên.", q("Q2E.3_A")),
   ("Từ nhiều phía cùng lúc", "Tinh mắt đấy: ánh sáng đến từ nhiều nguồn khác nhau.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn sàn nhà nhé.", q("Q2E.3_C")),
 ], fb="Tìm nguồn sáng giúp hiểu không gian được dựng thế nào.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu vào từ phía sau làm phong cảnh xa sáng hơn căn phòng. Bạn thấy điều đó gợi gì?", [
   ("Thế giới ngoài kia rộng mở", "Bên ngoài sáng sủa và rộng lớn.", None),
   ("Căn phòng ấm cúng", "Bên trong mờ hơn, ấm và kín đáo.", None),
   ("Mắt bị kéo ra ngoài", "Ánh sáng xa làm mắt muốn nhìn ra phong cảnh.", None),
 ], fb="Ánh sáng phía sau là lời mời nhìn ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Ánh sáng từ nhiều phía làm mọi chi tiết đều rõ. Bạn thấy điều đó giúp gì cho bức tranh?", [
   ("Mọi thứ đều rõ ràng", "Không chỗ nào bị chìm trong bóng tối.", None),
   ("Rất thật", "Như ánh sáng ban ngày trong một căn phòng thật.", None),
   ("Hơi phẳng", "Ít bóng sâu làm mọi thứ có vẻ phẳng hơn.", None),
 ], fb="Ánh sáng nhiều nguồn là một kỹ thuật đặc trưng của van Eyck.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn sàn nhà: gạch lát hoa văn nhiều màu, nhỏ dần về phía xa. Bạn thấy sàn nhà làm gì cho căn phòng?", [
   ("Tạo chiều sâu", "Gạch nhỏ dần làm căn phòng như sâu hơn.", None),
   ("Tạo sự sang trọng", "Hoa văn gạch như trong cung điện.", None),
   ("Giúp đo khoảng cách", "Đếm gạch có thể biết các nhân vật đứng xa gần thế nào.", None),
 ], fb="Sàn gạch là một công cụ thầm lặng của phối cảnh.", d=q("Q2E.4")),
 "Q2E.4": Q("Từ căn phòng gần, qua khu vườn, tới thành phố và dãy núi xa trong sương. Bạn thấy mắt mình đi bao xa trong bức tranh?", [
   ("Rất xa, như vô tận", "Bức tranh như một cửa sổ mở ra cả thế giới.", None),
   ("Xa nhưng vẫn có điểm dừng", "Dãy núi mờ là nơi mắt mình dừng lại.", None),
   ("Mình thích ở lại căn phòng hơn", "Với bạn, căn phòng ấm cúng thú vị hơn phong cảnh.", None),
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
   ("Thành kính", "Ông chắp tay, quỳ gối, chăm chú cầu nguyện.", q("Q3A.2_A")),
   ("Tự tin", "Ông dám đứng ngang hàng với người mẹ.", q("Q3A.2_B")),
   ("Kiêu hãnh", "Ông khoác áo đẹp nhất và nhìn thẳng.", q("Q3A.2_C")),
   ("Mong được tha thứ", "Có lẽ ông đang cầu xin điều gì cho mình.", q("Q3A.2_D")),
   ("Nhiều thái độ cùng lúc", "Ông vừa thành kính vừa tự tin.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự thành kính hiện rõ nhất ở đâu?", [
   ("Ở đôi tay chắp", "Đôi tay chắp lại là cử chỉ cầu nguyện.", None),
   ("Ở cuốn sách kinh", "Ông đang đọc kinh.", None),
   ("Ở dáng quỳ", "Quỳ gối là dấu hiệu khiêm nhường.", None),
 ], fb="Sự thành kính có thể đọc qua đôi tay, đồ vật và dáng người.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tự tin của ông đến từ đâu, theo bạn?", [
   ("Từ quyền lực", "Một thủ tướng quen đứng trên người khác.", None),
   ("Từ sự giàu có", "Ông đủ giàu để đặt vẽ một bức tranh như vậy.", None),
   ("Từ đức tin", "Ông tin mình được chúc phúc.", None),
 ], fb="Sự tự tin trước điều thiêng liêng là điều khiến bức tranh táo bạo.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao ông ngang hàng Đức Mẹ", "C3")),
 "Q3A.2_C": Q("Sự kiêu hãnh của ông có thể là một điều tốt hay không, theo bạn?", [
   ("Có thể là lòng tự trọng", "Biết giá trị của mình không phải là xấu.", None),
   ("Có thể là kiêu ngạo", "Đứng ngang người thánh có thể là quá đà.", None),
   ("Bức tranh đã nhắc ông", "Những chi tiết nhỏ quanh ông như một lời nhắc về sự khiêm nhường.", None),
 ], fb="Bức tranh có thể vừa tôn vinh vừa nhắc nhở người đặt vẽ.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự kiêu hãnh ấy rõ hơn. Đó là chi tiết nào?", [
   ("Áo gấm lộng lẫy", "Một bộ áo khoe sự giàu có.", q("Q3A.4")),
   ("Ánh mắt nhìn thẳng", "Ánh mắt không cúi xuống.", q("Q3A.4")),
   ("Những phù điêu trên đầu ông", "Có lẽ chúng đang nói điều gì về ông, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một thái độ thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu ông đang cầu xin, bạn nghĩ ông cầu xin điều gì?", [
   ("Sự tha thứ", "Một người quyền lực hẳn có nhiều điều cần được tha thứ.", None),
   ("Sự che chở", "Cầu cho gia đình và thành phố của mình.", None),
   ("Một chỗ ở thiên đường", "Cầu cho linh hồn mình sau này.", None),
 ], fb="Đoán lời cầu nguyện là cách bước vào nội tâm nhân vật.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Vừa thành kính vừa tự tin, bạn thấy hai thái độ ấy có mâu thuẫn không?", [
   ("Có, hơi mâu thuẫn", "Khiêm nhường và tự tin khó ở chung.", None),
   ("Không, chúng bổ sung nhau", "Một người có thể tự tin mà vẫn sùng đạo.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Những thái độ trái ngược trong một người làm chân dung trở nên sâu sắc.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên thái độ cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người đàn ông", "Mình cùng quay lại người đàn ông quỳ nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người quỳ và người xem", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Hai bên một dòng sông", "Mình cùng nghĩ về hai thế giới trong tranh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm ý nghĩa tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một mong ước. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Mong ước được chúc phúc", "Một người mong được thánh thần đón nhận.", None),
   ("Quyền lực của một người", "Một người muốn được nhớ tới với tất cả sự giàu có.", None),
   ("Một thế giới hoàn hảo", "Một nơi mà trần thế và thiêng liêng gặp nhau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người đặt vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Sự sang trọng và trang nghiêm đủ rõ để nhiều người cùng thấy.", None),
   ("Có lẽ khác", "Có người thấy lòng mộ đạo, có người thấy sự khoe khoang.", None),
   ("Tùy họ có thấy các chi tiết nhỏ", "Một nhận xét tinh: chi tiết nhỏ thay đổi cả cách hiểu.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người đàn ông quỳ bên trái, người mẹ bên phải, và bạn đứng phía trước. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một nhân chứng", "Như mình đang chứng kiến cuộc gặp gỡ.", q("Q3B.2_A")),
   ("Người đứng sau lưng người quỳ", "Như mình cũng đang quỳ cùng ông.", q("Q3B.2_B")),
   ("Người ngoài cuộc", "Hai nhân vật không ai nhìn ra phía mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là nhân chứng, bạn nghĩ mình được phép thấy điều mà người khác không thấy không?", [
   ("Có, như một thị kiến được chia sẻ", "Người xem được nhìn thấy điều mà chỉ người quỳ thấy.", None),
   ("Không, mình chỉ là người xem tranh", "Với bạn, đây chỉ là một bức tranh đẹp.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Được làm nhân chứng của một khoảnh khắc riêng tư là một trải nghiệm đặc biệt.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bức tranh có lẽ được treo cạnh chỗ ngồi của chính người đàn ông trong nhà nguyện. Bạn nghĩ ông cảm thấy thế nào khi nhìn bức tranh?", [
   ("Như được thấy mình bên Đức Mẹ", "Ông được nhìn chính mình trong khoảnh khắc thiêng liêng.", None),
   ("Như được nhắc phải cầu nguyện", "Bức tranh nhắc ông giữ lòng sùng đạo.", None),
   ("Hài lòng", "Một bức tranh đẹp mang hình ảnh của mình.", None),
 ], fb="Nghĩ về người đặt vẽ nhìn bức tranh giúp hiểu nó được làm ra để làm gì.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Không ai trong tranh nhìn ra phía bạn. Bạn cảm thấy thế nào?", [
   ("Tự do quan sát", "Không bị nhìn lại, mình được ngắm thoải mái.", None),
   ("Hơi xa cách", "Như mình không được mời vào.", None),
   ("Như đang nhìn trộm", "Như vô tình thấy một khoảnh khắc riêng.", None),
   ("Bình thường", "Với bạn, không nhìn ra là điều tự nhiên của cảnh cầu nguyện.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người đàn ông có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn tôi được chúc phúc", "Một lời khoe kín đáo.", None),
   ("Hãy cầu nguyện cùng tôi", "Một lời mời người xem cùng quỳ.", None),
   ("Mình không đoán được", "Một gương mặt cứng cỏi như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng chính bạn quỳ ở chỗ của người đàn ông. Bức tranh khi ấy sẽ có ý nghĩa thế nào với bạn?", [
   ("Một khoảnh khắc rất riêng", "Như được gặp điều thiêng liêng nhất.", None),
   ("Hơi ngại", "Ngồi ngang hàng với người thánh là điều khó tưởng tượng.", None),
   ("Mình sẽ cầu xin điều khác", "Mỗi người sẽ mang theo một lời cầu riêng.", None),
 ], fb="Đặt mình vào chỗ nhân vật là cách hiểu bức tranh từ bên trong.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía người đàn ông có những phù điêu về lỗi lầm, phía người mẹ có thiên thần và khu vườn. Bạn thấy bức tranh chia làm hai thế giới thế nào?", [
   ("Trần thế và thiêng liêng", "Bên trái là con người, bên phải là thánh thần.", q("Q3C.2_A")),
   ("Lỗi lầm và ân sủng", "Một bên nhắc về tội, một bên là sự chúc phúc.", q("Q3C.2_B")),
   ("Hai bờ của một dòng sông", "Dòng sông xa như đường ranh giới giữa hai bên.", q("Q3C.2_C")),
 ], fb="Bức tranh như một cán cân với hai đĩa cân rất khác nhau.", **trig("Người dùng hỏi về hai thế giới", "C11")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn đứng trước một điều lớn lao hơn mình, như một nơi thiêng liêng, cảm giác ấy có giống người đàn ông trong tranh không?", [
   ("Có, cũng thấy mình nhỏ bé", "Đứng trước điều thiêng liêng, ai cũng thấy mình nhỏ lại.", None),
   ("Có, nhưng không tự tin như ông", "Ông có một sự tự tin mà không phải ai cũng có.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu những lời nhắc về lỗi lầm nằm ngay trên đầu người đặt vẽ, bạn nghĩ ông có biết không?", [
   ("Có, ông muốn được nhắc", "Một người sùng đạo có thể muốn tự nhắc mình.", None),
   ("Không, họa sĩ giấu kín", "Có thể đó là lời nhắn riêng của họa sĩ.", None),
   ("Mình không chắc", "Chính các nhà nghiên cứu cũng chưa chắc.", None),
 ], fb="Câu hỏi ai muốn nói điều gì trong bức tranh mở ra nhiều cách hiểu.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Cây cầu bắc qua dòng sông nối hai bờ. Nếu hai bờ là hai thế giới, bạn nghĩ cây cầu là gì?", [
   ("Lời cầu nguyện", "Lời cầu nguyện như cây cầu nối con người với điều thiêng liêng.", None),
   ("Đức tin", "Đức tin là cách vượt qua khoảng cách.", None),
   ("Chỉ là một cây cầu", "Với bạn, đó là một chi tiết phong cảnh.", None),
 ], fb="Một chi tiết phong cảnh có thể trở thành một hình ảnh ẩn dụ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như hai thế giới. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Khi các chi tiết nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình nhìn người đàn ông khác đi", "Ông giờ vừa đáng kính vừa đáng được nhắc nhở.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại phong cảnh", "Mình cùng quay lại phong cảnh qua vòm cửa nhé.", b("BRANCH_2D")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một thủ tướng quyền lực tự đặt mình ngang hàng Đức Mẹ. Bạn thấy điều đó thế nào?", [
   ("Táo bạo", "Một điều rất mới so với tranh thời ấy.", S4),
   ("Kiêu ngạo", "Có lẽ ông đã quá tự tin vào địa vị của mình.", S4),
   ("Mình muốn nhìn lại ông", "Mình cùng quay lại người đàn ông quỳ nhé.", b("BRANCH_2A")),
 ], fb="Biết người trong tranh là ai giúp đọc thái độ của họ rõ hơn."),
 "Q3D.2_B": Q("Ban đầu em bé được vẽ chỉ xuống sàn, sau đổi thành ban phép lành. Bạn thấy sự thay đổi ấy thế nào?", [
   ("Hợp lý hơn", "Ban phép lành về phía người quỳ làm câu chuyện rõ ràng.", S4),
   ("Thú vị", "Thấy được suy nghĩ của họa sĩ thay đổi trong lúc vẽ.", S4),
   ("Mình muốn nhìn lại em bé", "Mình cùng quay lại người mẹ và em bé nhé.", b("BRANCH_2B")),
 ], fb="Những thay đổi trong lúc vẽ cho thấy họa sĩ cũng suy nghĩ như người xem."),
 "Q3D.2_C": Q("Cái túi tiền lớn bị xóa khỏi thắt lưng người đàn ông. Bạn nghĩ vì sao?", [
   ("Ông không muốn bị coi là tham", "Một túi tiền lớn có thể khiến người ta nghĩ xấu.", S4),
   ("Để bức tranh trang nghiêm hơn", "Tiền bạc không hợp với cảnh cầu nguyện.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Điều bị xóa khỏi tranh đôi khi nói nhiều như điều được vẽ."),
 "Q3D.2_D": Q("Thành phố có thể là quê của người đàn ông, khu vườn là phẩm chất của người mẹ. Bạn có muốn nhìn lại phong cảnh không?", [
   ("Có", "Mình cùng quay lại phong cảnh qua vòm cửa nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Phong cảnh trong tranh thường không chỉ là phong cảnh."),
 "Q3D.2_E": Q("Bảy mối tội đầu có thể được giấu trong phù điêu và đầu cột phía người đàn ông. Bạn thấy cách giấu ấy thế nào?", [
   ("Rất tinh tế", "Một lời nhắc mà chỉ người tinh mắt mới thấy.", None),
   ("Hơi khó tin", "Đó vẫn là cách đọc của các nhà nghiên cứu, chưa chắc chắn.", None),
   ("Mình muốn tự đi tìm", "Thử phóng to những phù điêu ngay trên đầu người đàn ông nhé.", None),
   ("Mình thấy nó hơi đáng sợ", "Những lời nhắc về lỗi lầm treo ngay trên đầu đúng là có chút nặng nề.", None),
 ], fb="Giấu ý nghĩa trong chi tiết nhỏ là một nghệ thuật của thời ấy.", d=S4),
 "Q3D.2_F": Q("Căn phòng thật ra rất nhỏ, mọi người chỉ cách hàng cột vài bước. Bạn có thấy vậy khi nhìn tranh không?", [
   ("Không, mình tưởng rộng hơn", "Đó chính là sự khéo léo của họa sĩ.", S4),
   ("Có, mình thấy hơi chật", "Bạn có con mắt rất tinh.", S4),
   ("Mình muốn nhìn lại căn phòng", "Mình cùng lùi lại nhìn không gian nhé.", b("BRANCH_2E")),
 ], fb="Một không gian nhỏ mà không ngột ngạt là một thành tựu của phối cảnh."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt thiên thần", "Nhìn từ trên cao, người đàn ông quỳ bé nhỏ trước điều thiêng liêng.", None),
   ("Qua mắt em bé", "Nhìn từ đó, người đàn ông là người đang cần được chúc phúc.", None),
   ("Qua mắt hai người nhỏ ở xa", "Nhìn từ đó, căn phòng là một thế giới mình không bước vào.", None),
   ("Qua mắt người họa sĩ", "Nhìn từ đó, đây là nơi mình khoe hết tài năng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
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
  "Người đàn ông quỳ là người đặt vẽ, và bạn đã nhìn ông thật kỹ.",
  "Em bé ban phép lành là cầu nối giữa hai nửa bức tranh, bạn đã thấy.",
  "Chiếc vương miện là một trong những chi tiết tỉ mỉ nhất, ít người phóng to như bạn.",
  "Phong cảnh xa giấu cả thành phố và hai người nhỏ, bạn có con mắt tinh tường.",
  "Bạn nhớ cách căn phòng được dựng lên, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
