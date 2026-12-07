"""Kịch bản Socratic: Phong cảnh khi Icarus rơi (phỏng theo Pieter Bruegel the Elder).
Chạy: python content/paintings/fall-of-icarus/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Landscape with the Fall of Icarus"
M = "Royal Museums of Fine Arts of Belgium (inv. 4030), qua Google Arts & Culture"
BRIEF = {
 "title_vi": "Phong cảnh khi Icarus rơi", "artist_vi": "Pieter Bruegel the Elder", "painting_type": "landscape",
 "figure_terms": "Icarus dưới nước, người cày ruộng, người chăn cừu và con tàu",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đôi chân dưới nước", "short": "Icarus",
   "keywords": ["icarus", "đôi chân", "rơi xuống biển", "mặt nước", "lông chim", "chết đuối"]},
  {"id": "BRANCH_2B", "title": "Người cày ruộng", "short": "Người cày",
   "keywords": ["người cày", "cày ruộng", "nông dân", "con ngựa", "luống đất", "áo đỏ"]},
  {"id": "BRANCH_2C", "title": "Người chăn cừu", "short": "Người chăn cừu",
   "keywords": ["người chăn cừu", "đàn cừu", "con chó", "chống gậy", "ngước nhìn", "nhìn trời"]},
  {"id": "BRANCH_2D", "title": "Con tàu buồm", "short": "Con tàu",
   "keywords": ["con tàu", "cánh buồm", "thủy thủ", "ra khơi", "cột buồm", "tàu buồm"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "vẻ bình yên đẹp đẽ và một bi kịch không ai để ý"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem là người duy nhất thấy Icarus"},
                 "BRANCH_3C": {"title": "Nỗi đau và sự thờ ơ", "focus": "cuộc sống vẫn tiếp diễn khi một người gặp nạn"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: khi nào, ở đâu, lớn cỡ nào", "source": W + "; " + M,
   "keywords": ["vẽ khi nào", "ở đâu", "brussels", "bảo tàng", "kích thước", "sơn dầu trên vải"],
   "trigger_condition": "Hỏi vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Bức tranh vẽ bằng sơn dầu, nay trên vải, cao 73,5 cm, rộng 112 cm, ở Bảo tàng Mỹ thuật Hoàng gia Bỉ tại Brussels (số kiểm kê 4030). Bảo tàng mua tranh năm 1912 từ một phòng tranh ở London; trước đó không ai biết đến nó. Một bản khác vẽ trên gỗ, kém hơn, ở Bảo tàng van Buuren cũng tại Brussels."},
  {"code": "C2", "topic": "Có phải Bruegel vẽ không?", "source": W, "certainty": "contested",
   "keywords": ["bruegel vẽ", "bản chép", "bản gốc đã mất", "xác định tác giả", "nghi ngờ"],
   "trigger_condition": "Hỏi bức tranh có phải của Bruegel không",
   "content": "Bức tranh từ lâu được coi là của Pieter Bruegel the Elder. Sau các kiểm tra kỹ thuật năm 1996, nhiều người cho đây là một bản chép sớm và đẹp của một họa sĩ không rõ tên, vẽ khoảng những năm 1560, từ bản gốc đã mất của Bruegel (có lẽ khoảng năm 1558). Bảo tàng viết: 'Chưa chắc Bruegel tự tay vẽ, nhưng bố cục chắc chắn là của ông', dù các nghiên cứu kỹ thuật gần đây lại mở lại câu hỏi này."},
  {"code": "C3", "topic": "Các xét nghiệm khoa học", "source": W, "certainty": "contested",
   "keywords": ["xét nghiệm", "carbon phóng xạ", "chuyển từ gỗ sang vải", "lớp màu", "hồng ngoại"],
   "trigger_condition": "Hỏi người ta kiểm tra bức tranh thế nào",
   "content": "Năm 1998, các nhà khoa học Bỉ và Hà Lan định tuổi tấm vải bằng carbon phóng xạ và kết luận Bruegel không thể vẽ trên tấm vải này; năm 2006, giáo sư J. Reisse phản bác kết quả ấy. Phân tích một mẫu màu xanh cho thấy dưới lớp màu gốc có lớp nền phấn: tức tranh vốn vẽ trên gỗ rồi được chuyển sang vải. Cấu trúc lớp màu khớp với các tranh gỗ chắc chắn của Bruegel, nên có ý kiến cho rằng khó là tay một người chép, trừ khi là con trai ông."},
  {"code": "C4", "topic": "Câu chuyện Icarus", "source": W,
   "keywords": ["daedalus", "đôi cánh", "sáp ong", "mặt trời", "thần thoại hy lạp", "ovid"],
   "trigger_condition": "Hỏi câu chuyện Icarus là gì",
   "content": "Trong thần thoại Hy Lạp, Icarus bay được nhờ đôi cánh cha là Daedalus làm bằng lông chim gắn sáp ong. Không nghe lời cha dặn, Icarus bay quá gần mặt trời, sáp chảy, cậu rơi xuống biển và chết đuối. Đây là bức tranh duy nhất của Bruegel lấy đề tài thần thoại cổ điển, chủ yếu dựa theo thi sĩ La Mã Ovid."},
  {"code": "C5", "topic": "Icarus nhỏ xíu, mặt trời ở rất xa", "source": W,
   "keywords": ["đôi chân", "dưới con tàu", "mặt trời lặn", "rất xa", "daedalus vắng mặt"],
   "trigger_condition": "Hỏi Icarus ở đâu, mặt trời ở đâu",
   "content": "Chỉ thấy đôi chân Icarus trên mặt nước, ngay dưới con tàu. Mặt trời đã lặn một nửa ở chân trời, rất xa: chuyến bay chẳng hề tới gần mặt trời. Daedalus không có trong bản này, nhưng trong bản van Buuren ông vẫn đang bay trên trời."},
  {"code": "C6", "topic": "Người cày, người chăn cừu, người câu cá", "source": W,
   "keywords": ["người cày", "người chăn cừu", "người câu cá", "ovid", "kinh ngạc", "nhìn lên trời"],
   "trigger_condition": "Hỏi những người trong tranh là ai, vì sao họ không nhìn",
   "content": "Người cày ruộng, người chăn cừu và người câu cá đều có trong lời kể của Ovid, nơi họ 'kinh ngạc, tưởng thấy thần linh bay qua bầu trời'; nhưng trong tranh, họ không hề kinh ngạc. Người chăn cừu nhìn lên trời, quay khỏi phía con tàu: có lẽ bản gốc có hình Daedalus đang bay ở bên trái, và anh đang nhìn ông."},
  {"code": "C7", "topic": "Và người nông dân vẫn cày", "source": W,
   "keywords": ["tục ngữ", "vẫn cày", "thờ ơ", "nỗi đau", "auden"],
   "trigger_condition": "Hỏi vì sao không ai để ý Icarus, bức tranh muốn nói gì",
   "content": "Có một câu tục ngữ Flanders: 'Và người nông dân vẫn cứ cày...', nói về sự thờ ơ của con người trước nỗi khổ của người khác. Như bài thơ của Auden gợi ý, bức tranh có thể nói về sự dửng dưng của con người trước đau khổ, bằng cách làm nổi những việc thường ngày vẫn diễn ra dù Icarus chết mà không ai thấy."},
  {"code": "C8", "topic": "Người thường ở tiền cảnh, thần thoại ở góc", "source": W,
   "keywords": ["phong cảnh thế giới", "tiền cảnh", "đảo ngược", "patinir", "tham vọng"],
   "trigger_condition": "Hỏi về bố cục, vì sao người cày to hơn Icarus",
   "content": "Kiểu 'phong cảnh thế giới' với nhân vật chính nhỏ xíu ở xa đã có từ Joachim Patinir. Điều mới là Bruegel đặt một người nông dân to lớn, không liên quan, ở tiền cảnh: đề tài 'thấp' được đưa lên trước đề tài thần thoại 'cao'. Bài học cũ của chuyện Icarus, cảnh báo tham vọng quá mức, càng rõ khi những người lao động khiêm tốn, bằng lòng với việc đồng áng, được đặt lên hàng đầu."},
  {"code": "C9", "topic": "Những bài thơ về bức tranh", "source": W,
   "keywords": ["bài thơ", "auden", "musée des beaux-arts", "william carlos williams", "brecht"],
   "trigger_condition": "Hỏi bài thơ nào nói về bức tranh",
   "content": "Bài thơ 'Musée des Beaux-Arts' (1938) của W. H. Auden tả người cày ruộng coi cú rơi của Icarus là 'một thất bại không quan trọng'. Năm 1962, William Carlos Williams viết bài thơ cùng tên với bức tranh, nhắc tới 'một tiếng tõm không ai để ý'. Nhà viết kịch Bertolt Brecht khen Bruegel 'không để thảm họa làm thay đổi cảnh thanh bình'."},
  {"code": "C10", "topic": "Con tàu và phối cảnh", "source": W,
   "keywords": ["con tàu", "phối cảnh", "không nhất quán", "bản khắc", "hai người rơi"],
   "trigger_condition": "Hỏi về con tàu, phối cảnh",
   "content": "Phối cảnh của con tàu và các nhân vật không hoàn toàn nhất quán, nhưng điều đó có thể làm bố cục thêm sức mạnh. Bruegel cũng từng vẽ mẫu cho một bản khắc có con tàu và hai người đang rơi."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Icarus ở đâu trong tranh?",
                     "Câu chuyện Icarus là gì?", "Vì sao không ai nhìn Icarus?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người cày ruộng áo đỏ, người chăn cừu, con tàu buồm, mặt trời lặn trên biển, và ở góc dưới bên phải có gì đó trên mặt nước. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Bình yên", "Bạn thấy một khung cảnh bình yên.", q("Q1.1_A")),
   ("Rộng lớn", "Bạn thấy biển và đất trải rộng.", q("Q1.1_B")),
   ("Chăm chỉ", "Bạn thấy mọi người đang chăm chỉ làm việc.", q("Q1.1_C")),
   ("Có gì đó lạ", "Bạn thấy có gì đó lạ mà chưa rõ.", q("Q1.1_D")),
   ("Ấm áp", "Bạn thấy ánh chiều ấm áp.", q("Q1.1_E")),
   ("Cô đơn", "Bạn thấy mỗi người như đang một mình.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự bình yên ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Luống đất mới cày", "Bạn thấy nó ở luống đất mới cày.", b("BRANCH_2B")),
   ("Đàn cừu gặm cỏ", "Bạn thấy nó ở đàn cừu gặm cỏ.", b("BRANCH_2C")),
   ("Mặt biển phẳng", "Bạn thấy nó ở mặt biển xanh phẳng lặng.", b("BRANCH_2E"), CL),
   ("Con tàu căng buồm", "Bạn thấy nó ở con tàu căng buồm êm ả.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem sự bình yên ấy có thật trọn vẹn không nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự rộng lớn ấy đến từ đâu, theo bạn?", [
   ("Biển tới chân trời", "Bạn thấy nó từ biển trải tới chân trời.", b("BRANCH_2E"), CL),
   ("Con tàu ra khơi", "Bạn thấy nó từ con tàu đang ra khơi.", b("BRANCH_2D")),
   ("Đồi cao", "Bạn thấy nó từ ngọn đồi cao người chăn cừu đứng.", b("BRANCH_2C")),
   ("Ruộng trên đồi", "Bạn thấy nó từ thửa ruộng trên đồi nhìn xuống biển.", b("BRANCH_2B")),
 ], fb="Mình cùng đi qua vùng đất rộng ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự chăm chỉ ấy hiện rõ nhất ở ai, theo bạn?", [
   ("Người cày ruộng", "Bạn thấy nó ở người cày ruộng.", b("BRANCH_2B")),
   ("Thủy thủ trên tàu", "Bạn thấy nó ở những thủy thủ trên tàu.", b("BRANCH_2D")),
   ("Người chăn cừu", "Bạn thấy nó ở người chăn cừu.", b("BRANCH_2C")),
   ("Người câu cá", "Bạn thấy nó ở người câu cá ở góc.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn những người đang làm việc ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Điều lạ ấy nằm ở đâu, theo bạn?", [
   ("Trên mặt nước", "Bạn thấy nó ở thứ gì đó trên mặt nước góc phải.", b("BRANCH_2A")),
   ("Người nhìn trời", "Bạn thấy nó ở người chăn cừu nhìn lên trời.", b("BRANCH_2C")),
   ("Tên tranh", "Bạn thấy nó ở chỗ tên tranh nhắc Icarus mà khó tìm.", b("BRANCH_2A")),
   ("Người cày to quá", "Bạn thấy nó ở người cày to hơn mọi thứ khác.", b("BRANCH_2B")),
 ], fb="Mình cùng đi tìm điều lạ ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự ấm áp ấy đến từ đâu, theo bạn?", [
   ("Mặt trời lặn", "Bạn thấy nó từ mặt trời đang lặn.", b("BRANCH_2E"), CL),
   ("Áo đỏ người cày", "Bạn thấy nó từ chiếc áo đỏ của người cày.", b("BRANCH_2B")),
   ("Con chó bên chủ", "Bạn thấy nó từ con chó ngồi cạnh người chăn cừu.", b("BRANCH_2C")),
   ("Ánh vàng trên buồm", "Bạn thấy nó từ ánh vàng trên cánh buồm.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm nơi sự ấm áp ấy tỏa ra nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác cô đơn ấy hiện ra ở đâu, theo bạn?", [
   ("Người cày một mình", "Bạn thấy nó ở người cày một mình trên đồi.", b("BRANCH_2B")),
   ("Con tàu giữa biển", "Bạn thấy nó ở con tàu giữa biển rộng.", b("BRANCH_2D")),
   ("Người nhìn trời", "Bạn thấy nó ở người chăn cừu nhìn lên khoảng trống.", b("BRANCH_2C")),
   ("Góc nước tối", "Bạn thấy nó ở góc nước tối bên phải.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn gần từng người ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Icarus", "Bạn chọn đi tìm Icarus, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Người cày", "Bạn chọn người cày ruộng, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Người chăn cừu", "Bạn chọn người chăn cừu, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Con tàu", "Bạn chọn con tàu buồm, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Phong cảnh và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả vùng biển và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng đi tìm Icarus nhé. Bạn thấy gì ở góc dưới bên phải, gần con tàu?", [
   ("Đôi chân trên mặt nước", "Bạn thấy một đôi chân quẫy trên mặt nước.", q("Q2A.2_A")),
   ("Nước sủi bọt", "Bạn thấy nước sủi bọt.", q("Q2A.2_A")),
   ("Lông chim rơi", "Bạn thấy vài chiếc lông chim rơi.", q("Q2A.2_B")),
   ("Chưa thấy gì", "Bạn chưa thấy gì rõ ràng.", q("Q2A.2_C")),
 ], fb="Nhân vật trong tên tranh lại là một chi tiết nhỏ nhất."),
 "Q2A.2_A": Q("Mình đã phóng to góc ấy rồi đó: giữa làn nước xanh sẫm sủi bọt, chỉ còn đôi chân trần của Icarus chổng lên, vài chiếc lông chim rơi quanh; một con chim đậu trên cành gần bờ. Bạn cảm thấy gì?", [
   ("Bất ngờ", "Bạn thấy bất ngờ vì nó nhỏ quá.", None),
   ("Buồn", "Bạn thấy buồn.", None),
   ("Hơi buồn cười", "Bạn thấy hơi buồn cười, như một tiếng tõm.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn xem có ai đang cứu cậu không nhé.", None),
 ], fb="Đó là Icarus, vừa rơi xuống biển.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi Icarus ở đâu", "C5")),
 "Q2A.3_A": Q("Icarus bay quá gần mặt trời nên sáp chảy, cánh rời ra. Nhưng nhìn lại: mặt trời trong tranh ở tận đâu?", [
   ("Rất xa", "Bạn thấy mặt trời ở rất xa.", None),
   ("Đang lặn", "Bạn thấy mặt trời đang lặn ở chân trời.", None),
   ("Không liên quan", "Bạn thấy mặt trời như không liên quan.", None),
 ], fb="Chuyến bay chẳng hề tới gần mặt trời: tham vọng lớn, kết cục nhỏ.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi câu chuyện Icarus", "C4")),
 "Q2A.4_A": Q("Nếu Icarus kịp kêu lên một câu trước khi chìm, bạn nghĩ cậu sẽ nói gì?", [
   ("Cứu tôi", "Bạn nghe cậu kêu cứu.", None),
   ("Cha ơi", "Bạn nghe cậu gọi cha.", None),
   ("Lẽ ra tôi phải nghe lời", "Bạn nghe cậu hối hận.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có lẽ không ai nghe thấy dù cậu nói gì.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Vài chiếc lông chim bay quanh chỗ Icarus rơi. Bạn thấy chi tiết ấy nhắc gì?", [
   ("Đôi cánh đã rã", "Bạn thấy nó nhắc đôi cánh đã rã ra.", None),
   ("Giấc mơ bay", "Bạn thấy nó nhắc giấc mơ bay đã vỡ.", None),
   ("Mình không nhìn thấy", "Không sao, lông rất nhỏ, bạn thử nhìn quanh đôi chân nhé.", None),
 ], fb="Đôi cánh bằng lông chim gắn sáp ong đã tan.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Đôi cánh do chính cha cậu làm. Bạn nghĩ Daedalus đang ở đâu lúc này?", [
   ("Vẫn bay trên trời", "Bạn nghĩ ông vẫn đang bay.", None),
   ("Đã bay đi xa", "Bạn nghĩ ông đã bay đi xa.", None),
   ("Mình không biết", "Không biết cũng không sao, ông không có trong bản tranh này.", None),
 ], fb="Bản tranh khác ở Brussels vẫn có Daedalus đang bay.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Daedalus ở đâu", "C5")),
 "Q2A.2_C": Q("Chưa thấy cũng không sao. Bạn thử nhìn ngay dưới con tàu lớn, sát mép nước bên phải. Giờ bạn thấy gì?", [
   ("Đôi chân", "Bạn thấy một đôi chân.", None),
   ("Một con chim", "Bạn thấy một con chim.", None),
   ("Vẫn chưa thấy", "Vẫn chưa thấy cũng không sao, rất nhiều người cũng mất một lúc mới tìm ra.", None),
 ], fb="Icarus nhỏ đến mức người xem cũng dễ bỏ qua.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Người xem cũng khó tìm Icarus, như những người trong tranh. Bạn thấy họa sĩ đang làm gì với mình?", [
   ("Thử mắt mình", "Bạn thấy họa sĩ đang thử mắt mình.", None),
   ("Làm mình giống người trong tranh", "Bạn thấy mình cũng thờ ơ như người trong tranh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để câu hỏi ấy lại đó.", None),
 ], fb="Bức tranh đặt người xem vào chỗ của những người không nhìn thấy.", d=b("BRANCH_3B")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người cày ruộng ở tiền cảnh nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Áo đỏ", "Bạn để ý chiếc áo đỏ nổi bật.", q("Q2B.2_A")),
   ("Mắt cúi xuống", "Bạn để ý anh cúi nhìn luống đất.", q("Q2B.2_A")),
   ("Con ngựa nâu", "Bạn để ý con ngựa nâu kéo cày.", q("Q2B.2_B")),
   ("Luống đất cong", "Bạn để ý những luống đất uốn cong.", q("Q2B.2_C")),
 ], fb="Người cày ruộng là nhân vật lớn nhất trong tranh."),
 "Q2B.2_A": Q("Mình đã phóng to người cày rồi đó: người nông dân áo đỏ, váy xám dài, cúi đầu đẩy chiếc cày gỗ; luống đất mới lật uốn cong dưới đôi giày. Bạn thấy anh thế nào?", [
   ("Chăm chú", "Bạn thấy anh chăm chú.", None),
   ("Không hay biết", "Bạn thấy anh không hay biết gì.", None),
   ("Bình thản", "Bạn thấy anh bình thản.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn anh đang nhìn đâu nhé.", None),
 ], fb="Anh cúi nhìn luống đất, quay lưng với biển.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Có một câu tục ngữ cổ: 'Và người nông dân vẫn cứ cày...'. Bạn thấy câu ấy nói gì về anh?", [
   ("Anh thờ ơ", "Bạn thấy anh thờ ơ.", None),
   ("Anh phải sống", "Bạn thấy anh phải lo cho cuộc sống của mình.", None),
   ("Anh không biết", "Bạn thấy anh chỉ là không biết.", None),
 ], fb="Câu tục ngữ nói về sự thờ ơ của con người trước nỗi khổ của người khác.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi vì sao không ai để ý Icarus", "C7")),
 "Q2B.4_A": Q("Nếu người cày biết có người vừa rơi xuống biển, bạn nghĩ anh sẽ làm gì?", [
   ("Chạy xuống cứu", "Bạn nghĩ anh sẽ chạy xuống cứu.", None),
   ("Vẫn cày tiếp", "Bạn nghĩ anh vẫn cày tiếp.", None),
   ("Gọi người khác", "Bạn nghĩ anh sẽ gọi người khác.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu hỏi này khó.", None),
 ], fb="Đặt mình vào chỗ người cày là cách nghĩ về chính mình.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Con ngựa nâu kéo cày, đầu cúi xuống, gần như bị cành cây che. Bạn thấy con ngựa thế nào?", [
   ("Nhẫn nại", "Bạn thấy nó nhẫn nại.", None),
   ("Mệt", "Bạn thấy nó mệt.", None),
   ("Như người cày", "Bạn thấy nó cũng chỉ nhìn đất như người cày.", None),
 ], fb="Người và ngựa cùng cúi xuống công việc.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người cày to hơn mọi thứ trong tranh, còn Icarus thì nhỏ xíu. Bạn nghĩ vì sao họa sĩ làm vậy?", [
   ("Đời thường quan trọng hơn", "Bạn nghĩ đời thường quan trọng hơn thần thoại.", None),
   ("Để giấu Icarus", "Bạn nghĩ để giấu Icarus đi.", None),
   ("Để mình nhìn người cày trước", "Bạn nghĩ để mình nhìn người cày trước.", None),
 ], fb="Bruegel đặt đề tài 'thấp' lên trước đề tài thần thoại 'cao'.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao người cày to hơn Icarus", "C8")),
 "Q2B.2_C": Q("Những luống đất mới lật uốn cong như những gợn sóng. Bạn thấy chúng giống gì?", [
   ("Như sóng biển", "Bạn thấy như sóng biển.", None),
   ("Như vải", "Bạn thấy như nếp vải.", None),
   ("Như dấu vết thời gian", "Bạn thấy như dấu vết thời gian.", None),
 ], fb="Đất được cày cũng gợn như mặt nước bên dưới.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Một bên là đất được cày, một bên là biển nuốt Icarus. Bạn thấy hai mặt ấy nói gì?", [
   ("Đất nuôi người, biển lấy người", "Bạn thấy đất nuôi người, biển lấy người.", None),
   ("Làm việc và mơ mộng", "Bạn thấy một bên làm việc, một bên mơ bay.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn từ luống đất ra biển nhé.", None),
 ], fb="Bài học cũ: hãy bằng lòng với công việc của mình, đừng tham vọng quá mức.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người chăn cừu trên đồi nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngước nhìn trời", "Bạn để ý anh ngước nhìn lên trời.", q("Q2C.2_A")),
   ("Con chó nâu", "Bạn để ý con chó nâu ngồi cạnh.", q("Q2C.2_A")),
   ("Đàn cừu", "Bạn để ý đàn cừu trắng.", q("Q2C.2_B")),
   ("Cây gậy", "Bạn để ý cây gậy anh chống.", q("Q2C.2_C")),
 ], fb="Người chăn cừu là người duy nhất ngẩng lên."),
 "Q2C.2_A": Q("Mình đã phóng to người chăn cừu rồi đó: người chăn cừu áo xanh xám chống gậy, ngửa mặt nhìn lên bầu trời; con chó nâu ngồi cạnh, những con cừu trắng gặm cỏ quanh chân. Bạn nghĩ anh đang nhìn gì?", [
   ("Một con chim", "Bạn nghĩ anh nhìn một con chim.", None),
   ("Một người đang bay", "Bạn nghĩ anh nhìn thấy ai đang bay.", None),
   ("Chỉ ngắm trời", "Bạn nghĩ anh chỉ ngắm trời.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng mặt anh nhé.", None),
 ], fb="Anh nhìn lên trời, quay khỏi phía Icarus.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi người chăn cừu nhìn gì", "C6")),
 "Q2C.3_A": Q("Có lẽ trong bản gốc, Daedalus đang bay ở phía trái và anh đang nhìn ông. Biết vậy, bạn thấy cảnh ấy thế nào?", [
   ("Trớ trêu", "Bạn thấy trớ trêu: nhìn người bay, không thấy người rơi.", None),
   ("Dễ hiểu hơn", "Bạn thấy dễ hiểu hơn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chỉ là một giả thuyết.", None),
 ], fb="Bản tranh van Buuren có Daedalus, và người chăn cừu nhìn đúng về phía ông.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu người chăn cừu quay lại nói với bạn một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Có người đang bay", "Bạn nghe anh kể có người đang bay.", None),
   ("Trời hôm nay đẹp", "Bạn nghe anh khen trời đẹp.", None),
   ("Tôi có thấy gì đâu", "Bạn nghe anh nói mình chẳng thấy gì.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ánh mắt anh cứ để nó nói.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Đàn cừu trắng gặm cỏ quanh chân, không con nào ngẩng lên. Bạn thấy đàn cừu thế nào?", [
   ("Bình yên", "Bạn thấy bình yên.", None),
   ("Như người cày", "Bạn thấy chúng cũng cúi xuống như người cày.", None),
   ("Vô tư", "Bạn thấy chúng vô tư.", None),
 ], fb="Đàn cừu tiếp tục gặm cỏ, như mọi ngày.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Người, ngựa, cừu, chó: ai cũng làm việc của mình. Bạn thấy điều đó làm bức tranh thế nào?", [
   ("Yên ả", "Bạn thấy yên ả.", None),
   ("Lạnh lùng", "Bạn thấy lạnh lùng.", None),
   ("Rất thật", "Bạn thấy rất thật.", None),
 ], fb="Cuộc sống thường ngày vẫn tiếp diễn, như chưa có gì xảy ra.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Người chăn cừu chống gậy, đứng trên đồi cao. Bạn thấy anh đứng ở chỗ tốt nhất để thấy gì?", [
   ("Thấy cả biển", "Bạn thấy anh đứng chỗ thấy được cả biển.", None),
   ("Thấy Icarus", "Bạn thấy anh lẽ ra phải thấy Icarus.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn từ chỗ anh đứng xuống biển nhé.", None),
 ], fb="Người có chỗ đứng tốt nhất lại nhìn sai hướng.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Trong thơ cổ của Ovid, người chăn cừu kinh ngạc tưởng thấy thần linh bay qua. Trong tranh anh có kinh ngạc không?", [
   ("Có một chút", "Bạn thấy anh có chút ngạc nhiên.", None),
   ("Không", "Bạn thấy anh không kinh ngạc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại gương mặt anh nhé.", None),
 ], fb="Tranh khác với lời thơ: người trong tranh không mấy bận tâm.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi những người trong tranh là ai", "C6")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn con tàu buồm bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cánh buồm căng", "Bạn để ý những cánh buồm căng gió.", q("Q2D.2_A")),
   ("Thủy thủ nhỏ", "Bạn để ý những thủy thủ nhỏ xíu trên cột buồm.", q("Q2D.2_A")),
   ("Gần chỗ Icarus", "Bạn để ý con tàu ở rất gần chỗ Icarus.", q("Q2D.2_B")),
   ("Con tàu xa hơn", "Bạn để ý con tàu nhỏ hơn ở xa.", q("Q2D.2_C")),
 ], fb="Con tàu là thứ gần Icarus nhất."),
 "Q2D.2_A": Q("Mình đã phóng to con tàu rồi đó: con tàu gỗ lớn với những cánh buồm trắng căng phồng, thủy thủ nhỏ xíu trên cột buồm và dây chão, cờ bay trên đỉnh cột. Bạn thấy con tàu thế nào?", [
   ("Mạnh mẽ", "Bạn thấy mạnh mẽ.", None),
   ("Vội vã", "Bạn thấy vội vã.", None),
   ("Đẹp", "Bạn thấy rất đẹp.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng con tàu đang đi nhé.", None),
 ], fb="Con tàu căng buồm đi ra khơi, không dừng lại.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Con tàu đi ngay cạnh chỗ Icarus rơi mà không dừng. Bạn nghĩ thủy thủ có thấy không?", [
   ("Không thấy", "Bạn nghĩ họ không thấy.", None),
   ("Thấy mà không dừng", "Bạn nghĩ họ thấy mà vẫn đi.", None),
   ("Mình không chắc", "Không chắc cũng không sao, đó là điều Auden cũng tự hỏi.", None),
 ], fb="Bài thơ của Auden nói con tàu 'có nơi phải đến', và cứ thế đi tiếp.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi bài thơ nào nói về bức tranh", "C9")),
 "Q2D.4_A": Q("Nếu bạn là thủy thủ trên cột buồm, nhìn xuống thấy đôi chân trên mặt nước, bạn sẽ làm gì?", [
   ("Hô lên", "Bạn sẽ hô lên báo mọi người.", None),
   ("Nhảy xuống cứu", "Bạn sẽ nhảy xuống cứu.", None),
   ("Không kịp làm gì", "Bạn nghĩ mình không kịp làm gì.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu hỏi này đáng nghĩ.", None),
 ], fb="Đặt mình lên con tàu là cách nghĩ về trách nhiệm.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Con tàu ở ngay trên chỗ Icarus rơi, to lớn và rực rỡ. Bạn thấy hai hình ảnh ấy đặt cạnh nhau thế nào?", [
   ("Trớ trêu", "Bạn thấy trớ trêu.", None),
   ("Như che mất Icarus", "Bạn thấy con tàu như che mất Icarus.", None),
   ("Như dẫn mắt tới Icarus", "Bạn thấy con tàu dẫn mắt mình tới Icarus.", None),
 ], fb="Con tàu vừa che vừa chỉ: ai nhìn kỹ mới thấy.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Phối cảnh của con tàu và các nhân vật không hoàn toàn khớp nhau. Bạn có thấy gì lạ không?", [
   ("Có, tàu như to quá", "Bạn thấy con tàu như to quá.", None),
   ("Không thấy gì", "Bạn không thấy gì lạ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so con tàu với con tàu ở xa nhé.", None),
 ], fb="Sự lệch phối cảnh có thể lại làm bố cục mạnh hơn.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về con tàu, phối cảnh", "C10")),
 "Q2D.2_C": Q("Xa hơn có những con tàu nhỏ khác, hướng về thành phố và hòn đảo. Bạn thấy biển ấy thế nào?", [
   ("Nhộn nhịp", "Bạn thấy nhộn nhịp.", None),
   ("Rộng lớn", "Bạn thấy rộng lớn.", None),
   ("Bình thường", "Bạn thấy như một ngày bình thường.", None),
 ], fb="Biển đầy tàu bè, như mọi ngày.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Giữa bao nhiêu con tàu, không chiếc nào quay lại chỗ Icarus. Bạn thấy điều đó nói gì?", [
   ("Ai cũng có việc riêng", "Bạn thấy ai cũng có việc riêng.", None),
   ("Không ai để ý", "Bạn thấy không ai để ý.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để câu hỏi ấy lại đó.", None),
 ], fb="Cuộc sống vẫn đi tiếp quanh một bi kịch nhỏ.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy mắt mình đi theo đường nào?", [
   ("Từ người cày ra biển", "Bạn thấy mắt đi từ người cày ra biển.", None),
   ("Từ đồi xuống nước", "Bạn thấy mắt đi từ đồi xuống mặt nước.", None),
   ("Thẳng ra chân trời", "Bạn thấy mắt đi thẳng ra chân trời.", None),
   ("Mình không chắc", "Không sao, bạn thử bắt đầu từ chiếc áo đỏ nhé.", None),
 ], fb="Mắt đi từ người cày, qua người chăn cừu, ra con tàu, rồi mới gặp Icarus.", d=q("Q2E.2")),
 "Q2E.2": Q("Kiểu tranh này gọi là 'phong cảnh thế giới': nhìn từ trên cao, nhân vật chính nhỏ xíu. Bạn thấy kiểu nhìn ấy làm câu chuyện thế nào?", [
   ("Nhỏ lại", "Bạn thấy câu chuyện nhỏ lại.", None),
   ("Xa cách", "Bạn thấy câu chuyện xa cách.", None),
   ("Như một phần của thế giới", "Bạn thấy câu chuyện chỉ là một phần của thế giới.", None),
 ], fb="Bruegel đặt người thường to lớn ở tiền cảnh, đó là điều mới mẻ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về bố cục", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng Icarus to bằng người cày, rơi ngay giữa tranh. Bạn thấy bức tranh khác đi thế nào?", [
   ("Kịch tính hơn", "Bạn thấy kịch tính hơn.", None),
   ("Mất ý nghĩa", "Bạn thấy mất đi ý nghĩa sâu.", None),
   ("Bình thường hơn", "Bạn thấy bình thường hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại góc nhỏ bên phải nhé.", None),
 ], fb="Chính sự nhỏ bé của Icarus làm bức tranh đáng nhớ.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Mặt trời lặn", "Bạn thấy mặt trời lặn sáng nhất.", q("Q2E.3_A")),
   ("Mặt biển xanh", "Bạn thấy mặt biển xanh sáng nhất.", q("Q2E.3_C")),
   ("Áo đỏ", "Bạn thấy chiếc áo đỏ nổi nhất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh chiều tà trải trên cả vùng biển.", _light_entry=True),
 "Q2E.3_A": Q("Mặt trời đang lặn ở chân trời, ánh vàng trải trên mặt biển. Bạn thấy ánh chiều tà gợi gì?", [
   ("Một ngày sắp hết", "Bạn thấy một ngày sắp hết.", None),
   ("Một kết thúc", "Bạn thấy như một kết thúc.", None),
   ("Bình yên", "Bạn thấy bình yên.", None),
 ], fb="Mặt trời Icarus muốn bay tới lại đang lặn ở tận chân trời.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Áo đỏ nổi bật giữa xanh lá và xanh biển. Bạn thấy màu đỏ ấy kéo mắt mình đến đâu?", [
   ("Đến người cày", "Bạn thấy nó kéo mắt đến người cày.", None),
   ("Khỏi Icarus", "Bạn thấy nó kéo mắt khỏi Icarus.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử tìm màu đỏ đầu tiên mắt mình gặp nhé.", None),
 ], fb="Màu đỏ đặt người cày làm điểm nhìn đầu tiên.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Mặt biển xanh lục trong và yên. Bạn thấy mặt nước ấy có biết chuyện gì vừa xảy ra không?", [
   ("Không, vẫn yên", "Bạn thấy nó vẫn yên như không có gì.", None),
   ("Có, ở một góc", "Bạn thấy chỉ một góc nước sủi bọt.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm chỗ nước gợn sóng nhé.", None),
 ], fb="Biển lặng lẽ nuốt Icarus, chỉ để lại vài gợn sóng.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to góc dưới bên phải rồi đó: một người câu cá áo trắng ngồi trên bờ đá, quay lưng lại, tay cầm cần câu chĩa ra mặt nước tối. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Người gần nhất cũng không thấy", "Bạn thấy ngay người gần nhất cũng không thấy Icarus.", None),
   ("Sự kiên nhẫn", "Bạn thấy sự kiên nhẫn của người câu cá.", None),
   ("Một người nữa thờ ơ", "Bạn thấy thêm một người nữa thờ ơ.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc dưới cùng bên phải nhé.", None),
 ], fb="Người câu cá ngồi ngay gần, mải nhìn cần câu.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về người câu cá", "C6")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người cày to nhất tranh, Icarus nhỏ nhất. Bạn thấy họa sĩ cân hai người ấy thế nào?",
   "Nếu người cày quay mặt ra biển, bạn nghĩ câu chuyện có khác đi không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người chăn cừu nhìn lên trời, Icarus đã ở dưới nước. Bạn thấy hai hướng nhìn ấy nói gì?",
   "Nếu người chăn cừu nhìn xuống biển, bạn nghĩ anh sẽ làm gì?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Con tàu đi ngay cạnh chỗ Icarus rơi. Bạn thấy sự gần mà xa ấy thế nào?",
   "Nếu con tàu dừng lại, bạn nghĩ bức tranh có còn nói về sự thờ ơ không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Người cày cúi xuống, người chăn cừu ngẩng lên, nhưng không ai thấy Icarus. Bạn thấy điều đó trớ trêu thế nào?",
   "Nếu cả hai cùng nhìn ra biển, bạn nghĩ họ có thấy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Áo đỏ của người cày là điểm mắt dừng đầu tiên. Bạn thấy màu sắc đã dẫn mắt mình xa khỏi Icarus thế nào?",
   "Nếu người cày mặc áo xám, bạn có tìm ra Icarus nhanh hơn không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Con tàu căng buồm hướng ra chân trời có mặt trời lặn. Bạn thấy bố cục kéo mọi thứ đi về đâu?",
   "Nếu không có mặt trời lặn, bạn nghĩ bức tranh có còn nhắc tới tham vọng của Icarus không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Bình yên", "Bạn thấy sự bình yên.", q("Q3A.2_A")),
   ("Trớ trêu", "Bạn thấy sự trớ trêu.", q("Q3A.2_B")),
   ("Buồn lặng", "Bạn thấy một nỗi buồn lặng.", q("Q3A.2_C")),
   ("Thờ ơ", "Bạn thấy sự thờ ơ.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy bình yên, trớ trêu, buồn lặng cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự bình yên hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người cày", "Bạn thấy nó ở người cày.", None),
   ("Ở mặt biển", "Bạn thấy nó ở mặt biển.", None),
   ("Ở ánh chiều", "Bạn thấy nó ở ánh chiều.", None),
 ], fb="Brecht khen Bruegel 'không để thảm họa làm thay đổi cảnh thanh bình'.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự trớ trêu ấy làm bạn cảm thấy thế nào?", [
   ("Muốn cười", "Bạn thấy muốn cười.", None),
   ("Chua xót", "Bạn thấy chua xót.", None),
   ("Tò mò", "Bạn tò mò họa sĩ muốn nói gì.", None),
 ], fb="Bi kịch lớn được kể bằng một chi tiết nhỏ.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự trớ trêu rõ hơn. Đó là chi tiết nào?", [
   ("Mặt trời ở xa", "Bạn chọn mặt trời ở tận chân trời.", q("Q3A.4")),
   ("Người chăn cừu nhìn sai hướng", "Bạn chọn người chăn cừu nhìn sai hướng.", q("Q3A.4")),
   ("Không ai thấy Icarus", "Bạn chọn việc không ai thấy Icarus; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Nỗi buồn lặng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở đôi chân trên nước", "Bạn thấy nó ở đôi chân trên nước.", None),
   ("Ở lông chim rơi", "Bạn thấy nó ở những chiếc lông chim rơi.", None),
   ("Ở mặt trời lặn", "Bạn thấy nó ở mặt trời lặn.", None),
 ], fb="Nỗi buồn ở đây không ồn ào, chỉ lặng lẽ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự thờ ơ ấy đến từ đâu, theo bạn?", [
   ("Từ người cày", "Bạn thấy nó từ người cày.", None),
   ("Từ con tàu", "Bạn thấy nó từ con tàu đi tiếp.", None),
   ("Từ cả thế giới", "Bạn thấy nó từ cả thế giới trong tranh.", None),
 ], fb="Câu tục ngữ cổ nói: 'Và người nông dân vẫn cứ cày...'.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ người cày tới Icarus, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ yên ả đến bi kịch", "Bạn thấy từ yên ả đến bi kịch.", None),
   ("Từ lớn đến nhỏ", "Bạn thấy từ cái lớn đến cái nhỏ.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ áo đỏ tới đôi chân nhé.", None),
 ], fb="Đường đi của mắt cũng là đường đi của câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Icarus", "Bạn muốn nhìn lại Icarus, mình cùng quay về góc nước nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Đau khổ không ai hay", "Bạn chọn nghĩ về cuộc sống vẫn tiếp diễn quanh một bi kịch.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Chuyện Icarus thường được kể để cảnh báo tham vọng quá mức. Theo bạn, bức tranh này nhấn vào điều gì hơn?", [
   ("Tham vọng bị phạt", "Bạn thấy nó nhấn vào tham vọng bị phạt.", None),
   ("Sự thờ ơ của mọi người", "Bạn thấy nó nhấn vào sự thờ ơ của mọi người.", None),
   ("Cả hai", "Bạn thấy nó nhấn vào cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Người lao động khiêm tốn ở tiền cảnh làm bài học về tham vọng càng rõ.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C7")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng sẽ đi tìm Icarus.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng gặp nạn mà không ai giúp sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý người cày, người để ý con tàu, người để ý mặt trời.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Trong cả bức tranh, có lẽ chỉ người xem là thấy được Icarus. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như nhân chứng duy nhất", "Bạn thấy mình như nhân chứng duy nhất.", q("Q3B.2_A")),
   ("Như người cũng bỏ lỡ", "Bạn thấy mình cũng suýt bỏ lỡ.", q("Q3B.2_B")),
   ("Như người đứng trên đồi", "Bạn thấy mình như đứng trên đồi cùng người chăn cừu.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là nhân chứng duy nhất, bạn thấy mình có trách nhiệm gì không?", [
   ("Có, phải nhớ", "Bạn thấy mình phải nhớ đến Icarus.", None),
   ("Có, phải kể lại", "Bạn thấy mình phải kể lại.", None),
   ("Không làm được gì", "Bạn thấy mình không làm được gì.", None),
 ], fb="Người xem là người duy nhất có thể nhớ đến cú rơi ấy.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Lần đầu nhìn, bạn có thấy Icarus ngay không?", [
   ("Có, thấy ngay", "Bạn thấy ngay.", None),
   ("Không, mất một lúc", "Bạn mất một lúc mới thấy.", None),
   ("Chỉ thấy khi được chỉ", "Bạn chỉ thấy khi được chỉ.", None),
 ], fb="Bức tranh thử xem người xem có giống những người trong tranh không.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Từ trên đồi, bạn thấy cả biển, cả thành phố, cả con tàu. Bạn thấy chỗ đứng ấy cho mình điều gì?", [
   ("Thấy hết mọi thứ", "Bạn thấy mình nhìn được hết mọi thứ.", None),
   ("Xa mọi thứ", "Bạn thấy mình xa mọi thứ.", None),
   ("Bình thản", "Bạn thấy mình bình thản.", None),
 ], fb="Nhìn từ trên cao, người xem thấy được điều người trong tranh không thấy.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con chim đậu trên cành gần Icarus quay sang nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Cậu ấy bay giỏi lắm", "Bạn nghe nó khen Icarus bay giỏi.", None),
   ("Lẽ ra phải hỏi chim", "Bạn nghe nó trêu: lẽ ra phải hỏi chim cách bay.", None),
   ("Mình không đoán được", "Một con chim thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Hai nhà thơ nổi tiếng đã viết thơ về bức tranh: một người gọi cú rơi là 'thất bại không quan trọng', một người nhắc tới 'tiếng tõm không ai để ý'. Bạn thấy họ hiểu bức tranh thế nào?", [
   ("Rất đúng", "Bạn thấy họ hiểu rất đúng.", None),
   ("Hơi buồn", "Bạn thấy cách hiểu ấy hơi buồn.", None),
   ("Mình hiểu khác", "Bạn hiểu bức tranh khác họ.", None),
 ], fb="Bức tranh đã trở thành một bài thơ cho nhiều thế hệ.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bài thơ nào nói về bức tranh", "C9")),
}

B3C = {
 "Q3C.1": Q("Một người rơi xuống biển, còn cả thế giới vẫn cày ruộng, chăn cừu, ra khơi. Bạn thấy nỗi đau và sự thờ ơ gặp nhau ở đây thế nào?", [
   ("Cuộc sống phải tiếp diễn", "Bạn thấy cuộc sống phải tiếp diễn.", q("Q3C.2_A")),
   ("Con người vô tâm", "Bạn thấy con người vô tâm.", q("Q3C.2_B")),
   ("Họ không biết thôi", "Bạn thấy họ chỉ không biết.", q("Q3C.2_C")),
 ], fb="Bức tranh có thể nói về sự dửng dưng của con người trước đau khổ.",
    **trig("Người dùng hỏi vì sao không ai để ý Icarus", "C7")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn gặp chuyện buồn mà mọi người quanh mình vẫn sống bình thường. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra mình cũng từng là Icarus.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn bốn trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, mỗi ngày mình lướt qua bao nhiêu tin buồn mà vẫn tiếp tục việc của mình. Bạn thấy mình có giống người cày không?", [
   ("Có", "Bạn thấy mình có giống.", None),
   ("Đôi khi", "Bạn thấy đôi khi giống.", None),
   ("Không", "Bạn thấy mình không giống.", None),
 ], fb="Câu hỏi về sự thờ ơ vẫn còn nguyên với thời mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có thể người trong tranh không vô tâm, chỉ là không thấy. Bạn thấy không thấy và không muốn thấy khác nhau thế nào?", [
   ("Khác nhiều", "Bạn thấy khác nhiều.", None),
   ("Gần giống nhau", "Bạn thấy gần giống nhau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là câu hỏi khó.", None),
 ], fb="Trong thơ Ovid họ kinh ngạc; trong tranh, họ không nhìn.", d=q("Q3C.6"),
    **trig("Người dùng hỏi những người trong tranh là ai", "C6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về nỗi đau và sự thờ ơ. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về nỗi đau và sự thờ ơ. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó buồn hơn", "Bạn thấy bức tranh buồn hơn vẻ bình yên bên ngoài.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người cày", "Bạn muốn nhìn lại người cày, mình cùng quay về tiền cảnh nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh ở đâu, lớn cỡ nào?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Có phải Bruegel vẽ?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Câu chuyện Icarus?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Vì sao không ai nhìn?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Vì sao người cày to vậy?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Những bài thơ?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Con tàu và phối cảnh?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Tranh ở Brussels, bảo tàng mua năm 1912; một bản khác trên gỗ ở Bảo tàng van Buuren, vẫn còn Daedalus đang bay. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, muốn so hai bản", "Bạn muốn so hai bản tranh.", S4),
   ("Có, thấy nó bí ẩn hơn", "Bạn thấy bức tranh bí ẩn hơn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Một bức tranh có hai phiên bản kể hai câu chuyện hơi khác."),
 "Q3D.2_B": Q("Có thể đây là bản chép từ bản gốc đã mất; xét nghiệm carbon và phân tích lớp màu cho kết quả trái ngược. Bạn thấy bức tranh có kém đi nếu không phải Bruegel tự vẽ không?", [
   ("Không, vẫn hay", "Bạn thấy bức tranh vẫn hay.", S4),
   ("Có, một chút", "Bạn thấy kém đi một chút.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là câu hỏi các chuyên gia vẫn tranh luận.", S4),
 ], fb="Bố cục chắc chắn là của Bruegel, người vẽ thì chưa chắc."),
 "Q3D.2_C": Q("Icarus bay bằng cánh lông chim gắn sáp, bay quá gần mặt trời và rơi; nhưng mặt trời trong tranh ở tận chân trời. Bạn có muốn nhìn lại Icarus không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc nước nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Trong thơ Ovid, người cày, người chăn cừu, người câu cá kinh ngạc; trong tranh thì không. Tục ngữ nói: 'Và người nông dân vẫn cứ cày...'. Bạn có muốn nhìn lại người cày không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về người cày nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Bức tranh đổi lời thơ thành một câu hỏi về sự thờ ơ."),
 "Q3D.2_E": Q("Đặt người nông dân to lớn ở tiền cảnh, thần thoại ở góc: một sự đảo ngược táo bạo thời ấy. Bạn thấy điều đó thế nào?", [
   ("Táo bạo", "Bạn thấy rất táo bạo.", None),
   ("Hiện đại", "Bạn thấy rất hiện đại.", None),
   ("Tự nhiên", "Bạn thấy tự nhiên, đời thường quan trọng hơn.", None),
 ], fb="Đề tài 'thấp' được đặt lên trước đề tài 'cao'.", d=S4),
 "Q3D.2_F": Q("Auden, William Carlos Williams đều viết thơ về bức tranh; Brecht khen nó không để thảm họa phá cảnh thanh bình. Bạn thấy lời nào hay nhất?", [
   ("Thất bại không quan trọng", "Bạn thấy 'thất bại không quan trọng' hay nhất.", S4),
   ("Tiếng tõm không ai để ý", "Bạn thấy 'tiếng tõm không ai để ý' hay nhất.", S4),
   ("Cảnh thanh bình không đổi", "Bạn thấy lời của Brecht hay nhất.", S4),
 ], fb="Bức tranh sống tiếp trong thơ."),
 "Q3D.2_G": Q("Phối cảnh con tàu và các nhân vật không hoàn toàn khớp, nhưng có thể làm bố cục mạnh hơn. Bạn có muốn nhìn lại con tàu không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về con tàu nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một chút lệch có thể làm bức tranh đáng nhớ hơn."),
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
   ("Qua mắt Icarus", "Bạn nhìn từ dưới nước: cả thế giới quay lưng.", None),
   ("Qua mắt Daedalus", "Bạn nhìn từ trên trời: tìm con giữa biển rộng.", None),
   ("Qua mắt người cày", "Bạn nhìn từ luống đất: một ngày làm việc như mọi ngày.", None),
   ("Qua mắt thủy thủ", "Bạn nhìn từ cột buồm: gió đẹp, đường xa.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước đôi chân nhỏ bé ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã tìm ra Icarus: chỉ còn đôi chân quẫy trên mặt nước, vài chiếc lông chim rơi quanh.",
  "Bạn đã để ý người cày áo đỏ cúi nhìn luống đất, quay lưng với biển.",
  "Bạn nhớ người chăn cừu ngước nhìn trời, đàn cừu và con chó quanh chân.",
  "Bạn đã nhìn con tàu căng buồm đi ngay cạnh chỗ Icarus rơi mà không dừng.",
  "Bạn nhớ mặt trời lặn ở tận chân trời và người câu cá ngồi quay lưng ở góc.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
