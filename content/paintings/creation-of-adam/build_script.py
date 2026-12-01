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
   ("Hồi hộp, như sắp có điều gì", "Cảm giác ấy có cơ sở: hai ngón tay gần chạm mà chưa chạm, như một hơi thở bị nín lại.", q("Q1.1_A")),
   ("Mạnh mẽ, đầy năng lượng", "Bên phải là cả một khối người lao tới, áo choàng cuộn, râu tóc bay ngược.", q("Q1.1_B")),
   ("Thiêng liêng", "Nhiều người cũng thấy vậy: đây là khoảnh khắc sự sống bắt đầu theo câu chuyện Sáng Thế.", q("Q1.1_C")),
   ("Đẹp về cơ thể", "Michelangelo là nhà điêu khắc, và cơ thể trong tranh như được tạc từ đá.", q("Q1.1_D")),
   ("Quen thuộc, mình từng thấy", "Bức tranh này được bắt chước nhiều tới mức ai cũng từng thấy ít nhất hai bàn tay ấy.", q("Q1.1_E")),
   ("Trống trải, cô đơn", "Bạn để ý đúng: giữa hai nhóm là một khoảng trời trống, và người bên trái nằm một mình.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự hồi hộp thường dồn vào một điểm rất nhỏ. Với bạn, điểm ấy nằm ở đâu?", [
   ("Khoảng hở giữa hai ngón tay", "Một khoảng hở nhỏ xíu mà giữ cả bức tranh căng như dây đàn.", b("BRANCH_2A")),
   ("Ánh mắt của người nằm", "Người nằm ngẩng đầu nhìn sang, như đang chờ đợi.", b("BRANCH_2B")),
   ("Đà lao tới của nhóm bên phải", "Cả nhóm như vẫn đang chuyển động, chưa dừng hẳn.", b("BRANCH_2C")),
   ("Khoảng trời trống ở giữa", "Khoảng trống giữa hai nhóm là nơi sự chờ đợi được treo lên.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự hồi hộp ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Năng lượng trong tranh thường đến từ chuyển động. Bạn thấy chuyển động mạnh nhất ở chỗ nào?", [
   ("Ông lão đang lao tới", "Cánh tay vươn dài, thân người chồm tới: ông lão như vừa bay đến.", b("BRANCH_2C")),
   ("Khối đỏ căng như cánh buồm", "Tấm áo đỏ cuộn lại như một cánh buồm căng gió.", b("BRANCH_2D")),
   ("Những nhân vật nhỏ bám theo", "Một nhóm người nhỏ quấn quýt quanh ông lão, như bị cuốn theo.", b("BRANCH_2D")),
   ("Sự đối lập hai bên", "Một bên nằm yên, một bên lao tới: sự đối lập làm năng lượng càng rõ.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo dòng năng lượng chạy từ phải sang trái nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác thiêng liêng có thể đến từ nhiều thứ. Với bạn, điều gì làm bức tranh thiêng liêng nhất?", [
   ("Khoảnh khắc trao sự sống", "Hai bàn tay ở giữa là nơi câu chuyện thiêng liêng diễn ra.", b("BRANCH_2A")),
   ("Hình ảnh ông lão", "Ông lão râu trắng là hình ảnh Thiên Chúa quen thuộc nhất trong nghệ thuật phương Tây.", b("BRANCH_2C")),
   ("Người đàn ông vừa được tạo ra", "Người đàn ông đầu tiên, nằm trên mặt đất, chờ được sống.", b("BRANCH_2B")),
   ("Bức tranh ở trên cao", "Đây là một phần trần nhà nguyện, người xem phải ngước nhìn lên.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự thiêng liêng ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cơ thể trong tranh được vẽ như tượng điêu khắc. Bạn thấy điều đó rõ nhất ở đâu?", [
   ("Cơ thể người nằm", "Từng khối cơ trên ngực, bụng, đùi đều được vẽ rõ như đá cẩm thạch.", b("BRANCH_2B")),
   ("Cánh tay ông lão", "Cánh tay vươn ra căng tràn sức mạnh dù đó là một ông lão.", b("BRANCH_2C")),
   ("Những nhân vật nhỏ", "Ngay cả những nhân vật nhỏ cũng có thân hình khỏe khoắn.", b("BRANCH_2D")),
   ("Hai bàn tay", "Hai bàn tay được vẽ chính xác tới từng đốt ngón.", b("BRANCH_2A")),
 ], fb="Con mắt của nhà điêu khắc hiện diện trong từng đường nét của bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Bức tranh quen thuộc tới mức ta có thể lướt qua mà không thật sự nhìn. Bạn muốn thử nhìn lại phần nào như lần đầu?", [
   ("Hai bàn tay quen thuộc", "Mình cùng nhìn thật chậm hai bàn tay, như chưa từng thấy.", b("BRANCH_2A")),
   ("Phần ít được nhắc tới", "Nhóm nhân vật nhỏ quanh ông lão hiếm khi được để ý.", b("BRANCH_2D")),
   ("Gương mặt người nằm", "Ánh mắt người nằm thường bị lu mờ vì hai bàn tay.", b("BRANCH_2B")),
   ("Toàn bộ bố cục", "Mình cùng lùi lại nhìn cả khung tranh nhé.", b("BRANCH_2E")),
 ], fb="Nhìn lại một hình ảnh quen thuộc là cách khám phá điều mình tưởng đã biết.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác trống trải và cô đơn có nguồn gốc rõ trên tranh. Bạn thấy nó ở đâu?", [
   ("Người nằm một mình", "Người bên trái nằm một mình trên sườn đồi trống.", b("BRANCH_2B")),
   ("Mặt đất trơ trụi", "Phía dưới người nằm là đất trống, gần như không có cây cỏ.", b("BRANCH_2E"), CL),
   ("Khoảng cách giữa hai bàn tay", "Khoảng cách ấy là nơi cảm giác cô đơn đậm nhất.", b("BRANCH_2A")),
   ("Sự đông đúc bên phải", "Bên phải đông đúc, bên trái lẻ loi: sự đối lập làm nỗi cô đơn rõ hơn.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đôi bàn tay ở giữa", "Mình cùng nhìn gần hai bàn tay nhé.", b("BRANCH_2A")),
   ("Người bên trái", "Mình cùng nhìn người đàn ông đang nằm nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Mình cùng nhìn ông lão đang bay tới nhé.", b("BRANCH_2C")),
   ("Khối màu đỏ", "Mình cùng nhìn tấm áo choàng và những nhân vật nhỏ nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn thật gần hai bàn tay ở giữa nhé. Điều gì ở chúng giữ mắt bạn lại đầu tiên?", [
   ("Khoảng hở nhỏ xíu", "Hai đầu ngón tay gần như chạm mà không chạm: một khoảng hở rất nhỏ.", q("Q2A.2_A")),
   ("Hai bàn tay khác nhau", "Một bàn tay duỗi thẳng mạnh mẽ, một bàn tay buông lơi.", q("Q2A.2_B")),
   ("Hai cánh tay như soi gương", "Hai cánh tay vươn về nhau như hình phản chiếu.", q("Q2A.2_C")),
   ("Chúng nằm giữa khoảng trời trống", "Hai bàn tay hiện lên trên nền trời nhạt, không có gì che khuất.", q("Q2A.2_A")),
 ], fb="Hai bàn tay là trung tâm nổi tiếng nhất của bức tranh."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào khoảng hở giữa hai ngón trỏ. Khoảng hở ấy cho bạn cảm giác gì?", [
   ("Như sắp chạm tới", "Như một khoảnh khắc chỉ còn tích tắc nữa thôi là xảy ra.", None),
   ("Như vừa mới rời ra", "Cũng có thể sự sống vừa được trao và hai bàn tay đang rời nhau.", None),
   ("Như không bao giờ chạm được", "Một khoảng cách nhỏ mà có thể mãi mãi không vượt qua.", None),
   ("Căng thẳng", "Khoảng hở nhỏ tạo một sức căng như tia điện sắp phóng qua.", None),
 ], fb="Khoảng hở ấy được đọc theo nhiều cách, và chính nó làm bức tranh sống mãi.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao hai ngón tay không chạm", "C4")),
 "Q2A.3_A": Q("Mình thử một thí nghiệm: hình dung hai ngón tay chạm hẳn vào nhau. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự hồi hộp", "Khi đã chạm, câu chuyện đã xong, không còn gì để chờ đợi.", None),
   ("Rõ ràng hơn", "Một cái chạm rõ ràng cho thấy ngay sự sống đã được trao.", None),
   ("Kém thiêng liêng hơn", "Một cái chạm bình thường có thể làm khoảnh khắc trở nên quá đời thường.", None),
 ], fb="Thử thay đổi một chi tiết là cách thấy chi tiết ấy quan trọng thế nào.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho khoảng hở ấy một cái tên, bạn chọn tên gì?", [
   ("Khoảnh khắc", "Một khoảnh khắc treo lơ lửng giữa trước và sau.", None),
   ("Khoảng cách", "Khoảng cách giữa con người và điều lớn lao hơn mình.", None),
   ("Tia lửa", "Nơi tia lửa sự sống sắp phóng qua.", None),
   ("Lời hứa", "Một lời hứa sắp được thực hiện.", None),
 ], fb="Đặt tên cho một chi tiết là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Bạn thử so hai bàn tay: bàn tay bên phải duỗi thẳng, ngón trỏ chỉ tới; bàn tay bên trái buông lơi, ngón tay hơi cong. Hai bàn tay nói gì về hai người?", [
   ("Một người trao, một người nhận", "Bàn tay chủ động và bàn tay chờ đợi: hai vai trò rất rõ.", None),
   ("Một người mạnh, một người yếu", "Bàn tay căng sức sống và bàn tay chưa có sức lực.", None),
   ("Một người muốn, một người do dự", "Bàn tay bên trái như chưa quyết định vươn tới hay không.", None),
 ], fb="Hai bàn tay kể câu chuyện của cả hai nhân vật mà không cần gương mặt.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi vì sao bàn tay Adam buông lơi", "C5")),
 "Q2A.3_B": Q("Bàn tay bên trái hơi rủ xuống ở cổ tay, như chưa đủ sức giơ lên. Nếu bàn tay ấy cũng duỗi thẳng mạnh mẽ, bạn nghĩ câu chuyện sẽ khác đi thế nào?", [
   ("Hai người ngang hàng nhau", "Hai bàn tay cùng mạnh sẽ biến cảnh trao tặng thành một cái bắt tay.", None),
   ("Người nằm không cần được trao gì", "Nếu đã đủ sức, có lẽ người ấy không còn chờ sự sống nữa.", None),
   ("Không khác mấy", "Với bạn, khoảng hở vẫn là điều quan trọng nhất.", None),
 ], fb="Sức nặng của một cổ tay có thể thay đổi cả ý nghĩa của câu chuyện.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử nhìn hai cánh tay: chúng vươn về nhau gần như song song, như hình trong gương. Sự giống nhau ấy khiến bạn nghĩ gì?", [
   ("Hai người giống nhau", "Cánh tay như phản chiếu nhau gợi rằng người này được tạo theo hình ảnh người kia.", None),
   ("Hai người đang tìm về nhau", "Hai cánh tay hướng về nhau như hai nửa của một vòng tròn.", None),
   ("Chỉ là để cân đối", "Với bạn, đó là lựa chọn bố cục để bức tranh cân bằng.", None),
 ], fb="Sự lặp lại hình dáng giữa hai nhân vật là một cách nói về mối quan hệ của họ.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi về hai cánh tay giống nhau", "C4")),
 "Q2A.3_C": Q("Sự sống được trao qua một ngón tay, không phải qua hơi thở hay cái ôm. Bạn thấy lựa chọn ấy thế nào?", [
   ("Tinh tế, chỉ cần một chút", "Chỉ một điểm chạm nhỏ là đủ để trao điều lớn lao nhất.", b("BRANCH_3C")),
   ("Lạ, mình không quen hình dung như vậy", "Một hình ảnh mới mẻ khiến người xem nhớ mãi.", b("BRANCH_3C")),
   ("Mình muốn biết ý tưởng ấy từ đâu", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Cách trao sự sống qua ngón tay đã trở thành một hình ảnh của cả nhân loại."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người đàn ông đang nằm bên trái nhé. Điều gì ở người ấy thu hút bạn đầu tiên?", [
   ("Dáng nằm thả lỏng", "Người ấy dựa nghiêng trên sườn đồi, một chân co, một tay chống: rất thư thái.", q("Q2B.2_A")),
   ("Ánh mắt nhìn sang", "Đầu ngẩng lên, mắt hướng về phía ông lão.", q("Q2B.2_B")),
   ("Cơ thể khỏe mạnh", "Từng khối cơ được vẽ rõ, như một bức tượng nằm.", q("Q2B.2_C")),
   ("Nằm một mình trên đất trống", "Xung quanh chỉ có sườn đồi trơ trụi.", q("Q2B.2_A")),
 ], fb="Người nằm bên trái là người sắp nhận được món quà lớn nhất."),
 "Q2B.2_A": Q("Bạn thử nhìn dáng nằm: thân người ngả ra sau, một tay chống xuống đất, một chân co lên. Dáng nằm ấy gợi cho bạn cảm giác gì?", [
   ("Uể oải, chưa tỉnh hẳn", "Như người vừa ngủ dậy, cơ thể còn nặng nề, chưa có sức sống.", None),
   ("Thư thái, nghỉ ngơi", "Một dáng nằm thoải mái như đang nghỉ trên cỏ.", None),
   ("Mệt mỏi", "Như người kiệt sức, không đủ lực ngồi dậy.", None),
   ("Kiêu hãnh", "Một dáng nằm phô bày cơ thể như tượng thần cổ đại.", None),
 ], fb="Dáng nằm là cách họa sĩ cho ta biết người ấy đang ở trạng thái nào.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi Adam đã sống chưa", "C5")),
 "Q2B.3_A": Q("Một cơ thể khỏe mạnh nhưng lại uể oải như chưa có sức. Theo bạn, người ấy đang thiếu điều gì?", [
   ("Sự sống", "Có hình hài rồi, nhưng chưa có sinh khí: đúng điều sắp được trao.", None),
   ("Ý chí", "Có sức mạnh nhưng chưa có ý muốn làm gì.", None),
   ("Một người bên cạnh", "Người ấy nằm một mình, có lẽ đang thiếu một người đồng hành.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Điều nhân vật thiếu thường là điều câu chuyện sẽ mang đến.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho người nằm một từ, bạn chọn từ nào?", [
   ("Chờ đợi", "Mọi thứ ở người ấy như đang chờ một điều sắp tới.", None),
   ("Ngây thơ", "Như một người mới bước vào thế giới, chưa biết gì.", None),
   ("Mạnh mẽ", "Cơ thể ấy hứa hẹn một sức mạnh lớn khi được đánh thức.", None),
   ("Cô đơn", "Nằm một mình trên đất trống, người ấy rất lẻ loi.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn gương mặt người nằm: đầu nghiêng, mắt nhìn về phía ông lão. Ánh mắt ấy gợi cho bạn điều gì?", [
   ("Ngưỡng mộ", "Ánh mắt như ngước nhìn một điều lớn lao.", None),
   ("Mong chờ", "Như đang chờ đợi điều sắp xảy ra.", None),
   ("Ngơ ngác", "Như người chưa hiểu chuyện gì đang diễn ra.", None),
   ("Buồn", "Có người thấy trong ánh mắt ấy một nỗi buồn nhẹ.", None),
 ], fb="Ánh mắt nối hai nhân vật cũng mạnh như hai bàn tay.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người nằm nhìn ông lão, nhưng bạn thử xem: ông lão có nhìn lại người nằm không?", [
   ("Có, hai người nhìn nhau", "Ánh mắt của ông lão hướng về phía bàn tay và người nằm.", None),
   ("Ông lão nhìn vào bàn tay", "Ông lão như tập trung vào điểm trao sự sống.", None),
   ("Mình không chắc", "Gương mặt ông lão khá nhỏ trong tranh, thử phóng to nhé.", None),
 ], fb="Ai nhìn ai trong tranh là cách đọc mối quan hệ giữa các nhân vật.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Bạn thử nhìn kỹ thân hình người nằm: ngực, bụng, đùi. Bạn thấy họa sĩ vẽ cơ thể như thế nào?", [
   ("Như tượng đá", "Các khối cơ tròn đầy và rõ nét như được tạc từ cẩm thạch.", None),
   ("Như người thật", "Rất chi tiết, như thể họa sĩ đã nghiên cứu cơ thể người rất kỹ.", None),
   ("Lý tưởng, hoàn hảo", "Một cơ thể đẹp hơn người thường, như một hình mẫu.", None),
 ], fb="Michelangelo là nhà điêu khắc, và con mắt của ông hiện rõ trong từng khối cơ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Bạn thử tìm trên bụng người nằm: có một chiếc rốn. Theo câu chuyện, người ấy được tạo ra chứ không được sinh ra. Bạn thấy chi tiết ấy thế nào?", [
   ("Rất lạ, đáng để ý", "Một chi tiết nhỏ mà đặt ra cả một câu hỏi lớn.", None),
   ("Họa sĩ vẽ theo người thật", "Có lẽ đơn giản là vì người mẫu nào cũng có rốn.", None),
   ("Mình chưa từng để ý", "Rất ít người để ý chi tiết này khi nhìn lần đầu.", None),
 ], fb="Một chi tiết không khớp với câu chuyện có thể là lỗi, cũng có thể là một manh mối.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết vì sao Adam có rốn", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang bên phải, nơi ông lão râu trắng cùng một nhóm người đang bay tới nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cánh tay vươn dài", "Cánh tay phải vươn hết cỡ về phía trước, như đang cố với tới.", q("Q2C.2_A")),
   ("Râu tóc bay ngược", "Râu tóc bạc bị gió thổi ngược ra sau, như đang lao rất nhanh.", q("Q2C.2_B")),
   ("Gương mặt tập trung", "Gương mặt ông lão nghiêm và chăm chú.", q("Q2C.2_C")),
   ("Ông lão không có cánh mà vẫn bay", "Không có đôi cánh nào, vậy mà cả nhóm vẫn lơ lửng trên không.", q("Q2C.2_B")),
 ], fb="Ông lão bên phải là nguồn năng lượng của cả bức tranh."),
 "Q2C.2_A": Q("Bạn thử so cánh tay vươn ra của ông lão với cánh tay của người nằm. Cánh tay nào trông mạnh mẽ hơn?", [
   ("Cánh tay ông lão", "Cánh tay duỗi thẳng, căng cơ: một sức mạnh đang dồn ra đầu ngón tay.", None),
   ("Cánh tay người nằm", "Cánh tay người nằm to khỏe hơn, nhưng lại buông lơi.", None),
   ("Mạnh theo hai kiểu khác nhau", "Một bên mạnh vì hành động, một bên mạnh vì hình thể.", None),
 ], fb="Sức mạnh trong tranh không chỉ ở cơ bắp mà ở ý muốn hành động.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Một ông lão râu tóc bạc mà lại đầy sức lực như vậy. Bạn thấy hình ảnh ấy gợi điều gì?", [
   ("Trí tuệ và sức mạnh cùng lúc", "Râu bạc của tuổi tác và cơ bắp của sức mạnh trong một con người.", None),
   ("Một điều vượt thời gian", "Già mà không yếu, như không bị thời gian chạm tới.", None),
   ("Hình ảnh người cha", "Một người cha mạnh mẽ đang trao điều quý nhất cho con.", None),
 ], fb="Hình ảnh ông lão này đã ảnh hưởng tới cách người phương Tây hình dung Thiên Chúa suốt nhiều thế kỷ.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi ông lão là ai", "C1")),
 "Q2C.2_B": Q("Râu tóc bay ngược, áo choàng căng phồng, cả nhóm như đang lao tới. Bạn nghĩ họ vừa từ đâu đến?", [
   ("Từ một nơi rất xa", "Đà lao mạnh như vậy gợi một chặng đường dài vừa đi qua.", None),
   ("Từ bầu trời", "Họ lơ lửng trên không, như vừa từ trời cao xuống.", None),
   ("Không từ đâu cả, họ luôn ở đó", "Có thể họ không đi đâu, chỉ chuyển động mãi như vậy.", None),
 ], fb="Chuyển động trong tranh gợi một câu chuyện trước và sau khoảnh khắc được vẽ.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bên trái tĩnh lặng, bên phải chuyển động. Nếu đổi ngược lại, người nằm lao tới còn ông lão nằm yên, bạn nghĩ câu chuyện sẽ ra sao?", [
   ("Ý nghĩa đảo ngược hoàn toàn", "Người nhận trở thành người chủ động tìm đến, một câu chuyện rất khác.", None),
   ("Không hợp lý", "Người chưa có sự sống thì khó mà lao tới được.", None),
   ("Thú vị để nghĩ", "Một cách đọc ngược giúp thấy rõ lựa chọn của họa sĩ.", None),
 ], fb="Đảo vai trò của nhân vật là cách thấy rõ ai đang làm gì trong câu chuyện.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Bạn thử phóng to gương mặt ông lão: lông mày nhíu, mắt chăm chú. Bạn đọc thấy gì trên gương mặt ấy?", [
   ("Sự tập trung", "Như đang dồn hết tâm sức vào điều sắp làm.", None),
   ("Sự nghiêm trang", "Đây là một khoảnh khắc trọng đại, không phải trò đùa.", None),
   ("Sự âu lo", "Có người thấy một chút lo lắng, như sợ không thành.", None),
   ("Sự trìu mến", "Có người lại thấy sự trìu mến của người cha nhìn đứa con.", None),
 ], fb="Gương mặt của người trao cũng nói nhiều như bàn tay của họ.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn tấm áo choàng đỏ bao quanh ông lão và những nhân vật nhỏ bên trong nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Hình dạng của tấm áo", "Tấm áo cuộn lại thành một hình khối tròn lạ mắt.", q("Q2D.2_A")),
   ("Những gương mặt nhỏ", "Bên trong có nhiều gương mặt nhỏ, như những đứa trẻ hay thiên thần.", q("Q2D.2_B")),
   ("Người phụ nữ dưới cánh tay", "Dưới cánh tay trái ông lão có một người phụ nữ đang nhìn ra.", q("Q2D.2_C")),
   ("Dải lụa xanh rủ xuống", "Một dải lụa xanh lục thòng xuống từ mép áo choàng.", q("Q2D.2_A")),
 ], fb="Tấm áo choàng và những nhân vật nhỏ là phần bí ẩn nhất của bức tranh."),
 "Q2D.2_A": Q("Bạn thử nheo mắt nhìn đường viền của tấm áo choàng đỏ cùng các nhân vật bên trong. Hình dạng ấy gợi cho bạn liên tưởng gì?", [
   ("Một bộ não", "Nhiều người, cả các bác sĩ, cũng thấy một bộ não người ở đó.", None),
   ("Một vỏ sò hay hạt đậu", "Một hình bầu dục khép kín ôm lấy những người bên trong.", None),
   ("Một đám mây", "Như một đám mây đỏ chở các nhân vật bay đi.", None),
   ("Không gợi gì đặc biệt", "Với bạn, đó chỉ là tấm áo cuộn theo gió.", None),
 ], fb="Hình dạng tấm áo đã gợi ra nhiều giả thuyết thú vị qua các thời kỳ.", d=q("Q2D.3_A"),
    **trig("Người dùng nhắc tới hình bộ não", "C7")),
 "Q2D.3_A": Q("Nếu tấm áo thật sự có hình bộ não, bạn nghĩ điều ấy có thể muốn nói gì?", [
   ("Thứ được trao là trí tuệ", "Có lẽ món quà không chỉ là sự sống mà là khả năng suy nghĩ.", None),
   ("Họa sĩ khoe hiểu biết giải phẫu", "Michelangelo rất am hiểu cơ thể người, có thể ông đã gửi gắm điều đó.", None),
   ("Chỉ là sự trùng hợp", "Mắt người rất giỏi tìm ra hình quen thuộc ở mọi nơi.", None),
 ], fb="Giả thuyết hay đến đâu cũng cần được giữ ở vị trí của một giả thuyết.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết thêm các giả thuyết", b("BRANCH_3D"))),
 "Q2D.2_B": Q("Bạn thử đếm những gương mặt nhỏ quanh ông lão. Họ đang làm gì?", [
   ("Nâng đỡ ông lão", "Một số như đang đỡ ông lão bay, như một chiếc xe sống.", None),
   ("Tò mò nhìn ra", "Một số ngó ra như muốn xem chuyện gì sắp xảy ra.", None),
   ("Bám theo", "Họ quấn quýt quanh ông lão như những đứa trẻ bám người lớn.", None),
   ("Mình không đếm được", "Có khoảng mười hai nhân vật, một số khá khuất.", None),
 ], fb="Những nhân vật nhỏ làm bức tranh đông đúc và sống động ở phía bên phải.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Bên trái chỉ có một người, bên phải có cả một nhóm. Bạn nghĩ sự chênh lệch ấy nói gì?", [
   ("Người nằm rất cô đơn", "Một mình đối diện cả một thế giới đông đúc.", None),
   ("Thế giới bên phải đầy sự sống", "Phía bên phải là nơi sự sống tràn đầy, sắp được trao sang.", None),
   ("Để cân bằng sức nặng", "Một khối người lớn cân với một cơ thể to khỏe nằm dài.", None),
 ], fb="Sự chênh lệch số người hai bên là một lựa chọn có ý nghĩa của bố cục.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Bạn thử tìm người phụ nữ được cánh tay trái ông lão ôm lấy. Cô ấy đang nhìn đi đâu?", [
   ("Nhìn về phía người nằm", "Ánh mắt cô hướng về phía người đàn ông bên trái.", None),
   ("Nhìn ra ngoài tranh", "Có người thấy cô nhìn ra phía người xem.", None),
   ("Mình không tìm thấy cô ấy", "Cô ở ngay dưới cánh tay trái ông lão, hơi khuất sau vai.", None),
 ], fb="Người phụ nữ ấy là một trong những bí ẩn được bàn luận nhiều nhất của bức tranh.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C6")),
 "Q2D.3_C": Q("Một người phụ nữ được che chở, nhìn sang người đàn ông còn đang chờ sự sống. Bạn nghĩ cô ấy có thể là ai?", [
   ("Một người sắp được tạo ra tiếp", "Cô như đang chờ tới lượt mình bước vào câu chuyện.", None),
   ("Một thiên thần", "Cô có thể là một trong những thiên thần đi cùng ông lão.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, chính các học giả cũng chưa thống nhất.", None),
 ], fb="Danh tính người phụ nữ vẫn là một câu hỏi mở, và mỗi câu trả lời kể một câu chuyện khác.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và nhìn cách bức tranh được chia nhé. Bạn thấy bố cục thế nào?", [
   ("Hai khối hai bên, giữa trống", "Hai nhóm ở hai đầu, một khoảng trống ở giữa: bố cục rất đơn giản.", None),
   ("Một đường chéo", "Từ người nằm dưới thấp bên trái lên ông lão cao hơn bên phải.", None),
   ("Lệch về bên phải", "Khối đỏ bên phải nặng hơn, kéo mắt sang đó.", None),
   ("Như một cây cầu", "Hai cánh tay bắc qua khoảng trống như một cây cầu.", None),
 ], fb="Một bố cục đơn giản đến bất ngờ cho một khoảnh khắc lớn lao.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Màu da của các cơ thể", "Màu da ấm áp chiếm nhiều nhất, trên cả hai bên.", None),
   ("Đỏ của tấm áo choàng", "Mảng đỏ là màu mạnh nhất, kéo mắt về bên phải.", None),
   ("Xanh lục của sườn đồi và dải lụa", "Xanh lục xuất hiện ở cả hai bên, nối chúng với nhau.", None),
   ("Trời nhạt ở giữa", "Khoảng trời nhạt ở giữa là nền cho hai bàn tay.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Cơ thể người nằm", "Cơ thể người nằm được chiếu sáng như đang phơi dưới nắng.", q("Q2E.3_A")),
   ("Khoảng trời giữa hai bàn tay", "Khoảng trời sáng làm hai bàn tay nổi bật như hình cắt.", q("Q2E.3_B")),
   ("Cánh tay ông lão", "Cánh tay sáng nổi trên nền áo đỏ sẫm.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn mặt đất nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng làm nổi từng khối cơ trên cơ thể. Bạn thấy ánh sáng giúp gì cho cảm giác về hình khối?", [
   ("Làm cơ thể như tượng thật", "Sáng tối rõ ràng làm cơ thể nổi khối như có thể chạm vào.", None),
   ("Làm cơ thể đẹp hơn", "Ánh sáng tôn vinh vẻ đẹp của cơ thể người.", None),
   ("Mình không để ý ánh sáng", "Thử nhìn phần vai và ngực người nằm, nơi sáng tối rõ nhất.", None),
 ], fb="Ánh sáng trên cơ thể là cách họa sĩ biến mặt phẳng thành khối tượng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai bàn tay nằm trên nền trời trống, không có gì khác xung quanh. Bạn thấy lựa chọn ấy có tác dụng gì?", [
   ("Làm hai bàn tay nổi bật hoàn toàn", "Không có gì cạnh tranh, mắt người xem chỉ còn nhìn vào đó.", None),
   ("Làm khoảng hở rõ ràng hơn", "Trên nền trống, khoảng hở nhỏ hiện ra rất rõ.", None),
   ("Tạo cảm giác trống vắng", "Khoảng trời trống cũng gợi sự hư không trước khi có sự sống.", None),
 ], fb="Khoảng trống quanh một chi tiết cũng quan trọng như chính chi tiết ấy.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn mặt đất dưới người nằm: sườn đồi trơ trụi, chỉ có vài mảng xanh. Mặt đất ấy cho bạn cảm giác gì?", [
   ("Như thế giới còn trống", "Mặt đất chưa có gì, như thế giới vừa mới bắt đầu.", None),
   ("Cằn cỗi", "Một vùng đất khô cằn chờ sự sống.", None),
   ("Không đáng để ý", "Với bạn, mặt đất chỉ là chỗ để người nằm tựa vào.", None),
 ], fb="Phong cảnh trơ trụi có thể là một cách kể rằng mọi thứ mới vừa bắt đầu.", d=q("Q2E.4")),
 "Q2E.4": Q("Bức tranh này nằm trên trần nhà, người xem phải đứng dưới ngước lên. Bạn nghĩ điều đó thay đổi gì trong cách cảm nhận?", [
   ("Cảm thấy mình nhỏ bé", "Ngước lên nhìn những hình người khổng lồ làm người xem thấy mình nhỏ bé.", None),
   ("Cảm thấy như nhìn lên trời", "Trần nhà trở thành bầu trời nơi câu chuyện diễn ra.", None),
   ("Mỏi cổ", "Một cảm giác rất thật của người xem trần nhà Sistine.", None),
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
   ("Chờ đợi", "Mọi thứ đều đang hướng về một điều sắp xảy ra.", q("Q3A.2_A")),
   ("Khao khát", "Hai bàn tay vươn về nhau như một sự khao khát được chạm.", q("Q3A.2_B")),
   ("Trìu mến", "Có một sự dịu dàng giữa người trao và người nhận.", q("Q3A.2_C")),
   ("Hùng tráng", "Sức mạnh của cơ thể và chuyển động làm khoảnh khắc trở nên lớn lao.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Mỗi bên mang một cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự chờ đợi hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người nằm", "Người nằm là người đang chờ điều sắp được trao.", None),
   ("Ở khoảng hở", "Khoảng hở là nơi chính sự chờ đợi được vẽ ra.", None),
   ("Ở người phụ nữ được che chở", "Cô ấy cũng như đang chờ tới lượt mình.", None),
 ], fb="Sự chờ đợi là một cảm xúc khó vẽ, vì nó nằm ở điều chưa xảy ra.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Nhớ lại một lần bạn chờ một điều rất quan trọng, cảm giác lúc ấy giống bức tranh ở điểm nào?", [
   ("Hồi hộp", "Hồi hộp như khoảng hở giữa hai ngón tay.", None),
   ("Bất lực", "Như người nằm, chỉ có thể chờ mà không làm gì được.", None),
   ("Hy vọng", "Như ánh mắt người nằm hướng về phía ông lão.", None),
 ], fb="Liên hệ bản thân làm một khoảnh khắc thần thoại trở nên gần gũi.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Khao khát thường đến từ cả hai phía hay chỉ một phía, theo bạn?", [
   ("Từ cả hai phía", "Cả hai cánh tay đều vươn ra, dù với sức mạnh khác nhau.", None),
   ("Chủ yếu từ ông lão", "Người chủ động vươn tới rõ ràng là ông lão.", None),
   ("Chủ yếu từ người nằm", "Ánh mắt người nằm mang nhiều khao khát hơn.", None),
 ], fb="Khao khát được chạm tới là một cảm xúc rất con người trong một câu chuyện thiêng liêng.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự trìu mến hiện ra ở đâu trên tranh, theo bạn?", [
   ("Ở gương mặt ông lão", "Gương mặt chăm chú như người cha nhìn đứa con.", None),
   ("Ở cánh tay ôm người phụ nữ", "Cánh tay trái che chở cũng là một cử chỉ trìu mến.", None),
   ("Ở ánh mắt người nằm", "Ánh mắt ngước nhìn mang một sự tin cậy dịu dàng.", None),
 ], fb="Sự trìu mến làm khoảnh khắc lớn lao trở nên ấm áp.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự hùng tráng đến từ đâu, theo bạn?", [
   ("Từ những cơ thể khỏe mạnh", "Những thân hình như tượng làm mọi thứ trông lớn lao.", None),
   ("Từ chuyển động mạnh", "Đà lao tới của ông lão là nguồn hùng tráng.", None),
   ("Từ ý nghĩa câu chuyện", "Khởi đầu của loài người là một câu chuyện hùng tráng.", None),
 ], fb="Sự hùng tráng của Michelangelo đến từ cả hình thể lẫn câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so hai bên, bạn thấy cảm xúc của mỗi bên là gì?", [
   ("Bên trái chờ đợi, bên phải hành động", "Một sự đối lập rõ giữa nhận và trao.", None),
   ("Bên trái yếu đuối, bên phải mạnh mẽ", "Hai trạng thái trước và sau khi có sự sống.", None),
   ("Mình chưa so sánh được", "Thử che một bên rồi nhìn bên kia nhé.", None),
 ], fb="So sánh hai bên là cách thấy mỗi bên rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai bàn tay", "Mình cùng quay lại hai bàn tay nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Đứng dưới trần ngước lên", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Khoảnh khắc trước khi chạm", "Mình cùng nghĩ về khoảng hở giữa hai ngón tay nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một câu chuyện. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Khoảnh khắc sự sống bắt đầu", "Ngay trước lúc mọi thứ bắt đầu.", None),
   ("Mối quan hệ giữa con người và điều lớn lao hơn", "Một khoảng cách nhỏ mà sâu sắc.", None),
   ("Vẻ đẹp của cơ thể người", "Một bài ca về hình thể con người.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Hai bàn tay đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Người có đức tin và người không có sẽ thấy rất khác nhau.", None),
   ("Mỗi người sẽ thấy một kiểu", "Đó cũng là lý do bức tranh được nhại lại theo vô số cách.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Thử tưởng tượng bạn đứng trong nhà nguyện, ngước nhìn bức tranh trên trần cao. Bạn thấy mình ở vị trí nào so với câu chuyện?", [
   ("Ở dưới, như người trần thế", "Người xem ở mặt đất, câu chuyện diễn ra trên trời.", q("Q3B.2_A")),
   ("Như người nằm, đang ngước lên", "Người xem ngước lên giống hệt người nằm ngước nhìn ông lão.", q("Q3B.2_B")),
   ("Một người chứng kiến", "Như đứng xem một sự kiện lớn diễn ra trên đầu.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng, bức này đặt người xem ở dưới thấp."),
 "Q3B.2_A": Q("Đứng dưới nhìn lên, bạn cảm thấy bức tranh gần hay xa mình?", [
   ("Xa, vì ở trên cao", "Khoảng cách thật làm câu chuyện như ở một thế giới khác.", None),
   ("Gần, vì nó lớn", "Những hình người khổng lồ khiến câu chuyện như bao trùm lấy mình.", None),
   ("Vừa gần vừa xa", "Gần về kích thước, xa về khoảng cách.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Người nằm ngước lên nhìn ông lão, người xem ngước lên nhìn bức tranh. Bạn thấy sự trùng hợp ấy thế nào?", [
   ("Như mình là người nằm", "Người xem trở thành một phần của câu chuyện.", None),
   ("Có lẽ là cố ý", "Có thể họa sĩ muốn người xem chia sẻ ánh nhìn của nhân vật.", None),
   ("Chỉ là tình cờ", "Với bạn, đó chỉ là vì tranh nằm trên trần.", None),
 ], fb="Khi người xem làm cùng động tác với nhân vật, ranh giới giữa tranh và đời thật mờ đi.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bức tranh là một trong hơn ba trăm nhân vật trên trần. Bạn nghĩ người xem sẽ dừng lại ở cảnh này vì sao?", [
   ("Vì hai bàn tay", "Hai bàn tay là điểm dễ nhận ra nhất giữa cả trần nhà.", None),
   ("Vì bố cục đơn giản", "Giữa trần nhà đông đúc, một bố cục thoáng sẽ nổi bật.", None),
   ("Vì câu chuyện quan trọng", "Khởi đầu của con người là cảnh ai cũng muốn tìm.", None),
 ], fb="Một cảnh nổi bật giữa hàng trăm nhân vật phải có lý do riêng.", d=q("Q3B.5"),
    **trig("Người dùng hỏi trần nhà lớn thế nào", "C2")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người nằm có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Mình đang chờ", "Câu ấy hợp với bàn tay buông lơi và ánh mắt ngước lên.", None),
   ("Hãy nhìn lên kia", "Một lời mời người xem cùng hướng mắt về phía ông lão.", None),
   ("Mình không đoán được", "Một gương mặt như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh này được treo ngang tầm mắt trong một phòng tranh nhỏ. Trải nghiệm của bạn sẽ thay đổi thế nào?", [
   ("Dễ nhìn hơn nhưng bớt choáng ngợp", "Ngang tầm mắt thì thấy rõ chi tiết nhưng mất cảm giác ngước lên trời.", None),
   ("Gần gũi hơn", "Bức tranh như hạ xuống ngang hàng với người xem.", None),
   ("Không thay đổi nhiều", "Với bạn, hai bàn tay vẫn mạnh mẽ ở bất cứ đâu.", None),
 ], fb="Tưởng tượng một vị trí khác giúp thấy vị trí hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Khoảng hở nhỏ giữa hai ngón tay giữ bức tranh lại ngay trước khoảnh khắc chạm. Bạn nghĩ khoảng hở ấy nói về điều gì?", [
   ("Về khoảnh khắc trước khi bắt đầu", "Mọi thứ đã sẵn sàng, chỉ còn chờ tia sự sống.", q("Q3C.2_A")),
   ("Về khoảng cách không vượt qua được", "Con người dù được tạo theo hình ảnh vẫn không chạm tới được sự hoàn hảo.", q("Q3C.2_B")),
   ("Về sự lựa chọn", "Có lẽ người nằm vẫn còn phải tự vươn thêm một chút.", q("Q3C.2_C")),
 ], fb="Một khoảng hở nhỏ có thể chứa cả một câu hỏi lớn."),
 "Q3C.2_A": Q("Nghĩ về khoảnh khắc ngay trước khi một điều quan trọng với bạn bắt đầu, cảm giác ấy có giống khoảng hở trong tranh không?", [
   ("Có, rất giống", "Khoảnh khắc ấy luôn có chút nín thở như hai ngón tay chưa chạm.", None),
   ("Có, nhưng ồn ào hơn", "Ngoài đời, khoảnh khắc ấy thường không yên tĩnh như trong tranh.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu khoảng hở là điều không thể vượt qua, bạn thấy bức tranh buồn hay đầy hy vọng?", [
   ("Buồn", "Một khoảng cách vĩnh viễn có thể là nỗi buồn của con người.", None),
   ("Đầy hy vọng", "Dù không chạm, hai bàn tay vẫn luôn hướng về nhau.", None),
   ("Cả hai", "Có lẽ sức mạnh của bức tranh nằm ở chính sự lưng chừng ấy.", None),
 ], fb="Một hình ảnh có thể chứa cả nỗi buồn lẫn hy vọng.", d=q("Q3C.3"),
    **trig("Người dùng hỏi ý nghĩa khoảng hở", "C4")),
 "Q3C.2_C": Q("Nếu người nằm phải tự vươn thêm, bạn nghĩ bức tranh đang nói gì về con người?", [
   ("Con người cần chủ động", "Món quà được trao, nhưng con người cũng phải vươn tay đón.", None),
   ("Con người còn do dự", "Bàn tay buông lơi cho thấy sự do dự.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Đọc khoảng hở như một lựa chọn mở ra một cách hiểu rất riêng.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về khoảng hở nhỏ nhất và ý nghĩa lớn nhất của bức tranh. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sâu sắc hơn", "Một chi tiết nhỏ giờ đã mang cả một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần gũi hơn", "Một khoảnh khắc thần thoại giờ cũng là khoảnh khắc của mình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai bàn tay", "Mình cùng quay lại hai bàn tay nhé.", b("BRANCH_2A")),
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
   ("Có, giờ mình hiểu vì sao nó yếu", "Bàn tay ấy đúng là của một người chưa có sinh khí.", S4),
   ("Mình muốn nhìn lại người nằm", "Mình cùng quay lại người đàn ông bên trái nhé.", b("BRANCH_2B")),
   ("Cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để cảm nhận khoảnh khắc ấy.", S4),
 ], fb="Biết câu chuyện giúp đọc tranh, nhưng cái nhìn của bạn vẫn là điểm khởi đầu."),
 "Q3D.2_B": Q("Một nhà điêu khắc vẽ cả một trần nhà khổng lồ trong bốn năm. Điều đó khiến bạn nghĩ gì?", [
   ("Thật phi thường", "Một công trình như vậy đòi hỏi sức lực và ý chí phi thường.", S4),
   ("Hiểu vì sao cơ thể như tượng", "Con mắt nhà điêu khắc hiện rõ trong từng hình người.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết hoàn cảnh ra đời giúp mình trân trọng bức tranh hơn."),
 "Q3D.2_C": Q("Khoảng hở có thể là sự hoàn hảo không với tới, cũng có thể chỉ là khoảnh khắc trước khi chạm. Bạn nghiêng về cách hiểu nào?", [
   ("Không với tới", "Một cách đọc sâu sắc về giới hạn của con người.", S4),
   ("Trước khi chạm", "Một cách đọc đầy hy vọng về khoảnh khắc khởi đầu.", S4),
   ("Mình muốn nhìn lại hai bàn tay", "Mình cùng quay lại hai bàn tay nhé.", b("BRANCH_2A")),
 ], fb="Hai cách hiểu cùng tồn tại cho thấy bức tranh được vẽ để người xem suy ngẫm."),
 "Q3D.2_D": Q("Người phụ nữ có thể là Eva, là Đức Mẹ, hay một thiên thần. Bạn có muốn tự nhìn lại cô ấy không?", [
   ("Có", "Mình cùng quay lại tấm áo choàng và các nhân vật nhỏ nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tự tìm lại một chi tiết sau khi đọc giúp mình nhớ lâu hơn."),
 "Q3D.2_E": Q("Bộ não hay tử cung, cả hai giả thuyết đều do người làm y học đưa ra. Bạn thấy những cách đọc này thế nào?", [
   ("Thú vị và có lý", "Michelangelo am hiểu giải phẫu, nên những giả thuyết này đáng để nghĩ.", None),
   ("Hơi gượng ép", "Mắt người rất giỏi tìm hình quen thuộc, nên cần thận trọng.", None),
   ("Mình thích tự cảm nhận hơn", "Giả thuyết là một chuyện, cảm nhận của mình là chuyện khác.", None),
 ], fb="Giả thuyết hay đến đâu cũng cần được giữ ở vị trí của một giả thuyết.", d=S4),
 "Q3D.2_F": Q("Dáng Adam có thể bắt nguồn từ một viên đá chạm khắc nhỏ. Bạn thấy một tác phẩm lớn học từ một vật nhỏ là chuyện thế nào?", [
   ("Rất thú vị", "Cảm hứng có thể đến từ những nơi không ngờ nhất.", S4),
   ("Bình thường", "Họa sĩ nào cũng học từ những gì mình thấy quanh mình.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Mọi tác phẩm lớn đều đứng trên vai những gì đã có trước nó."),
 "Q3D.2_G": Q("Hai bàn tay đã được nhại lại trong vô số quảng cáo, áp phích. Bạn thấy điều đó làm bức tranh mạnh hơn hay mòn đi?", [
   ("Mạnh hơn", "Một hình ảnh được lặp lại nhiều là hình ảnh đã thuộc về cả nhân loại.", None),
   ("Mòn đi", "Thấy quá nhiều có thể khiến ta không còn thật sự nhìn nữa.", None),
   ("Tùy cách mình nhìn", "Nhìn chậm như hôm nay có thể làm hình ảnh quen thuộc mới lại.", None),
 ], fb="Nhìn lại một hình ảnh quen thuộc là cách làm nó sống lại với mình.", d=S4),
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
   ("Qua mắt người nằm", "Nhìn từ đó, cả một thế giới đông đúc đang lao về phía mình.", None),
   ("Qua mắt ông lão", "Nhìn từ đó, người nằm là điều quý giá mình sắp trao sự sống.", None),
   ("Qua mắt người phụ nữ", "Nhìn từ đó, người nằm là người mình sắp gặp.", None),
   ("Qua mắt một nhân vật nhỏ", "Nhìn từ đó, mình đang chứng kiến khởi đầu của mọi thứ.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
   ("Câu chuyện mình đã biết từ trước", "Câu chuyện quen thuộc giúp đọc tranh, nhưng cũng có thể che mắt mình.", None),
   ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Hai bàn tay là trung tâm nổi tiếng nhất, và bạn đã nhìn chúng thật chậm.",
  "Người nằm với bàn tay buông lơi là chỗ nhiều người lướt qua.",
  "Ông lão lao tới là nguồn năng lượng của cả bức tranh, và bạn đã cảm nhận được.",
  "Tấm áo choàng đỏ giấu nhiều bí ẩn nhất, bạn có con mắt của người đi tìm.",
  "Bạn nhớ cách bức tranh được dựng lên, như cách nhìn của người họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
