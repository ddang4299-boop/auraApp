"""Kịch bản Socratic: Chúa Kitô chịu đánh đòn (Piero della Francesca). Chạy: python content/paintings/flagellation-of-christ/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Flagellation of Christ (Piero della Francesca)"
BRIEF = {
 "title_vi": "Chúa Kitô chịu đánh đòn", "artist_vi": "Piero della Francesca", "painting_type": "religious",
 "figure_terms": "các nhân vật",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Cảnh trong hành lang", "short": "Cảnh trong hành lang",
   "keywords": ["hành lang", "người bị trói", "cái cột", "cầm roi", "đánh đòn", "phía sau"]},
  {"id": "BRANCH_2B", "title": "Ba người đàn ông", "short": "Ba người đàn ông",
   "keywords": ["ba người", "phía trước", "bên phải", "chàng trai", "người râu", "chân trần"]},
  {"id": "BRANCH_2C", "title": "Người ngồi trên ghế", "short": "Người ngồi trên ghế",
   "keywords": ["người ngồi", "cái ghế", "mũ cao", "bên trái", "ngai", "nhìn"]},
  {"id": "BRANCH_2D", "title": "Trần và sàn kẻ ô", "short": "Trần và sàn kẻ ô",
   "keywords": ["sàn nhà", "trần nhà", "ô vuông", "cột", "phối cảnh", "kiến trúc"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Sự tĩnh lặng lạ lùng", "focus": "một cảnh bạo lực mà không ai xao động"},
                 "BRANCH_3B": {"title": "Người xem là người thứ tư", "focus": "người xem đứng gần ba người đàn ông"},
                 "BRANCH_3C": {"title": "Hai thời gian trong một khung", "focus": "cảnh phía sau và cảnh phía trước như hai thời khác nhau"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh nhỏ vĩ đại", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "nổi tiếng", "urbino"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, vì sao nổi tiếng",
   "content": "Piero della Francesca vẽ bức tranh khoảng 1459–1460; tranh hiện ở Phòng trưng bày Quốc gia vùng Marche tại Urbino, Ý. Nhà sử học nghệ thuật Kenneth Clark gọi đây là 'bức tranh nhỏ vĩ đại nhất thế giới'. Bố cục phức tạp và khác thường của nó đã sinh ra rất nhiều giả thuyết trái ngược nhau."},
  {"code": "C2", "topic": "Hai cảnh trong một khung", "source": W, "keywords": ["vẽ gì", "cảnh gì", "đánh đòn", "ba người không để ý"],
   "trigger_condition": "Hỏi bức tranh vẽ cảnh gì",
   "content": "Đề tài là cảnh người La Mã đánh đòn Chúa Giêsu trong cuộc Khổ nạn. Cảnh ấy diễn ra trong một hành lang có mái ở khoảng giữa tranh, trong khi ba người đàn ông ở phía trước bên phải dường như không để ý gì tới chuyện đang xảy ra phía sau họ."},
  {"code": "C3", "topic": "Chữ ký của họa sĩ", "source": W, "keywords": ["chữ ký", "dòng chữ", "ký tên", "dưới ghế"],
   "trigger_condition": "Hỏi họa sĩ có ký tên không",
   "content": "Bức tranh được ký ngay dưới chỗ người ngồi trên ghế, bằng tiếng Latin: 'Tác phẩm của Piero xứ Borgo Santo Sepolcro', tên quê hương của họa sĩ."},
  {"code": "C4", "topic": "Hai nguồn sáng, hai thời gian", "source": W, "keywords": ["ánh sáng", "hai nguồn sáng", "hai thời gian", "khung tranh", "họ đã tụ họp"],
   "trigger_condition": "Hỏi về ánh sáng, vì sao có hai cảnh tách rời",
   "content": "Cảnh đánh đòn được chiếu sáng từ bên phải, còn cảnh ngoài trời phía trước lại được chiếu từ bên trái. Vì thế nhiều người cho rằng bức tranh ghép hai thời gian khác nhau. Khung tranh ban đầu có khắc câu Latin 'Convenerunt in unum' (Họ đã tụ họp lại), lấy từ Thánh Vịnh 2."},
  {"code": "C5", "topic": "Người ngồi trên ghế", "source": W, "certainty": "contested", "keywords": ["người ngồi", "philatô", "mũ đỏ", "hoàng đế", "byzantine"],
   "trigger_condition": "Hỏi người ngồi trên ghế là ai",
   "content": "Theo một nghĩa, người ngồi chắc chắn là quan tổng trấn Philatô, nhân vật quen thuộc của đề tài. Nhưng chiếc mũ đỏ vành hất lên của ông giống mũ của hoàng đế Byzantine Gioan VIII Palaiologos trên một huy chương của Pisanello, nên có người cho rằng ông mang cả gương mặt ấy."},
  {"code": "C6", "topic": "Ba người đàn ông là ai", "source": W, "certainty": "contested", "keywords": ["ba người", "là ai", "chàng trai", "quá khứ hiện tại tương lai"],
   "trigger_condition": "Hỏi ba người phía trước là ai",
   "content": "Phần lớn tranh luận xoay quanh ba người phía trước. Có người cho rằng họ tượng trưng cho quá khứ, hiện tại và tương lai, hoặc ba tuổi đời của con người; có người cho rằng họ là người đương thời, hoặc những nhân vật liên quan tới cuộc Khổ nạn, hoặc mang nhiều danh tính cùng lúc. Chân dung người râu ở phía trước được coi là có cường độ biểu cảm hiếm thấy thời ấy."},
  {"code": "C7", "topic": "Cách hiểu truyền thống ở Urbino", "source": W, "certainty": "contested", "keywords": ["oddantonio", "montefeltro", "bị ám sát", "urbino"],
   "trigger_condition": "Hỏi cách hiểu truyền thống",
   "content": "Theo cách hiểu vẫn được giữ ở Urbino, chàng trai ở giữa là Oddantonio da Montefeltro, Công tước Urbino, bị ám sát năm 1444 cùng hai cố vấn đứng hai bên; cái chết vô tội của anh được so với Chúa. Nhưng có lý lẽ phản bác: người kế vị Federico đã cam kết không ghi nhớ những xúc phạm đối với Oddantonio, và Oddantonio được chôn trong một ngôi mộ không tên."},
  {"code": "C8", "topic": "Cách hiểu chính trị", "source": W, "certainty": "contested", "keywords": ["constantinople", "thập tự chinh", "bessarion", "chính trị"],
   "trigger_condition": "Hỏi bức tranh có thông điệp chính trị không",
   "content": "Một hướng hiểu khác xem bức tranh là thông điệp chính trị của Hồng y Bessarion: Chúa bị đánh đòn tượng trưng cho nỗi khổ của Constantinople, vừa rơi vào tay quân Ottoman năm 1453, và của cả Kitô giáo; bức tranh như lời kêu gọi tham gia thập tự chinh."},
  {"code": "C9", "topic": "Hai người cha mất con", "source": W, "certainty": "contested", "keywords": ["hai người cha", "mất con", "cây nguyệt quế", "quỳ", "bàn thờ"],
   "trigger_condition": "Hỏi về chàng trai ở giữa, cây phía sau",
   "content": "Nhà nghiên cứu Marilyn Aronberg Lavin cho rằng hai người đàn ông lớn tuổi là hai người cha vừa mất con, chàng trai ở giữa tượng trưng cho những người con ấy, đầu anh được cây nguyệt quế, biểu tượng vinh quang, bao quanh. Bà cho rằng tranh treo trên một bàn thờ có mặt trước đúng bằng kích thước tranh, nên phối cảnh chỉ trông đúng với người đang quỳ trước nó."},
  {"code": "C10", "topic": "Hình học và sự tĩnh lặng", "source": W, "keywords": ["phối cảnh", "hình học", "kiến trúc", "tĩnh lặng", "tỉ lệ"],
   "trigger_condition": "Hỏi về kiến trúc, phối cảnh",
   "content": "Bức tranh được ngưỡng mộ vì phép phối cảnh đường thẳng, vì cách vẽ hành lang rất thật so với kích thước con người, vì trật tự hình học của bố cục, và vì bầu không khí tĩnh lặng bao trùm."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ba người đàn ông phía trước là ai?",
                     "Vì sao không ai để ý cảnh đánh đòn?", "Vì sao bức tranh được gọi là bí ẩn?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: bên trái là một hành lang có người bị trói vào cột, bên phải là ba người đàn ông đứng ngoài trời. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Lạ, như hai bức tranh ghép lại", "Cảm giác ấy có cơ sở: hai cảnh như không liên quan gì tới nhau.", q("Q1.1_A")),
   ("Tĩnh lặng đến lạ", "Một cảnh đánh đòn mà không ai la hét, không ai vội vàng.", q("Q1.1_B")),
   ("Chính xác như bản vẽ kỹ thuật", "Sàn, trần, cột đều thẳng hàng như được đo bằng thước.", q("Q1.1_C")),
   ("Bí ẩn", "Nhiều người cũng thấy vậy: ba người phía trước là ai, đang nói gì?", q("Q1.1_D")),
   ("Buồn, nặng nề", "Một người bị trói chịu đòn ở phía xa, như bị bỏ quên.", q("Q1.1_E")),
   ("Đẹp và hài hòa", "Màu sắc nhẹ, ánh sáng trong, kiến trúc thanh lịch.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác hai bức tranh ghép lại đến từ đâu, theo bạn?", [
   ("Hai cảnh không nhìn nhau", "Ba người phía trước không hề quay lại nhìn cảnh phía sau.", b("BRANCH_2B")),
   ("Một trong nhà, một ngoài trời", "Bên trái là hành lang có mái, bên phải là quảng trường.", b("BRANCH_2D")),
   ("Hai kiểu ánh sáng", "Hai bên như được chiếu sáng theo những cách khác nhau.", b("BRANCH_2E"), CL),
   ("Người ngồi ở xa nhìn chăm chú", "Chỉ có người ngồi trên ghế là đang nhìn cảnh đánh đòn.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem hai cảnh ấy được ghép lại thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tĩnh lặng trong một cảnh bạo lực là điều đáng để ý. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người bị trói đứng thẳng", "Người bị trói đứng yên, không quằn quại.", b("BRANCH_2A")),
   ("Những người cầm roi", "Những người cầm roi giơ tay lên mà như đứng im.", b("BRANCH_2A")),
   ("Ba người đang trò chuyện", "Ba người phía trước bình thản như đang nói chuyện thường ngày.", b("BRANCH_2B")),
   ("Người ngồi bất động", "Người ngồi trên ghế nhìn mà không phản ứng.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm hiểu sự tĩnh lặng lạ lùng ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự chính xác hiện rõ nhất ở đâu, theo bạn?", [
   ("Sàn nhà kẻ ô", "Những ô gạch thu nhỏ dần về phía sau.", b("BRANCH_2D")),
   ("Trần nhà kẻ ô", "Trần nhà có những ô vuông đều đặn.", b("BRANCH_2D")),
   ("Hàng cột thẳng", "Những cây cột thẳng tắp đứng đều nhau.", b("BRANCH_2E"), CL),
   ("Dáng đứng các nhân vật", "Các nhân vật đứng thẳng như những cây cột.", b("BRANCH_2B")),
 ], fb="Họa sĩ của bức tranh này còn là một nhà toán học, và điều đó hiện rõ.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy điều gì khó hiểu nhất?", [
   ("Ba người phía trước", "Họ là ai và vì sao lại đứng đó?", b("BRANCH_2B")),
   ("Người ngồi đội mũ lạ", "Một người đội mũ cao vành hất lên, rất khác lạ.", b("BRANCH_2C")),
   ("Hai cảnh không liên quan", "Hai cảnh như ở hai thế giới.", b("BRANCH_2E")),
   ("Bức tượng trên cột", "Trên đỉnh cột có một bức tượng nhỏ màu vàng.", b("BRANCH_2A")),
 ], fb="Bức tranh này đã sinh ra rất nhiều giả thuyết, và bạn đang bắt đầu đi tìm.", condition="Q1 == D"),
 "Q1.1_E": Q("Nỗi buồn trong tranh thường bám vào một chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người bị trói ở xa", "Người bị trói nhỏ bé ở cuối hành lang.", b("BRANCH_2A")),
   ("Sự thờ ơ của ba người", "Ba người không để ý tới người đang chịu đòn.", b("BRANCH_2B")),
   ("Người ngồi chỉ nhìn", "Người ngồi trên ghế nhìn mà không can thiệp.", b("BRANCH_2C")),
   ("Khoảng cách giữa hai cảnh", "Khoảng cách làm người bị trói như bị bỏ quên.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo nỗi buồn ấy trên bức tranh nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Vẻ đẹp hài hòa hiện ra qua nhiều chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh sáng trong trẻo", "Ánh sáng sáng và đều, không có bóng gắt.", b("BRANCH_2E"), CL),
   ("Màu áo nhẹ nhàng", "Áo xanh, đỏ, vàng của các nhân vật rất thanh nhã.", b("BRANCH_2B")),
   ("Kiến trúc thanh lịch", "Cột trắng, trần kẻ ô, sàn hoa văn.", b("BRANCH_2D")),
   ("Bầu trời và cây xanh", "Phía sau ba người có bầu trời và một tán cây.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem vẻ hài hòa ấy được dựng nên thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Cảnh phía sau bên trái", "Mình cùng nhìn cảnh trong hành lang nhé.", b("BRANCH_2A")),
   ("Ba người phía trước", "Mình cùng nhìn ba người đàn ông nhé.", b("BRANCH_2B")),
   ("Người ngồi ngoài cùng bên trái", "Mình cùng nhìn người ngồi trên ghế nhé.", b("BRANCH_2C")),
   ("Trần và sàn", "Mình cùng nhìn kiến trúc nhé.", b("BRANCH_2D")),
   ("Ánh sáng và bố cục", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn cảnh trong hành lang phía sau nhé. Điều gì ở đây giữ mắt bạn lại đầu tiên?", [
   ("Người bị trói vào cột", "Một người đứng thẳng, tay bị trói vào một cây cột trắng.", q("Q2A.2_A")),
   ("Những người cầm roi", "Hai người giơ roi lên, như sắp đánh.", q("Q2A.2_B")),
   ("Bức tượng trên đỉnh cột", "Trên cột có một bức tượng nhỏ màu vàng.", q("Q2A.2_C")),
   ("Người quay lưng", "Có một người quay lưng lại phía người xem, đội khăn.", q("Q2A.2_B")),
 ], fb="Cảnh phía sau là đề tài chính của bức tranh, nhưng lại được đặt rất xa."),
 "Q2A.2_A": Q("Bạn thử nhìn người bị trói: đứng thẳng, gương mặt bình thản, thân người sáng. Bạn thấy người ấy thế nào?", [
   ("Bình thản lạ lùng", "Không đau đớn, không sợ hãi, như chấp nhận mọi thứ.", None),
   ("Cao quý", "Đứng thẳng như một bức tượng cổ.", None),
   ("Cô đơn", "Một mình giữa những người đang hành hạ.", None),
   ("Mình không nhìn rõ", "Người ấy khá nhỏ trong tranh, thử phóng to phía bên trái nhé.", None),
 ], fb="Người bị trói được vẽ bình thản như một bức tượng, khác hẳn các tranh cùng đề tài.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi bức tranh vẽ cảnh gì", "C2")),
 "Q2A.3_A": Q("Người bị trói là nhân vật chính của đề tài, vậy mà lại ở xa và nhỏ. Bạn nghĩ vì sao họa sĩ làm vậy?", [
   ("Để người xem phải tìm", "Như một điều quan trọng bị giấu sau những điều khác.", None),
   ("Để nói về sự thờ ơ", "Người ta thường không để ý tới nỗi đau ở xa.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, nhiều nhà nghiên cứu cũng đang tranh luận.", None),
 ], fb="Đặt nhân vật chính ở xa là một trong những lựa chọn khó hiểu nhất của bức tranh.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho người bị trói một từ, bạn chọn từ nào?", [
   ("Nhẫn nhục", "Chịu đựng mà không phản kháng.", None),
   ("Thanh thản", "Như tâm hồn ở một nơi khác.", None),
   ("Bị lãng quên", "Như không ai để ý tới.", None),
   ("Kiên định", "Đứng thẳng như không gì lay chuyển được.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Những người cầm roi giơ tay lên, nhưng trông như đứng im. Bạn thấy chuyển động của họ thế nào?", [
   ("Như bị đông cứng", "Như một bức ảnh chụp đúng khoảnh khắc giơ roi.", None),
   ("Như đang múa", "Dáng giơ tay nhẹ nhàng như một điệu múa.", None),
   ("Thiếu sức mạnh", "Không thấy sự dữ dội của một trận đòn.", None),
 ], fb="Bạo lực được vẽ tĩnh lặng là điều khiến bức tranh rất lạ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu những người cầm roi được vẽ dữ dội, gương mặt hung tợn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Đau đớn và kịch tính hơn", "Người xem sẽ bị cuốn vào cảnh bạo lực.", None),
   ("Mất đi sự tĩnh lặng", "Không còn bầu không khí lặng lẽ đặc biệt.", None),
   ("Ba người phía trước sẽ khó thờ ơ hơn", "Một cảnh dữ dội sẽ khó bị phớt lờ.", None),
 ], fb="Thử thay đổi một chi tiết giúp thấy lựa chọn của họa sĩ.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử phóng to đỉnh cây cột: có một bức tượng nhỏ màu vàng, giơ tay. Bạn nghĩ bức tượng ấy là gì?", [
   ("Một vị thần cổ", "Một bức tượng kiểu La Mã cổ đại.", None),
   ("Một biểu tượng quyền lực", "Như đại diện cho kẻ đang cầm quyền.", None),
   ("Mình không nhìn rõ", "Bức tượng rất nhỏ, thử phóng to đỉnh cột trắng nhé.", None),
 ], fb="Bức tượng nhỏ trên đỉnh cột là một chi tiết ít người để ý.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Một bức tượng sáng vàng ở trên, người bị trói ở dưới. Bạn thấy hai hình ảnh ấy nói gì với nhau?", [
   ("Quyền lực trần thế và người chịu đau", "Một bên là quyền lực, một bên là sự hy sinh.", b("BRANCH_3C")),
   ("Thế giới cũ và thế giới mới", "Tượng cổ và nhân vật của một đức tin mới.", b("BRANCH_3C")),
   ("Mình muốn biết thêm", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Đặt hai hình ảnh theo chiều dọc có thể tạo nên một sự đối lập rất mạnh."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ba người đàn ông đứng phía trước bên phải nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Chàng trai ở giữa", "Một chàng trai trẻ, chân trần, áo đỏ, tóc vàng.", q("Q2B.2_A")),
   ("Người râu bên trái", "Một người đàn ông có râu, gương mặt rất có hồn.", q("Q2B.2_B")),
   ("Người áo gấm bên phải", "Một người mặc áo gấm xanh lộng lẫy.", q("Q2B.2_C")),
   ("Không ai quay lại", "Không ai trong ba người quay lại nhìn cảnh đánh đòn.", q("Q2B.2_D")),
 ], fb="Ba người phía trước là bí ẩn lớn nhất của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn chàng trai ở giữa: chân trần, ánh mắt nhìn xa, đứng thẳng. Chàng trai cho bạn cảm giác gì?", [
   ("Ngây thơ", "Một gương mặt trẻ, trong trẻo.", None),
   ("Như không thuộc về thế giới này", "Chân trần, ánh mắt xa xăm như một thiên thần.", None),
   ("Buồn", "Có một nỗi buồn khó gọi tên.", None),
   ("Bình thản", "Một sự yên tĩnh sâu.", None),
 ], fb="Chàng trai ở giữa là nhân vật được tranh luận nhiều nhất.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi chàng trai là ai", "C9")),
 "Q2B.3_A": Q("Bạn thử nhìn phía sau đầu chàng trai: có một tán cây xanh. Tán cây ấy làm gì cho chàng?", [
   ("Như một vầng hào quang", "Tán cây bao quanh đầu như một vầng sáng.", None),
   ("Làm chàng nổi bật", "Nền xanh tách chàng khỏi bầu trời và kiến trúc.", None),
   ("Mình chưa để ý", "Thử nhìn ngay phía sau đầu chàng trai nhé.", None),
 ], fb="Một chi tiết thiên nhiên có thể là một biểu tượng.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho chàng trai một từ, bạn chọn từ nào?", [
   ("Thuần khiết", "Như chưa vướng bụi trần.", None),
   ("Xa xôi", "Như đang ở một nơi khác.", None),
   ("Vô tội", "Như một người không có lỗi gì.", None),
   ("Bí ẩn", "Không biết chàng là ai, đang nghĩ gì.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bạn thử nhìn thật lâu vào gương mặt người râu bên trái: nếp nhăn, ánh mắt, chòm râu. Ông trông như thế nào?", [
   ("Đang nói điều gì quan trọng", "Miệng hơi mở như đang giải thích.", None),
   ("Lo âu", "Gương mặt có chút lo lắng.", None),
   ("Thông thái", "Một gương mặt của người hiểu biết.", None),
 ], fb="Gương mặt người râu được coi là một chân dung có cường độ biểu cảm hiếm thấy thời ấy.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi ba người là ai", "C6")),
 "Q2B.3_B": Q("Người râu có vẻ đang nói, người áo gấm thì lắng nghe. Bạn nghĩ họ đang nói chuyện gì?", [
   ("Chuyện chính trị", "Có thể là chuyện quyền lực, chiến tranh.", None),
   ("Chuyện đau buồn", "Có thể là một mất mát nào đó.", None),
   ("Chuyện thường ngày", "Có thể chẳng có gì quan trọng.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, chính các học giả cũng chưa đồng ý.", None),
 ], fb="Câu chuyện của ba người là điều đã sinh ra hàng chục giả thuyết.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết các giả thuyết", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Người bên phải mặc áo gấm xanh hoa văn vàng, rất lộng lẫy. Bộ áo ấy nói gì về ông?", [
   ("Một người giàu có", "Áo gấm như vậy hẳn rất đắt tiền.", None),
   ("Một người có quyền thế", "Trang phục của người có địa vị.", None),
   ("Một người thời Phục Hưng", "Trang phục giống thời của họa sĩ hơn là thời cổ.", None),
 ], fb="Trang phục là manh mối cho biết ba người có thể thuộc thời nào.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Ba người phía trước mặc trang phục thời họa sĩ, còn cảnh phía sau là chuyện cổ xưa. Bạn thấy điều ấy gợi gì?", [
   ("Hai thời gian khác nhau", "Như quá khứ và hiện tại cùng trong một khung.", None),
   ("Chuyện xưa vẫn liên quan tới hôm nay", "Như nỗi đau xưa phản chiếu chuyện hôm nay.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Trộn hai thời gian trong một bức tranh là một cách kể chuyện rất tinh tế.", d=b("BRANCH_3C")),
 "Q2B.2_D": Q("Ba người đứng rất gần người xem mà không hề quay lại nhìn cảnh phía sau. Bạn cảm thấy thế nào về điều đó?", [
   ("Khó chịu", "Như họ thờ ơ trước nỗi đau của người khác.", None),
   ("Tò mò", "Có lẽ chuyện của họ còn quan trọng hơn.", None),
   ("Bình thường", "Có thể họ ở một thời gian khác, không thấy được.", None),
 ], fb="Sự thờ ơ hay sự tách biệt của ba người là chìa khóa của nhiều cách hiểu.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người ngồi trên ghế ở ngoài cùng bên trái nhé. Điều gì ở ông thu hút bạn đầu tiên?", [
   ("Thứ đội trên đầu", "Ông đội một chiếc mũ cao, vành hất lên.", q("Q2C.2_A")),
   ("Ánh mắt hướng vào cảnh đánh đòn", "Ông ngồi trên ghế, nhìn thẳng vào cảnh đánh đòn.", q("Q2C.2_B")),
   ("Dòng chữ dưới chân", "Bên dưới chỗ ông ngồi có một dòng chữ nhỏ.", q("Q2C.2_C")),
   ("Áo choàng xanh và đôi giày đỏ", "Ông mặc áo choàng và đi giày màu nổi bật.", q("Q2C.2_A")),
 ], fb="Người ngồi trên ghế là người duy nhất thật sự nhìn cảnh đánh đòn."),
 "Q2C.2_A": Q("Bạn thử nhìn kỹ chiếc mũ cao của người ngồi: vành hất lên, rất khác mọi người. Bạn nghĩ chiếc mũ cho biết điều gì?", [
   ("Ông đến từ phương xa", "Một chiếc mũ lạ có thể là của người nước ngoài.", None),
   ("Ông có quyền lực", "Mũ cao thường là dấu hiệu của người cầm quyền.", None),
   ("Ông là một nhân vật đặc biệt", "Chiếc mũ làm ông khác hẳn mọi người.", None),
 ], fb="Chiếc mũ của người ngồi là một manh mối quan trọng cho các giả thuyết.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người ngồi là ai", "C5")),
 "Q2C.3_A": Q("Người ngồi trên ghế là người ra lệnh cho cảnh đánh đòn. Bạn thấy ông có vẻ gì?", [
   ("Thờ ơ", "Ngồi nhìn mà không biểu lộ cảm xúc.", None),
   ("Quyền lực", "Ngồi trên cao như người quyết định.", None),
   ("Mệt mỏi", "Như một người đã chán chuyện này.", None),
 ], fb="Thái độ của người ngồi kể về quyền lực và trách nhiệm.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Người ngồi nhìn cảnh đánh đòn, còn ba người phía trước thì không. Bạn thấy sự khác biệt ấy nói gì?", [
   ("Ông ở trong câu chuyện, họ ở ngoài", "Ông thuộc về cảnh cổ xưa, họ thì không.", None),
   ("Ông chịu trách nhiệm", "Người ra lệnh phải nhìn hậu quả.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Ai nhìn và ai không nhìn là một câu hỏi lớn của bức tranh.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Dưới chỗ người ngồi có một dòng chữ Latin nhỏ. Bạn đoán nó là gì?", [
   ("Chữ ký của họa sĩ", "Họa sĩ có thể ký tên ở chỗ này.", None),
   ("Tên của người ngồi", "Có thể là tên nhân vật.", None),
   ("Một câu Kinh Thánh", "Có thể là một câu trích dẫn.", None),
 ], fb="Dòng chữ nhỏ là một manh mối về người tạo ra bức tranh.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về chữ ký", "C3")),
 "Q2C.3_C": Q("Họa sĩ ký tên ngay dưới chân người ra lệnh đánh đòn. Bạn thấy vị trí ấy có ý nghĩa gì không?", [
   ("Có thể là tình cờ", "Có lẽ đó chỉ là một chỗ trống phù hợp.", None),
   ("Như một lời nhận trách nhiệm", "Như họa sĩ cũng là người chứng kiến.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Vị trí chữ ký đôi khi cũng mở ra những câu hỏi thú vị.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn kiến trúc nhé: trần kẻ ô, sàn hoa văn, hàng cột. Điều gì ở đây bạn thấy trước tiên?", [
   ("Sàn hoa văn", "Sàn gạch có những ô hoa văn hình học thu nhỏ dần.", q("Q2D.2_A")),
   ("Trần kẻ ô", "Trần hành lang có những ô vuông đều đặn.", q("Q2D.2_A")),
   ("Hàng cột trắng", "Những cây cột trắng thẳng tắp chia không gian.", q("Q2D.2_B")),
   ("Các tòa nhà bên phải", "Phía sau ba người có những tòa nhà và bầu trời.", q("Q2D.2_C")),
 ], fb="Kiến trúc trong bức tranh này được tính toán rất chính xác."),
 "Q2D.2_A": Q("Bạn thử dõi theo các đường của sàn và trần: chúng thu nhỏ dần về phía sau. Mắt bạn bị kéo về đâu?", [
   ("Về cảnh đánh đòn", "Các đường dẫn về phía hành lang bên trái.", None),
   ("Về cuối hành lang", "Mắt bị kéo vào sâu tới bức tường cuối.", None),
   ("Mình không thấy rõ", "Thử dò theo các ô gạch trên sàn nhé.", None),
 ], fb="Phối cảnh đưa mắt người xem đi qua ba người để tới cảnh phía sau.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về phối cảnh", "C10")),
 "Q2D.3_A": Q("Hành lang và người được vẽ với tỉ lệ rất đúng. Bạn thấy điều đó làm cảnh trông thế nào?", [
   ("Như thật", "Như có thể bước vào hành lang ấy.", None),
   ("Như một sân khấu", "Như một sân khấu được dựng kỹ lưỡng.", None),
   ("Hơi lạnh lẽo", "Sự chính xác làm cảnh có vẻ xa cách.", None),
 ], fb="Sự chính xác hình học tạo nên bầu không khí tĩnh lặng đặc biệt của bức tranh.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Hàng cột trắng chia bức tranh thành hai phần. Bạn thấy cột nào quan trọng nhất?", [
   ("Cột người bị trói", "Cây cột ở giữa hành lang, nơi người bị trói.", None),
   ("Cột ngăn hai cảnh", "Cây cột ngăn hành lang với quảng trường bên phải.", None),
   ("Mình không chắc", "Thử tìm cây cột đứng giữa hai cảnh nhé.", None),
 ], fb="Một cây cột có thể là một đường ranh giới trong bố cục.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Nếu bỏ cây cột ngăn giữa hai cảnh, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Hai cảnh sẽ hòa vào nhau", "Không còn ranh giới, hai cảnh thành một.", None),
   ("Ba người sẽ khó thờ ơ hơn", "Không còn gì ngăn họ với cảnh đánh đòn.", None),
   ("Không khác mấy", "Với bạn, hai cảnh vẫn tách biệt nhờ ánh sáng.", None),
 ], fb="Thử bỏ đi một yếu tố là cách thấy vai trò của nó.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Phía sau ba người là các tòa nhà và bầu trời rộng. Bạn thấy khung cảnh ấy khác gì hành lang bên trái?", [
   ("Mở hơn, thoáng hơn", "Ngoài trời rộng mở, trong hành lang khép kín.", None),
   ("Sáng hơn", "Bầu trời làm bên phải sáng sủa.", None),
   ("Đời thường hơn", "Như một thành phố bình thường.", None),
 ], fb="Sự khác biệt giữa trong và ngoài là một phần của câu chuyện hai cảnh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục thế nào?", [
   ("Chia đôi trái phải", "Bên trái hành lang, bên phải quảng trường.", None),
   ("Gần và xa", "Ba người ở gần, cảnh đánh đòn ở xa.", None),
   ("Như một bài toán hình học", "Mọi thứ được sắp xếp theo đường thẳng và tỉ lệ.", None),
 ], fb="Bố cục chia đôi đặt hai câu chuyện cạnh nhau.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Trắng của cột và sàn", "Màu trắng sáng của kiến trúc.", None),
   ("Đỏ và xanh của áo", "Những mảng màu đậm ở ba người phía trước.", None),
   ("Xanh lơ của bầu trời", "Bầu trời nhạt phía trên bên phải.", None),
 ], fb="Màu sắc trong tranh nhẹ nhàng, góp phần tạo bầu không khí tĩnh lặng.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm hướng ánh sáng trong hai cảnh. Theo bạn, ánh sáng chiếu từ đâu?", [
   ("Cùng một hướng", "Với bạn, cả bức tranh được chiếu từ một phía.", q("Q2E.3_A")),
   ("Hai hướng khác nhau", "Tinh mắt đấy: hai cảnh như được chiếu từ hai phía.", q("Q2E.3_B")),
   ("Từ trên cao", "Ánh sáng như từ trời chiếu xuống.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn bóng đổ nhé.", q("Q2E.3_C")),
 ], fb="Hướng ánh sáng trong bức tranh này là một manh mối quan trọng.", _light_entry=True),
 "Q2E.3_A": Q("Thử so bóng đổ của ba người phía trước với bóng trong hành lang. Bạn thấy chúng có cùng hướng không?", [
   ("Có vẻ khác nhau", "Có sự khác biệt thật, và nhiều nhà nghiên cứu cũng đã nhận ra.", None),
   ("Có vẻ giống nhau", "Thử nhìn kỹ hơn bên nào của các nhân vật sáng nhé.", None),
   ("Mình không thấy bóng", "Bóng khá nhẹ, thử nhìn dưới chân các nhân vật nhé.", None),
 ], fb="So bóng đổ là cách tìm ra những bí mật về ánh sáng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nếu hai cảnh được chiếu sáng từ hai phía khác nhau, bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Hai thời gian khác nhau", "Như hai cảnh xảy ra vào hai lúc khác nhau.", None),
   ("Hai thế giới khác nhau", "Một thế giới thiêng liêng, một thế giới đời thường.", None),
   ("Chỉ là kỹ thuật", "Có thể họa sĩ chỉ muốn mỗi cảnh sáng rõ nhất.", None),
 ], fb="Hai nguồn sáng là lý do nhiều người cho rằng bức tranh ghép hai thời gian.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về hai nguồn sáng", "C4")),
 "Q2E.3_C": Q("Bạn thử nhìn thân người bị trói: rất sáng, như được chiếu riêng. Bạn thấy điều đó gợi gì?", [
   ("Như có ánh sáng thiêng", "Người bị trói như phát sáng giữa hành lang.", None),
   ("Làm người ấy nổi bật", "Dù ở xa, mắt vẫn tìm về đó.", None),
   ("Mình không nhìn rõ", "Thử phóng to cảnh trong hành lang nhé.", None),
 ], fb="Ánh sáng có thể làm một nhân vật nhỏ trở nên quan trọng.", d=q("Q2E.4")),
 "Q2E.4": Q("Một bức tranh nhỏ mà chứa cả hành lang, quảng trường, hai cảnh và nhiều bí ẩn. Bạn thấy kích thước nhỏ ấy ảnh hưởng thế nào?", [
   ("Làm mình phải nhìn gần", "Như phải ghé sát mới thấy hết.", None),
   ("Làm nó như một viên ngọc", "Một thế giới nhỏ mà hoàn chỉnh.", None),
   ("Không ảnh hưởng nhiều", "Với bạn, bức tranh lớn hay nhỏ cũng như nhau.", None),
 ], fb="Có người gọi đây là bức tranh nhỏ vĩ đại nhất thế giới.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao bức tranh nổi tiếng", "C1")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Cảnh đánh đòn ở xa, ba người trò chuyện ở gần. Bạn thấy ai mới là nhân vật chính của bức tranh?",
   "Nếu ba người quay lại nhìn cảnh đánh đòn, bạn nghĩ bức tranh sẽ thay đổi ý nghĩa thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người ngồi nhìn cảnh đánh đòn mà không can thiệp. Bạn thấy ông và người bị trói đối lập thế nào?",
   "Nếu người ngồi đứng dậy ngăn lại, bạn nghĩ câu chuyện có còn là câu chuyện này không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Người ngồi nhìn, ba người phía trước không nhìn. Bạn thấy hai thái độ ấy khác nhau thế nào?",
   "Nếu một trong ba người là người ngồi trên ghế ở thời khác, bạn nghĩ bức tranh đang muốn nói gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Kiến trúc dẫn mắt người xem đi qua ba người để tới cảnh phía sau. Bạn thấy ba người như một bức tường hay một cánh cửa?",
   "Nếu ba người đứng ở phía sau và cảnh đánh đòn ở phía trước, bạn nghĩ cảm giác bức tranh sẽ ra sao?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Kiến trúc chính xác và ánh sáng từ hai phía. Bạn thấy chúng cùng tạo nên không khí gì?",
   "Nếu kiến trúc được vẽ lộn xộn, bạn nghĩ sự tĩnh lặng của bức tranh có còn không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Người bị trói được chiếu sáng rõ dù ở xa. Bạn thấy ánh sáng đang nói gì về người ấy?",
   "Nếu cảnh đánh đòn chìm trong bóng tối, bạn nghĩ người xem có còn tìm thấy nó không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính của bức tranh là gì?", [
   ("Tĩnh lặng", "Một cảnh bạo lực mà không có tiếng động nào.", q("Q3A.2_A")),
   ("Thờ ơ", "Những người gần nhất không quan tâm tới nỗi đau.", q("Q3A.2_B")),
   ("Buồn", "Một nỗi buồn lặng lẽ, không thành tiếng.", q("Q3A.2_C")),
   ("Bí ẩn", "Mọi thứ như đang giấu một điều gì đó.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Hai cảnh mang hai cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự tĩnh lặng trong một cảnh bạo lực làm bạn cảm thấy thế nào?", [
   ("Lạ lùng", "Một cảm giác không quen.", None),
   ("Rợn người", "Sự yên lặng làm bạo lực càng đáng sợ.", None),
   ("Thanh thản", "Như nỗi đau đã được vượt qua.", None),
 ], fb="Sự tĩnh lặng là điều được ngưỡng mộ nhất ở bức tranh này.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao bức tranh tĩnh lặng", "C10")),
 "Q3A.2_B": Q("Sự thờ ơ của ba người làm bạn nghĩ tới điều gì trong đời sống?", [
   ("Người ta thường không để ý nỗi đau ở xa", "Một sự thật buồn của đời sống.", None),
   ("Mỗi người có mối bận tâm riêng", "Có thể họ cũng đang có nỗi đau của mình.", None),
   ("Mình không nghĩ họ thờ ơ", "Có thể họ ở một thời gian khác, không thấy được.", None),
 ], fb="Bức tranh có thể là một tấm gương cho người xem hôm nay.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Nỗi buồn hiện rõ nhất ở đâu?", [
   ("Ở người bị trói", "Một mình chịu đau ở cuối hành lang.", None),
   ("Ở chàng trai ở giữa", "Một gương mặt trẻ mang nỗi buồn khó hiểu.", None),
   ("Ở khoảng cách giữa hai cảnh", "Khoảng cách làm mọi thứ thêm cô đơn.", None),
 ], fb="Nỗi buồn trong bức tranh này rất kìm nén.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ánh mắt xa xăm của chàng trai", "Ánh mắt như nhìn vào một nơi không có ai.", q("Q3A.4")),
   ("Người bị trói đứng một mình", "Không ai bên cạnh người ấy.", q("Q3A.4")),
   ("Hai cảnh tách rời", "Như hai thời gian không chạm nhau, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự bí ẩn đến từ đâu, theo bạn?", [
   ("Từ ba người không rõ danh tính", "Không ai biết chắc họ là ai.", None),
   ("Từ hai cảnh như hai thời gian", "Không rõ hai cảnh liên quan thế nào.", None),
   ("Từ chiếc mũ lạ của người ngồi", "Một chi tiết như đến từ phương xa.", None),
 ], fb="Bức tranh này được gọi là một bức tranh nhỏ đầy bí ẩn.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai cảnh, bạn thấy cảm xúc mỗi cảnh là gì?", [
   ("Phía sau đau đớn, phía trước bình thường", "Hai cảm xúc đối lập cạnh nhau.", None),
   ("Cả hai đều lặng lẽ", "Không cảnh nào có tiếng động.", None),
   ("Mình chưa so được", "Thử che một cảnh rồi nhìn cảnh kia nhé.", None),
 ], fb="So hai cảnh giúp thấy mỗi cảnh rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Quay lại nhóm phía trước", "Mình cùng quay lại ba người đàn ông nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người xem là người thứ tư", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Hai thời gian trong một khung", "Mình cùng nghĩ về hai cảnh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một câu đố. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một câu đố chưa có lời giải", "Gần sáu trăm năm mà vẫn chưa ai giải được.", None),
   ("Một nỗi đau bị lãng quên", "Nỗi đau ở xa mà người gần không thấy.", None),
   ("Một trật tự hoàn hảo", "Một thế giới hình học tĩnh lặng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Sự tĩnh lặng đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Một bức tranh bí ẩn sẽ được mỗi người đọc một kiểu.", None),
   ("Mỗi người sẽ có một giả thuyết riêng", "Chính các nhà nghiên cứu cũng mỗi người một giả thuyết.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Ba người đứng rất gần mép tranh, như đứng ngay cạnh bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người thứ tư trong nhóm", "Như mình cũng đang đứng nói chuyện với họ.", q("Q3B.2_A")),
   ("Người duy nhất nhìn thấy cảnh phía sau", "Mình thấy điều mà ba người không thấy.", q("Q3B.2_B")),
   ("Người đứng ngoài nhìn vào", "Như nhìn qua một cửa sổ.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Bức tranh này đặt người xem vào một vị trí rất lạ."),
 "Q3B.2_A": Q("Nếu bạn là người thứ tư trong nhóm, bạn có quay lại nhìn cảnh đánh đòn không?", [
   ("Có, mình sẽ quay lại", "Mình không thể thờ ơ trước nỗi đau.", None),
   ("Không, mình sẽ nghe họ nói", "Câu chuyện của họ có lẽ cũng quan trọng.", None),
   ("Mình không chắc", "Có lẽ mình cũng sẽ do dự như họ.", None),
 ], fb="Đặt mình vào nhóm là cách tự hỏi mình sẽ làm gì.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bạn thấy được điều mà ba người không thấy. Điều ấy làm bạn cảm thấy thế nào?", [
   ("Có trách nhiệm", "Thấy rồi thì không thể làm như không thấy.", None),
   ("Bất lực", "Thấy mà không làm gì được.", None),
   ("Như được chọn để chứng kiến", "Như bức tranh muốn mình nhớ điều này.", None),
 ], fb="Người xem trở thành nhân chứng, đó là một vai không dễ.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Có giả thuyết rằng phối cảnh chỉ đúng khi người xem quỳ trước tranh. Bạn nghĩ điều đó nói gì?", [
   ("Bức tranh được làm để cầu nguyện", "Người xem được mời quỳ trước nó.", None),
   ("Họa sĩ tính toán cả vị trí người xem", "Một sự chính xác đáng kinh ngạc.", None),
   ("Mình muốn thử nhìn từ thấp", "Thử hạ màn hình xuống thấp và nhìn lên nhé.", None),
 ], fb="Vị trí người xem có thể là một phần của thiết kế bức tranh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về giả thuyết quỳ trước tranh", "C9")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chàng trai ở giữa có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đừng nhìn phía sau", "Một lời như muốn che giấu.", None),
   ("Hãy nhớ tới tôi", "Một lời của người đã mất.", None),
   ("Mình không đoán được", "Một gương mặt như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng ba người phía trước biến mất, chỉ còn cảnh đánh đòn. Trải nghiệm của bạn sẽ thay đổi thế nào?", [
   ("Rõ ràng hơn nhưng kém bí ẩn", "Chỉ còn một câu chuyện quen thuộc.", None),
   ("Mình sẽ nhìn thẳng vào nỗi đau", "Không còn gì ngăn cách mình với cảnh phía sau.", None),
   ("Mất đi điều đặc biệt nhất", "Ba người là thứ khiến bức tranh khác mọi bức khác.", None),
 ], fb="Tưởng tượng bỏ đi một phần giúp thấy phần ấy quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía sau là một chuyện xưa, phía trước là người mặc áo thời họa sĩ, hai cảnh được chiếu sáng từ hai phía. Bạn nghĩ bức tranh đang nói về điều gì?", [
   ("Quá khứ và hiện tại cùng tồn tại", "Một nỗi đau xưa vẫn hiện diện hôm nay.", q("Q3C.2_A")),
   ("Hai thế giới không chạm nhau", "Thiêng liêng và đời thường ở cạnh nhau mà tách biệt.", q("Q3C.2_B")),
   ("Một nỗi đau được so sánh", "Nỗi đau phía sau như phản chiếu một nỗi đau phía trước.", q("Q3C.2_C")),
 ], fb="Hai thời gian trong một khung là điều khiến bức tranh này được bàn luận không dứt.",
    **trig("Người dùng hỏi về hai thời gian", "C4")),
 "Q3C.2_A": Q("Nghĩ về một chuyện xưa mà bạn thấy như đang lặp lại hôm nay, cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Có những nỗi đau như lặp lại qua mọi thời đại.", None),
   ("Có, nhưng không lặng lẽ như vậy", "Ngoài đời, chuyện lặp lại thường ồn ào hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu hai thế giới không chạm nhau, bạn nghĩ cái gì ngăn cách chúng?", [
   ("Cây cột", "Một cây cột đứng giữa như ranh giới.", None),
   ("Ánh sáng", "Hai nguồn sáng như hai bầu trời khác nhau.", None),
   ("Sự thờ ơ", "Không ai bước qua ranh giới để nhìn.", None),
 ], fb="Ranh giới trong tranh có thể là vật thể, ánh sáng, hay thái độ.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu nỗi đau phía sau phản chiếu một nỗi đau phía trước, bạn nghĩ đó là nỗi đau gì?", [
   ("Mất một người thân", "Như những người cha mất con.", None),
   ("Một thành phố bị chiếm", "Như một vùng đất đang chịu khổ.", None),
   ("Một cái chết oan", "Như một người vô tội bị giết.", None),
   ("Mình không đoán được", "Không sao, các học giả cũng đưa ra rất nhiều câu trả lời.", None),
 ], fb="Mỗi giả thuyết về bức tranh là một cách đọc nỗi đau phía trước.", d=q("Q3C.6"),
    **trig("Người dùng hỏi các giả thuyết", "C8")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như hai thời gian trong một khung. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Khi hai cảnh nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy ba người khác đi", "Họ giờ không còn chỉ là người thờ ơ.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại cảnh phía sau", "Mình cùng quay lại cảnh trong hành lang nhé.", b("BRANCH_2A")),
 ], fb="Nhìn hai cảnh như một câu chuyện thường làm bức tranh trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vì sao nổi tiếng?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Bức tranh vẽ cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2", "C10"]}),
   ("Người ngồi trên ghế là ai?", "", q("Q3D.2_C"), {"context": ["C5"]}),
   ("Ba người phía trước là ai?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Có thông điệp chính trị không?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Vì sao có hai nguồn sáng?", "", q("Q3D.2_F"), {"context": ["C4", "C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh nhỏ được gọi là bức tranh nhỏ vĩ đại nhất thế giới. Bạn thấy lời khen ấy có hợp không?", [
   ("Rất hợp", "Một thế giới hoàn chỉnh trong một khung nhỏ.", S4),
   ("Hơi quá", "Mỗi người có một bức tranh vĩ đại của riêng mình.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Lời khen nổi tiếng là một gợi ý, còn cảm nhận của bạn mới là điều quan trọng."),
 "Q3D.2_B": Q("Biết đề tài là cảnh đánh đòn trong cuộc Khổ nạn, bạn có muốn nhìn lại người bị trói không?", [
   ("Có", "Mình cùng quay lại cảnh trong hành lang nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Biết câu chuyện giúp nhìn lại chi tiết với con mắt mới."),
 "Q3D.2_C": Q("Người ngồi vừa là quan tổng trấn trong câu chuyện, vừa có thể mang gương mặt một hoàng đế phương Đông. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Một nhân vật mang hai danh tính cùng lúc.", S4),
   ("Khó tin", "Đó vẫn là giả thuyết, chưa chắc chắn.", S4),
   ("Mình muốn nhìn lại ông", "Mình cùng quay lại người ngồi trên ghế nhé.", b("BRANCH_2C")),
 ], fb="Một nhân vật nhiều danh tính là đặc trưng của những bức tranh nhiều tầng nghĩa."),
 "Q3D.2_D": Q("Ba người có thể là người bị ám sát, người cha mất con, hay biểu tượng của ba thời. Bạn nghiêng về cách hiểu nào?", [
   ("Người bị ám sát", "Một câu chuyện lịch sử của thành phố Urbino.", None),
   ("Những người cha mất con", "Một câu chuyện về nỗi đau riêng tư.", None),
   ("Ba thời của đời người", "Một cách hiểu mang tính biểu tượng.", None),
   ("Mình thích để mở", "Không chọn cũng là một cách tôn trọng sự bí ẩn.", None),
 ], fb="Mỗi cách hiểu là một câu chuyện khác, và chưa cách nào được tất cả đồng ý.", d=S4),
 "Q3D.2_E": Q("Một bức tranh tôn giáo có thể là một lời kêu gọi chính trị. Bạn thấy điều đó thế nào?", [
   ("Thông minh", "Dùng câu chuyện quen thuộc để nói chuyện thời sự.", S4),
   ("Hơi bất ngờ", "Mình không nghĩ tranh thờ lại mang thông điệp chính trị.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Nghệ thuật thời Phục Hưng thường mang nhiều tầng ý nghĩa cùng lúc."),
 "Q3D.2_F": Q("Hai nguồn sáng có thể nghĩa là hai thời gian. Bạn có muốn tự kiểm tra lại ánh sáng không?", [
   ("Có", "Mình cùng lùi lại nhìn ánh sáng nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tự kiểm tra một giả thuyết là cách nhìn tranh rất khoa học."),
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
   ("Qua mắt người bị trói", "Nhìn từ đó, ba người phía trước là những người không thấy mình.", None),
   ("Qua mắt người ngồi trên ghế", "Nhìn từ đó, mình là người quyết định số phận người khác.", None),
   ("Qua mắt chàng trai ở giữa", "Nhìn từ đó, hai người bên cạnh đang nói về mình.", None),
   ("Qua mắt người họa sĩ", "Nhìn từ đó, đây là một bài toán về không gian.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
   ("Các giả thuyết mình đã đọc", "Giả thuyết giúp mình nhìn, nhưng không thay được con mắt mình.", None),
   ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Cảnh trong hành lang là đề tài chính mà nhiều người lướt qua, còn bạn thì không.",
  "Ba người đàn ông là bí ẩn lớn nhất, và bạn đã dừng lại với họ.",
  "Người ngồi trên ghế với chiếc mũ lạ là một manh mối mà bạn đã để ý.",
  "Trần và sàn kẻ ô là nơi họa sĩ khoe tài hình học, bạn đã nhìn thấy.",
  "Bạn nhớ cách ánh sáng chia đôi bức tranh, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
