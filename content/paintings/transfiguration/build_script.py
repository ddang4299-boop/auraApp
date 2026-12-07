"""Kịch bản Socratic: Chúa Hiển Dung (Raphael). Chạy: python content/paintings/transfiguration/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Transfiguration (Raphael)"
BRIEF = {
 "title_vi": "Chúa Hiển Dung", "artist_vi": "Raphael", "painting_type": "figure",
 "figure_terms": "Chúa Giêsu, các tông đồ và cậu bé",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Chúa Giêsu trên núi", "short": "Chúa Giêsu",
   "keywords": ["chúa giêsu", "áo trắng", "bay lên", "môsê", "êlia", "nhà tiên tri"]},
  {"id": "BRANCH_2B", "title": "Cậu bé và người cha", "short": "Cậu bé",
   "keywords": ["cậu bé", "người cha", "co giật", "mắt trợn", "bị quỷ ám", "bệnh"]},
  {"id": "BRANCH_2C", "title": "Các tông đồ dưới chân núi", "short": "Tông đồ dưới núi",
   "keywords": ["chỉ tay", "ôm sách", "đám đông", "bối rối", "dưới chân núi", "matthêu"]},
  {"id": "BRANCH_2D", "title": "Ba tông đồ trên đỉnh núi", "short": "Đỉnh núi",
   "keywords": ["đỉnh núi", "ngã rạp", "che mắt", "phêrô", "giacôbê", "gioan"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "ánh sáng bình an phía trên, hỗn loạn và bất lực phía dưới"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng ngang tầm đám đông, được một tông đồ ngoảnh lại nhìn"},
                 "BRANCH_3C": {"title": "Hai cảnh trong một", "focus": "nửa trên và nửa dưới bổ sung cho nhau"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, cho ai, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "medici", "narbonne", "vatican"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Đây là bức tranh cuối cùng của Raphael. Hồng y Giulio de' Medici, sau này là Giáo hoàng Clêmentê VII, đặt vẽ làm tranh bàn thờ cho nhà thờ chính tòa Narbonne ở Pháp; Raphael vẽ trong những năm trước khi mất năm 1520. Tranh nay ở Phòng tranh Vatican. Từ cuối thế kỷ 16 đến đầu thế kỷ 20, nhiều người coi nó là bức tranh sơn dầu nổi tiếng nhất thế giới."},
  {"code": "C2", "topic": "Cuộc đua với Michelangelo", "source": W, "keywords": ["cuộc đua", "michelangelo", "sebastiano", "lazarô", "đối thủ"],
   "trigger_condition": "Hỏi vì sao tranh có hai cảnh, cuộc đua với Michelangelo",
   "content": "Cùng lúc, Hồng y Medici đặt Sebastiano del Piombo vẽ bức 'Lazarô sống lại' cho cùng nhà thờ, với hình vẽ phác của Michelangelo, khơi lại cuộc đua giữa Michelangelo và Raphael. Có nhiều bằng chứng Raphael đã làm việc gấp rút để cạnh tranh, thêm hẳn một cảnh thứ hai và mười chín nhân vật so với bản thiết kế ban đầu."},
  {"code": "C3", "topic": "Hai câu chuyện liền nhau", "source": W, "keywords": ["hai cảnh", "phúc âm", "hiển dung", "chữa lành", "núi tabor"],
   "trigger_condition": "Hỏi hai cảnh trong tranh là gì",
   "content": "Bức tranh ghép hai câu chuyện liền nhau trong Phúc Âm Matthêu và Máccô. Ở trên, trên núi (theo truyền thống là núi Tabor), Chúa Giêsu hiển dung, Môsê và Êlia hiện ra trò chuyện với Người trước mắt Phêrô, Giacôbê và Gioan. Ở dưới, các tông đồ còn lại không chữa được một cậu bé bị quỷ ám và đang chờ Người trở về. Ghép hai cảnh như vậy là điều hiếm gặp."},
  {"code": "C4", "topic": "Nửa trên", "source": W, "certainty": "contested", "keywords": ["môsê", "êlia", "đức tin", "hy vọng", "tình yêu", "hai vị thánh quỳ"],
   "trigger_condition": "Hỏi những người ở nửa trên là ai",
   "content": "Chúa Giêsu bay trước những đám mây sáng, giữa Môsê bên phải và Êlia bên trái. Trên đỉnh núi, từ trái sang phải là Giacôbê, Phêrô và Gioan, theo truyền thống tượng trưng cho đức tin, hy vọng và tình yêu, nên áo họ mang màu xanh-vàng, xanh lá và đỏ. Hai người quỳ ở mép trái thường được cho là thánh Justus và Pastor, bổn mạng của giáo phận Narbonne."},
  {"code": "C5", "topic": "Cậu bé được chữa lành", "source": W, "keywords": ["cậu bé", "chữa lành", "miệng há", "chúa chữa lành", "goethe"],
   "trigger_condition": "Hỏi cậu bé bị làm sao",
   "content": "Các tông đồ không chữa được cậu bé cho đến khi Chúa Giêsu trở về. Cậu không còn nằm co giật mà đã đứng dậy, miệng há ra, dấu hiệu linh hồn ma quỷ đang rời đi. Tên Raphael trong tiếng Do Thái nghĩa là 'Thiên Chúa đã chữa lành'. Goethe viết: 'Hai cảnh là một: dưới là đau khổ, cần giúp đỡ; trên là quyền năng, sự cứu giúp.'"},
  {"code": "C6", "topic": "Người ngoảnh lại nhìn ta", "source": W, "certainty": "contested", "keywords": ["matthêu", "anrê", "ôm sách", "nhìn ra", "alberti"],
   "trigger_condition": "Hỏi người ngồi ôm sách là ai",
   "content": "Người ngồi ở góc dưới bên trái là tông đồ, tác giả Phúc Âm Matthêu (có người cho là thánh Anrê), được vẽ ngang tầm mắt người xem để làm người dẫn chuyện. Kiến trúc sư Alberti từng khuyên nên có một nhân vật như vậy, người nói cho khán giả biết chuyện gì đang xảy ra hoặc ra hiệu cho họ nhìn. Ông ra hiệu cho người xem chờ, mắt hướng về người phụ nữ quỳ."},
  {"code": "C7", "topic": "Người phụ nữ quỳ", "source": W, "keywords": ["người phụ nữ", "vasari", "nhân vật chính", "dáng rắn", "cầu nối"],
   "trigger_condition": "Hỏi người phụ nữ quỳ là ai",
   "content": "Vasari gọi người phụ nữ quỳ là 'nhân vật chính' của phần này. Nàng quỳ theo kiểu 'dáng rắn', vai và hông xoay ngược nhau, làm cầu nối giữa gia đình cậu bé bên phải và chín tông đồ bên trái. Raphael vẽ nàng bằng tông lạnh hơn, khoác vải hồng đầy nắng, và trừ Matthêu, không ai trong tranh để ý đến nàng."},
  {"code": "C8", "topic": "Số phận bức tranh", "source": W, "keywords": ["linh cữu", "montorio", "napoléon", "louvre", "canova", "trả lại"],
   "trigger_condition": "Hỏi số phận bức tranh sau khi Raphael mất",
   "content": "Raphael mất ngày 6 tháng 4 năm 1520; mấy ngày sau, bức tranh được đặt ở đầu linh cữu ông. Hồng y Medici giữ lại tranh thay vì gửi sang Pháp, năm 1523 đặt nó trên bàn thờ chính nhà thờ San Pietro in Montorio ở Rome. Năm 1797, quân Napoléon mang tranh về Louvre; năm 1815, Canova đòi được tranh về theo Hiệp ước Paris."},
  {"code": "C9", "topic": "Danh tiếng lên và xuống", "source": W, "keywords": ["nổi tiếng nhất", "mark twain", "goethe", "phê bình", "mona lisa"],
   "trigger_condition": "Hỏi vì sao bức tranh từng nổi tiếng nhất",
   "content": "Năm 1577, Pablo de Céspedes lần đầu gọi đây là bức tranh sơn dầu nổi tiếng nhất thế giới, và danh hiệu ấy giữ hơn 300 năm. Cha con Richardson từng chê hai nửa không ăn nhập; Goethe bênh vực rằng hai nửa bổ sung cho nhau. Mark Twain viết năm 1869 rằng ai cũng công nhận đây là bức tranh sơn dầu đầu tiên của thế giới. Đầu thế kỷ 20, danh tiếng ấy giảm nhanh: người xem thấy tranh quá đông, quá kịch tính."},
  {"code": "C10", "topic": "Mặt trăng và phong cách mới", "source": W, "keywords": ["mặt trăng", "động kinh", "sáng tối", "baroque", "kiểu cách"],
   "trigger_condition": "Hỏi về phong cách, ý nghĩa mặt trăng",
   "content": "Raphael dựa vào quan niệm xưa gắn bệnh động kinh với mặt trăng: ở góc dưới bên trái có bóng trăng phản chiếu trên nước, rất khó thấy. Dáng người vặn vẹo ở nửa dưới báo trước trường phái Kiểu cách; sự căng thẳng kịch tính và cách dùng sáng tối mạnh báo trước hội họa Baroque."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao tranh có hai cảnh?",
                     "Cậu bé bị làm sao?", "Người phụ nữ quỳ là ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: nửa trên sáng rực với Chúa Giêsu bay lên, nửa dưới tối với một đám đông xô đẩy quanh cậu bé. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Hỗn loạn", "Bạn cảm được sự hỗn loạn của đám đông.", q("Q1.1_A")),
   ("Siêu thoát", "Bạn thấy sự siêu thoát ở nửa trên.", q("Q1.1_B")),
   ("Căng thẳng", "Bạn thấy sự căng thẳng, như có chuyện gấp.", q("Q1.1_C")),
   ("Tương phản", "Bạn thấy hai nửa đối lập rõ rệt.", q("Q1.1_D")),
   ("Kịch tính", "Bạn thấy như một cảnh kịch trên sân khấu.", q("Q1.1_E")),
   ("Thiêng liêng", "Bạn thấy không khí thiêng liêng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự hỗn loạn ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Mắt trợn ngược", "Bạn thấy hỗn loạn ở cậu bé mắt trợn ngược.", b("BRANCH_2B")),
   ("Những ngón tay chỉ", "Bạn thấy hỗn loạn ở những ngón tay chỉ trỏ.", b("BRANCH_2C")),
   ("Ba người ngã rạp", "Bạn thấy cả trên đỉnh núi cũng chao đảo.", b("BRANCH_2D")),
   ("Sáng tối xen kẽ", "Bạn thấy hỗn loạn ở những mảng sáng tối gắt.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự hỗn loạn ấy được dựng nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự siêu thoát ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Hai tay giang", "Bạn thấy nó ở Chúa Giêsu giang tay.", b("BRANCH_2A")),
   ("Mây sáng", "Bạn thấy nó ở vầng mây sáng.", b("BRANCH_2A")),
   ("Hai người bay", "Bạn thấy nó ở hai nhà tiên tri bay hai bên.", b("BRANCH_2A")),
   ("Nửa trên sáng rực", "Bạn thấy nó ở cả vùng sáng phía trên.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn lên vùng sáng ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự căng thẳng hiện rõ nhất ở đâu, theo bạn?", [
   ("Người cha ôm con", "Bạn thấy căng thẳng ở người cha ôm giữ con.", b("BRANCH_2B")),
   ("Người ôm sách", "Bạn thấy căng thẳng ở người ngồi ôm sách ngoảnh lại.", b("BRANCH_2C")),
   ("Che mắt", "Bạn thấy các tông đồ trên núi che mắt sợ hãi.", b("BRANCH_2D")),
   ("Người phụ nữ quỳ", "Bạn thấy nàng vặn người chỉ về cậu bé.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo sự căng thẳng ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự tương phản ấy rõ nhất ở đâu với bạn?", [
   ("Áo trắng", "Bạn thấy áo trắng sáng của Chúa Giêsu giữa trời.", b("BRANCH_2A")),
   ("Mắt trợn ngược", "Bạn thấy cậu bé đau đớn đối lập với bình an phía trên.", b("BRANCH_2B")),
   ("Đám đông", "Bạn thấy đám đông tối đối lập với khoảng trời sáng.", b("BRANCH_2C")),
   ("Nửa trên sáng rực", "Bạn thấy ánh sáng hai nửa khác hẳn nhau.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem hai nửa ấy khác nhau ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảnh kịch ấy hiện ra rõ nhất ở đâu, theo bạn?", [
   ("Những ngón tay chỉ", "Bạn thấy kịch tính ở các cử chỉ chỉ trỏ.", b("BRANCH_2C")),
   ("Người cha ôm con", "Bạn thấy kịch tính ở gia đình cậu bé.", b("BRANCH_2B")),
   ("Ba người ngã rạp", "Bạn thấy kịch tính ở ba người ngã trên núi.", b("BRANCH_2D")),
   ("Người phụ nữ quỳ", "Bạn thấy kịch tính ở dáng quỳ vặn người.", b("BRANCH_2E")),
 ], fb="Mình cùng xem từng vai trong cảnh kịch ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Không khí thiêng liêng hiện ra ở đâu, theo bạn?", [
   ("Mây sáng", "Bạn thấy nó ở vầng mây sáng quanh Chúa Giêsu.", b("BRANCH_2A")),
   ("Che mắt", "Bạn thấy nó ở các tông đồ không dám nhìn.", b("BRANCH_2D")),
   ("Hai người quỳ bên trái", "Bạn thấy nó ở hai người quỳ cầu nguyện bên mép núi.", b("BRANCH_2D")),
   ("Người ôm sách", "Bạn thấy nó ở cuốn sách thánh dưới tay tông đồ.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm nơi sự thiêng liêng ấy tỏa ra nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Chúa Giêsu", "Bạn chọn nửa trên, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Cậu bé", "Bạn chọn cậu bé và người cha, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Tông đồ dưới núi", "Bạn chọn các tông đồ dưới chân núi, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Đỉnh núi", "Bạn chọn ba người trên đỉnh núi, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn hai nửa tranh nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn nửa trên nhé. Điều gì ở Chúa Giêsu thu hút bạn đầu tiên?", [
   ("Hai tay giang", "Bạn để ý hai tay giang rộng.", q("Q2A.2_A")),
   ("Áo trắng", "Bạn để ý áo trắng sáng như ánh sáng.", q("Q2A.2_A")),
   ("Hai người bay", "Bạn để ý hai người bay hai bên.", q("Q2A.2_B")),
   ("Mây sáng", "Bạn để ý vầng mây sáng rực sau lưng.", q("Q2A.2_C")),
 ], fb="Nửa trên là khoảnh khắc hiển dung."),
 "Q2A.2_A": Q("Mình đã phóng to nửa trên rồi đó: Chúa Giêsu áo trắng bay lên giữa mây sáng, hai tay giang, mắt ngước lên, áo choàng tung bay. Bạn thấy Người thế nào?", [
   ("Nhẹ bẫng", "Bạn thấy Người nhẹ như không trọng lượng.", None),
   ("Rạng rỡ", "Bạn thấy Người rạng rỡ.", None),
   ("Xa cách", "Bạn thấy Người xa hẳn đám đông bên dưới.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so Người với những người bên dưới nhé.", None),
 ], fb="Theo Phúc Âm, áo Người trắng như ánh sáng.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Ở trên, Chúa Giêsu trong ánh sáng; ở dưới, các tông đồ không chữa được cậu bé. Bạn thấy hai điều ấy liên quan thế nào?", [
   ("Người là câu trả lời", "Bạn thấy Người là lời giải cho rắc rối phía dưới.", None),
   ("Hai thế giới tách rời", "Bạn thấy hai thế giới chưa chạm nhau.", None),
   ("Mình chưa thấy liên quan", "Chưa thấy cũng không sao, bạn thử theo những ngón tay chỉ lên nhé.", None),
 ], fb="Bức tranh ghép hai câu chuyện liền nhau trong Phúc Âm.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi hai cảnh là gì", "C3")),
 "Q2A.4_A": Q("Nếu Chúa Giêsu có thể nhìn xuống và nói một câu với đám đông, bạn nghĩ đó sẽ là câu gì?", [
   ("Ta đến đây", "Bạn nghe Người nói \"ta đến đây\".", None),
   ("Đừng sợ", "Bạn nghe Người nói \"đừng sợ\".", None),
   ("Hãy tin", "Bạn nghe Người nói \"hãy tin\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Hai bên Chúa Giêsu là hai người bay: bên phải ôm tấm bia đá, bên trái cầm sách. Bạn đoán họ là ai?", [
   ("Hai nhà tiên tri", "Bạn đoán họ là hai nhà tiên tri.", None),
   ("Hai thiên thần", "Bạn đoán họ là thiên thần.", None),
   ("Hai tông đồ", "Bạn đoán họ là tông đồ.", None),
 ], fb="Đó là Môsê, ôm bia đá, và Êlia.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi những người ở nửa trên là ai", "C4")),
 "Q2A.3_B": Q("Ba nhân vật bay tạo thành một hình tam giác, Chúa Giêsu ở đỉnh. Bạn thấy hình ấy tạo cảm giác gì?", [
   ("Vững chãi", "Bạn thấy vững chãi như kim tự tháp.", None),
   ("Cân đối", "Bạn thấy cân đối, khác hẳn nửa dưới.", None),
   ("Như đang bay lên", "Bạn thấy hình tam giác hướng lên trời.", None),
 ], fb="Họa sĩ Turner từng chỉ ra nửa trên dựng từ những tam giác giao nhau.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Sau lưng Chúa Giêsu, mây sáng như tỏa ra từ chính Người. Bạn thấy ánh sáng ấy thế nào?", [
   ("Chói lòa", "Bạn thấy chói lòa.", None),
   ("Dịu dàng", "Bạn thấy dịu dàng.", None),
   ("Như mặt trời", "Bạn thấy như mặt trời.", None),
 ], fb="Ánh sáng nửa trên đối lập với bóng tối nửa dưới.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu nửa trên tối như nửa dưới, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Mất điểm sáng hy vọng", "Bạn thấy sẽ mất điểm sáng hy vọng.", None),
   ("Rối hơn", "Bạn thấy cả tranh sẽ rối hơn.", None),
   ("Không còn câu chuyện", "Bạn thấy mất đi lời giải của câu chuyện.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn cậu bé bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mắt trợn ngược", "Bạn để ý đôi mắt trợn và miệng há.", q("Q2B.2_A")),
   ("Người cha ôm con", "Bạn để ý người cha ôm giữ con.", q("Q2B.2_A")),
   ("Hai tay vung", "Bạn để ý một tay vung lên, tay kia xòe ra.", q("Q2B.2_B")),
   ("Những người phía sau", "Bạn để ý những người sau lưng hai cha con.", q("Q2B.2_C")),
 ], fb="Cậu bé là trung tâm của nửa dưới."),
 "Q2B.2_A": Q("Mình đã phóng to cậu bé rồi đó: mắt trợn ngược, miệng há, một tay vung lên, tay kia xòe ra; người cha râu rậm áo xanh lá ôm giữ. Bạn thấy cảnh ấy thế nào?", [
   ("Đau đớn", "Bạn thấy cậu bé đau đớn.", None),
   ("Đáng sợ", "Bạn thấy cảnh đáng sợ.", None),
   ("Thương xót", "Bạn thấy thương hai cha con.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt người cha nhé.", None),
 ], fb="Gia đình cậu bé mang cậu đến xin các tông đồ chữa lành.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Cậu bé đã đứng dậy, miệng há ra, như ma quỷ đang rời đi. Biết vậy, bạn nhìn cậu khác đi không?", [
   ("Có, thấy hy vọng", "Bạn thấy hy vọng trong cơn đau.", None),
   ("Có, như phép lạ bắt đầu", "Bạn thấy như phép lạ đang bắt đầu.", None),
   ("Vẫn thấy đau đớn", "Bạn vẫn thấy cậu đau đớn.", None),
 ], fb="Tên Raphael nghĩa là 'Thiên Chúa đã chữa lành'.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi cậu bé bị làm sao", "C5")),
 "Q2B.4_A": Q("Nếu người cha có thể nói một câu lúc này, bạn nghĩ đó sẽ là câu gì?", [
   ("Cứu con tôi", "Bạn nghe ông nói \"cứu con tôi\".", None),
   ("Sao không ai giúp", "Bạn nghe ông trách \"sao không ai giúp\".", None),
   ("Con ơi, cố lên", "Bạn nghe ông động viên con.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có khi ánh mắt ông đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách cảm cùng họ.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Cậu bé vung một tay lên trời, tay kia xòe xuống đất. Bạn thấy hai cánh tay ấy như đang làm gì?", [
   ("Chỉ lên núi", "Bạn thấy tay cậu như chỉ lên nơi Chúa Giêsu.", None),
   ("Co giật", "Bạn thấy đó là cơn co giật.", None),
   ("Nối trời và đất", "Bạn thấy cậu như sợi dây nối trên và dưới.", None),
 ], fb="Cánh tay cậu bé hướng lên nửa trên của tranh.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Thời Raphael, bệnh động kinh bị gắn với mặt trăng và ma quỷ, người bệnh có khi bị thiêu sống. Bạn thấy điều đó thế nào?", [
   ("Đáng sợ", "Bạn thấy đáng sợ.", None),
   ("Buồn", "Bạn thấy buồn cho người bệnh thời ấy.", None),
   ("Hiểu hơn cậu bé", "Bạn hiểu hơn nỗi sợ quanh cậu bé.", None),
 ], fb="Ở góc dưới bên trái có bóng trăng phản chiếu trên nước, rất khó thấy.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về mặt trăng", "C10")),
 "Q2B.2_C": Q("Sau lưng hai cha con là nhiều người khác chen lấn, giơ tay. Bạn thấy họ đang làm gì?", [
   ("Cầu xin", "Bạn thấy họ đang cầu xin.", None),
   ("Tò mò", "Bạn thấy họ tò mò nhìn.", None),
   ("Chỉ trích", "Bạn thấy họ như đang trách các tông đồ.", None),
 ], fb="Gia đình cậu bé làm thành một nhóm riêng, đối diện các tông đồ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Bên phải là gia đình cậu bé, bên trái là các tông đồ, giữa họ là một khoảng trống. Bạn thấy khoảng trống ấy nói gì?", [
   ("Sự bất lực", "Bạn thấy các tông đồ không chạm được tới cậu bé.", None),
   ("Sự xung đột", "Bạn thấy hai nhóm như đang tranh cãi.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn khoảng giữa hai nhóm nhé.", None),
 ], fb="Khoảng trống giữa hai nhóm là chỗ người phụ nữ quỳ.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn các tông đồ dưới chân núi nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Những ngón tay chỉ", "Bạn để ý những ngón tay chỉ về các hướng.", q("Q2C.2_B")),
   ("Người ôm sách", "Bạn để ý người râu bạc ngồi ôm sách ngoảnh lại.", q("Q2C.2_A")),
   ("Người chỉ lên núi", "Bạn để ý người áo đỏ chỉ tay lên đỉnh núi.", q("Q2C.2_B")),
   ("Những gương mặt bối rối", "Bạn để ý vẻ bối rối trên mặt họ.", q("Q2C.2_C")),
 ], fb="Các tông đồ dưới núi chưa chữa được cậu bé."),
 "Q2C.2_A": Q("Mình đã phóng to góc dưới bên trái rồi đó: một tông đồ râu bạc áo xanh, khoác vàng, ngồi ôm cuốn sách, ngoảnh lại, tay giơ ra như ra hiệu. Bạn thấy ông đang làm gì?", [
   ("Bảo ta chờ", "Bạn thấy ông như bảo người xem hãy chờ.", None),
   ("Ngạc nhiên", "Bạn thấy ông ngạc nhiên.", None),
   ("Kể chuyện cho ta", "Bạn thấy ông như đang kể chuyện cho ta nghe.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ông đang hướng mắt về ai nhé.", None),
 ], fb="Ông được vẽ ngang tầm mắt người xem, như người dẫn chuyện.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người ấy thường được cho là tông đồ Matthêu, tác giả một sách Phúc Âm, nên ôm cuốn sách. Bạn thấy chi tiết ấy thế nào?", [
   ("Hợp lý", "Bạn thấy cuốn sách hợp với người viết Phúc Âm.", None),
   ("Như chính câu chuyện", "Bạn thấy như ông đang ôm chính câu chuyện mình kể.", None),
   ("Mình không để ý cuốn sách", "Không sao, bạn thử nhìn dưới tay ông nhé.", None),
 ], fb="Có người lại cho rằng đó là thánh Anrê.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi người ngồi ôm sách là ai", "C6")),
 "Q2C.4_A": Q("Nếu ông quay hẳn ra nói với bạn một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kìa", "Bạn nghe ông nói \"hãy nhìn kìa\".", None),
   ("Chúng tôi không làm được", "Bạn nghe ông thú nhận bất lực.", None),
   ("Chờ chút", "Bạn nghe ông bảo chờ chút.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có khi cử chỉ của ông đã nói đủ.", None),
 ], fb="Một nhân vật nhìn ra là lời mời người xem bước vào.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Có người chỉ lên núi, có người chỉ về cậu bé. Bạn thấy những ngón tay ấy nói gì?", [
   ("Mỗi người một ý", "Bạn thấy họ không thống nhất.", None),
   ("Lời giải ở trên núi", "Bạn thấy họ chỉ ra rằng lời giải ở trên núi.", None),
   ("Rối loạn", "Bạn thấy sự rối loạn.", None),
 ], fb="Những ngón tay nối hai nửa tranh lại với nhau.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Có người nói ngón tay chỉ lên gợi nhớ ngón tay nổi tiếng trên trần Nhà nguyện Sistine của Michelangelo. Bạn thấy so sánh ấy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Như lời đáp trả", "Bạn thấy như Raphael đáp trả Michelangelo.", None),
   ("Không giống lắm", "Bạn thấy không giống lắm.", None),
 ], fb="Bức tranh ra đời giữa cuộc đua với Michelangelo.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về cuộc đua với Michelangelo", "C2")),
 "Q2C.2_C": Q("Gương mặt các tông đồ dưới núi đầy bối rối. Bạn nghĩ họ đang cảm thấy gì?", [
   ("Bất lực", "Bạn thấy họ bất lực.", None),
   ("Xấu hổ", "Bạn thấy họ xấu hổ.", None),
   ("Lo lắng", "Bạn thấy họ lo lắng.", None),
 ], fb="Các tông đồ chờ Thầy trở về.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Các tông đồ là người theo Chúa, nhưng ở đây họ không làm được gì. Bạn thấy chi tiết ấy nói gì?", [
   ("Ai cũng có lúc bất lực", "Bạn thấy ai cũng có giới hạn.", None),
   ("Cần chờ đợi", "Bạn thấy có những điều phải chờ.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại gương mặt họ nhé.", None),
 ], fb="Nửa dưới là thế giới của con người, với giới hạn của nó.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn ba người trên đỉnh núi nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Che mắt", "Bạn để ý một người lấy tay che mắt.", q("Q2D.2_A")),
   ("Ba người ngã rạp", "Bạn để ý ba người nằm rạp xuống.", q("Q2D.2_A")),
   ("Ba màu áo", "Bạn để ý ba màu áo xanh, vàng, đỏ.", q("Q2D.2_B")),
   ("Hai người quỳ bên trái", "Bạn để ý hai người quỳ ở mép trái.", q("Q2D.2_C")),
 ], fb="Ba tông đồ là nhân chứng của phép hiển dung."),
 "Q2D.2_A": Q("Mình đã phóng to đỉnh núi rồi đó: ba người ngã rạp trên đỉnh núi xanh, áo xanh lá, vàng, hồng đỏ; một người lấy tay che mắt. Bạn thấy họ đang cảm thấy gì?", [
   ("Chói mắt", "Bạn thấy họ bị chói mắt.", None),
   ("Sợ hãi", "Bạn thấy họ sợ hãi.", None),
   ("Kính sợ", "Bạn thấy họ kính sợ trước điều linh thiêng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn tay họ đang để đâu nhé.", None),
 ], fb="Ba tông đồ không dám nhìn thẳng vào ánh sáng.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Ba người được chọn lên núi cùng Thầy, nhưng lại không dám nhìn. Bạn thấy điều đó thế nào?", [
   ("Rất người", "Bạn thấy rất con người.", None),
   ("Lạ", "Bạn thấy lạ.", None),
   ("Như một bài học", "Bạn thấy có những điều quá lớn để nhìn thẳng.", None),
 ], fb="Họ là Phêrô, Giacôbê và Gioan.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi những người ở nửa trên là ai", "C4")),
 "Q2D.4_A": Q("Nếu bạn là một trong ba người ấy, bạn có dám nhìn lên không?", [
   ("Có", "Bạn sẽ cố nhìn lên.", None),
   ("Không", "Bạn cũng sẽ che mắt.", None),
   ("Nhìn qua kẽ tay", "Bạn sẽ hé nhìn qua kẽ tay.", None),
   ("Mình không biết", "Không biết cũng không sao, có lẽ chỉ khi ở đó mới biết.", None),
 ], fb="Đặt mình vào nhân vật là cách bước vào câu chuyện.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Áo ba người mang ba màu: xanh và vàng, xanh lá, đỏ. Bạn đoán những màu ấy có ý nghĩa gì không?", [
   ("Có ý nghĩa", "Bạn đoán màu áo mang ý nghĩa.", None),
   ("Chỉ để đẹp", "Bạn đoán chỉ để đẹp.", None),
   ("Để phân biệt ba người", "Bạn đoán để phân biệt ba người.", None),
 ], fb="Theo truyền thống, ba màu tượng trưng cho đức tin, hy vọng và tình yêu.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về màu áo ba tông đồ", "C4")),
 "Q2D.3_B": Q("Đức tin, hy vọng, tình yêu nằm rạp ngay dưới chân Chúa Giêsu. Bạn thấy hình ảnh ấy thế nào?", [
   ("Đẹp", "Bạn thấy hình ảnh đẹp.", None),
   ("Sâu sắc", "Bạn thấy sâu sắc.", None),
   ("Khó đoán ra", "Bạn thấy nếu không ai nói thì khó đoán ra.", None),
 ], fb="Màu sắc có thể mang cả một ý tưởng.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Ở mép trái, hai người quỳ chắp tay, như không thuộc câu chuyện. Bạn đoán họ là ai?", [
   ("Người đặt vẽ", "Bạn đoán họ liên quan đến người đặt vẽ.", None),
   ("Hai vị thánh", "Bạn đoán họ là hai vị thánh.", None),
   ("Mình không nhìn thấy họ", "Không sao, họ khá nhỏ; bạn thử nhìn mép trái, ngang đỉnh núi nhé.", None),
 ], fb="Họ thường được cho là thánh Justus và Pastor, bổn mạng của giáo phận Narbonne.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Bức tranh vốn được đặt vẽ cho một nhà thờ ở Pháp, nhưng chưa bao giờ đến đó. Bạn thấy điều đó thế nào?", [
   ("Tiếc", "Bạn thấy tiếc cho nhà thờ ấy.", None),
   ("Tự nhiên", "Bạn thấy tranh đẹp thì người ta muốn giữ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, số phận bức tranh còn nhiều khúc quanh.", None),
 ], fb="Hồng y Medici giữ lại tranh ở Rome.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi số phận bức tranh", "C8")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hai nửa khác nhau thế nào?", [
   ("Trên cân đối, dưới rối", "Bạn thấy nửa trên cân đối, nửa dưới hỗn loạn.", None),
   ("Trên sáng, dưới tối", "Bạn thấy nửa trên sáng, nửa dưới tối.", None),
   ("Trên ít người, dưới đông", "Bạn thấy nửa trên ít người, nửa dưới đông.", None),
   ("Mình không chắc", "Không sao, bạn thử che một nửa rồi nhìn nửa kia nhé.", None),
 ], fb="Hai nửa tương phản về ánh sáng, số người và trật tự.", d=q("Q2E.2")),
 "Q2E.2": Q("Có người từng chê hai nửa không ăn nhập; Goethe lại cho rằng chúng bổ sung cho nhau. Bạn đứng về phía nào?", [
   ("Không ăn nhập", "Bạn thấy hai nửa như hai bức tranh.", None),
   ("Bổ sung cho nhau", "Bạn thấy hai nửa cần nhau.", None),
   ("Chưa chắc", "Bạn chưa quyết được.", None),
 ], fb="Cuộc tranh luận về hai nửa kéo dài hàng thế kỷ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi vì sao tranh nổi tiếng", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa trên, chỉ nhìn nửa dưới. Bạn thấy bức tranh giống gì?", [
   ("Một cảnh chữa bệnh", "Bạn thấy một cảnh chữa bệnh.", None),
   ("Một cuộc cãi vã", "Bạn thấy một cuộc cãi vã.", None),
   ("Thiếu lời giải", "Bạn thấy thiếu điều mọi người đang chờ.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Có người còn đề nghị đổi tên tranh thành 'Chữa lành cậu bé'.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Mây sau Chúa Giêsu", "Bạn thấy vầng mây sau Chúa Giêsu sáng nhất.", q("Q2E.3_A")),
   ("Thân cậu bé", "Bạn thấy thân cậu bé sáng lên trong bóng tối.", q("Q2E.3_C")),
   ("Áo hồng người phụ nữ", "Bạn thấy áo hồng người phụ nữ bắt nắng.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng nửa trên trải đều, nửa dưới lóe lên từng mảng.", _light_entry=True),
 "Q2E.3_A": Q("Vầng mây sáng như tỏa ra từ Chúa Giêsu. Bạn thấy ánh sáng ấy tạo cảm giác gì?", [
   ("Bình an", "Bạn thấy bình an.", None),
   ("Siêu thoát", "Bạn thấy siêu thoát.", None),
   ("Chói lọi", "Bạn thấy chói lọi.", None),
 ], fb="Ánh sáng nửa trên là ánh sáng thiêng liêng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Áo trắng, đỏ, xanh lá, vàng, hồng nổi lên trên nền tối. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Mạnh mẽ", "Bạn thấy màu sắc mạnh mẽ.", None),
   ("Như đèn sân khấu", "Bạn thấy như được đèn chiếu.", None),
   ("Hơi gắt", "Bạn thấy hơi gắt.", None),
 ], fb="Sáng tối mạnh ở nửa dưới báo trước hội họa Baroque.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về phong cách", "C10")),
 "Q2E.3_C": Q("Ở nửa dưới, ánh sáng lóe lên trên vài thân hình giữa bóng tối. Bạn thấy điều đó làm gì?", [
   ("Dẫn mắt", "Bạn thấy nó dẫn mắt tới những người quan trọng.", None),
   ("Tạo kịch tính", "Bạn thấy nó tạo kịch tính.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm những mảng sáng ở nửa dưới nhé.", None),
 ], fb="Ánh sáng chọn ra những nhân vật chính.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to người phụ nữ quỳ rồi đó: tóc vàng búi, áo hồng choàng xanh, quỳ quay lưng, vặn vai chỉ về phía cậu bé. Bạn nghĩ nàng làm gì cho bức tranh?", [
   ("Nối hai nhóm", "Bạn thấy nàng nối nhóm tông đồ với gia đình cậu bé.", None),
   ("Dẫn mắt người xem", "Bạn thấy nàng dẫn mắt ta tới cậu bé.", None),
   ("Như một bức tượng", "Bạn thấy nàng như bức tượng giữa đám đông.", None),
   ("Mình không nhìn thấy nàng", "Không sao, bạn thử nhìn chính giữa nửa dưới, người áo hồng nhé.", None),
 ], fb="Vasari gọi nàng là 'nhân vật chính' của phần này.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người phụ nữ quỳ là ai", "C7")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Chúa Giêsu giang tay bình an, cậu bé vung tay đau đớn. Bạn thấy hai cánh tay ấy nói chuyện với nhau thế nào?",
   "Nếu không có nửa trên, bạn có tin cậu bé sẽ được chữa lành không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Chúa Giêsu bay trong ánh sáng, ba tông đồ ngay dưới thì che mắt. Bạn thấy khoảng cách giữa họ thế nào?",
   "Nếu ba tông đồ đứng dậy nhìn thẳng, bạn nghĩ ánh sáng còn mạnh như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Các tông đồ chỉ trỏ, gia đình cậu bé cầu xin. Bạn thấy hai nhóm ấy nhìn nhau thế nào?",
   "Nếu một tông đồ bước tới ôm cậu bé, bạn nghĩ cảnh sẽ đổi ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Người ôm sách nhìn ra, người phụ nữ quỳ quay lưng. Bạn thấy hai người ấy dẫn mắt bạn đi đâu?",
   "Nếu không có người nhìn ra, bạn có thấy mình bị kéo vào cảnh không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Đỉnh núi là dải ngăn giữa ánh sáng và bóng tối. Bạn thấy ba tông đồ nằm ở ranh giới ấy thế nào?",
   "Nếu không có đỉnh núi, bạn nghĩ hai nửa còn tách bạch không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Nửa trên dựng từ những tam giác, Chúa Giêsu ở đỉnh. Bạn thấy trật tự ấy đối lập với nửa dưới thế nào?",
   "Nếu nửa trên cũng rối như nửa dưới, bạn nghĩ mắt bạn sẽ dừng ở đâu?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Hy vọng", "Bạn thấy hy vọng từ ánh sáng phía trên.", q("Q3A.2_A")),
   ("Bất lực", "Bạn thấy sự bất lực ở phía dưới.", q("Q3A.2_B")),
   ("Căng thẳng", "Bạn thấy căng thẳng khắp nửa dưới.", q("Q3A.2_C")),
   ("Bình an", "Bạn thấy bình an ở nửa trên.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy đau đớn, bối rối, kính sợ và hy vọng cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Hy vọng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ánh sáng", "Bạn thấy nó ở ánh sáng.", None),
   ("Ở ngón tay chỉ lên", "Bạn thấy nó ở ngón tay chỉ lên núi.", None),
   ("Ở cậu bé đứng dậy", "Bạn thấy nó ở cậu bé đã đứng dậy.", None),
 ], fb="Hy vọng nối nửa dưới với nửa trên.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bất lực ấy làm bạn cảm thấy thế nào?", [
   ("Thương cảm", "Bạn thấy thương cảm.", None),
   ("Bức bối", "Bạn thấy bức bối.", None),
   ("Gần gũi", "Bạn thấy gần gũi vì ai cũng từng bất lực.", None),
 ], fb="Nửa dưới là thế giới của con người, với giới hạn của nó.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bất lực rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt các tông đồ", "Bạn chọn những gương mặt bối rối.", q("Q3A.4")),
   ("Người cha", "Bạn chọn người cha ôm con.", q("Q3A.4")),
   ("Hai nửa tách rời", "Bạn chọn khoảng cách giữa hai nửa; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Nhìn lại cả nửa dưới, bạn thấy sự căng thẳng dồn nhiều nhất vào đâu?", [
   ("Ở cậu bé", "Bạn thấy nó ở cậu bé.", None),
   ("Ở những ngón tay", "Bạn thấy nó ở những ngón tay chỉ trỏ.", None),
   ("Ở người phụ nữ quỳ", "Bạn thấy nó ở dáng vặn người.", None),
 ], fb="Dáng người vặn vẹo báo trước trường phái Kiểu cách.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự bình an đến từ đâu, theo bạn?", [
   ("Từ Chúa Giêsu", "Bạn thấy nó từ Chúa Giêsu.", None),
   ("Từ mây sáng", "Bạn thấy nó từ vầng mây sáng.", None),
   ("Từ hình tam giác", "Bạn thấy nó từ bố cục cân đối.", None),
 ], fb="Nửa trên tinh khiết, cân đối.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ dưới lên trên, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ đau đớn đến bình an", "Bạn thấy từ đau đớn đến bình an.", None),
   ("Từ tối đến sáng", "Bạn thấy từ tối đến sáng.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ dưới lên một lần nữa nhé.", None),
 ], fb="Đọc tranh từ dưới lên là đi từ câu hỏi đến lời giải.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại cậu bé", "Bạn muốn nhìn lại cậu bé, mình cùng quay về bên phải nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đứng trước đám đông.", b("BRANCH_3B")),
   ("Hai cảnh trong một", "Bạn chọn nghĩ về hai nửa tranh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Đây là bức tranh cuối cùng của Raphael, đặt ở đầu linh cữu ông. Theo bạn, điều đó có làm bức tranh mang thêm ý nghĩa không?", [
   ("Có, như lời từ biệt", "Bạn thấy nó như lời từ biệt của họa sĩ.", None),
   ("Có, như di chúc", "Bạn thấy nó như di chúc nghệ thuật.", None),
   ("Không nhiều", "Bạn thấy bức tranh tự nó đã đủ ý nghĩa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Mấy ngày sau khi Raphael mất, bức tranh được đặt ở đầu linh cữu ông.", d=q("Q3A.6"),
    **trig("Người dùng hỏi số phận bức tranh", "C8")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy hai nửa đối lập.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý cậu bé, người để ý ánh sáng, người để ý người phụ nữ.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng ngang tầm đám đông dưới chân núi, và tông đồ ôm sách đang ngoảnh lại nhìn bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một người trong đám đông", "Bạn thấy mình như đang đứng giữa đám đông.", q("Q3B.2_A")),
   ("Như người được kể chuyện", "Bạn thấy mình như người được ông kể chuyện.", q("Q3B.2_B")),
   ("Như người nhìn lên núi", "Bạn thấy mình như đang ngước nhìn lên ánh sáng.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn ở giữa đám đông, bạn sẽ đứng gần nhóm nào?", [
   ("Các tông đồ", "Bạn đứng gần các tông đồ.", None),
   ("Gia đình cậu bé", "Bạn đứng gần gia đình cậu bé.", None),
   ("Người phụ nữ quỳ", "Bạn đứng gần người phụ nữ quỳ.", None),
 ], fb="Chọn chỗ đứng là chọn góc nhìn.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Có lời khuyên thời Phục Hưng: nên có một nhân vật nói cho khán giả biết chuyện gì đang xảy ra. Bạn thấy người ôm sách làm được điều đó không?", [
   ("Có", "Bạn thấy ông làm tốt vai người dẫn chuyện.", None),
   ("Một phần", "Bạn thấy ông chỉ gợi ý.", None),
   ("Không", "Bạn thấy ông cũng bối rối như mọi người.", None),
 ], fb="Kiến trúc sư Alberti từng khuyên như vậy.", d=q("Q3B.5"),
    **trig("Người dùng hỏi người ngồi ôm sách là ai", "C6")),
 "Q3B.2_C": Q("Từ dưới nhìn lên, Chúa Giêsu ở rất cao, rất xa. Bạn thấy khoảng cách ấy thế nào?", [
   ("Xa vời", "Bạn thấy xa vời.", None),
   ("Như mục tiêu", "Bạn thấy như một mục tiêu để hướng tới.", None),
   ("Gần hơn mình tưởng", "Bạn thấy chỉ cần ngước lên là thấy.", None),
 ], fb="Khoảng cách trong tranh cũng là khoảng cách giữa con người và cái thiêng.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng cậu bé quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Cứu tôi", "Bạn nghe cậu kêu cứu.", None),
   ("Nhìn lên kìa", "Bạn nghe cậu chỉ lên trời.", None),
   ("Mình không đoán được", "Một cậu bé đang đau đớn thì khó nói thành lời, có lẽ ánh mắt đã đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh treo trên bàn thờ, bạn đứng dưới nhìn lên như người đi lễ. Bức tranh khi ấy sẽ nói gì với bạn?", [
   ("Hãy cầu nguyện", "Bạn nghe nó mời cầu nguyện.", None),
   ("Đừng mất hy vọng", "Bạn nghe nó nói đừng mất hy vọng.", None),
   ("Hãy nhìn lên", "Bạn nghe nó bảo hãy nhìn lên.", None),
 ], fb="Bức tranh được làm để treo trên bàn thờ, nhìn từ dưới lên.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh ghép hai cảnh: phép lạ trên núi và sự bất lực dưới chân núi. Bạn thấy hai cảnh ấy là một hay hai?", [
   ("Là một", "Bạn thấy hai cảnh là một câu chuyện.", q("Q3C.2_A")),
   ("Là hai", "Bạn thấy hai cảnh tách rời.", q("Q3C.2_B")),
   ("Vừa một vừa hai", "Bạn thấy chúng tách mà vẫn nối.", q("Q3C.2_C")),
 ], fb="Goethe viết: 'Hai cảnh là một'.",
    **trig("Người dùng hỏi hai cảnh là gì", "C3")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn gặp khó khăn rồi được giúp đỡ từ một nơi không ngờ. Khoảnh khắc ấy có giống hai nửa bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra lời giải thường đến từ nơi khác.", None),
   ("Không, mình tự vượt qua", "Bạn thấy mình tự vượt qua.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Raphael thêm cảnh thứ hai khi đang đua với một bức tranh có hình vẽ phác của Michelangelo. Bạn nghĩ cuộc đua ấy giúp hay hại bức tranh?", [
   ("Giúp", "Bạn thấy cuộc đua đẩy Raphael vẽ hay hơn.", None),
   ("Hại", "Bạn thấy nó làm tranh quá tải.", None),
   ("Mình không chắc", "Không chắc cũng không sao, người xem đã tranh luận điều này hàng thế kỷ.", None),
 ], fb="Raphael thêm mười chín nhân vật so với thiết kế ban đầu.", d=q("Q3C.3"),
    **trig("Người dùng hỏi về cuộc đua", "C2")),
 "Q3C.2_C": Q("Nửa trên trật tự, nửa dưới hỗn loạn, nhưng ngón tay, ánh mắt và cánh tay cậu bé nối chúng lại. Bạn thấy sợi dây nối nào rõ nhất?", [
   ("Ngón tay chỉ lên", "Bạn thấy ngón tay chỉ lên núi.", None),
   ("Cánh tay cậu bé", "Bạn thấy cánh tay cậu bé vung lên.", None),
   ("Ánh sáng", "Bạn thấy ánh sáng tràn xuống.", None),
 ], fb="Những sợi dây nối làm hai nửa thành một.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như hai cảnh trong một. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như hai nửa của một câu chuyện. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nối hai nửa, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó cảm động hơn", "Bạn thấy bức tranh cảm động hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người cha ôm con", "Bạn muốn nhìn lại cậu bé và người cha, mình cùng quay về đó nhé.", b("BRANCH_2B")),
 ], fb="Nối hai nửa thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Hai cảnh là gì?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Nửa trên có ai?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Cậu bé bị làm sao?", "", q("Q3D.2_D"), {"context": ["C5", "C10"]}),
   ("Người ôm sách và người phụ nữ?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Số phận bức tranh?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Vì sao từng nổi tiếng nhất?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Đây là bức tranh cuối cùng của Raphael, vẽ trong cuộc đua với một bức có hình phác của Michelangelo. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó như một trận đấu", "Bạn thấy bức tranh như một trận đấu nghệ thuật.", S4),
   ("Có, thấy nó như lời từ biệt", "Bạn thấy bức tranh như lời từ biệt.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết hoàn cảnh giúp mình đoán ý người vẽ."),
 "Q3D.2_B": Q("Trên núi là phép hiển dung; dưới núi, các tông đồ chờ Thầy về để chữa cậu bé. Bạn có muốn nhìn lại nửa trên không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ngẩng lên nửa trên nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Môsê và Êlia hai bên; ba tông đồ trên núi mang màu đức tin, hy vọng, tình yêu. Bạn có muốn nhìn lại đỉnh núi không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đỉnh núi nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Mỗi nhân vật nửa trên đều có tên và ý nghĩa."),
 "Q3D.2_D": Q("Cậu bé đang được chữa lành; bệnh động kinh thời ấy bị gắn với mặt trăng và ma quỷ. Bạn thấy điều gì đáng suy nghĩ nhất?", [
   ("Nỗi sợ thời ấy", "Bạn suy nghĩ về nỗi sợ bệnh tật thời ấy.", S4),
   ("Phép chữa lành", "Bạn suy nghĩ về phép chữa lành.", S4),
   ("Tên Raphael", "Bạn suy nghĩ về tên Raphael nghĩa là 'Thiên Chúa đã chữa lành'.", S4),
 ], fb="Bức tranh cuối của Raphael nói về sự chữa lành."),
 "Q3D.2_E": Q("Người ôm sách là người dẫn chuyện; người phụ nữ quỳ là 'nhân vật chính' theo Vasari. Bạn thấy ai quan trọng hơn?", [
   ("Người ôm sách", "Bạn thấy người dẫn chuyện quan trọng hơn.", None),
   ("Người phụ nữ quỳ", "Bạn thấy người phụ nữ quan trọng hơn.", None),
   ("Cả hai", "Bạn thấy cả hai cùng dẫn mắt người xem.", None),
 ], fb="Hai nhân vật cùng giúp người xem hiểu cảnh.", d=S4),
 "Q3D.2_F": Q("Tranh đặt ở đầu linh cữu Raphael, bị Napoléon mang về Paris, rồi trở về Vatican. Bạn thấy hành trình ấy thế nào?", [
   ("Ly kỳ", "Bạn thấy ly kỳ.", S4),
   ("Buồn", "Bạn thấy buồn.", S4),
   ("Cho thấy tranh được quý", "Bạn thấy ai cũng muốn giữ bức tranh.", S4),
 ], fb="Số phận một bức tranh cũng là một câu chuyện."),
 "Q3D.2_G": Q("Hơn 300 năm, đây là bức tranh sơn dầu nổi tiếng nhất thế giới; rồi danh tiếng giảm nhanh ở thế kỷ 20. Bạn nghĩ vì sao?", [
   ("Vì khẩu vị thay đổi", "Bạn nghĩ khẩu vị người xem thay đổi.", S4),
   ("Vì tranh quá phức tạp", "Bạn nghĩ tranh quá đông, quá kịch tính.", S4),
   ("Mình không chắc", "Không chắc cũng không sao, danh tiếng nghệ thuật luôn đổi thay.", S4),
 ], fb="Danh tiếng một tác phẩm có thể kéo dài hàng thế kỷ rồi giảm rất nhanh."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người cha", "Bạn nhìn từ người cha: con mình đau đớn, không ai giúp được.", None),
   ("Qua mắt một tông đồ dưới núi", "Bạn nhìn từ một tông đồ: muốn giúp mà không làm được.", None),
   ("Qua mắt Phêrô trên núi", "Bạn nhìn từ Phêrô: ánh sáng chói đến không dám nhìn.", None),
   ("Qua mắt Raphael", "Bạn nhìn từ Raphael: bức tranh cuối cùng của đời mình.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước hai nửa tranh ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Chúa Giêsu áo trắng bay lên giữa mây sáng, hai nhà tiên tri hai bên.",
  "Bạn đã để ý cậu bé mắt trợn, tay vung lên, trong vòng tay người cha.",
  "Bạn nhớ các tông đồ dưới núi chỉ trỏ bối rối, và người ôm sách ngoảnh lại nhìn bạn.",
  "Bạn đã thấy ba tông đồ ngã rạp trên đỉnh núi, che mắt trước ánh sáng.",
  "Bạn nhớ người phụ nữ áo hồng quỳ giữa, nối hai nhóm người ở nửa dưới.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
