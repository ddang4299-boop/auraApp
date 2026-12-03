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
   ("Lạ, như hai bức tranh ghép lại", "Bạn cảm thấy hai cảnh như được ghép lại: hành lang bên trái và ba người bên phải dường như không biết tới nhau.", q("Q1.1_A")),
   ("Tĩnh lặng đến lạ", "Bạn để ý sự tĩnh lặng lạ lùng: một cảnh đánh đòn mà không ai la hét, không ai vội vàng.", q("Q1.1_B")),
   ("Chính xác như bản vẽ kỹ thuật", "Bạn thấy sự chính xác ấy ở sàn, trần và cột: mọi đường đều thẳng hàng như được đo bằng thước.", q("Q1.1_C")),
   ("Bí ẩn", "Bạn cảm thấy bí ẩn, nhất là ở ba người phía trước: họ là ai, và đang nói với nhau điều gì?", q("Q1.1_D")),
   ("Buồn, nặng nề", "Bạn cảm được nỗi buồn: một người bị trói chịu đòn ở cuối hành lang, nhỏ bé, như bị bỏ quên.", q("Q1.1_E")),
   ("Đẹp và hài hòa", "Bạn thấy vẻ hài hòa: màu sắc nhẹ, ánh sáng trong, kiến trúc trắng và thanh lịch.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác hai bức tranh ghép lại đến từ đâu, theo bạn?", [
   ("Hai cảnh không nhìn nhau", "Bạn để ý ba người phía trước không hề quay lại nhìn cảnh phía sau, như hai cảnh quay lưng vào nhau.", b("BRANCH_2B")),
   ("Một trong nhà, một ngoài trời", "Bạn thấy hai không gian khác nhau: bên trái là hành lang có mái, bên phải là khoảng trời và nhà cửa.", b("BRANCH_2D")),
   ("Hai kiểu ánh sáng", "Bạn để ý hai bên như được chiếu sáng theo hai cách khác nhau, một chi tiết rất đáng nhìn kỹ.", b("BRANCH_2E"), CL),
   ("Người ngồi ở xa nhìn chăm chú", "Bạn thấy chỉ có người ngồi trên ghế là đang nhìn cảnh đánh đòn, còn những người khác thì không.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem hai cảnh ấy được ghép lại thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tĩnh lặng trong một cảnh bạo lực là điều đáng để ý. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người bị trói đứng thẳng", "Bạn thấy người bị trói đứng thẳng, yên lặng, không hề quằn quại dưới những ngọn roi.", b("BRANCH_2A")),
   ("Những người cầm roi", "Bạn để ý những người cầm roi giơ tay lên mà như đứng im, như bị dừng lại giữa chừng.", b("BRANCH_2A")),
   ("Ba người đang trò chuyện", "Bạn thấy ba người phía trước bình thản như đang trò chuyện thường ngày, ngay cạnh một cảnh bạo lực.", b("BRANCH_2B")),
   ("Người ngồi bất động", "Bạn để ý người ngồi trên ghế nhìn mà không phản ứng, bất động như một bức tượng.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm hiểu sự tĩnh lặng lạ lùng ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự chính xác hiện rõ nhất ở đâu, theo bạn?", [
   ("Sàn nhà kẻ ô", "Bạn thấy sàn nhà kẻ ô với những viên gạch hoa văn thu nhỏ dần về phía sau.", b("BRANCH_2D")),
   ("Trần nhà kẻ ô", "Bạn để ý trần nhà với những ô vuông đều đặn, xếp thành hàng như trên giấy kẻ.", b("BRANCH_2D")),
   ("Hàng cột thẳng", "Bạn thấy những cây cột trắng thẳng tắp, đứng cách nhau đều đặn như những vạch thước.", b("BRANCH_2E"), CL),
   ("Dáng đứng các nhân vật", "Bạn để ý các nhân vật cũng đứng thẳng như những cây cột, không ai nghiêng ngả.", b("BRANCH_2B")),
 ], fb="Họa sĩ của bức tranh này còn là một nhà toán học, và điều đó hiện rõ.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy điều gì khó hiểu nhất?", [
   ("Ba người phía trước", "Bạn thấy ba người phía trước là điều khó hiểu nhất: họ là ai, và vì sao lại đứng đó?", b("BRANCH_2B")),
   ("Người ngồi đội mũ lạ", "Bạn để ý người ngồi đội chiếc mũ cao vành hất lên, rất khác mọi người trong tranh.", b("BRANCH_2C")),
   ("Hai cảnh không liên quan", "Bạn thấy hai cảnh như ở hai thế giới, đặt cạnh nhau mà không có gì nối lại.", b("BRANCH_2E")),
   ("Bức tượng trên cột", "Bạn tìm thấy bức tượng nhỏ màu vàng trên đỉnh cột, một chi tiết rất dễ bị bỏ qua.", b("BRANCH_2A")),
 ], fb="Bức tranh này đã sinh ra rất nhiều giả thuyết, và bạn đang bắt đầu đi tìm.", condition="Q1 == D"),
 "Q1.1_E": Q("Nỗi buồn trong tranh thường bám vào một chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người bị trói ở xa", "Bạn thấy nỗi buồn ở người bị trói, nhỏ bé ở cuối hành lang, xa hẳn tầm mắt.", b("BRANCH_2A")),
   ("Sự thờ ơ của ba người", "Bạn để ý sự thờ ơ của ba người, không ai để mắt tới người đang chịu đòn phía sau.", b("BRANCH_2B")),
   ("Người ngồi chỉ nhìn", "Bạn thấy người ngồi trên ghế chỉ nhìn mà không can thiệp, và nỗi buồn ở chính sự im lặng ấy.", b("BRANCH_2C")),
   ("Khoảng cách giữa hai cảnh", "Bạn thấy khoảng cách giữa hai cảnh làm người bị trói như bị bỏ quên ở phía xa.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo nỗi buồn ấy trên bức tranh nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Vẻ đẹp hài hòa hiện ra qua nhiều chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh sáng trong trẻo", "Bạn thấy ánh sáng sáng và đều, không có bóng gắt, phủ lên mọi thứ một vẻ trong trẻo.", b("BRANCH_2E"), CL),
   ("Màu áo nhẹ nhàng", "Bạn để ý những màu áo xanh, đỏ, vàng của các nhân vật, đậm mà vẫn rất thanh nhã.", b("BRANCH_2B")),
   ("Kiến trúc thanh lịch", "Bạn thấy kiến trúc thanh lịch: cột trắng, trần kẻ ô, sàn hoa văn hình học.", b("BRANCH_2D")),
   ("Bầu trời và cây xanh", "Bạn để ý khoảng trời xanh và tán cây phía sau ba người, mảng thiên nhiên duy nhất của bức tranh.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem vẻ hài hòa ấy được dựng nên thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Cảnh phía sau bên trái", "Bạn chọn cảnh phía sau, mình cùng nhìn vào trong hành lang nhé.", b("BRANCH_2A")),
   ("Ba người phía trước", "Bạn chọn ba người phía trước, mình cùng nhìn họ thật kỹ nhé.", b("BRANCH_2B")),
   ("Người ngồi ngoài cùng bên trái", "Bạn chọn người ngồi ngoài cùng bên trái, mình cùng nhìn người trên chiếc ghế nhé.", b("BRANCH_2C")),
   ("Trần và sàn", "Bạn chọn trần và sàn, mình cùng nhìn kiến trúc của bức tranh nhé.", b("BRANCH_2D")),
   ("Ánh sáng và bố cục", "Bạn muốn lùi lại một bước, mình cùng nhìn ánh sáng và cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn cảnh trong hành lang phía sau nhé. Điều gì ở đây giữ mắt bạn lại đầu tiên?", [
   ("Người bị trói vào cột", "Bạn để ý người đứng thẳng, tay bị trói vào một cây cột trắng ở giữa hành lang.", q("Q2A.2_A")),
   ("Những người cầm roi", "Bạn để ý những người cầm roi, tay giơ lên như sắp đánh xuống.", q("Q2A.2_B")),
   ("Bức tượng trên đỉnh cột", "Bạn tìm thấy bức tượng nhỏ màu vàng trên đỉnh cột, sáng lên giữa nền trần nhà.", q("Q2A.2_C")),
   ("Người quay lưng", "Bạn để ý người đội khăn quay lưng lại phía mình, đứng chắn một phần cảnh phía sau.", q("Q2A.2_B")),
 ], fb="Cảnh phía sau là đề tài chính của bức tranh, nhưng lại được đặt rất xa."),
 "Q2A.2_A": Q("Mình đã phóng to người bị trói trên màn hình rồi đó. Bạn thử nhìn: đứng thẳng, gương mặt bình thản, thân người sáng. Bạn thấy người ấy thế nào?", [
   ("Bình thản lạ lùng", "Bạn thấy sự bình thản lạ lùng: không đau đớn, không sợ hãi, như đã chấp nhận mọi điều.", None),
   ("Cao quý", "Bạn thấy một vẻ cao quý: thân người thẳng, sáng, đứng như một bức tượng cổ.", None),
   ("Cô đơn", "Bạn thấy sự cô đơn: một mình giữa những người đang làm đau mình.", None),
   ("Mình không nhìn rõ", "Không sao, người ấy khá nhỏ trong tranh; nhìn phần phóng to trên màn hình sẽ rõ hơn.", None),
 ], fb="Người bị trói được vẽ bình thản như một bức tượng, khác hẳn các tranh cùng đề tài.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi bức tranh vẽ cảnh gì", "C2")),
 "Q2A.3_A": Q("Người bị trói là nhân vật chính của đề tài, vậy mà lại ở xa và nhỏ. Bạn nghĩ vì sao họa sĩ làm vậy?", [
   ("Để người xem phải tìm", "Bạn nghĩ người vẽ muốn người xem phải tìm, như một điều quan trọng bị giấu sau những điều khác.", None),
   ("Để nói về sự thờ ơ", "Bạn đọc ra sự thờ ơ: nỗi đau ở xa thường bị người ở gần bỏ qua.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại; khi nhìn ba người phía trước, có thể bạn sẽ thấy thêm gợi ý.", None),
 ], fb="Đặt nhân vật chính ở xa là một trong những lựa chọn khó hiểu nhất của bức tranh.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho người bị trói một từ, bạn chọn từ nào?", [
   ("Nhẫn nhục", "Bạn chọn “nhẫn nhục”, vì người ấy chịu đựng mà không phản kháng.", None),
   ("Thanh thản", "Bạn chọn “thanh thản”, như tâm hồn người ấy đang ở một nơi khác.", None),
   ("Bị lãng quên", "Bạn chọn “bị lãng quên”, vì đứng ở cuối hành lang mà không ai trong tiền cảnh để ý.", None),
   ("Kiên định", "Bạn chọn “kiên định”, vì thân người đứng thẳng như không gì lay chuyển được.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Những người cầm roi giơ tay lên, nhưng trông như đứng im. Bạn thấy chuyển động của họ thế nào?", [
   ("Như bị đông cứng", "Bạn thấy họ như bị đông cứng, như một bức ảnh chụp đúng khoảnh khắc giơ roi.", None),
   ("Như đang múa", "Bạn thấy dáng giơ tay nhẹ nhàng như một điệu múa hơn là một trận đòn.", None),
   ("Thiếu sức mạnh", "Bạn thấy thiếu sức mạnh: không có sự dữ dội nào của một trận đòn thật.", None),
 ], fb="Bạo lực được vẽ tĩnh lặng là điều khiến bức tranh rất lạ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu những người cầm roi được vẽ dữ dội, gương mặt hung tợn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Đau đớn và kịch tính hơn", "Bạn hình dung một cảnh đau đớn và kịch tính hơn, cuốn người xem vào bạo lực.", None),
   ("Mất đi sự tĩnh lặng", "Bạn thấy bức tranh sẽ mất đi bầu không khí lặng lẽ, thứ làm nó khác thường.", None),
   ("Ba người phía trước sẽ khó thờ ơ hơn", "Bạn nghĩ một cảnh dữ dội sẽ khiến ba người phía trước khó mà quay lưng làm ngơ.", None),
 ], fb="Thử thay đổi một chi tiết giúp thấy lựa chọn của họa sĩ.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Mình đã phóng to đỉnh cây cột trên màn hình rồi đó: có một bức tượng nhỏ màu vàng, một tay giơ lên. Bạn nghĩ bức tượng ấy là gì?", [
   ("Một vị thần cổ", "Bạn đoán đó là một vị thần, vì bức tượng trần trụi, sáng vàng, đứng cao trên cột như được tôn thờ.", None),
   ("Một biểu tượng quyền lực", "Bạn đọc bức tượng như biểu tượng của quyền lực, đứng cao hơn mọi người trong hành lang.", None),
   ("Mình không nhìn rõ", "Không sao, bức tượng rất nhỏ; giờ đã phóng to trên màn hình, bạn thử nhìn bàn tay giơ lên của nó nhé.", None),
 ], fb="Bức tượng nhỏ trên đỉnh cột là một chi tiết ít người để ý.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Một bức tượng sáng vàng ở trên, người bị trói ở dưới. Bạn thấy hai hình ảnh ấy nói gì với nhau?", [
   ("Quyền lực trần thế và người chịu đau", "Bạn thấy một bên là quyền lực, một bên là người chịu đau, đặt chồng lên nhau trên cùng một cây cột.", b("BRANCH_3C")),
   ("Thế giới cũ và thế giới mới", "Bạn thấy hai thế giới: một bức tượng cũ ở trên, một người của một niềm tin khác ở dưới.", b("BRANCH_3C")),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm, mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Đặt hai hình ảnh theo chiều dọc có thể tạo nên một sự đối lập rất mạnh."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ba người đàn ông đứng phía trước bên phải nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Chàng trai ở giữa", "Bạn để ý chàng trai ở giữa: chân trần, áo đỏ, mái tóc vàng sáng lên.", q("Q2B.2_A")),
   ("Người râu bên trái", "Bạn để ý người râu bên trái, gương mặt rất có hồn, như đang nói điều gì.", q("Q2B.2_B")),
   ("Người áo gấm bên phải", "Bạn để ý người bên phải mặc áo gấm xanh hoa văn vàng, lộng lẫy hơn hẳn hai người kia.", q("Q2B.2_C")),
   ("Không ai quay lại", "Bạn để ý không ai trong ba người quay lại nhìn cảnh đánh đòn phía sau.", q("Q2B.2_D")),
 ], fb="Ba người phía trước là bí ẩn lớn nhất của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn chàng trai ở giữa: chân trần, ánh mắt nhìn xa, đứng thẳng. Chàng trai cho bạn cảm giác gì?", [
   ("Ngây thơ", "Bạn thấy sự ngây thơ trên gương mặt trẻ và trong trẻo của chàng.", None),
   ("Như không thuộc về thế giới này", "Bạn thấy chàng như không thuộc về thế giới này: chân trần, ánh mắt xa xăm, như một thiên thần.", None),
   ("Buồn", "Bạn thấy một nỗi buồn khó gọi tên trên gương mặt chàng, như đang nghĩ về điều gì rất xa.", None),
   ("Bình thản", "Bạn thấy sự bình thản, một sự yên tĩnh sâu giữa hai người đang nói chuyện.", None),
 ], fb="Chàng trai ở giữa là nhân vật được tranh luận nhiều nhất.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi chàng trai là ai", "C9")),
 "Q2B.3_A": Q("Bạn thử nhìn phía sau đầu chàng trai: có một tán cây xanh. Tán cây ấy làm gì cho chàng?", [
   ("Như một vầng hào quang", "Bạn thấy tán cây bao quanh đầu chàng như một vầng hào quang xanh.", None),
   ("Làm chàng nổi bật", "Bạn để ý nền xanh tách chàng khỏi bầu trời và kiến trúc, khiến chàng nổi bật giữa ba người.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn ngay phía sau đầu chàng trai, nơi tán cây tròn xòe ra nhé.", None),
 ], fb="Một chi tiết thiên nhiên có thể là một biểu tượng.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho chàng trai một từ, bạn chọn từ nào?", [
   ("Thuần khiết", "Bạn chọn “thuần khiết”, như chàng chưa vướng chút bụi trần nào.", None),
   ("Xa xôi", "Bạn chọn “xa xôi”, như chàng đứng đó mà tâm trí ở một nơi khác.", None),
   ("Vô tội", "Bạn chọn “vô tội”, như một người không có lỗi gì mà vẫn mang nỗi buồn.", None),
   ("Bí ẩn", "Bạn chọn “bí ẩn”, vì không biết chàng là ai, đang nghĩ gì.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bạn thử nhìn thật lâu vào gương mặt người râu bên trái: nếp nhăn, ánh mắt, chòm râu. Ông trông như thế nào?", [
   ("Đang nói điều gì quan trọng", "Bạn thấy miệng ông hơi mở, bàn tay đưa ra, như đang giải thích điều gì quan trọng.", None),
   ("Lo âu", "Bạn đọc thấy nét lo âu trong những nếp nhăn và ánh mắt của ông.", None),
   ("Thông thái", "Bạn thấy một gương mặt của người hiểu biết, chòm râu và ánh mắt điềm tĩnh.", None),
 ], fb="Gương mặt người râu được coi là một chân dung có cường độ biểu cảm hiếm thấy thời ấy.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi ba người là ai", "C6")),
 "Q2B.3_B": Q("Người râu có vẻ đang nói, người áo gấm thì lắng nghe. Bạn nghĩ họ đang nói chuyện gì?", [
   ("Chuyện chính trị", "Bạn đoán họ nói chuyện chính trị, chuyện quyền lực hay chiến tranh, những câu chuyện của người có địa vị.", None),
   ("Chuyện đau buồn", "Bạn đoán họ nói về một mất mát, vì không gương mặt nào trong ba người vui vẻ.", None),
   ("Chuyện thường ngày", "Bạn nghĩ có thể chẳng có gì quan trọng, chỉ là chuyện thường ngày giữa những người quen.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, cuộc trò chuyện ấy vốn để ngỏ; mình có thể tìm hiểu ở phần sau.", None),
 ], fb="Câu chuyện của ba người là điều đã sinh ra hàng chục giả thuyết.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết các giả thuyết", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Người bên phải mặc áo gấm xanh hoa văn vàng, rất lộng lẫy. Bộ áo ấy nói gì về ông?", [
   ("Một người giàu có", "Bạn thấy áo gấm như vậy hẳn rất đắt tiền, của một người giàu có.", None),
   ("Một người có quyền thế", "Bạn đọc trang phục như dấu hiệu của người có địa vị và quyền thế.", None),
   ("Một người thời Phục Hưng", "Bạn để ý ông mặc giống người đương thời của người vẽ hơn là người trong một câu chuyện cổ.", None),
 ], fb="Trang phục là manh mối cho biết ba người có thể thuộc thời nào.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Ba người phía trước mặc trang phục thời họa sĩ, còn cảnh phía sau là chuyện cổ xưa. Bạn thấy điều ấy gợi gì?", [
   ("Hai thời gian khác nhau", "Bạn thấy hai thời gian khác nhau, như quá khứ và hiện tại cùng đứng trong một khung.", None),
   ("Chuyện xưa vẫn liên quan tới hôm nay", "Bạn thấy chuyện xưa vẫn liên quan tới hôm nay, như nỗi đau cũ phản chiếu một chuyện mới.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử so áo của ba người với áo người trong hành lang nhé.", None),
 ], fb="Trộn hai thời gian trong một bức tranh là một cách kể chuyện rất tinh tế.", d=b("BRANCH_3C")),
 "Q2B.2_D": Q("Ba người đứng rất gần người xem mà không hề quay lại nhìn cảnh phía sau. Bạn cảm thấy thế nào về điều đó?", [
   ("Khó chịu", "Bạn cảm thấy khó chịu, như họ đang thờ ơ trước nỗi đau của người khác.", None),
   ("Tò mò", "Bạn tò mò: có lẽ chuyện của họ còn quan trọng hơn cả cảnh phía sau.", None),
   ("Bình thường", "Bạn nghĩ có thể họ ở một thời gian khác, nên không thấy được cảnh phía sau.", None),
 ], fb="Sự thờ ơ hay sự tách biệt của ba người là chìa khóa của nhiều cách hiểu.", d=q("Q2B.3_D")),
 "Q2B.3_D": Q("Mình đã phóng to ba gương mặt trên màn hình rồi đó. Nhìn gần, bạn thấy có ai trong ba người đang nhìn vào người khác không?", [
   ("Người râu nhìn người áo gấm", "Bạn để ý ánh mắt người râu hướng sang bên kia, như đang nói với người mặc áo gấm.", None),
   ("Chàng trai không nhìn ai cả", "Bạn thấy chàng trai ở giữa nhìn thẳng ra xa, không dừng mắt ở ai trong hai người bên cạnh.", None),
   ("Mỗi người nhìn một hướng", "Bạn nhận ra ba ánh mắt đi ba ngả, như ba người đứng cạnh nhau mà mỗi người một suy nghĩ.", None),
   ("Mình không chắc", "Không sao, bạn thử lần theo hướng mắt của từng người một, từ trái sang phải nhé.", None),
 ], fb="Hướng nhìn của mỗi người có thể cho biết họ có đang thật sự ở cùng nhau không.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người ngồi trên ghế ở ngoài cùng bên trái nhé. Điều gì ở ông thu hút bạn đầu tiên?", [
   ("Thứ đội trên đầu", "Bạn để ý chiếc mũ cao, vành hất lên, rất khác mọi người trong tranh.", q("Q2C.2_A")),
   ("Ánh mắt hướng vào cảnh đánh đòn", "Bạn để ý ông ngồi trên ghế, nhìn thẳng vào cảnh đánh đòn trước mặt.", q("Q2C.2_B")),
   ("Dòng chữ dưới chân", "Bạn tìm thấy dòng chữ nhỏ bên dưới chỗ ông ngồi, một chi tiết rất dễ lướt qua.", q("Q2C.2_C")),
   ("Áo choàng xanh và đôi giày đỏ", "Bạn để ý áo choàng xanh và đôi giày đỏ, những màu nổi bật trong góc tối của hành lang.", q("Q2C.2_A")),
 ], fb="Người ngồi trên ghế là người duy nhất thật sự nhìn cảnh đánh đòn."),
 "Q2C.2_A": Q("Bạn thử nhìn kỹ chiếc mũ cao của người ngồi: vành hất lên, rất khác mọi người. Bạn nghĩ chiếc mũ cho biết điều gì?", [
   ("Ông đến từ phương xa", "Bạn đoán ông đến từ phương xa, vì chiếc mũ lạ ấy không giống ai khác trong tranh.", None),
   ("Ông có quyền lực", "Bạn đọc chiếc mũ cao như dấu hiệu của người cầm quyền.", None),
   ("Ông là một nhân vật đặc biệt", "Bạn thấy chiếc mũ làm ông khác hẳn mọi người, như một nhân vật đặc biệt.", None),
 ], fb="Chiếc mũ của người ngồi là một manh mối quan trọng cho các giả thuyết.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người ngồi là ai", "C5")),
 "Q2C.3_A": Q("Người ngồi trên ghế là người ra lệnh cho cảnh đánh đòn. Bạn thấy ông có vẻ gì?", [
   ("Thờ ơ", "Bạn thấy sự thờ ơ: ông ngồi nhìn mà không biểu lộ chút cảm xúc nào.", None),
   ("Quyền lực", "Bạn thấy quyền lực: ông ngồi trên cao, như người quyết định mọi việc.", None),
   ("Mệt mỏi", "Bạn thấy sự mệt mỏi, như một người đã chán chuyện này từ lâu.", None),
 ], fb="Thái độ của người ngồi kể về quyền lực và trách nhiệm.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Người ngồi nhìn cảnh đánh đòn, còn ba người phía trước thì không. Bạn thấy sự khác biệt ấy nói gì?", [
   ("Ông ở trong câu chuyện, họ ở ngoài", "Bạn thấy ông thuộc về câu chuyện trong hành lang, còn ba người phía trước thì đứng ngoài nó.", None),
   ("Ông chịu trách nhiệm", "Bạn đọc ra trách nhiệm: người ra lệnh thì phải ngồi nhìn hậu quả.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ lại; bạn thử nhìn lại hướng mắt của từng người khi đi tiếp nhé.", None),
 ], fb="Ai nhìn và ai không nhìn là một câu hỏi lớn của bức tranh.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Mình đã phóng to người ngồi trên ghế trên màn hình rồi đó. Nhìn gần, bạn thấy ông đang thật sự theo dõi, hay chỉ ngồi đó?", [
   ("Đang theo dõi chăm chú", "Bạn để ý đầu ông hơi cúi về phía trước, ánh mắt hướng thẳng vào người bị trói.", None),
   ("Chỉ ngồi đó cho có", "Bạn thấy hai tay ông đặt yên trên đùi, dáng ngồi như người đang chờ cho xong việc.", None),
   ("Như một bức tượng", "Bạn thấy ông bất động, cứng như chiếc ghế ông ngồi, không có một cử động nào.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn hai bàn tay ông rồi tới ánh mắt, xem chúng nói cùng một điều không nhé.", None),
 ], fb="Dáng ngồi của một người có thể cho biết họ có liên quan tới điều đang diễn ra hay không.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Mình đã phóng to bậc dưới chiếc ghế trên màn hình rồi đó: có một dòng chữ Latin nhỏ. Bạn đoán nó là gì?", [
   ("Chữ ký của họa sĩ", "Bạn đoán đó là chữ ký của người vẽ, đặt ở một chỗ khiêm tốn dưới chân nhân vật.", None),
   ("Tên của người ngồi", "Bạn đoán đó là tên của người ngồi, như một dòng chú thích dưới chân ông.", None),
   ("Một câu Kinh Thánh", "Bạn đoán đó là một câu trích dẫn, như những dòng chữ thường thấy trong tranh thờ.", None),
 ], fb="Dòng chữ nhỏ là một manh mối về người tạo ra bức tranh.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về chữ ký", "C3")),
 "Q2C.3_C": Q("Họa sĩ ký tên ngay dưới chân người ra lệnh đánh đòn. Bạn thấy vị trí ấy có ý nghĩa gì không?", [
   ("Có thể là tình cờ", "Bạn nghĩ có thể chỉ là tình cờ, vì bậc dưới chiếc ghế là một chỗ trống phù hợp.", None),
   ("Như một lời nhận trách nhiệm", "Bạn đọc đó như một lời nhận trách nhiệm, như người vẽ cũng là một người chứng kiến.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ lại; vị trí một chữ ký đôi khi cũng là một lời nói.", None),
 ], fb="Vị trí chữ ký đôi khi cũng mở ra những câu hỏi thú vị.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn kiến trúc nhé: trần kẻ ô, sàn hoa văn, hàng cột. Điều gì ở đây bạn thấy trước tiên?", [
   ("Sàn hoa văn", "Bạn để ý sàn gạch với những ô hoa văn hình học thu nhỏ dần về phía sau.", q("Q2D.2_A")),
   ("Trần kẻ ô", "Bạn để ý trần hành lang với những ô vuông đều đặn, như một tấm lưới.", q("Q2D.2_A")),
   ("Hàng cột trắng", "Bạn để ý những cây cột trắng thẳng tắp chia không gian thành từng ngăn.", q("Q2D.2_B")),
   ("Các tòa nhà bên phải", "Bạn để ý phía sau ba người là những tòa nhà và khoảng trời xanh.", q("Q2D.2_C")),
 ], fb="Kiến trúc trong bức tranh này được tính toán rất chính xác."),
 "Q2D.2_A": Q("Bạn thử dõi theo các đường của sàn và trần: chúng thu nhỏ dần về phía sau. Mắt bạn bị kéo về đâu?", [
   ("Về cảnh đánh đòn", "Bạn thấy các đường dẫn mắt về phía hành lang bên trái, nơi cảnh đánh đòn diễn ra.", None),
   ("Về cuối hành lang", "Bạn thấy mắt bị kéo vào sâu tới bức tường cuối hành lang.", None),
   ("Mình không thấy rõ", "Không sao, bạn thử dò theo một hàng ô gạch trên sàn, từ mép tranh vào sâu bên trong nhé.", None),
 ], fb="Phối cảnh đưa mắt người xem đi qua ba người để tới cảnh phía sau.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về phối cảnh", "C10")),
 "Q2D.3_A": Q("Hành lang và người được vẽ với tỉ lệ rất đúng. Bạn thấy điều đó làm cảnh trông thế nào?", [
   ("Như thật", "Bạn thấy cảnh như thật, như có thể bước vào hành lang ấy.", None),
   ("Như một sân khấu", "Bạn thấy cảnh như một sân khấu được dựng kỹ lưỡng, mọi thứ đứng đúng chỗ.", None),
   ("Hơi lạnh lẽo", "Bạn cảm thấy sự chính xác làm cảnh hơi lạnh lẽo và xa cách.", None),
 ], fb="Sự chính xác hình học tạo nên bầu không khí tĩnh lặng đặc biệt của bức tranh.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Hàng cột trắng chia bức tranh thành hai phần. Bạn thấy cột nào quan trọng nhất?", [
   ("Cột người bị trói", "Bạn chọn cây cột ở giữa hành lang, nơi người bị trói đứng tựa vào.", None),
   ("Cột ngăn hai cảnh", "Bạn chọn cây cột ngăn hành lang với khoảng sân bên phải, ranh giới giữa hai cảnh.", None),
   ("Mình không chắc", "Không sao, bạn thử tìm cây cột đứng ngay giữa bức tranh, sát vai người râu bên trái nhé.", None),
 ], fb="Một cây cột có thể là một đường ranh giới trong bố cục.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Nếu bỏ cây cột ngăn giữa hai cảnh, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Hai cảnh sẽ hòa vào nhau", "Bạn thấy hai cảnh sẽ hòa vào nhau, không còn ranh giới nào giữa trong và ngoài.", None),
   ("Ba người sẽ khó thờ ơ hơn", "Bạn nghĩ không còn gì ngăn cách, ba người sẽ khó mà làm ngơ cảnh phía sau.", None),
   ("Không khác mấy", "Bạn thấy hai cảnh vẫn tách biệt nhờ ánh sáng và khoảng cách, dù không có cây cột.", None),
 ], fb="Thử bỏ đi một yếu tố là cách thấy vai trò của nó.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Phía sau ba người là các tòa nhà và bầu trời rộng. Bạn thấy khung cảnh ấy khác gì hành lang bên trái?", [
   ("Mở hơn, thoáng hơn", "Bạn thấy bên ngoài mở và thoáng, khác hẳn hành lang khép kín bên trái.", None),
   ("Sáng hơn", "Bạn để ý bầu trời làm bên phải sáng sủa hơn hẳn.", None),
   ("Đời thường hơn", "Bạn thấy bên phải giống một con phố bình thường, đời thường hơn cảnh trong hành lang.", None),
 ], fb="Sự khác biệt giữa trong và ngoài là một phần của câu chuyện hai cảnh.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Mình đã phóng to góc trời và những tòa nhà phía sau ba người trên màn hình rồi đó. Theo bạn, nơi ấy giống một con phố có thật hay một nơi được dựng lên?", [
   ("Một con phố có thật", "Bạn thấy mái ngói, ban công, bức tường hồng như của một thành phố mà người vẽ từng đi qua.", None),
   ("Một nơi được dựng lên", "Bạn để ý mọi đường nét quá gọn gàng, như một sân khấu được dựng để làm nền.", None),
   ("Vừa thật vừa dựng", "Bạn thấy những chi tiết rất đời thường, nhưng được sắp xếp gọn gàng hơn một con phố thật.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mái nhà và ô cửa trên bức tường hồng, xem chúng có giống nơi bạn từng thấy không nhé.", None),
 ], fb="Khung cảnh phía sau cho biết các nhân vật đang đứng ở thế giới nào.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục thế nào?", [
   ("Chia đôi trái phải", "Bạn thấy bức tranh chia đôi: bên trái là hành lang, bên phải là khoảng sân ngoài trời.", None),
   ("Gần và xa", "Bạn thấy một trật tự gần và xa: ba người ở sát mép tranh, cảnh đánh đòn ở tít phía sau.", None),
   ("Như một bài toán hình học", "Bạn thấy mọi thứ được sắp xếp theo đường thẳng và tỉ lệ, như một bài toán hình học.", None),
 ], fb="Bố cục chia đôi đặt hai câu chuyện cạnh nhau.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Trắng của cột và sàn", "Bạn thấy màu trắng sáng của cột và sàn trải khắp, làm nền cho mọi thứ.", None),
   ("Đỏ và xanh của áo", "Bạn thấy những mảng đỏ và xanh đậm ở ba người phía trước, chỗ màu mạnh nhất bức tranh.", None),
   ("Xanh lơ của bầu trời", "Bạn để ý khoảng trời xanh lơ nhạt phía trên bên phải.", None),
 ], fb="Màu sắc trong tranh nhẹ nhàng, góp phần tạo bầu không khí tĩnh lặng.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che ba người phía trước, chỉ để lại hành lang bên trái trên màn hình. Khi chỉ còn hành lang, cảnh đánh đòn có còn nhỏ và xa như lúc nãy không?", [
   ("Vẫn nhỏ và xa", "Bạn thấy cảnh đánh đòn vẫn nằm sâu trong hành lang, dù không còn ai đứng chắn phía trước.", None),
   ("Rõ hơn hẳn", "Bạn nhận ra khi không còn ba người to lớn bên cạnh, mắt mình tìm ngay tới người bị trói.", None),
   ("Như một bức tranh khác", "Bạn thấy chỉ còn hành lang, bức tranh thành một cảnh quen thuộc, mất đi sự lạ lùng ban đầu.", None),
   ("Mình không chắc", "Không sao, bạn thử so cảm giác lúc này với lúc nhìn cả bức tranh, xem điều gì đã thay đổi nhé.", None),
 ], fb="Che một nửa bức tranh đi giúp mình thấy nửa ấy đang làm gì cho nửa còn lại.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm hướng ánh sáng trong hai cảnh. Theo bạn, ánh sáng chiếu từ đâu?", [
   ("Cùng một hướng", "Bạn thấy cả bức tranh như được chiếu từ một phía, liền mạch từ trái sang phải.", q("Q2E.3_A")),
   ("Hai hướng khác nhau", "Bạn để ý hai cảnh như được chiếu từ hai phía khác nhau, một chi tiết rất đáng nhìn kỹ.", q("Q2E.3_B")),
   ("Từ trên cao", "Bạn thấy ánh sáng như từ trời chiếu xuống, phủ lên cả hành lang lẫn khoảng sân.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nhìn bóng đổ dưới chân các nhân vật nhé.", q("Q2E.3_C")),
 ], fb="Hướng ánh sáng trong bức tranh này là một manh mối quan trọng.", _light_entry=True),
 "Q2E.3_A": Q("Thử so bóng đổ của ba người phía trước với bóng trong hành lang. Bạn thấy chúng có cùng hướng không?", [
   ("Có vẻ khác nhau", "Bạn nhận ra bóng đổ ở hai cảnh có vẻ khác nhau, một khác biệt nhỏ mà rất đáng giữ lại.", None),
   ("Có vẻ giống nhau", "Bạn thấy chúng có vẻ giống nhau; bạn thử nhìn kỹ xem bên nào của mỗi nhân vật sáng hơn nhé.", None),
   ("Mình không thấy bóng", "Không sao, bóng khá nhẹ; bạn thử nhìn ngay dưới chân các nhân vật nhé.", None),
 ], fb="So bóng đổ là cách tìm ra những bí mật về ánh sáng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nếu hai cảnh được chiếu sáng từ hai phía khác nhau, bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Hai thời gian khác nhau", "Bạn đọc ra hai thời gian: như hai cảnh xảy ra vào hai lúc khác nhau.", None),
   ("Hai thế giới khác nhau", "Bạn đọc ra hai thế giới: một cảnh thiêng liêng, một cảnh đời thường.", None),
   ("Chỉ là kỹ thuật", "Bạn nghĩ có thể người vẽ chỉ muốn mỗi cảnh được sáng rõ nhất.", None),
 ], fb="Hai nguồn sáng là lý do nhiều người cho rằng bức tranh ghép hai thời gian.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về hai nguồn sáng", "C4")),
 "Q2E.3_C": Q("Bạn thử nhìn thân người bị trói: rất sáng, như được chiếu riêng. Bạn thấy điều đó gợi gì?", [
   ("Như có ánh sáng thiêng", "Bạn thấy người bị trói như phát sáng giữa hành lang, như có một ánh sáng riêng.", None),
   ("Làm người ấy nổi bật", "Bạn thấy ánh sáng làm người ấy nổi bật: dù ở xa, mắt vẫn tìm về đó.", None),
   ("Mình không nhìn rõ", "Không sao, bạn thử phóng to cảnh trong hành lang, chỗ thân người sáng nhất nhé.", None),
 ], fb="Ánh sáng có thể làm một nhân vật nhỏ trở nên quan trọng.", d=q("Q2E.4")),
 "Q2E.4": Q("Một bức tranh nhỏ mà chứa cả hành lang, quảng trường, hai cảnh và nhiều bí ẩn. Bạn thấy kích thước nhỏ ấy ảnh hưởng thế nào?", [
   ("Làm mình phải nhìn gần", "Bạn thấy kích thước nhỏ buộc mình phải ghé sát mới thấy hết mọi chi tiết.", None),
   ("Làm nó như một viên ngọc", "Bạn thấy nó như một viên ngọc: một thế giới nhỏ mà hoàn chỉnh.", None),
   ("Không ảnh hưởng nhiều", "Bạn thấy kích thước không quan trọng với mình, điều mình nhìn là những gì có trong khung.", None),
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
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng là cảm xúc chính: một cảnh bạo lực mà không có tiếng động nào.", q("Q3A.2_A")),
   ("Thờ ơ", "Bạn thấy sự thờ ơ: những người gần mình nhất lại không quan tâm tới nỗi đau phía sau.", q("Q3A.2_B")),
   ("Buồn", "Bạn thấy một nỗi buồn lặng lẽ, không thành tiếng, lan khắp hai cảnh.", q("Q3A.2_C")),
   ("Bí ẩn", "Bạn thấy sự bí ẩn: mọi thứ như đang giấu một điều gì đó.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy hai cảnh mang hai cảm xúc khác nhau, và bức tranh giữ cả hai trong một khung.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự tĩnh lặng trong một cảnh bạo lực làm bạn cảm thấy thế nào?", [
   ("Lạ lùng", "Bạn thấy lạ lùng, vì mình không quen một cảnh bạo lực mà lại yên lặng như vậy.", None),
   ("Rợn người", "Bạn thấy rợn người: chính sự yên lặng làm bạo lực càng đáng sợ.", None),
   ("Thanh thản", "Bạn thấy thanh thản, như nỗi đau đã được vượt qua.", None),
 ], fb="Sự tĩnh lặng là điều được ngưỡng mộ nhất ở bức tranh này.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao bức tranh tĩnh lặng", "C10")),
 "Q3A.2_B": Q("Sự thờ ơ của ba người làm bạn nghĩ tới điều gì trong đời sống?", [
   ("Người ta thường không để ý nỗi đau ở xa", "Bạn nghĩ tới một sự thật buồn: người ta thường không để ý tới nỗi đau ở xa.", None),
   ("Mỗi người có mối bận tâm riêng", "Bạn nghĩ mỗi người có mối bận tâm riêng, có thể họ cũng đang mang nỗi đau của mình.", None),
   ("Mình không nghĩ họ thờ ơ", "Bạn không nghĩ họ thờ ơ: có thể họ ở một thời gian khác, không thấy được cảnh phía sau.", None),
 ], fb="Bức tranh có thể là một tấm gương cho người xem hôm nay.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Nỗi buồn hiện rõ nhất ở đâu?", [
   ("Ở người bị trói", "Bạn thấy nỗi buồn ở người bị trói, một mình chịu đau ở cuối hành lang.", None),
   ("Ở chàng trai ở giữa", "Bạn thấy nỗi buồn ở chàng trai ở giữa, một gương mặt trẻ mang nỗi buồn khó hiểu.", None),
   ("Ở khoảng cách giữa hai cảnh", "Bạn thấy nỗi buồn ở khoảng cách giữa hai cảnh, thứ làm mọi thứ thêm cô đơn.", None),
 ], fb="Nỗi buồn trong bức tranh này rất kìm nén.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ánh mắt xa xăm của chàng trai", "Bạn chọn ánh mắt xa xăm của chàng trai, như nhìn vào một nơi không có ai.", q("Q3A.4")),
   ("Người bị trói đứng một mình", "Bạn chọn người bị trói đứng một mình, không ai bên cạnh.", q("Q3A.4")),
   ("Hai cảnh tách rời", "Bạn chọn hai cảnh tách rời, như hai thời gian không chạm nhau; mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự bí ẩn đến từ đâu, theo bạn?", [
   ("Từ ba người không rõ danh tính", "Bạn thấy bí ẩn đến từ ba người không rõ danh tính, đứng sát mép tranh mà không ai biết chắc là ai.", None),
   ("Từ hai cảnh như hai thời gian", "Bạn thấy bí ẩn đến từ hai cảnh như hai thời gian, không rõ chúng liên quan thế nào.", None),
   ("Từ chiếc mũ lạ của người ngồi", "Bạn thấy bí ẩn đến từ chiếc mũ lạ của người ngồi, như một manh mối đến từ phương xa.", None),
 ], fb="Bức tranh này được gọi là một bức tranh nhỏ đầy bí ẩn.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai cảnh, bạn thấy cảm xúc mỗi cảnh là gì?", [
   ("Phía sau đau đớn, phía trước bình thường", "Bạn thấy hai cảm xúc đối lập cạnh nhau: phía sau đau đớn, phía trước bình thường.", None),
   ("Cả hai đều lặng lẽ", "Bạn thấy cả hai cảnh đều lặng lẽ, không cảnh nào có tiếng động.", None),
   ("Mình chưa so được", "Không sao, bạn thử lấy tay che một cảnh rồi nhìn cảnh kia, xem cảm xúc mỗi bên là gì nhé.", None),
 ], fb="So hai cảnh giúp thấy mỗi cảnh rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Quay lại nhóm phía trước", "Bạn muốn quay lại nhóm phía trước, mình cùng nhìn lại ba người đàn ông nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu một bức tranh bí ẩn như vậy.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người xem là người thứ tư", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Hai thời gian trong một khung", "Mình cùng nghĩ về hai cảnh nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một câu đố. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một câu đố chưa có lời giải", "Bạn thấy bức tranh giữ lại một câu đố, và rất lâu rồi vẫn chưa ai giải trọn được.", None),
   ("Một nỗi đau bị lãng quên", "Bạn thấy bức tranh giữ lại một nỗi đau bị lãng quên, ở xa mà người gần không thấy.", None),
   ("Một trật tự hoàn hảo", "Bạn thấy bức tranh giữ lại một trật tự hoàn hảo, một thế giới hình học tĩnh lặng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì sự tĩnh lặng đủ rõ để ai cũng cảm nhận.", None),
   ("Có lẽ khác", "Bạn nghĩ một bức tranh bí ẩn sẽ được mỗi người đọc theo một kiểu.", None),
   ("Mỗi người sẽ có một giả thuyết riêng", "Bạn thấy mỗi người sẽ có một giả thuyết riêng, và bức tranh này vốn sinh ra rất nhiều giả thuyết.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Ba người đứng rất gần mép tranh, như đứng ngay cạnh bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người thứ tư trong nhóm", "Bạn thấy mình như người thứ tư trong nhóm, cũng đang đứng nói chuyện với họ.", q("Q3B.2_A")),
   ("Người duy nhất nhìn thấy cảnh phía sau", "Bạn thấy mình là người duy nhất nhìn thấy cảnh phía sau, điều mà ba người kia không thấy.", q("Q3B.2_B")),
   ("Người đứng ngoài nhìn vào", "Bạn thấy mình là người đứng ngoài nhìn vào, như nhìn qua một ô cửa sổ.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Bức tranh này đặt người xem vào một vị trí rất lạ."),
 "Q3B.2_A": Q("Nếu bạn là người thứ tư trong nhóm, bạn có quay lại nhìn cảnh đánh đòn không?", [
   ("Có, mình sẽ quay lại", "Bạn sẽ quay lại nhìn, vì không thể thờ ơ trước nỗi đau ngay sau lưng mình.", None),
   ("Không, mình sẽ nghe họ nói", "Bạn sẽ nghe họ nói, vì câu chuyện của họ có lẽ cũng quan trọng.", None),
   ("Mình không chắc", "Bạn không chắc, và có lẽ mình cũng sẽ do dự như họ.", None),
 ], fb="Đặt mình vào nhóm là cách tự hỏi mình sẽ làm gì.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bạn thấy được điều mà ba người không thấy. Điều ấy làm bạn cảm thấy thế nào?", [
   ("Có trách nhiệm", "Bạn cảm thấy có trách nhiệm: thấy rồi thì không thể làm như không thấy.", None),
   ("Bất lực", "Bạn cảm thấy bất lực: thấy mà không làm gì được.", None),
   ("Như được chọn để chứng kiến", "Bạn cảm thấy như được chọn để chứng kiến, như bức tranh muốn mình nhớ điều này.", None),
 ], fb="Người xem trở thành nhân chứng, đó là một vai không dễ.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Có giả thuyết rằng phối cảnh chỉ đúng khi người xem quỳ trước tranh. Bạn nghĩ điều đó nói gì?", [
   ("Bức tranh được làm để cầu nguyện", "Bạn nghĩ bức tranh được làm cho người cầu nguyện, mời người xem quỳ xuống trước nó.", None),
   ("Họa sĩ tính toán cả vị trí người xem", "Bạn thấy người vẽ đã tính toán cả vị trí người xem, một sự chính xác đáng kinh ngạc.", None),
   ("Mình muốn thử nhìn từ thấp", "Bạn muốn tự thử, ý hay đấy: hạ màn hình xuống thấp rồi nhìn lên, xem sàn nhà có đổi khác không nhé.", None),
 ], fb="Vị trí người xem có thể là một phần của thiết kế bức tranh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về giả thuyết quỳ trước tranh", "C9")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chàng trai ở giữa có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đừng nhìn phía sau", "Bạn nghe chàng nói “đừng nhìn phía sau”, như một lời muốn che giấu.", None),
   ("Hãy nhớ tới tôi", "Bạn nghe chàng nói “hãy nhớ tới tôi”, như lời của một người đã đi xa.", None),
   ("Mình không đoán được", "Một gương mặt như vậy quả thật khó đoán lời, và có lẽ người vẽ để điều ấy cho người xem tự nghĩ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng ba người phía trước biến mất, chỉ còn cảnh đánh đòn. Trải nghiệm của bạn sẽ thay đổi thế nào?", [
   ("Rõ ràng hơn nhưng kém bí ẩn", "Bạn thấy bức tranh rõ ràng hơn nhưng kém bí ẩn, chỉ còn một câu chuyện quen thuộc.", None),
   ("Mình sẽ nhìn thẳng vào nỗi đau", "Bạn thấy mình sẽ nhìn thẳng vào nỗi đau, không còn gì ngăn cách với cảnh phía sau.", None),
   ("Mất đi điều đặc biệt nhất", "Bạn thấy ba người là điều đặc biệt nhất, thiếu họ bức tranh sẽ giống bao bức khác.", None),
 ], fb="Tưởng tượng bỏ đi một phần giúp thấy phần ấy quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía sau là một chuyện xưa, phía trước là người mặc áo thời họa sĩ, hai cảnh được chiếu sáng từ hai phía. Bạn nghĩ bức tranh đang nói về điều gì?", [
   ("Quá khứ và hiện tại cùng tồn tại", "Bạn đọc ra quá khứ và hiện tại cùng tồn tại: một nỗi đau xưa vẫn có mặt hôm nay.", q("Q3C.2_A")),
   ("Hai thế giới không chạm nhau", "Bạn đọc ra hai thế giới không chạm nhau: thiêng liêng và đời thường ở cạnh mà tách biệt.", q("Q3C.2_B")),
   ("Một nỗi đau được so sánh", "Bạn đọc ra một sự so sánh: nỗi đau phía sau như phản chiếu một nỗi đau phía trước.", q("Q3C.2_C")),
 ], fb="Hai thời gian trong một khung là điều khiến bức tranh này được bàn luận không dứt.",
    **trig("Người dùng hỏi về hai thời gian", "C4")),
 "Q3C.2_A": Q("Nghĩ về một chuyện xưa mà bạn thấy như đang lặp lại hôm nay, cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra có những nỗi đau như lặp lại qua mọi thời, và bức tranh đặt chúng cạnh nhau.", None),
   ("Có, nhưng không lặng lẽ như vậy", "Bạn thấy ngoài đời chuyện lặp lại thường ồn ào hơn, không lặng lẽ như trong tranh.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu hai thế giới không chạm nhau, bạn nghĩ cái gì ngăn cách chúng?", [
   ("Cây cột", "Bạn thấy cây cột đứng giữa là ranh giới giữa hai thế giới.", None),
   ("Ánh sáng", "Bạn thấy ánh sáng ngăn cách chúng, như hai bầu trời khác nhau.", None),
   ("Sự thờ ơ", "Bạn thấy sự thờ ơ ngăn cách chúng: không ai bước qua ranh giới để nhìn.", None),
 ], fb="Ranh giới trong tranh có thể là vật thể, ánh sáng, hay thái độ.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu nỗi đau phía sau phản chiếu một nỗi đau phía trước, bạn nghĩ đó là nỗi đau gì?", [
   ("Mất một người thân", "Bạn nghĩ tới nỗi đau mất một người thân, như những người cha mất con.", None),
   ("Một thành phố bị chiếm", "Bạn nghĩ tới nỗi đau của một vùng đất đang chịu khổ, một thành phố bị chiếm.", None),
   ("Một cái chết oan", "Bạn nghĩ tới một cái chết oan, một người vô tội bị giết.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, câu hỏi này vốn có rất nhiều câu trả lời khác nhau.", None),
 ], fb="Mỗi giả thuyết về bức tranh là một cách đọc nỗi đau phía trước.", d=q("Q3C.6"),
    **trig("Người dùng hỏi các giả thuyết", "C8")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như hai thời gian trong một khung. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Bạn thấy bức tranh sâu sắc hơn khi hai cảnh nối với nhau thành một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy ba người khác đi", "Bạn thấy ba người khác đi: họ giờ không còn chỉ là những người thờ ơ.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại cảnh phía sau", "Bạn muốn quay lại cảnh phía sau, mình cùng nhìn lại hành lang nhé.", b("BRANCH_2A")),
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
   ("Rất hợp", "Bạn thấy lời khen ấy rất hợp: một thế giới hoàn chỉnh trong một khung nhỏ.", S4),
   ("Hơi quá", "Bạn thấy lời khen hơi quá, vì mỗi người có một bức tranh vĩ đại của riêng mình.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Lời khen nổi tiếng là một gợi ý, còn cảm nhận của bạn mới là điều quan trọng."),
 "Q3D.2_B": Q("Biết đề tài là cảnh đánh đòn trong cuộc Khổ nạn, bạn có muốn nhìn lại người bị trói không?", [
   ("Có", "Mình cùng quay lại cảnh trong hành lang nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Biết câu chuyện giúp nhìn lại chi tiết với con mắt mới."),
 "Q3D.2_C": Q("Người ngồi vừa là quan tổng trấn trong câu chuyện, vừa có thể mang gương mặt một hoàng đế phương Đông. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất thú vị", "Bạn thấy thú vị khi một nhân vật mang hai danh tính cùng lúc, của chuyện xưa và của thời người vẽ.", S4),
   ("Khó tin", "Bạn thận trọng, vì đó vẫn là giả thuyết chưa chắc chắn.", S4),
   ("Mình muốn nhìn lại ông", "Bạn muốn nhìn lại ông, mình cùng quay lại người ngồi trên ghế nhé.", b("BRANCH_2C")),
 ], fb="Một nhân vật nhiều danh tính là đặc trưng của những bức tranh nhiều tầng nghĩa."),
 "Q3D.2_D": Q("Ba người có thể là người bị ám sát, người cha mất con, hay biểu tượng của ba thời. Bạn nghiêng về cách hiểu nào?", [
   ("Người bị ám sát", "Bạn nghiêng về câu chuyện người bị ám sát, một chuyện lịch sử của thành phố nơi bức tranh ra đời.", None),
   ("Những người cha mất con", "Bạn nghiêng về những người cha mất con, một câu chuyện về nỗi đau riêng tư.", None),
   ("Ba thời của đời người", "Bạn nghiêng về ba thời của đời người, một cách hiểu mang tính biểu tượng.", None),
   ("Mình thích để mở", "Bạn thích để mở, và không chọn cũng là một cách tôn trọng sự bí ẩn.", None),
 ], fb="Mỗi cách hiểu là một câu chuyện khác, và chưa cách nào được tất cả đồng ý.", d=S4),
 "Q3D.2_E": Q("Một bức tranh tôn giáo có thể là một lời kêu gọi chính trị. Bạn thấy điều đó thế nào?", [
   ("Thông minh", "Bạn thấy thông minh: dùng một câu chuyện quen thuộc để nói chuyện thời sự.", S4),
   ("Hơi bất ngờ", "Bạn thấy bất ngờ, vì không nghĩ tranh thờ lại mang thông điệp chính trị.", S4),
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
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người bị trói", "Bạn nhìn từ người bị trói: ba người phía trước là những người không thấy mình.", None),
   ("Qua mắt người ngồi trên ghế", "Bạn nhìn từ người ngồi trên ghế: mình là người quyết định số phận người khác.", None),
   ("Qua mắt chàng trai ở giữa", "Bạn nhìn từ chàng trai ở giữa: hai người bên cạnh đang nói về mình.", None),
   ("Qua mắt người họa sĩ", "Bạn nhìn qua mắt người vẽ: đây là một bài toán về không gian và ánh sáng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc của mình, một nguồn hiểu tranh rất thật.", None),
   ("Các giả thuyết mình đã đọc", "Bạn dựa vào các giả thuyết đã đọc; chúng giúp mình nhìn, nhưng không thay được con mắt của mình.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, giả thuyết đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn nhớ cảnh trong hành lang: người bị trói vào cột, những cây roi giơ lên, người ngồi nhìn.",
  "Bạn đã dừng lại với ba người đàn ông, bí ẩn lớn nhất đứng ngay sát mép tranh.",
  "Bạn đã để ý người ngồi trên ghế với chiếc mũ lạ, một manh mối nhỏ ở góc trái.",
  "Bạn đã nhìn trần và sàn kẻ ô, những đường thẳng dựng nên cả không gian.",
  "Bạn nhớ cách ánh sáng chia đôi bức tranh, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
