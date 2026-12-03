"""Kịch bản Socratic: Sự sáng tạo Adam (Michelangelo). Chạy: python content/paintings/creation-of-adam/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Creation of Adam"
BRIEF = {
 "title_vi": "Sự sáng tạo Adam", "artist_vi": "Michelangelo", "painting_type": "religious",
 "figure_terms": "người đàn ông nằm / ông lão bay tới",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Hai bàn tay", "short": "Hai bàn tay",
   "keywords": ["bàn tay", "ngón tay", "khoảng hở", "chạm", "gần chạm"]},
  {"id": "BRANCH_2B", "title": "Người đàn ông nằm", "short": "Người đàn ông nằm",
   "keywords": ["adam", "người nằm", "bên trái", "cơ thể", "dựa", "uể oải"]},
  {"id": "BRANCH_2C", "title": "Ông lão bay tới", "short": "Ông lão bay tới",
   "keywords": ["ông lão", "thiên chúa", "râu", "bay", "lao tới", "bên phải"]},
  {"id": "BRANCH_2D", "title": "Tấm áo choàng và các nhân vật nhỏ", "short": "Tấm áo choàng đỏ",
   "keywords": ["áo choàng", "màu đỏ", "nhân vật nhỏ", "thiên thần", "bộ não", "người phụ nữ"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự uể oải của người nằm và năng lượng của người bay tới"},
                 "BRANCH_3B": {"title": "Ngước nhìn lên trần", "focus": "người xem đứng dưới trần nhà ngước lên"},
                 "BRANCH_3C": {"title": "Khoảnh khắc trước khi chạm", "focus": "khoảng hở nhỏ giữa hai ngón tay"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh kể gì", "source": W, "keywords": ["kể gì", "nội dung", "chuyện gì", "là ai", "thiên chúa", "adam"],
   "trigger_condition": "Hỏi bức tranh kể chuyện gì, các nhân vật là ai",
   "content": "Michelangelo vẽ cảnh trong sách Sáng Thế: Thiên Chúa, một ông lão râu trắng quấn áo choàng cuộn bay, trao sự sống cho Adam, người đàn ông đầu tiên. Đây là cảnh thứ tư trong loạt cảnh Sáng Thế trên trần nhà nguyện Sistine, vẽ trong những năm 1508–1512."},
  {"code": "C2", "topic": "Cả một trần nhà", "source": W, "keywords": ["trần nhà", "sistine", "bao lớn", "kích thước", "vẽ bao lâu", "julius"],
   "trigger_condition": "Hỏi bức tranh ở đâu, trần nhà lớn cỡ nào",
   "content": "Cảnh này chỉ là một phần của trần nhà nguyện Sistine ở Vatican, rộng hơn 500 mét vuông với hơn 300 nhân vật, vẽ trong khoảng bốn năm cho Giáo hoàng Julius II. Ban đầu Michelangelo chỉ được giao vẽ mười hai Tông đồ; ông thuyết phục Giáo hoàng cho mình tự do và vẽ một chương trình phức tạp hơn nhiều, có chín cảnh Sáng Thế ở giữa."},
  {"code": "C3", "topic": "Một thử thách bất đắc dĩ", "source": W, "certainty": "contested", "keywords": ["vì sao vẽ", "bramante", "không quen", "bích họa", "điêu khắc"],
   "trigger_condition": "Hỏi vì sao Michelangelo, một nhà điêu khắc, lại vẽ trần nhà",
   "content": "Theo lời kể của Condivi, người viết tiểu sử Michelangelo, kiến trúc sư Bramante vì ganh ghét đã thuyết phục Giáo hoàng giao cho Michelangelo vẽ bích họa, một chất liệu ông chưa quen, mong ông thất bại. Đây là lời kể của một phía, không phải tài liệu chắc chắn."},
  {"code": "C4", "topic": "Khoảng hở giữa hai ngón tay", "source": W, "certainty": "contested", "keywords": ["khoảng hở", "ngón tay", "không chạm", "bao xa", "gần chạm"],
   "trigger_condition": "Hỏi vì sao hai ngón tay không chạm nhau",
   "content": "Hai ngón trỏ cách nhau một khoảng nhỏ, chừng 1,9 cm trên tranh. Một số học giả cho rằng khoảng hở ấy nói rằng con người không thể chạm tới sự hoàn hảo của Thiên Chúa. Cánh tay Adam lại đưa ra như phản chiếu cánh tay Thiên Chúa, gợi câu 'Ta hãy làm ra con người theo hình ảnh Ta'."},
  {"code": "C5", "topic": "Adam đã có hình hài", "source": W, "keywords": ["adam đã sống chưa", "uể oải", "nằm yên", "sự sống"],
   "trigger_condition": "Hỏi Adam đã sống chưa, vì sao trông uể oải",
   "content": "Trong tranh, Adam thật ra đã được tạo ra nhưng còn bất động, chưa có sinh khí. Thiên Chúa đưa tay phải ra để truyền tia sự sống từ ngón tay mình sang ngón tay Adam."},
  {"code": "C6", "topic": "Người phụ nữ dưới cánh tay", "source": W, "certainty": "contested", "keywords": ["người phụ nữ", "eva", "dưới cánh tay", "nhân vật nhỏ", "là ai"],
   "trigger_condition": "Hỏi những nhân vật quanh Thiên Chúa là ai",
   "content": "Theo cách hiểu do nhà phê bình Walter Pater đưa ra và hiện được nhiều người chấp nhận, người phụ nữ được tay trái Thiên Chúa che chở là Eva, đang nhìn về phía Adam; mười một nhân vật còn lại là linh hồn những con cháu chưa sinh ra. Cách hiểu này cũng bị phản bác; có người cho đó là Đức Mẹ, là hiện thân của Sự Khôn Ngoan, hoặc một thiên thần."},
  {"code": "C7", "topic": "Hình bộ não", "source": W, "certainty": "contested", "keywords": ["bộ não", "não người", "giải phẫu", "hình dạng áo choàng"],
   "trigger_condition": "Hỏi tấm áo choàng có hình gì",
   "content": "Năm 1990, bác sĩ Frank Meshberger viết trên Tạp chí Hiệp hội Y khoa Hoa Kỳ rằng hình khối phía sau Thiên Chúa trùng khớp với hình bộ não người, có cả các rãnh não, thân não, tuyến yên. Michelangelo vốn rất am hiểu giải phẫu, nhưng đây vẫn là một giả thuyết."},
  {"code": "C8", "topic": "Hình tử cung và rốn của Adam", "source": W, "certainty": "contested", "keywords": ["tử cung", "dây rốn", "rốn", "sinh nở", "dải lụa xanh"],
   "trigger_condition": "Hỏi về dải lụa xanh, rốn của Adam",
   "content": "Một giả thuyết khác thấy tấm áo đỏ có hình tử cung, còn dải lụa xanh rủ xuống như dây rốn vừa cắt. Cách đọc này giải thích một chi tiết lạ: Adam có rốn, dù theo câu chuyện ông được tạo ra chứ không được sinh ra."},
  {"code": "C9", "topic": "Nguồn cảm hứng cho dáng Adam", "source": W, "certainty": "contested", "keywords": ["cảm hứng", "lấy mẫu", "dáng nằm", "ghiberti", "chạm khắc"],
   "trigger_condition": "Hỏi Michelangelo lấy cảm hứng từ đâu",
   "content": "Dáng Adam có thể lấy cảm hứng từ một viên đá chạm nổi khắc hoàng đế Augustus nằm nghiêng, thuộc về hồng y Grimani, bạn của Michelangelo. Giả thuyết cũ hơn cho rằng ông học theo hình Adam của nhà điêu khắc Lorenzo Ghiberti."},
  {"code": "C10", "topic": "Bài thánh ca về ngón tay", "source": W, "keywords": ["thánh ca", "ngón tay của chúa", "veni creator"],
   "trigger_condition": "Hỏi vì sao sự sống được trao qua ngón tay",
   "content": "Ý tưởng trao sự sống qua ngón tay có thể đến từ bài thánh ca thời Trung cổ 'Veni Creator Spiritus', trong đó có lời khẩn cầu 'ngón tay của bàn tay phải Đức Chúa Cha'."},
  {"code": "C11", "topic": "Bức tranh được sao chép nhiều nhất", "source": W, "keywords": ["nổi tiếng", "sao chép", "nhại lại", "quảng cáo", "vì sao quen"],
   "trigger_condition": "Hỏi vì sao bức tranh nổi tiếng, quen thuộc",
   "content": "Sự sáng tạo Adam là một trong những bức tranh tôn giáo được sao chép nhiều nhất mọi thời đại, xuất hiện trong vô số bản bắt chước và bản nhại."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao hai ngón tay không chạm nhau?",
                     "Các nhân vật quanh ông lão là ai?", "Tấm áo choàng đỏ có hình gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người đàn ông nằm bên trái, ông lão cùng nhóm người bay tới bên phải, và hai bàn tay ở giữa. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Hồi hộp, như sắp có điều gì", "Bạn cảm được sự hồi hộp ấy: hai ngón tay gần chạm mà chưa chạm, như một hơi thở đang bị nín lại.", q("Q1.1_A")),
   ("Mạnh mẽ, đầy năng lượng", "Bạn thấy nguồn năng lượng ở bên phải: cả một khối người lao tới, áo choàng cuộn, râu tóc bay ngược.", q("Q1.1_B")),
   ("Thiêng liêng", "Bạn cảm thấy một điều thiêng liêng: hai bàn tay ở giữa như đang trao nhau một điều lớn lao hơn con người.", q("Q1.1_C")),
   ("Đẹp về cơ thể", "Bạn để ý vẻ đẹp của những cơ thể: từng khối cơ tròn đầy, như được tạc từ đá rồi đặt lên trần.", q("Q1.1_D")),
   ("Quen thuộc, mình từng thấy", "Bạn thấy bức tranh quen thuộc, nhất là hai bàn tay ở giữa; giờ là lúc thử nhìn chúng như lần đầu.", q("Q1.1_E")),
   ("Trống trải, cô đơn", "Bạn để ý khoảng trời trống giữa hai nhóm, và người đàn ông bên trái đang nằm một mình trên sườn đồi.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự hồi hộp thường dồn vào một điểm rất nhỏ. Với bạn, điểm ấy nằm ở đâu?", [
   ("Khoảng hở giữa hai ngón tay", "Bạn dồn mắt vào khoảng hở nhỏ xíu giữa hai đầu ngón tay, chỗ giữ cả bức tranh căng như dây đàn.", b("BRANCH_2A")),
   ("Ánh mắt của người nằm", "Bạn để ý ánh mắt người nằm: đầu ngẩng lên, mắt hướng sang, như đang chờ một điều sắp tới.", b("BRANCH_2B")),
   ("Đà lao tới của nhóm bên phải", "Bạn cảm thấy đà lao tới của nhóm bên phải, như cả khối người vẫn đang chuyển động, chưa dừng hẳn.", b("BRANCH_2C")),
   ("Khoảng trời trống ở giữa", "Bạn nhìn vào khoảng trời trống ở giữa, nơi sự chờ đợi như được treo lên giữa hai nhóm người.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự hồi hộp ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Năng lượng trong tranh thường đến từ chuyển động. Bạn thấy chuyển động mạnh nhất ở chỗ nào?", [
   ("Ông lão đang lao tới", "Bạn thấy năng lượng ở ông lão: cánh tay vươn dài, thân người chồm tới như vừa bay đến.", b("BRANCH_2C")),
   ("Khối đỏ căng như cánh buồm", "Bạn để ý khối đỏ cuộn lại như một cánh buồm căng gió, ôm lấy cả nhóm người bên phải.", b("BRANCH_2D")),
   ("Những nhân vật nhỏ bám theo", "Bạn thấy những nhân vật nhỏ quấn quýt quanh ông lão, như bị cuốn theo đà bay của ông.", b("BRANCH_2D")),
   ("Sự đối lập hai bên", "Bạn nhìn ra sự đối lập: một bên nằm yên, một bên lao tới, và chính sự trái ngược làm năng lượng rõ hơn.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo dòng năng lượng chạy từ phải sang trái nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác thiêng liêng có thể đến từ nhiều thứ. Với bạn, điều gì làm bức tranh thiêng liêng nhất?", [
   ("Khoảnh khắc trao sự sống", "Bạn đặt sự thiêng liêng vào hai bàn tay ở giữa, nơi điều quan trọng nhất của bức tranh đang diễn ra.", b("BRANCH_2A")),
   ("Hình ảnh ông lão", "Bạn thấy ông lão râu trắng mang một vẻ uy nghi, như một người cha già quyền năng đang tìm tới.", b("BRANCH_2C")),
   ("Người đàn ông vừa được tạo ra", "Bạn chọn người đàn ông bên trái, nằm trên mặt đất trống, như đang chờ được đánh thức.", b("BRANCH_2B")),
   ("Bức tranh ở trên cao", "Bạn nghĩ tới vị trí của bức tranh trên cao, nơi người xem phải ngước nhìn lên như nhìn trời.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự thiêng liêng ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cơ thể trong tranh được vẽ như tượng điêu khắc. Bạn thấy điều đó rõ nhất ở đâu?", [
   ("Cơ thể người nằm", "Bạn thấy từng khối cơ trên ngực, bụng, đùi người nằm được vẽ rõ, như đá cẩm thạch được đánh bóng.", b("BRANCH_2B")),
   ("Cánh tay ông lão", "Bạn để ý cánh tay vươn ra của ông lão căng tràn sức mạnh, dù râu tóc ông đã bạc trắng.", b("BRANCH_2C")),
   ("Những nhân vật nhỏ", "Bạn để ý ngay cả những nhân vật nhỏ cũng có thân hình khỏe khoắn, tròn đầy.", b("BRANCH_2D")),
   ("Hai bàn tay", "Bạn chọn hai bàn tay, được vẽ kỹ tới từng đốt ngón, từng nếp gấp ở khớp tay.", b("BRANCH_2A")),
 ], fb="Con mắt của nhà điêu khắc hiện diện trong từng đường nét của bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Bức tranh quen thuộc tới mức ta có thể lướt qua mà không thật sự nhìn. Bạn muốn thử nhìn lại phần nào như lần đầu?", [
   ("Hai bàn tay quen thuộc", "Bạn muốn nhìn chậm hai bàn tay quen thuộc như chưa từng thấy, mình cùng bắt đầu từ đó nhé.", b("BRANCH_2A")),
   ("Phần ít được nhắc tới", "Bạn chọn phần ít được nhắc tới, mình cùng nhìn nhóm nhân vật nhỏ quanh ông lão nhé.", b("BRANCH_2D")),
   ("Gương mặt người nằm", "Bạn chọn gương mặt người nằm, thứ thường bị hai bàn tay làm lu mờ, mình cùng nhìn kỹ nhé.", b("BRANCH_2B")),
   ("Toàn bộ bố cục", "Bạn muốn lùi lại nhìn toàn bộ, mình cùng xem bức tranh được chia và sắp xếp thế nào nhé.", b("BRANCH_2E")),
 ], fb="Nhìn lại một hình ảnh quen thuộc là cách khám phá điều mình tưởng đã biết.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác trống trải và cô đơn có nguồn gốc rõ trên tranh. Bạn thấy nó ở đâu?", [
   ("Người nằm một mình", "Bạn thấy nỗi cô đơn ở người bên trái, nằm một mình trên sườn đồi không có ai bên cạnh.", b("BRANCH_2B")),
   ("Mặt đất trơ trụi", "Bạn để ý mặt đất dưới người nằm trơ trụi, gần như không có một cây cỏ nào.", b("BRANCH_2E"), CL),
   ("Khoảng cách giữa hai bàn tay", "Bạn thấy khoảng cách giữa hai bàn tay là nơi cảm giác cô đơn đậm nhất, gần mà chưa tới.", b("BRANCH_2A")),
   ("Sự đông đúc bên phải", "Bạn nhìn ra sự đối lập: bên phải đông đúc, bên trái lẻ loi, và nỗi cô đơn vì thế càng rõ.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đôi bàn tay ở giữa", "Bạn chọn đôi bàn tay ở giữa, mình cùng nhìn thật gần hai bàn tay nhé.", b("BRANCH_2A")),
   ("Người bên trái", "Bạn chọn người bên trái, mình cùng nhìn người đàn ông đang nằm nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Bạn chọn người bên phải, mình cùng nhìn ông lão đang bay tới nhé.", b("BRANCH_2C")),
   ("Khối màu đỏ", "Bạn chọn khối màu đỏ, mình cùng nhìn tấm áo choàng và những nhân vật nhỏ bên trong nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn muốn lùi lại một bước, mình cùng nhìn cách mọi thứ được sắp xếp và tô màu nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn thật gần hai bàn tay ở giữa nhé. Điều gì ở chúng giữ mắt bạn lại đầu tiên?", [
   ("Khoảng hở nhỏ xíu", "Bạn để ý khoảng hở rất nhỏ: hai đầu ngón tay gần như chạm mà vẫn chưa chạm vào nhau.", q("Q2A.2_A")),
   ("Hai bàn tay khác nhau", "Bạn thấy hai bàn tay khác hẳn nhau: một bàn tay duỗi thẳng mạnh mẽ, một bàn tay buông lơi.", q("Q2A.2_B")),
   ("Hai cánh tay như soi gương", "Bạn thấy hai cánh tay vươn về nhau như hình phản chiếu trong gương, cùng một hướng, cùng một độ cao.", q("Q2A.2_C")),
   ("Chúng nằm giữa khoảng trời trống", "Bạn để ý hai bàn tay hiện lên trên nền trời nhạt, không có gì che khuất hay chen vào.", q("Q2A.2_A")),
 ], fb="Hai bàn tay là trung tâm nổi tiếng nhất của bức tranh."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào khoảng hở giữa hai ngón trỏ. Khoảng hở ấy cho bạn cảm giác gì?", [
   ("Như sắp chạm tới", "Bạn cảm thấy chỉ còn tích tắc nữa thôi là hai ngón tay chạm nhau, như một khoảnh khắc sắp vỡ ra.", None),
   ("Như vừa mới rời ra", "Bạn đọc theo chiều ngược lại: có thể điều gì đó vừa được trao, và hai bàn tay đang rời nhau.", None),
   ("Như không bao giờ chạm được", "Bạn thấy một khoảng cách nhỏ mà có thể mãi mãi không vượt qua, gần đến thế mà vẫn tách rời.", None),
   ("Căng thẳng", "Bạn cảm được sức căng của khoảng hở, như có một tia điện sắp phóng qua hai đầu ngón tay.", None),
 ], fb="Khoảng hở ấy được đọc theo nhiều cách, và chính nó làm bức tranh sống mãi.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao hai ngón tay không chạm", "C4")),
 "Q2A.3_A": Q("Mình đã phóng to hai đầu ngón tay trên màn hình rồi đó. Giờ mình thử một thí nghiệm: hình dung hai ngón tay chạm hẳn vào nhau. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự hồi hộp", "Bạn thấy khi đã chạm, câu chuyện kết thúc: không còn gì để chờ đợi, sự hồi hộp biến mất.", None),
   ("Rõ ràng hơn", "Bạn thấy một cái chạm sẽ rõ ràng hơn: người xem biết ngay điều được trao đã tới nơi.", None),
   ("Kém thiêng liêng hơn", "Bạn nghĩ một cái chạm bình thường có thể làm khoảnh khắc trở nên quá đời thường.", None),
 ], fb="Thử thay đổi một chi tiết là cách thấy chi tiết ấy quan trọng thế nào.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho khoảng hở ấy một cái tên, bạn chọn tên gì?", [
   ("Khoảnh khắc", "Bạn gọi nó là “khoảnh khắc”, một thời điểm treo lơ lửng giữa trước và sau.", None),
   ("Khoảng cách", "Bạn gọi nó là “khoảng cách”, khoảng giữa con người và điều lớn lao hơn mình.", None),
   ("Tia lửa", "Bạn gọi nó là “tia lửa”, nơi một điều gì đó sắp phóng qua từ bàn tay này sang bàn tay kia.", None),
   ("Lời hứa", "Bạn gọi nó là “lời hứa”, một điều đã định sẵn mà chưa được thực hiện.", None),
 ], fb="Đặt tên cho một chi tiết là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Bạn thử so hai bàn tay: bàn tay bên phải duỗi thẳng, ngón trỏ chỉ tới; bàn tay bên trái buông lơi, ngón tay hơi cong. Hai bàn tay nói gì về hai người?", [
   ("Một người trao, một người nhận", "Bạn đọc ra hai vai trò: bàn tay chủ động trao, và bàn tay chờ đợi để nhận.", None),
   ("Một người mạnh, một người yếu", "Bạn thấy một bàn tay căng sức sống, một bàn tay như chưa có sức lực để tự giơ lên.", None),
   ("Một người muốn, một người do dự", "Bạn để ý bàn tay bên trái như chưa quyết định vươn tới hay không, ngón tay còn hơi cong.", None),
 ], fb="Hai bàn tay kể câu chuyện của cả hai nhân vật mà không cần gương mặt.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi vì sao bàn tay Adam buông lơi", "C5")),
 "Q2A.3_B": Q("Bàn tay bên trái hơi rủ xuống ở cổ tay, như chưa đủ sức giơ lên. Nếu bàn tay ấy cũng duỗi thẳng mạnh mẽ, bạn nghĩ câu chuyện sẽ khác đi thế nào?", [
   ("Hai người ngang hàng nhau", "Bạn hình dung hai bàn tay cùng mạnh, và cảnh trao tặng sẽ thành một cái bắt tay ngang hàng.", None),
   ("Người nằm không cần được trao gì", "Bạn nghĩ nếu người nằm đã đủ sức, có lẽ người ấy không còn chờ được trao điều gì nữa.", None),
   ("Không khác mấy", "Bạn thấy khoảng hở vẫn là điều quan trọng nhất, dù bàn tay bên trái mạnh hay yếu.", None),
 ], fb="Sức nặng của một cổ tay có thể thay đổi cả ý nghĩa của câu chuyện.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử nhìn hai cánh tay: chúng vươn về nhau gần như song song, như hình trong gương. Sự giống nhau ấy khiến bạn nghĩ gì?", [
   ("Hai người giống nhau", "Bạn thấy hai người như giống nhau: cánh tay phản chiếu nhau, như người này mang hình ảnh của người kia.", None),
   ("Hai người đang tìm về nhau", "Bạn thấy hai cánh tay như hai nửa của một vòng tròn đang tìm về nhau.", None),
   ("Chỉ là để cân đối", "Bạn đọc sự giống nhau như một lựa chọn bố cục, để hai bên bức tranh cân với nhau.", None),
 ], fb="Sự lặp lại hình dáng giữa hai nhân vật là một cách nói về mối quan hệ của họ.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi về hai cánh tay giống nhau", "C4")),
 "Q2A.3_C": Q("Sự sống được trao qua một ngón tay, không phải qua hơi thở hay cái ôm. Bạn thấy lựa chọn ấy thế nào?", [
   ("Tinh tế, chỉ cần một chút", "Bạn thấy sự tinh tế: chỉ một điểm chạm nhỏ là đủ để trao điều lớn lao nhất.", b("BRANCH_3C")),
   ("Lạ, mình không quen hình dung như vậy", "Bạn thấy hình ảnh ấy lạ, và chính sự lạ ấy khiến người xem nhớ mãi.", b("BRANCH_3C")),
   ("Mình muốn biết ý tưởng ấy từ đâu", "Bạn muốn biết ý tưởng ấy đến từ đâu, mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Cách trao sự sống qua ngón tay đã trở thành một hình ảnh của cả nhân loại."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người đàn ông đang nằm bên trái nhé. Điều gì ở người ấy thu hút bạn đầu tiên?", [
   ("Dáng nằm thả lỏng", "Bạn để ý dáng nằm thả lỏng: dựa nghiêng trên sườn đồi, một chân co, một tay chống xuống đất.", q("Q2B.2_A")),
   ("Ánh mắt nhìn sang", "Bạn chú ý ánh mắt: đầu ngẩng lên, mắt hướng về phía ông lão đang bay tới.", q("Q2B.2_B")),
   ("Cơ thể khỏe mạnh", "Bạn để ý cơ thể khỏe mạnh, từng khối cơ được vẽ rõ như một bức tượng đang nằm.", q("Q2B.2_C")),
   ("Nằm một mình trên đất trống", "Bạn thấy người ấy nằm một mình, xung quanh chỉ có sườn đồi trơ trụi.", q("Q2B.2_A")),
 ], fb="Người nằm bên trái là người sắp nhận được món quà lớn nhất."),
 "Q2B.2_A": Q("Bạn thử nhìn dáng nằm: thân người ngả ra sau, một tay chống xuống đất, một chân co lên. Dáng nằm ấy gợi cho bạn cảm giác gì?", [
   ("Uể oải, chưa tỉnh hẳn", "Bạn thấy sự uể oải: như người vừa ngủ dậy, cơ thể còn nặng nề, chưa tỉnh hẳn.", None),
   ("Thư thái, nghỉ ngơi", "Bạn đọc ra sự thư thái, một dáng nằm thoải mái như đang nghỉ trên cỏ.", None),
   ("Mệt mỏi", "Bạn cảm thấy sự mệt mỏi, như người kiệt sức không đủ lực ngồi dậy.", None),
   ("Kiêu hãnh", "Bạn thấy một vẻ kiêu hãnh: cơ thể được phô bày như một bức tượng được đặt nằm trên đồi.", None),
 ], fb="Dáng nằm là cách họa sĩ cho ta biết người ấy đang ở trạng thái nào.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi Adam đã sống chưa", "C5")),
 "Q2B.3_A": Q("Một cơ thể khỏe mạnh nhưng lại uể oải như chưa có sức. Theo bạn, người ấy đang thiếu điều gì?", [
   ("Sự sống", "Bạn đoán người ấy đang thiếu sự sống: có hình hài rồi mà chưa có sinh khí.", None),
   ("Ý chí", "Bạn thấy một cơ thể có sức mạnh mà chưa có ý muốn làm gì, như đang thiếu ý chí.", None),
   ("Một người bên cạnh", "Bạn để ý người ấy nằm một mình, và đoán điều còn thiếu là một người bên cạnh.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại; bạn thử nhìn bàn tay buông lơi khi đi tiếp nhé.", None),
 ], fb="Điều nhân vật thiếu thường là điều câu chuyện sẽ mang đến.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho người nằm một từ, bạn chọn từ nào?", [
   ("Chờ đợi", "Bạn chọn “chờ đợi”, vì mọi thứ ở người ấy như đang hướng về một điều sắp tới.", None),
   ("Ngây thơ", "Bạn chọn “ngây thơ”, như một người mới bước vào thế giới, chưa biết gì.", None),
   ("Mạnh mẽ", "Bạn chọn “mạnh mẽ”, một cơ thể hứa hẹn sức lực lớn khi được đánh thức.", None),
   ("Cô đơn", "Bạn chọn “cô đơn”, vì người ấy nằm một mình trên mặt đất trống.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn gương mặt người nằm: đầu nghiêng, mắt nhìn về phía ông lão. Ánh mắt ấy gợi cho bạn điều gì?", [
   ("Ngưỡng mộ", "Bạn đọc thấy sự ngưỡng mộ trong ánh mắt ngước nhìn một điều lớn lao đang tới gần.", None),
   ("Mong chờ", "Bạn đọc thấy sự mong chờ, như người ấy đã biết điều gì sắp xảy ra.", None),
   ("Ngơ ngác", "Bạn đọc thấy sự ngơ ngác, như người chưa hiểu chuyện gì đang diễn ra quanh mình.", None),
   ("Buồn", "Bạn thấy một nỗi buồn nhẹ trong ánh mắt ấy, như người biết mình còn đang thiếu một điều gì.", None),
 ], fb="Ánh mắt nối hai nhân vật cũng mạnh như hai bàn tay.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người nằm nhìn ông lão, nhưng bạn thử xem: ông lão có nhìn lại người nằm không?", [
   ("Có, hai người nhìn nhau", "Bạn thấy hai người nhìn nhau, ánh mắt ông lão cũng hướng về phía người nằm.", None),
   ("Ông lão nhìn vào bàn tay", "Bạn để ý ông lão như tập trung vào bàn tay, vào điểm sắp trao đi, hơn là vào gương mặt người nằm.", None),
   ("Mình không chắc", "Không sao, gương mặt ông lão khá nhỏ trong tranh; bạn thử phóng to vùng giữa râu và cánh tay ông nhé.", None),
 ], fb="Ai nhìn ai trong tranh là cách đọc mối quan hệ giữa các nhân vật.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Bạn thử nhìn kỹ thân hình người nằm: ngực, bụng, đùi. Bạn thấy họa sĩ vẽ cơ thể như thế nào?", [
   ("Như tượng đá", "Bạn thấy các khối cơ tròn đầy và rõ nét, như được tạc từ cẩm thạch rồi đặt nằm xuống.", None),
   ("Như người thật", "Bạn thấy cơ thể rất chi tiết, như người vẽ đã quan sát cơ thể người rất kỹ.", None),
   ("Lý tưởng, hoàn hảo", "Bạn thấy một cơ thể đẹp hơn người thường, như một hình mẫu hoàn hảo.", None),
 ], fb="Michelangelo là nhà điêu khắc, và con mắt của ông hiện rõ trong từng khối cơ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Mình đã phóng to phần thân người nằm trên màn hình rồi đó. Bạn thử tìm trên bụng: có một chiếc rốn. Theo câu chuyện, người ấy được tạo ra chứ không được sinh ra. Bạn thấy chi tiết ấy thế nào?", [
   ("Rất lạ, đáng để ý", "Bạn thấy một chi tiết nhỏ mà đặt ra cả một câu hỏi lớn về người nằm là ai, đến từ đâu.", None),
   ("Họa sĩ vẽ theo người thật", "Bạn nghĩ đơn giản là người vẽ dựa vào người mẫu thật, mà người mẫu nào cũng có rốn.", None),
   ("Mình chưa từng để ý", "Không sao, chi tiết này rất dễ bị bỏ qua ở lần nhìn đầu; giờ bạn thử tìm nó trên bụng người nằm nhé.", None),
 ], fb="Một chi tiết không khớp với câu chuyện có thể là lỗi, cũng có thể là một manh mối.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết vì sao Adam có rốn", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang bên phải, nơi ông lão râu trắng cùng một nhóm người đang bay tới nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cánh tay vươn dài", "Bạn để ý cánh tay phải vươn hết cỡ về phía trước, như đang cố với tới người bên kia.", q("Q2C.2_A")),
   ("Râu tóc bay ngược", "Bạn thấy râu tóc bạc bị gió thổi ngược ra sau, như ông đang lao đi rất nhanh.", q("Q2C.2_B")),
   ("Gương mặt tập trung", "Bạn chú ý gương mặt ông lão: nghiêm, chăm chú, dồn hết vào một hướng.", q("Q2C.2_C")),
   ("Ông lão không có cánh mà vẫn bay", "Bạn để ý điều lạ: không có đôi cánh nào, vậy mà cả nhóm vẫn lơ lửng trên không.", q("Q2C.2_B")),
 ], fb="Ông lão bên phải là nguồn năng lượng của cả bức tranh."),
 "Q2C.2_A": Q("Bạn thử so cánh tay vươn ra của ông lão với cánh tay của người nằm. Cánh tay nào trông mạnh mẽ hơn?", [
   ("Cánh tay ông lão", "Bạn thấy cánh tay ông lão duỗi thẳng, căng cơ, như cả sức mạnh đang dồn ra đầu ngón tay.", None),
   ("Cánh tay người nằm", "Bạn để ý cánh tay người nằm to khỏe hơn, nhưng lại buông lơi, chưa dùng tới sức.", None),
   ("Mạnh theo hai kiểu khác nhau", "Bạn thấy hai kiểu mạnh: một bên mạnh vì hành động, một bên mạnh vì hình thể.", None),
 ], fb="Sức mạnh trong tranh không chỉ ở cơ bắp mà ở ý muốn hành động.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Một ông lão râu tóc bạc mà lại đầy sức lực như vậy. Bạn thấy hình ảnh ấy gợi điều gì?", [
   ("Trí tuệ và sức mạnh cùng lúc", "Bạn thấy trí tuệ và sức mạnh cùng lúc: râu bạc của tuổi tác và cơ bắp của người còn đầy sức.", None),
   ("Một điều vượt thời gian", "Bạn thấy một điều vượt thời gian: già mà không yếu, như không bị năm tháng chạm tới.", None),
   ("Hình ảnh người cha", "Bạn đọc ra hình ảnh người cha mạnh mẽ, đang vươn tay về phía đứa con.", None),
 ], fb="Hình ảnh ông lão này đã ảnh hưởng tới cách người phương Tây hình dung Thiên Chúa suốt nhiều thế kỷ.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi ông lão là ai", "C1")),
 "Q2C.2_B": Q("Râu tóc bay ngược, áo choàng căng phồng, cả nhóm như đang lao tới. Bạn nghĩ họ vừa từ đâu đến?", [
   ("Từ một nơi rất xa", "Bạn thấy đà lao mạnh như vậy gợi một chặng đường dài vừa đi qua.", None),
   ("Từ bầu trời", "Bạn thấy họ lơ lửng trên không, như vừa từ trời cao xuống.", None),
   ("Không từ đâu cả, họ luôn ở đó", "Bạn nghĩ họ không đi đâu cả, chỉ chuyển động mãi như vậy trong khối áo đỏ.", None),
 ], fb="Chuyển động trong tranh gợi một câu chuyện trước và sau khoảnh khắc được vẽ.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bên trái tĩnh lặng, bên phải chuyển động. Nếu đổi ngược lại, người nằm lao tới còn ông lão nằm yên, bạn nghĩ câu chuyện sẽ ra sao?", [
   ("Ý nghĩa đảo ngược hoàn toàn", "Bạn thấy nếu đổi ngược, người nhận trở thành người chủ động tìm đến, một câu chuyện rất khác.", None),
   ("Không hợp lý", "Bạn thấy điều đó khó hợp lý: người còn uể oải như vậy thì khó mà lao tới được.", None),
   ("Thú vị để nghĩ", "Bạn thấy đọc ngược là cách hay để nhận ra người vẽ đã chọn đặt ai tĩnh, ai động.", None),
 ], fb="Đảo vai trò của nhân vật là cách thấy rõ ai đang làm gì trong câu chuyện.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Mình đã phóng to gương mặt ông lão trên màn hình rồi đó: lông mày nhíu, mắt chăm chú. Bạn đọc thấy gì trên gương mặt ấy?", [
   ("Sự tập trung", "Bạn đọc thấy sự tập trung: lông mày nhíu, ánh mắt dồn hết vào điều sắp làm.", None),
   ("Sự nghiêm trang", "Bạn đọc thấy sự nghiêm trang, như đây là một khoảnh khắc không thể làm sai.", None),
   ("Sự âu lo", "Bạn thấy một chút âu lo trên gương mặt, như ông sợ điều mình làm không thành.", None),
   ("Sự trìu mến", "Bạn thấy sự trìu mến của một người cha đang nhìn về phía đứa con.", None),
 ], fb="Gương mặt của người trao cũng nói nhiều như bàn tay của họ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Ông lão không có đôi cánh nào mà vẫn lơ lửng giữa trời. Theo bạn, điều gì đang nâng ông lên?", [
   ("Những người nhỏ bên dưới", "Bạn để ý những thân người nhỏ chen dưới vai và chân ông, như đang đỡ cả khối người bay đi.", None),
   ("Tấm áo đỏ như cánh buồm", "Bạn thấy tấm áo căng phồng ôm lấy cả nhóm, như một cánh buồm đang đón gió.", None),
   ("Sức mạnh của chính ông", "Bạn đọc thân người chồm tới và cánh tay căng thẳng như một sức mạnh tự nó đủ để bay.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn phía dưới thân ông lão, xem có gì đang chạm vào ông không nhé.", None),
 ], fb="Một nhân vật bay mà không có cánh khiến người xem tự hỏi sức mạnh ấy đến từ đâu.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn tấm áo choàng đỏ bao quanh ông lão và những nhân vật nhỏ bên trong nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Hình dạng của tấm áo", "Bạn để ý hình dạng của tấm áo: nó cuộn lại thành một khối tròn lạ mắt, ôm trọn cả nhóm người.", q("Q2D.2_A")),
   ("Những gương mặt nhỏ", "Bạn thấy bên trong có nhiều gương mặt nhỏ, như những đứa trẻ đang ngó ra.", q("Q2D.2_B")),
   ("Người phụ nữ dưới cánh tay", "Bạn tìm thấy người phụ nữ dưới cánh tay trái ông lão, ánh mắt đang nhìn ra ngoài.", q("Q2D.2_C")),
   ("Dải lụa xanh rủ xuống", "Bạn để ý dải lụa xanh lục thòng xuống từ mép áo choàng, một mảng màu lạ giữa khối đỏ.", q("Q2D.2_A")),
 ], fb="Tấm áo choàng và những nhân vật nhỏ là phần bí ẩn nhất của bức tranh."),
 "Q2D.2_A": Q("Mình đã phóng to cả khối áo choàng đỏ trên màn hình rồi đó. Bạn thử nheo mắt nhìn đường viền của tấm áo cùng các nhân vật bên trong. Hình dạng ấy gợi cho bạn liên tưởng gì?", [
   ("Một bộ não", "Bạn thấy hình một bộ não người trong đường viền ấy, một liên tưởng mà nhiều người khác cũng có.", None),
   ("Một vỏ sò hay hạt đậu", "Bạn thấy một hình bầu dục khép kín như vỏ sò hay hạt đậu, ôm lấy những người bên trong.", None),
   ("Một đám mây", "Bạn thấy một đám mây đỏ đang chở các nhân vật bay đi.", None),
   ("Không gợi gì đặc biệt", "Bạn nhìn đó đơn giản là tấm áo cuộn theo gió, không cần gợi thêm hình gì.", None),
 ], fb="Hình dạng tấm áo đã gợi ra nhiều giả thuyết thú vị qua các thời kỳ.", d=q("Q2D.3_A"),
    **trig("Người dùng nhắc tới hình bộ não", "C7")),
 "Q2D.3_A": Q("Nếu tấm áo thật sự có hình bộ não, bạn nghĩ điều ấy có thể muốn nói gì?", [
   ("Thứ được trao là trí tuệ", "Bạn nghĩ món quà có thể không chỉ là sự sống, mà còn là khả năng suy nghĩ.", None),
   ("Họa sĩ khoe hiểu biết giải phẫu", "Bạn nghĩ người vẽ có thể muốn cho thấy mình hiểu cơ thể người sâu đến mức nào.", None),
   ("Chỉ là sự trùng hợp", "Bạn thấy đó có thể là trùng hợp, vì mắt người rất giỏi tìm ra hình quen thuộc ở mọi nơi.", None),
 ], fb="Giả thuyết hay đến đâu cũng cần được giữ ở vị trí của một giả thuyết.", d=q("Q2D.4_A"),
    **cond("Người dùng muốn biết thêm các giả thuyết", b("BRANCH_3D"))),
 "Q2D.4_A": Q("Mình đã phóng to dải lụa xanh thòng xuống dưới tấm áo đỏ trên màn hình rồi đó. Nhìn riêng nó, bạn thấy dải lụa giống gì?", [
   ("Một dải khăn bay theo gió", "Bạn thấy dải lụa uốn lượn như vừa bị gió kéo ra khỏi tấm áo, cùng nhịp với cả khối người đang lao tới.", None),
   ("Một dòng nước chảy", "Bạn để ý những nếp xanh cuộn xuống như một dòng nước, mảng màu mát duy nhất giữa khối đỏ.", None),
   ("Một sợi dây nối với điều gì", "Bạn thấy dải lụa như một sợi dây buông từ tấm áo xuống, và tự hỏi nó nối với điều gì.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn chỗ dải lụa bắt đầu ở mép áo đỏ rồi lần xuống đuôi của nó nhé.", None),
 ], fb="Một chi tiết nhỏ ở rìa tấm áo có thể gợi thêm những liên tưởng khác.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử đếm những gương mặt nhỏ quanh ông lão. Họ đang làm gì?", [
   ("Nâng đỡ ông lão", "Bạn thấy một số nhân vật như đang đỡ ông lão bay, như một cỗ xe làm bằng người.", None),
   ("Tò mò nhìn ra", "Bạn thấy vài gương mặt ngó ra, tò mò muốn xem chuyện gì sắp xảy ra.", None),
   ("Bám theo", "Bạn thấy họ quấn quýt quanh ông lão như những đứa trẻ bám lấy người lớn.", None),
   ("Mình không đếm được", "Không sao, nhiều gương mặt khá khuất sau vai và áo; bạn thử đếm từ người phụ nữ dưới cánh tay ông lão nhé.", None),
 ], fb="Những nhân vật nhỏ làm bức tranh đông đúc và sống động ở phía bên phải.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Bên trái chỉ có một người, bên phải có cả một nhóm. Bạn nghĩ sự chênh lệch ấy nói gì?", [
   ("Người nằm rất cô đơn", "Bạn thấy người nằm rất cô đơn: một mình đối diện cả một thế giới đông đúc.", None),
   ("Thế giới bên phải đầy sự sống", "Bạn thấy bên phải là nơi sự sống tràn đầy, sắp được trao sang phía trống trải.", None),
   ("Để cân bằng sức nặng", "Bạn thấy một sự cân bằng: khối người lớn bên phải cân với một cơ thể to khỏe nằm dài bên trái.", None),
 ], fb="Sự chênh lệch số người hai bên là một lựa chọn có ý nghĩa của bố cục.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Bạn thử tìm người phụ nữ được cánh tay trái ông lão ôm lấy. Cô ấy đang nhìn đi đâu?", [
   ("Nhìn về phía người nằm", "Bạn thấy ánh mắt cô hướng về phía người đàn ông đang nằm bên trái.", None),
   ("Nhìn ra ngoài tranh", "Bạn thấy cô như nhìn ra ngoài tranh, về phía người đang đứng xem.", None),
   ("Mình không tìm thấy cô ấy", "Không sao, cô khá khuất; bạn thử tìm ngay dưới cánh tay trái ông lão, hơi lấp sau vai ông nhé.", None),
 ], fb="Người phụ nữ ấy là một trong những bí ẩn được bàn luận nhiều nhất của bức tranh.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C6")),
 "Q2D.3_C": Q("Một người phụ nữ được che chở, nhìn sang người đàn ông còn đang chờ sự sống. Bạn nghĩ cô ấy có thể là ai?", [
   ("Một người sắp được tạo ra tiếp", "Bạn đọc cô như một người sắp bước vào câu chuyện, đang chờ tới lượt mình.", None),
   ("Một thiên thần", "Bạn đọc cô như một thiên thần đi cùng ông lão, giống những gương mặt nhỏ xung quanh.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, cô vốn để ngỏ nhiều cách hiểu; mình có thể tìm hiểu ở phần sau.", None),
 ], fb="Danh tính người phụ nữ vẫn là một câu hỏi mở, và mỗi câu trả lời kể một câu chuyện khác.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục thế nào?", [
   ("Hai khối hai bên, giữa trống", "Bạn thấy bố cục rất đơn giản: hai khối người ở hai đầu, một khoảng trống ở giữa.", None),
   ("Một đường chéo", "Bạn thấy một đường chéo đi từ người nằm dưới thấp bên trái lên ông lão cao hơn bên phải.", None),
   ("Lệch về bên phải", "Bạn để ý khối đỏ bên phải nặng hơn, kéo mắt sang phía đó.", None),
   ("Như một cây cầu", "Bạn thấy hai cánh tay bắc qua khoảng trống như một cây cầu nối hai bờ.", None),
 ], fb="Một bố cục đơn giản đến bất ngờ cho một khoảnh khắc lớn lao.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Màu da của các cơ thể", "Bạn thấy màu da ấm của các cơ thể chiếm nhiều nhất, ở cả hai bên tranh.", None),
   ("Đỏ của tấm áo choàng", "Bạn thấy mảng đỏ của tấm áo choàng là màu mạnh nhất, kéo mắt về bên phải.", None),
   ("Xanh lục của sườn đồi và dải lụa", "Bạn để ý màu xanh lục xuất hiện ở cả sườn đồi lẫn dải lụa, như sợi chỉ nối hai bên.", None),
   ("Trời nhạt ở giữa", "Bạn thấy khoảng trời nhạt ở giữa làm nền cho hai bàn tay nổi lên.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che cả người nằm lẫn ông lão, chỉ để lại hai bàn tay giữa khoảng trời trên màn hình. Khi chỉ còn hai bàn tay, bức tranh còn kể được câu chuyện không?", [
   ("Vẫn kể được, hai bàn tay đủ rồi", "Bạn thấy hai bàn tay tự chúng đã nói lên điều chính: một bên trao, một bên chờ, và khoảng hở ở giữa.", None),
   ("Kể được, nhưng mất sức nặng", "Bạn nhận ra thiếu cơ thể uể oải và khối người lao tới, hai bàn tay nhẹ hẳn đi.", None),
   ("Khoảng hở trở nên rõ hơn", "Bạn để ý khi không còn gì khác, mắt chỉ còn nhìn vào khoảng trống nhỏ giữa hai đầu ngón tay.", None),
   ("Mình không chắc", "Không sao, bạn thử so cảm giác lúc này với lúc nhìn cả bức tranh, xem điều gì đã biến mất nhé.", None),
 ], fb="Tách riêng một phần giúp mình thấy phần ấy gánh bao nhiêu câu chuyện của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Cơ thể người nằm", "Bạn thấy cơ thể người nằm được chiếu sáng như đang phơi dưới nắng.", q("Q2E.3_A")),
   ("Khoảng trời giữa hai bàn tay", "Bạn để ý khoảng trời sáng làm hai bàn tay nổi lên như hình cắt.", q("Q2E.3_B")),
   ("Cánh tay ông lão", "Bạn thấy cánh tay ông lão sáng nổi trên nền áo đỏ sẫm.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn mặt đất và bầu trời, xem đâu sáng hơn nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng làm nổi từng khối cơ trên cơ thể. Bạn thấy ánh sáng giúp gì cho cảm giác về hình khối?", [
   ("Làm cơ thể như tượng thật", "Bạn thấy sáng tối rõ ràng làm cơ thể nổi khối, như có thể đưa tay chạm vào.", None),
   ("Làm cơ thể đẹp hơn", "Bạn thấy ánh sáng tôn vinh vẻ đẹp của cơ thể người, làm làn da ấm và mịn.", None),
   ("Mình không để ý ánh sáng", "Không sao, bạn thử nhìn phần vai và ngực người nằm, nơi sáng tối rõ nhất nhé.", None),
 ], fb="Ánh sáng trên cơ thể là cách họa sĩ biến mặt phẳng thành khối tượng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai bàn tay nằm trên nền trời trống, không có gì khác xung quanh. Bạn thấy lựa chọn ấy có tác dụng gì?", [
   ("Làm hai bàn tay nổi bật hoàn toàn", "Bạn thấy không có gì cạnh tranh, nên mắt người xem chỉ còn nhìn vào hai bàn tay.", None),
   ("Làm khoảng hở rõ ràng hơn", "Bạn thấy trên nền trống, khoảng hở nhỏ giữa hai ngón tay hiện ra rất rõ.", None),
   ("Tạo cảm giác trống vắng", "Bạn cảm thấy khoảng trời trống cũng gợi một sự hư không trước khi điều gì đó bắt đầu.", None),
 ], fb="Khoảng trống quanh một chi tiết cũng quan trọng như chính chi tiết ấy.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn mặt đất dưới người nằm: sườn đồi trơ trụi, chỉ có vài mảng xanh. Mặt đất ấy cho bạn cảm giác gì?", [
   ("Như thế giới còn trống", "Bạn thấy mặt đất như thế giới còn trống, vừa mới bắt đầu, chưa có gì mọc lên.", None),
   ("Cằn cỗi", "Bạn thấy một vùng đất khô cằn, như cũng đang chờ được sống dậy.", None),
   ("Không đáng để ý", "Bạn nhìn mặt đất chỉ là chỗ để người nằm tựa vào, để mắt dành cho các nhân vật.", None),
 ], fb="Phong cảnh trơ trụi có thể là một cách kể rằng mọi thứ mới vừa bắt đầu.", d=q("Q2E.4")),
 "Q2E.4": Q("Bức tranh này nằm trên trần nhà, người xem phải đứng dưới ngước lên. Bạn nghĩ điều đó thay đổi gì trong cách cảm nhận?", [
   ("Cảm thấy mình nhỏ bé", "Bạn cảm thấy mình nhỏ bé khi ngước lên nhìn những hình người khổng lồ phía trên.", None),
   ("Cảm thấy như nhìn lên trời", "Bạn thấy trần nhà trở thành bầu trời, nơi câu chuyện diễn ra trên đầu mình.", None),
   ("Mỏi cổ", "Bạn nói ra một cảm giác rất thật: ngửa cổ nhìn lâu một bức tranh trên trần quả là mỏi.", None),
 ], fb="Vị trí của bức tranh trong không gian là một phần của trải nghiệm xem tranh.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi bức tranh ở đâu", "C2")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bạn đã nhìn hai bàn tay và người nằm. Bàn tay buông lơi nói gì về trạng thái của người ấy?",
   "Nếu người nằm ngồi bật dậy để chạm tay, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Người nằm tĩnh lặng, ông lão thì lao tới. Bạn thấy hai trạng thái ấy bổ sung cho nhau thế nào?",
   "Nếu ông lão cũng nằm yên như người bên trái, bạn nghĩ bức tranh có còn sức sống không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Cánh tay ông lão duỗi thẳng tới tận đầu ngón. Bạn thấy sức mạnh ấy dồn vào khoảng hở thế nào?",
   "Nếu ông lão không vươn tay mà chỉ đứng nhìn, bạn nghĩ câu chuyện có còn là câu chuyện trao sự sống không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Ông lão và những nhân vật nhỏ được gói trong tấm áo đỏ. Bạn thấy họ như một khối hay những cá nhân riêng lẻ?",
   "Nếu ông lão bay một mình, không có tấm áo và những người nhỏ, bạn nghĩ bức tranh sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Hai bàn tay nằm giữa khoảng trời trống. Bạn thấy khoảng trống ấy là trống rỗng hay đầy ý nghĩa?",
   "Nếu giữa hai bàn tay có một đám mây hay một thiên thần, bạn nghĩ sự chú ý của mình sẽ thay đổi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Người nằm trên mặt đất trơ trụi, được ánh sáng chiếu rõ. Bạn thấy ánh sáng và đất trống cùng kể điều gì?",
   "Nếu người nằm ở giữa một khu vườn đầy hoa, bạn nghĩ cảm giác cô đơn có còn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính của khoảnh khắc này là gì?", [
   ("Chờ đợi", "Bạn thấy sự chờ đợi: mọi thứ, từ ánh mắt tới bàn tay, đều hướng về một điều sắp xảy ra.", q("Q3A.2_A")),
   ("Khao khát", "Bạn thấy sự khao khát trong hai bàn tay vươn về nhau, như muốn được chạm.", q("Q3A.2_B")),
   ("Trìu mến", "Bạn thấy sự trìu mến giữa người trao và người nhận, dù họ còn cách nhau một khoảng nhỏ.", q("Q3A.2_C")),
   ("Hùng tráng", "Bạn thấy sự hùng tráng: cơ thể mạnh mẽ và chuyển động lớn làm khoảnh khắc trở nên lớn lao.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy mỗi bên mang một cảm xúc khác nhau, và bức tranh giữ cả hai trong cùng một khung.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những khoảnh khắc cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự chờ đợi hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người nằm", "Bạn thấy sự chờ đợi ở người nằm, người đang đón điều sắp được trao.", None),
   ("Ở khoảng hở", "Bạn thấy chính khoảng hở là nơi sự chờ đợi được vẽ ra thành hình.", None),
   ("Ở người phụ nữ được che chở", "Bạn thấy người phụ nữ được che chở cũng như đang chờ tới lượt mình.", None),
 ], fb="Sự chờ đợi là một cảm xúc khó vẽ, vì nó nằm ở điều chưa xảy ra.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Nhớ lại một lần bạn chờ một điều rất quan trọng, cảm giác lúc ấy giống bức tranh ở điểm nào?", [
   ("Hồi hộp", "Bạn nhớ cảm giác hồi hộp, giống như khoảng hở giữa hai ngón tay chưa chạm.", None),
   ("Bất lực", "Bạn nhớ cảm giác bất lực, như người nằm chỉ có thể chờ mà không làm gì được.", None),
   ("Hy vọng", "Bạn nhớ cảm giác hy vọng, như ánh mắt người nằm hướng về phía ông lão.", None),
 ], fb="Liên hệ bản thân làm một khoảnh khắc thần thoại trở nên gần gũi.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Khao khát thường đến từ cả hai phía hay chỉ một phía, theo bạn?", [
   ("Từ cả hai phía", "Bạn thấy khao khát đến từ cả hai phía: cả hai cánh tay đều vươn ra, dù với sức mạnh khác nhau.", None),
   ("Chủ yếu từ ông lão", "Bạn thấy người chủ động vươn tới rõ ràng là ông lão, cả thân người lao về phía trước.", None),
   ("Chủ yếu từ người nằm", "Bạn thấy ánh mắt người nằm mang nhiều khao khát hơn, dù bàn tay còn buông lơi.", None),
 ], fb="Khao khát được chạm tới là một cảm xúc rất con người trong một câu chuyện thiêng liêng.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự trìu mến hiện ra ở đâu trên tranh, theo bạn?", [
   ("Ở gương mặt ông lão", "Bạn thấy sự trìu mến trên gương mặt chăm chú của ông lão, như người cha nhìn đứa con.", None),
   ("Ở cánh tay ôm người phụ nữ", "Bạn thấy cánh tay trái che chở người phụ nữ cũng là một cử chỉ trìu mến.", None),
   ("Ở ánh mắt người nằm", "Bạn thấy ánh mắt ngước nhìn của người nằm mang một sự tin cậy dịu dàng.", None),
 ], fb="Sự trìu mến làm khoảnh khắc lớn lao trở nên ấm áp.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự hùng tráng đến từ đâu, theo bạn?", [
   ("Từ những cơ thể khỏe mạnh", "Bạn thấy sự hùng tráng từ những thân hình như tượng, làm mọi thứ trông lớn lao.", None),
   ("Từ chuyển động mạnh", "Bạn thấy đà lao tới của ông lão là nguồn hùng tráng của cả bức tranh.", None),
   ("Từ ý nghĩa câu chuyện", "Bạn thấy sự hùng tráng nằm ở ý nghĩa câu chuyện: một khởi đầu lớn của con người.", None),
 ], fb="Sự hùng tráng của Michelangelo đến từ cả hình thể lẫn câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai bên, bạn thấy cảm xúc của mỗi bên là gì?", [
   ("Bên trái chờ đợi, bên phải hành động", "Bạn nhìn ra sự đối lập rõ: bên trái chờ đợi, bên phải hành động, một bên nhận, một bên trao.", None),
   ("Bên trái yếu đuối, bên phải mạnh mẽ", "Bạn thấy hai trạng thái: bên trái yếu đuối như trước khi có sự sống, bên phải mạnh mẽ đầy sinh khí.", None),
   ("Mình chưa so sánh được", "Không sao, bạn thử lấy tay che một bên rồi nhìn bên kia, xem cảm xúc mỗi bên là gì nhé.", None),
 ], fb="So sánh hai bên là cách thấy mỗi bên rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai bàn tay", "Bạn muốn quay lại hai bàn tay, mình cùng nhìn lại chúng thêm lần nữa nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Đứng dưới trần ngước lên", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Khoảnh khắc trước khi chạm", "Mình cùng nghĩ về khoảng hở giữa hai ngón tay nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một câu chuyện. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Khoảnh khắc sự sống bắt đầu", "Bạn thấy bức tranh giữ lại khoảnh khắc ngay trước lúc sự sống bắt đầu.", None),
   ("Mối quan hệ giữa con người và điều lớn lao hơn", "Bạn thấy bức tranh giữ lại mối quan hệ giữa con người và điều lớn lao hơn, qua một khoảng hở nhỏ.", None),
   ("Vẻ đẹp của cơ thể người", "Bạn thấy bức tranh giữ lại vẻ đẹp của cơ thể người, như một bài ca về hình thể.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì hai bàn tay đủ rõ để ai cũng cảm nhận.", None),
   ("Có lẽ khác", "Bạn nghĩ mỗi người sẽ thấy khác, tùy họ mang theo niềm tin nào khi đứng trước bức tranh.", None),
   ("Mỗi người sẽ thấy một kiểu", "Bạn thấy mỗi người sẽ thấy một kiểu, và có lẽ vì vậy hình ảnh này được kể lại theo vô số cách.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Thử tưởng tượng bạn đứng trong nhà nguyện, ngước nhìn bức tranh trên trần cao. Bạn thấy mình ở vị trí nào so với câu chuyện?", [
   ("Ở dưới, như người trần thế", "Bạn thấy mình ở dưới, như người trần thế, còn câu chuyện diễn ra trên trời.", q("Q3B.2_A")),
   ("Như người nằm, đang ngước lên", "Bạn thấy mình như người nằm, cũng đang ngước lên nhìn một điều lớn lao phía trên.", q("Q3B.2_B")),
   ("Một người chứng kiến", "Bạn thấy mình là người chứng kiến, đứng xem một sự kiện lớn diễn ra trên đầu.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này đặt người xem ở dưới thấp."),
 "Q3B.2_A": Q("Đứng dưới nhìn lên, bạn cảm thấy bức tranh gần hay xa mình?", [
   ("Xa, vì ở trên cao", "Bạn thấy bức tranh xa, vì ở trên cao: khoảng cách thật làm câu chuyện như ở một thế giới khác.", None),
   ("Gần, vì nó lớn", "Bạn thấy bức tranh gần, vì những hình người khổng lồ như bao trùm lấy mình.", None),
   ("Vừa gần vừa xa", "Bạn thấy cả hai: gần về kích thước, xa về khoảng cách.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Người nằm ngước lên nhìn ông lão, người xem ngước lên nhìn bức tranh. Bạn thấy sự trùng hợp ấy thế nào?", [
   ("Như mình là người nằm", "Bạn thấy mình như người nằm, và người xem trở thành một phần của câu chuyện.", None),
   ("Có lẽ là cố ý", "Bạn nghĩ có thể người vẽ cố ý để người xem chia sẻ ánh nhìn của nhân vật.", None),
   ("Chỉ là tình cờ", "Bạn thấy đó chỉ là tình cờ, vì tranh nằm trên trần nên ai cũng phải ngước lên.", None),
 ], fb="Khi người xem làm cùng động tác với nhân vật, ranh giới giữa tranh và đời thật mờ đi.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bức tranh là một trong hơn ba trăm nhân vật trên trần. Bạn nghĩ người xem sẽ dừng lại ở cảnh này vì sao?", [
   ("Vì hai bàn tay", "Bạn nghĩ người xem dừng lại vì hai bàn tay, điểm dễ nhận ra nhất giữa cả trần nhà.", None),
   ("Vì bố cục đơn giản", "Bạn nghĩ bố cục thoáng giúp cảnh này nổi bật giữa một trần nhà đông đúc.", None),
   ("Vì câu chuyện quan trọng", "Bạn nghĩ câu chuyện về khởi đầu của con người là cảnh ai cũng muốn tìm.", None),
 ], fb="Một cảnh nổi bật giữa hàng trăm nhân vật phải có lý do riêng.", d=q("Q3B.5"),
    **trig("Người dùng hỏi trần nhà lớn thế nào", "C2")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người nằm có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Mình đang chờ", "Bạn nghe người nằm nói “mình đang chờ”, một câu hợp với bàn tay buông lơi và ánh mắt ngước lên.", None),
   ("Hãy nhìn lên kia", "Bạn nghe người nằm nói “hãy nhìn lên kia”, một lời mời người xem cùng hướng mắt về phía ông lão.", None),
   ("Mình không đoán được", "Một gương mặt như vậy quả thật khó đoán lời, và có lẽ người vẽ để điều ấy cho người xem tự nghĩ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh này được treo ngang tầm mắt trong một phòng tranh nhỏ. Trải nghiệm của bạn sẽ thay đổi thế nào?", [
   ("Dễ nhìn hơn nhưng bớt choáng ngợp", "Bạn thấy ngang tầm mắt thì dễ nhìn chi tiết, nhưng mất cảm giác ngước lên trời.", None),
   ("Gần gũi hơn", "Bạn thấy bức tranh sẽ gần gũi hơn, như hạ xuống ngang hàng với người xem.", None),
   ("Không thay đổi nhiều", "Bạn thấy hai bàn tay vẫn mạnh mẽ ở bất cứ đâu, trên trần hay trên tường.", None),
 ], fb="Tưởng tượng một vị trí khác giúp thấy vị trí hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Khoảng hở nhỏ giữa hai ngón tay giữ bức tranh lại ngay trước khoảnh khắc chạm. Bạn nghĩ khoảng hở ấy nói về điều gì?", [
   ("Về khoảnh khắc trước khi bắt đầu", "Bạn đọc khoảng hở như khoảnh khắc trước khi bắt đầu: mọi thứ đã sẵn sàng, chỉ còn chờ.", q("Q3C.2_A")),
   ("Về khoảng cách không vượt qua được", "Bạn đọc khoảng hở như một khoảng cách không vượt qua được giữa con người và sự hoàn hảo.", q("Q3C.2_B")),
   ("Về sự lựa chọn", "Bạn đọc khoảng hở như một sự lựa chọn: có lẽ người nằm vẫn phải tự vươn thêm một chút.", q("Q3C.2_C")),
 ], fb="Một khoảng hở nhỏ có thể chứa cả một câu hỏi lớn."),
 "Q3C.2_A": Q("Nghĩ về khoảnh khắc ngay trước khi một điều quan trọng với bạn bắt đầu, cảm giác ấy có giống khoảng hở trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra cảm giác nín thở ấy trong chính mình, như hai ngón tay chưa chạm.", None),
   ("Có, nhưng ồn ào hơn", "Bạn thấy ngoài đời khoảnh khắc ấy thường ồn ào hơn, không yên tĩnh như trong tranh.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu khoảng hở là điều không thể vượt qua, bạn thấy bức tranh buồn hay đầy hy vọng?", [
   ("Buồn", "Bạn thấy nỗi buồn của một khoảng cách vĩnh viễn, gần đến thế mà không chạm được.", None),
   ("Đầy hy vọng", "Bạn thấy hy vọng: dù không chạm, hai bàn tay vẫn luôn hướng về nhau.", None),
   ("Cả hai", "Bạn thấy cả hai, và có lẽ sức mạnh của bức tranh nằm ở chính sự lưng chừng ấy.", None),
 ], fb="Một hình ảnh có thể chứa cả nỗi buồn lẫn hy vọng.", d=q("Q3C.3"),
    **trig("Người dùng hỏi ý nghĩa khoảng hở", "C4")),
 "Q3C.2_C": Q("Nếu người nằm phải tự vươn thêm, bạn nghĩ bức tranh đang nói gì về con người?", [
   ("Con người cần chủ động", "Bạn thấy con người cần chủ động: món quà được trao, nhưng cũng phải vươn tay ra đón.", None),
   ("Con người còn do dự", "Bạn thấy con người còn do dự, như bàn tay buông lơi chưa quyết định vươn tới.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử nhìn lại cổ tay rủ xuống của người nằm nhé.", None),
 ], fb="Đọc khoảng hở như một lựa chọn mở ra một cách hiểu rất riêng.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về khoảng hở nhỏ nhất và ý nghĩa lớn nhất của bức tranh. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Bạn thấy bức tranh sâu sắc hơn khi một chi tiết nhỏ giờ đã mang cả một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Bạn thấy bức tranh gần gũi hơn, khi khoảnh khắc thần thoại cũng là khoảnh khắc của mình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai bàn tay", "Bạn muốn quay lại hai bàn tay, mình cùng nhìn lại khoảng hở ấy nhé.", b("BRANCH_2A")),
 ], fb="Nhìn kỹ một chi tiết nhỏ thường làm cả bức tranh trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh kể chuyện gì?", "", q("Q3D.2_A"), {"context": ["C1", "C5"]}),
   ("Trần nhà Sistine lớn thế nào?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Vì sao hai ngón tay không chạm?", "", q("Q3D.2_C"), {"context": ["C4", "C10"]}),
   ("Các nhân vật nhỏ là ai?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Tấm áo choàng có hình gì?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Michelangelo lấy cảm hứng từ đâu?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Vì sao bức tranh quen thuộc như vậy?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết người nằm đã có hình hài nhưng chưa có sự sống, bạn nhìn lại bàn tay buông lơi có thấy khác không?", [
   ("Có, giờ mình hiểu vì sao nó yếu", "Bạn giờ đã hiểu vì sao bàn tay ấy yếu: đó là bàn tay của một người chưa có sinh khí.", S4),
   ("Mình muốn nhìn lại người nằm", "Bạn muốn nhìn lại người nằm, mình cùng quay lại người đàn ông bên trái nhé.", b("BRANCH_2B")),
   ("Cảm nhận vẫn như trước", "Bạn thấy những gì mình thấy bằng mắt đã đủ để cảm nhận khoảnh khắc ấy.", S4),
 ], fb="Biết câu chuyện giúp đọc tranh, nhưng cái nhìn của bạn vẫn là điểm khởi đầu."),
 "Q3D.2_B": Q("Một nhà điêu khắc vẽ cả một trần nhà khổng lồ trong bốn năm. Điều đó khiến bạn nghĩ gì?", [
   ("Thật phi thường", "Bạn thấy một công trình như vậy đòi hỏi sức lực và ý chí phi thường, ngày này qua ngày khác trên giàn giáo.", S4),
   ("Hiểu vì sao cơ thể như tượng", "Bạn giờ hiểu vì sao cơ thể như tượng: con mắt của nhà điêu khắc hiện rõ trong từng hình người.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết hoàn cảnh ra đời giúp mình trân trọng bức tranh hơn."),
 "Q3D.2_C": Q("Khoảng hở có thể là sự hoàn hảo không với tới, cũng có thể chỉ là khoảnh khắc trước khi chạm. Bạn nghiêng về cách hiểu nào?", [
   ("Không với tới", "Bạn nghiêng về cách đọc “không với tới”, một cách nhìn sâu sắc về giới hạn của con người.", S4),
   ("Trước khi chạm", "Bạn nghiêng về cách đọc “trước khi chạm”, một cách nhìn đầy hy vọng về khoảnh khắc khởi đầu.", S4),
   ("Mình muốn nhìn lại hai bàn tay", "Mình cùng quay lại hai bàn tay nhé.", b("BRANCH_2A")),
 ], fb="Hai cách hiểu cùng tồn tại cho thấy bức tranh được vẽ để người xem suy ngẫm."),
 "Q3D.2_D": Q("Người phụ nữ có thể là Eva, là Đức Mẹ, hay một thiên thần. Bạn có muốn tự nhìn lại cô ấy không?", [
   ("Có", "Mình cùng quay lại tấm áo choàng và các nhân vật nhỏ nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tự tìm lại một chi tiết sau khi đọc giúp mình nhớ lâu hơn."),
 "Q3D.2_E": Q("Bộ não hay tử cung, cả hai giả thuyết đều do người làm y học đưa ra. Bạn thấy những cách đọc này thế nào?", [
   ("Thú vị và có lý", "Bạn thấy những giả thuyết ấy thú vị, vì người vẽ quả thật rất am hiểu cơ thể người.", None),
   ("Hơi gượng ép", "Bạn thận trọng, vì mắt người rất giỏi tìm hình quen thuộc ở những nơi không định có.", None),
   ("Mình thích tự cảm nhận hơn", "Bạn thích tự cảm nhận hơn: giả thuyết là một chuyện, điều mình thấy là chuyện khác.", None),
 ], fb="Giả thuyết hay đến đâu cũng cần được giữ ở vị trí của một giả thuyết.", d=S4),
 "Q3D.2_F": Q("Dáng Adam có thể bắt nguồn từ một viên đá chạm khắc nhỏ. Bạn thấy một tác phẩm lớn học từ một vật nhỏ là chuyện thế nào?", [
   ("Rất thú vị", "Bạn thấy thú vị khi cảm hứng có thể đến từ những nơi không ngờ nhất, như một vật nhỏ trong tay.", S4),
   ("Bình thường", "Bạn thấy điều đó bình thường: người vẽ nào cũng học từ những gì mình thấy quanh mình.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Mọi tác phẩm lớn đều đứng trên vai những gì đã có trước nó."),
 "Q3D.2_G": Q("Hai bàn tay đã được nhại lại trong vô số quảng cáo, áp phích. Bạn thấy điều đó làm bức tranh mạnh hơn hay mòn đi?", [
   ("Mạnh hơn", "Bạn thấy hình ảnh được lặp lại nhiều đã thành của chung, và vì thế mạnh hơn.", None),
   ("Mòn đi", "Bạn thấy hình ảnh có thể mòn đi, vì thấy quá nhiều khiến ta không còn thật sự nhìn.", None),
   ("Tùy cách mình nhìn", "Bạn thấy tùy cách nhìn, và nhìn chậm như hôm nay có thể làm hình ảnh quen thuộc mới lại.", None),
 ], fb="Nhìn lại một hình ảnh quen thuộc là cách làm nó sống lại với mình.", d=S4),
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
   ("Qua mắt người nằm", "Bạn nhìn từ người nằm: cả một thế giới đông đúc đang lao về phía mình.", None),
   ("Qua mắt ông lão", "Bạn nhìn từ ông lão: người nằm là điều quý giá mình sắp trao sự sống.", None),
   ("Qua mắt người phụ nữ", "Bạn nhìn từ người phụ nữ: người nằm là người mình sắp gặp.", None),
   ("Qua mắt một nhân vật nhỏ", "Bạn nhìn từ một nhân vật nhỏ: mình đang chứng kiến khởi đầu của mọi thứ.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc của mình, một nguồn hiểu tranh rất thật.", None),
   ("Câu chuyện mình đã biết từ trước", "Bạn dựa vào câu chuyện đã biết từ trước; nó giúp đọc tranh, nhưng cũng có thể che bớt điều mắt thấy.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, câu chuyện đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã nhìn thật chậm hai bàn tay, và khoảng hở nhỏ giữa hai đầu ngón tay.",
  "Bạn đã để ý người nằm với bàn tay buông lơi, một chỗ nhiều người lướt qua.",
  "Ông lão lao tới là nguồn năng lượng của cả bức tranh, và bạn đã cảm nhận được.",
  "Bạn đã tìm vào tấm áo choàng đỏ, nơi giấu những gương mặt nhỏ và người phụ nữ dưới cánh tay.",
  "Bạn nhớ cách bức tranh được chia hai bên và chiếu sáng, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
