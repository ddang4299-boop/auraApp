"""Kịch bản Socratic: Lễ rửa tội của Chúa Kitô (Verrocchio và Leonardo). Chạy: python content/paintings/baptism-of-christ/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Baptism of Christ (Verrocchio and Leonardo)"
BRIEF = {
 "title_vi": "Lễ rửa tội của Chúa Kitô", "artist_vi": "Andrea del Verrocchio và Leonardo da Vinci", "painting_type": "figure",
 "figure_terms": "Chúa Giêsu, thánh Gioan và hai thiên thần",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Hai thiên thần", "short": "Hai thiên thần",
   "keywords": ["thiên thần", "leonardo", "quay nghiêng", "cầm áo", "tóc xoăn", "góc trái"]},
  {"id": "BRANCH_2B", "title": "Chúa Giêsu dưới dòng sông", "short": "Chúa Giêsu",
   "keywords": ["chúa giêsu", "gương mặt", "chắp tay", "cầu nguyện", "dòng sông", "chân trần"]},
  {"id": "BRANCH_2C", "title": "Thánh Gioan Tẩy Giả", "short": "Thánh Gioan",
   "keywords": ["gioan", "chiếc bát", "rót nước", "cây gậy", "thánh giá", "cuộn giấy", "ecce"]},
  {"id": "BRANCH_2D", "title": "Bầu trời mở ra", "short": "Bầu trời",
   "keywords": ["bàn tay", "chim bồ câu", "tia sáng", "trên trời", "chim săn mồi", "cây cọ"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự thành kính, tĩnh lặng và dịu dàng"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng bên bờ sông, ngang với hai thiên thần"},
                 "BRANCH_3C": {"title": "Thầy và trò", "focus": "một bức tranh có nhiều bàn tay, thầy và học trò cùng vẽ"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "uffizi", "verrocchio", "leonardo"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Bức tranh xong khoảng năm 1475 trong xưởng của họa sĩ Phục Hưng Ý Andrea del Verrocchio, thường được cho là của ông và học trò Leonardo da Vinci; một số nhà nghiên cứu còn thấy bàn tay của các thành viên khác trong xưởng. Tranh ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Cảnh rửa tội", "source": W, "keywords": ["cảnh gì", "rửa tội", "sông giođan", "phúc âm"],
   "trigger_condition": "Hỏi bức tranh vẽ cảnh gì",
   "content": "Tranh vẽ cảnh thánh Gioan Tẩy Giả làm phép rửa cho Chúa Giêsu bên bờ sông Giođan, như được kể trong các sách Phúc Âm Mátthêu, Máccô và Luca. Chúa Giêsu chân trần dưới sông, chắp tay cầu nguyện; Gioan cũng chân trần, mặc áo choàng, có hào quang, rót nước sông lên đầu Chúa và cầm cây gậy có thánh giá vàng."},
  {"code": "C3", "topic": "Hai thiên thần và cây cọ", "source": W, "keywords": ["hai thiên thần", "cầm áo", "cây cọ", "chắp tay"],
   "trigger_condition": "Hỏi về hai thiên thần, cây cọ",
   "content": "Hai thiên thần quỳ bên bờ, một người cầm áo của Chúa Giêsu, người kia chắp tay; phía sau họ là cây cọ, biểu tượng của sự cứu rỗi và sự sống."},
  {"code": "C4", "topic": "Thiên thần của Leonardo", "source": W, "keywords": ["leonardo vẽ", "thiên thần bên trái", "học trò", "phong cảnh", "sơn dầu"],
   "trigger_condition": "Hỏi Leonardo vẽ phần nào",
   "content": "Thiên thần bên trái được ghi nhận là do Leonardo trẻ vẽ, điều này nổi tiếng đến mức giá trị của cả bức tranh trong sự nghiệp Verrocchio thường bị bỏ quên. Các nhà phê bình ngày nay cũng cho rằng phần lớn phong cảnh phía sau là của Leonardo, vì nó được vẽ bằng sơn dầu như thiên thần, còn phần còn lại vẽ bằng tempera."},
  {"code": "C5", "topic": "Câu chuyện Verrocchio bỏ vẽ", "source": W, "certainty": "contested", "keywords": ["bỏ vẽ", "vasari", "verrocchio thôi vẽ", "ngỡ ngàng"],
   "trigger_condition": "Hỏi vì sao Verrocchio bỏ vẽ",
   "content": "Theo Giorgio Vasari, thiên thần và cách dùng màu của Leonardo ấn tượng đến mức Verrocchio bỏ không vẽ tranh nữa. Vasari không quen biết Leonardo nên không rõ chuyện này có thật không, dù việc vẽ tranh của Verrocchio dường như dừng lại khá đột ngột."},
  {"code": "C6", "topic": "Thiên thần thứ hai", "source": W, "certainty": "contested", "keywords": ["thiên thần thứ hai", "cân bằng", "wallace", "thêm vào"],
   "trigger_condition": "Hỏi thiên thần bên phải do ai vẽ",
   "content": "Nhà nghiên cứu William E. Wallace cho rằng sau khi Leonardo vẽ thiên thần thứ nhất, Verrocchio đã thêm thiên thần thứ hai bên cạnh để cân bằng lại bố cục, nhờ 'con mắt tinh' của ông. Hầu hết tranh Ý thế kỷ 14–15 về đề tài này có từ hai thiên thần trở lên."},
  {"code": "C7", "topic": "Cuộn giấy ECCE AGNIUS", "source": W, "keywords": ["cuộn giấy", "chữ latin", "ecce agnius", "chiên thiên chúa"],
   "trigger_condition": "Hỏi chữ trên cuộn giấy nghĩa là gì",
   "content": "Cuộn giấy bên tay trái Gioan có hai chữ Latin 'ECCE AGNIUS', nhắc câu trong Phúc Âm Gioan 1:29 (bản Vulgata): 'Ecce agnus Dei, qui tollit peccata mundi' — 'Đây là Chiên Thiên Chúa, Đấng xóa tội trần gian'."},
  {"code": "C8", "topic": "Bầu trời mở ra", "source": W, "keywords": ["bàn tay", "chim bồ câu", "tia sáng", "chúa thánh thần", "chim săn mồi"],
   "trigger_condition": "Hỏi những gì trên trời",
   "content": "Trên đỉnh tranh, đôi bàn tay Thiên Chúa hiện ra khi trời mở. Chim bồ câu và những tia nắng tượng trưng cho Chúa Thánh Thần chiếu xuống, cho thấy bản tính thần linh của Chúa Giêsu. Còn có một con chim săn mồi mắt sáng sà xuống trên đầu Gioan, bay vào hàng cây phía sau."},
  {"code": "C9", "topic": "Xưởng Verrocchio", "source": W, "keywords": ["xưởng", "học trò", "botticelli", "perugino", "điêu khắc"],
   "trigger_condition": "Hỏi về Verrocchio và xưởng của ông",
   "content": "Verrocchio là nhà điêu khắc, thợ kim hoàn, họa sĩ, điều hành một xưởng lớn ở Florence. Ông dạy học trò giải phẫu bề mặt, vẽ, cơ khí, điêu khắc, vẽ nếp áo, sáng tối, cả địa lý và thơ ca. Ông thường dành những vùng trong tác phẩm cho học trò vẽ. Học trò và cộng sự của ông có Botticelli, Perugino, Lorenzo di Credi và Leonardo."},
  {"code": "C10", "topic": "Lịch sử bức tranh", "source": W, "keywords": ["đặt vẽ", "san salvi", "don simone", "1468", "hành trình"],
   "trigger_condition": "Hỏi ai đặt vẽ, bức tranh đã qua những đâu",
   "content": "Theo Antonio Billi (1515), tranh được Don Simone, anh em của Verrocchio, người đứng đầu nhà thờ tu viện San Salvi, đặt vẽ khoảng năm 1468. Phân tích kỹ thuật gần đây cho thấy Verrocchio bắt đầu khoảng 1468, để đó vài năm, rồi Leonardo vẽ lại một số phần trong những năm 1470. Tranh về Viện Hàn lâm năm 1810 rồi chuyển sang Uffizi."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Leonardo vẽ phần nào?",
                     "Chữ trên cuộn giấy nghĩa là gì?", "Vì sao Verrocchio bỏ vẽ?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: Chúa Giêsu đứng dưới sông, thánh Gioan rót nước, hai thiên thần quỳ góc trái, và bầu trời mở ra phía trên. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Thành kính", "Bạn cảm được sự thành kính: ai cũng cúi đầu hoặc chắp tay.", q("Q1.1_A")),
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng của một nghi lễ bên bờ sông.", q("Q1.1_B")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng, nhất là ở hai thiên thần.", q("Q1.1_C")),
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm của một khoảnh khắc thiêng liêng.", q("Q1.1_D")),
   ("Có gì đó không đều", "Bạn thấy các phần trong tranh như được vẽ bởi những bàn tay khác nhau.", q("Q1.1_E")),
   ("Rộng mở", "Bạn thấy không gian rộng mở: trời cao, thung lũng xa.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự thành kính trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Hai tay chắp", "Bạn thấy sự thành kính ở đôi tay chắp của Chúa Giêsu.", b("BRANCH_2B")),
   ("Thiên thần nhìn lên", "Bạn thấy thiên thần ngước nhìn với vẻ kính cẩn.", b("BRANCH_2A")),
   ("Chiếc bát rót nước", "Bạn thấy Gioan rót nước một cách trang trọng.", b("BRANCH_2C")),
   ("Tia sáng vàng", "Bạn thấy những tia sáng vàng từ trời tỏa xuống.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem sự thành kính ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tĩnh lặng thường nằm ở những thứ không chuyển động. Bạn thấy nó rõ nhất ở đâu?", [
   ("Mặt nước phẳng", "Bạn thấy sự tĩnh lặng ở dòng sông phẳng dưới chân.", b("BRANCH_2B")),
   ("Phong cảnh xa mờ", "Bạn thấy thung lũng xa mờ trong làn hơi xanh.", b("BRANCH_2E"), CL),
   ("Hai thiên thần quỳ", "Bạn thấy hai thiên thần quỳ yên lặng.", b("BRANCH_2A")),
   ("Chim bồ câu", "Bạn thấy chim bồ câu sải cánh đứng yên trên trời.", b("BRANCH_2D")),
 ], fb="Mình cùng đi tìm nơi sự tĩnh lặng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự dịu dàng thường hiện qua gương mặt và ánh sáng. Bạn thấy nó ở đâu?", [
   ("Mái tóc xoăn", "Bạn để ý mái tóc xoăn mềm của thiên thần bên trái.", b("BRANCH_2A")),
   ("Gương mặt cúi xuống", "Bạn thấy gương mặt Chúa Giêsu cúi xuống hiền hòa.", b("BRANCH_2B")),
   ("Phong cảnh xa mờ", "Bạn thấy phong cảnh mềm như sương.", b("BRANCH_2E"), CL),
   ("Đôi bàn tay trên trời", "Bạn thấy đôi bàn tay mở ra từ trời.", b("BRANCH_2D")),
 ], fb="Mình cùng xem sự dịu dàng ấy nằm ở đâu nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự trang nghiêm có thể đến từ cách sắp xếp. Bạn thấy nó ở đâu?", [
   ("Cây gậy có thánh giá", "Bạn thấy cây gậy có thánh giá vàng của Gioan.", b("BRANCH_2C")),
   ("Chúa Giêsu đứng giữa", "Bạn thấy Chúa Giêsu đứng thẳng ở chính giữa.", b("BRANCH_2B")),
   ("Tia sáng vàng", "Bạn thấy những tia sáng vàng đối xứng trên trời.", b("BRANCH_2D")),
   ("Bố cục cân đối", "Bạn thấy bố cục cân đối hai bên.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng lên thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Bạn để ý các phần như được vẽ khác nhau. Bạn thấy khác biệt rõ nhất ở đâu?", [
   ("Hai thiên thần", "Bạn thấy hai thiên thần như do hai người vẽ.", b("BRANCH_2A")),
   ("Phong cảnh xa mờ", "Bạn thấy phong cảnh phía sau mềm hơn hẳn phần còn lại.", b("BRANCH_2E"), CL),
   ("Thân hình Gioan", "Bạn thấy Gioan được vẽ cứng, gân guốc hơn.", b("BRANCH_2C")),
   ("Cây cọ", "Bạn thấy cây cọ trông như hình trang trí.", b("BRANCH_2D")),
 ], fb="Con mắt của bạn rất tinh: bức tranh đúng là có nhiều bàn tay.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự rộng mở hiện ra ở đâu rõ nhất với bạn?", [
   ("Bầu trời mở ra", "Bạn thấy bầu trời như mở ra phía trên.", b("BRANCH_2D")),
   ("Phong cảnh xa mờ", "Bạn thấy thung lũng, dòng sông trải xa.", b("BRANCH_2E"), CL),
   ("Dòng sông", "Bạn thấy dòng sông chảy từ xa về chân Chúa Giêsu.", b("BRANCH_2B")),
   ("Cánh tay giơ cao", "Bạn thấy cánh tay Gioan giơ cao như mở không gian lên trời.", b("BRANCH_2C")),
 ], fb="Mình cùng xem không gian ấy được mở ra thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Hai thiên thần", "Bạn chọn góc trái, mình cùng nhìn hai thiên thần nhé.", b("BRANCH_2A")),
   ("Chúa Giêsu", "Bạn chọn giữa tranh, mình cùng nhìn Chúa Giêsu dưới dòng sông nhé.", b("BRANCH_2B")),
   ("Thánh Gioan", "Bạn chọn bên phải, mình cùng nhìn thánh Gioan nhé.", b("BRANCH_2C")),
   ("Bầu trời", "Bạn chọn phía trên, mình cùng nhìn những gì từ trời đi xuống nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn phong cảnh và cách bức tranh được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn hai thiên thần ở góc trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mái tóc xoăn", "Bạn để ý mái tóc xoăn vàng của thiên thần bên trái.", q("Q2A.2_A")),
   ("Thiên thần nhìn lên", "Bạn để ý thiên thần bên phải ngước mắt nhìn lên.", q("Q2A.2_A")),
   ("Tấm áo trên tay", "Bạn để ý thiên thần bên trái cầm tấm áo của Chúa.", q("Q2A.2_B")),
   ("Áo choàng xanh", "Bạn để ý áo choàng xanh rủ xuống đất.", q("Q2A.2_C")),
 ], fb="Hai thiên thần là phần nổi tiếng nhất của bức tranh."),
 "Q2A.2_A": Q("Mình đã phóng to hai thiên thần trên màn hình rồi đó: thiên thần bên trái quay nghiêng, tóc xoăn mềm; thiên thần bên phải nhìn lên. Bạn thấy hai gương mặt ấy khác nhau thế nào?", [
   ("Bên trái mềm mại hơn", "Bạn thấy thiên thần bên trái mềm mại, sống động hơn.", None),
   ("Bên phải rõ nét hơn", "Bạn thấy thiên thần bên phải rõ nét, đơn giản hơn.", None),
   ("Gần giống nhau", "Bạn thấy hai thiên thần gần giống nhau.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn mái tóc của hai người nhé.", None),
 ], fb="Hai gương mặt cạnh nhau là cơ hội hiếm để so sánh hai bàn tay vẽ.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Thiên thần bên trái được ghi nhận là do Leonardo trẻ vẽ. Biết vậy, bạn nhìn thiên thần ấy khác đi không?", [
   ("Có, thấy đẹp hơn", "Bạn thấy thiên thần đẹp hơn khi biết là của Leonardo.", None),
   ("Có, thấy rõ sự khác", "Bạn thấy rõ hơn sự khác biệt với thiên thần bên cạnh.", None),
   ("Không khác", "Bạn thấy thiên thần vẫn như vậy, dù ai vẽ.", None),
 ], fb="Biết người vẽ có thể đổi cách mình nhìn, và điều đó đáng để tự hỏi.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi Leonardo vẽ phần nào", "C4")),
 "Q2A.4_A": Q("Theo Vasari, thiên thần ấy đẹp đến mức Verrocchio bỏ không vẽ nữa. Bạn nghĩ câu chuyện ấy có thật không?", [
   ("Có thể thật", "Bạn nghĩ có thể thật, thiên thần quá đẹp.", None),
   ("Có lẽ là chuyện thêu dệt", "Bạn nghĩ đó là chuyện kể cho hay.", None),
   ("Mình không chắc", "Không chắc cũng đúng thôi, Vasari không quen biết Leonardo.", None),
 ], fb="Câu chuyện chưa chắc có thật, dù Verrocchio quả thật vẽ ít đi.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi vì sao Verrocchio bỏ vẽ", "C5")),
 "Q2A.2_B": Q("Thiên thần bên trái quỳ, cầm tấm áo của Chúa Giêsu trên tay. Bạn thấy cử chỉ ấy thế nào?", [
   ("Chu đáo", "Bạn thấy thiên thần chu đáo chờ Chúa lên bờ.", None),
   ("Kính cẩn", "Bạn thấy thiên thần cầm áo một cách kính cẩn.", None),
   ("Bình thường", "Bạn thấy đó là việc phụ giúp bình thường.", None),
 ], fb="Một thiên thần cầm áo, một thiên thần chắp tay.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi hai thiên thần làm gì", "C3")),
 "Q2A.3_B": Q("Có ý kiến cho rằng Verrocchio thêm thiên thần thứ hai để cân bằng bố cục. Nếu chỉ có một thiên thần, bạn nghĩ góc trái sẽ thế nào?", [
   ("Trống trải", "Bạn thấy góc trái sẽ trống.", None),
   ("Lệch", "Bạn thấy bức tranh sẽ lệch sang phải.", None),
   ("Vẫn ổn", "Bạn thấy một thiên thần vẫn đủ.", None),
 ], fb="Thêm một nhân vật có thể là để giữ thăng bằng.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi thiên thần thứ hai", "C6")),
 "Q2A.2_C": Q("Áo choàng xanh của thiên thần bên trái rủ xuống đất thành những nếp lớn. Bạn thấy nó thế nào?", [
   ("Mềm và nặng", "Bạn thấy vải mềm mà có sức nặng.", None),
   ("Như sóng", "Bạn thấy nếp áo như những con sóng.", None),
   ("Rực rỡ", "Bạn thấy màu xanh nổi bật ở góc tranh.", None),
 ], fb="Vẽ nếp áo là bài tập học trò được luyện nhiều trong xưởng Verrocchio.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi về xưởng Verrocchio", "C9")),
 "Q2A.3_C": Q("Nếu hai thiên thần đứng thay vì quỳ, bạn nghĩ cảm giác của góc trái sẽ khác đi ra sao?", [
   ("Bớt kính cẩn", "Bạn thấy sẽ bớt vẻ kính cẩn.", None),
   ("Che mất phong cảnh", "Bạn thấy họ sẽ che phong cảnh phía sau.", None),
   ("Không khác mấy", "Bạn thấy họ vẫn là thiên thần dịu dàng.", None),
 ], fb="Tư thế quỳ hạ thấp góc trái, để mắt nhìn lên Chúa.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn Chúa Giêsu ở giữa tranh nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt cúi xuống", "Bạn để ý gương mặt cúi xuống, mắt nhìn xuống.", q("Q2B.2_A")),
   ("Hai tay chắp", "Bạn để ý đôi tay chắp trước ngực.", q("Q2B.2_B")),
   ("Đôi chân dưới nước", "Bạn để ý đôi chân trần đứng trong dòng nước.", q("Q2B.2_C")),
   ("Tấm vải sọc", "Bạn để ý tấm vải sọc đỏ quấn ngang hông.", q("Q2B.2_C")),
 ], fb="Chúa Giêsu đứng ở trung tâm, khiêm nhường giữa dòng sông."),
 "Q2B.2_A": Q("Mình đã phóng to gương mặt Chúa Giêsu trên màn hình rồi đó: ngài cúi xuống, nước từ chiếc bát rót lên đầu. Gương mặt ấy cho bạn cảm giác gì?", [
   ("Khiêm nhường", "Bạn thấy sự khiêm nhường.", None),
   ("Tập trung", "Bạn thấy ngài tập trung cầu nguyện.", None),
   ("Buồn", "Bạn thấy một nỗi buồn nhẹ trên gương mặt.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đôi mắt nhé.", None),
 ], fb="Gương mặt cúi xuống là dấu hiệu của sự đón nhận.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Người được rửa tội cúi đầu trước người rửa tội. Bạn thấy sự sắp xếp ấy nói gì?", [
   ("Sự khiêm nhường", "Bạn thấy Chúa tự hạ mình.", None),
   ("Sự tin tưởng", "Bạn thấy sự tin tưởng giữa hai người.", None),
   ("Một nghi lễ", "Bạn thấy đó là tư thế của một nghi lễ.", None),
 ], fb="Cảnh này được kể trong các sách Phúc Âm.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi bức tranh vẽ cảnh gì", "C2")),
 "Q2B.4_A": Q("Nếu phải đặt cho khoảnh khắc ấy một cái tên, bạn chọn tên nào?", [
   ("Sự bắt đầu", "Bạn chọn \"sự bắt đầu\".", None),
   ("Nước và ánh sáng", "Bạn chọn \"nước và ánh sáng\".", None),
   ("Cúi đầu", "Bạn chọn \"cúi đầu\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho khoảnh khắc là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn đôi tay chắp trước ngực, ngón tay thon dài. Đôi tay ấy cho bạn cảm giác gì?", [
   ("Cầu nguyện", "Bạn thấy một lời cầu nguyện lặng lẽ.", None),
   ("Bình an", "Bạn thấy sự bình an.", None),
   ("Mảnh mai", "Bạn thấy đôi tay mảnh mai, dịu dàng.", None),
 ], fb="Đôi tay chắp là điểm nhấn giữa thân hình.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Có ý kiến cho rằng Leonardo cũng chỉnh sửa một phần thân thể Chúa. Bạn thấy thân hình ở đây được vẽ thế nào?", [
   ("Mềm và thật", "Bạn thấy da thịt mềm, rất thật.", None),
   ("Gầy, gân guốc", "Bạn thấy thân hình gầy, xương rõ.", None),
   ("Như tượng", "Bạn thấy thân hình như tượng điêu khắc.", None),
 ], fb="Nhiều bàn tay có thể cùng nằm trên một nhân vật.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Đôi chân trần đứng trong dòng nước trong, tấm vải sọc quấn ngang hông. Bạn thấy chi tiết ấy gợi gì?", [
   ("Sự giản dị", "Bạn thấy sự giản dị, không có gì cầu kỳ.", None),
   ("Sự gần gũi với thiên nhiên", "Bạn thấy con người gần với dòng sông.", None),
   ("Sự thật", "Bạn thấy nước trong, chân thật như đời thường.", None),
 ], fb="Dòng nước dưới chân là nơi nghi lễ diễn ra.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Dòng sông từ thung lũng xa chảy về ngay dưới chân Chúa. Bạn thấy dòng sông nối gì với gì?", [
   ("Gần và xa", "Bạn thấy dòng sông nối tiền cảnh với phong cảnh xa.", None),
   ("Thiên nhiên và con người", "Bạn thấy thiên nhiên đưa nước đến cho nghi lễ.", None),
   ("Mình chưa để ý", "Không sao, bạn thử lần theo dòng nước từ xa về nhé.", None),
 ], fb="Dòng sông là đường dẫn mắt từ xa vào giữa tranh.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn thánh Gioan bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chiếc bát rót nước", "Bạn để ý cánh tay giơ cao cầm chiếc bát.", q("Q2C.2_B")),
   ("Cuộn giấy có chữ", "Bạn để ý cuộn giấy có chữ quấn quanh cây gậy.", q("Q2C.2_A")),
   ("Cây gậy có thánh giá", "Bạn để ý cây gậy dài có thánh giá vàng.", q("Q2C.2_A")),
   ("Thân hình gân guốc", "Bạn để ý thân hình gầy, gân guốc của Gioan.", q("Q2C.2_C")),
 ], fb="Thánh Gioan là người thực hiện nghi lễ."),
 "Q2C.2_A": Q("Mình đã phóng to cuộn giấy trên màn hình rồi đó: nó quấn quanh cây gậy, có hai chữ Latin 'ECCE AGNIUS'. Bạn đoán hai chữ ấy nói gì?", [
   ("Một lời giới thiệu", "Bạn đoán đó là lời giới thiệu Chúa Giêsu.", None),
   ("Tên của Gioan", "Bạn đoán đó là tên người cầm gậy.", None),
   ("Một lời cầu nguyện", "Bạn đoán đó là một lời cầu nguyện.", None),
   ("Mình không đoán được", "Không sao, mình kể ở câu sau nhé.", None),
 ], fb="Chữ viết trong tranh là một cách để nhân vật 'nói'.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Hai chữ ấy nhắc câu 'Đây là Chiên Thiên Chúa', lời Gioan nói khi thấy Chúa Giêsu. Biết vậy, bạn thấy cuộn giấy làm gì cho bức tranh?", [
   ("Như lời thoại", "Bạn thấy cuộn giấy như lời thoại của Gioan.", None),
   ("Giải thích cảnh", "Bạn thấy nó giúp người xem hiểu cảnh.", None),
   ("Trang trí", "Bạn thấy nó chủ yếu để trang trí.", None),
 ], fb="Người xem thời ấy đọc được câu Latin quen thuộc này.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi chữ trên cuộn giấy nghĩa là gì", "C7")),
 "Q2C.4_A": Q("Nếu cuộn giấy có thể nói thành tiếng, bạn nghĩ giọng Gioan sẽ thế nào?", [
   ("Trầm, chắc chắn", "Bạn nghe một giọng trầm, chắc chắn.", None),
   ("Nhẹ, thành kính", "Bạn nghe một giọng nhẹ, thành kính.", None),
   ("Mình không tưởng tượng được", "Không sao, có lẽ bức tranh muốn người xem tự đọc.", None),
 ], fb="Tưởng tượng giọng nói là cách đến gần nhân vật.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Bạn thử nhìn cánh tay Gioan giơ cao, nghiêng chiếc bát rót nước lên đầu Chúa. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Trang trọng", "Bạn thấy một cử chỉ trang trọng.", None),
   ("Dứt khoát", "Bạn thấy một cử chỉ dứt khoát.", None),
   ("Dịu dàng", "Bạn thấy nước được rót nhẹ nhàng.", None),
 ], fb="Cánh tay giơ cao nối Gioan với Chúa và với bầu trời.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi Gioan đang làm gì", "C2")),
 "Q2C.3_B": Q("Cánh tay Gioan, chiếc bát, đầu Chúa và tia sáng từ trời gần như thẳng hàng. Bạn thấy sự sắp xếp ấy làm gì?", [
   ("Nối trời và đất", "Bạn thấy nó nối trời với người.", None),
   ("Tạo tâm điểm", "Bạn thấy nó dồn mắt vào đầu Chúa.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn từ tia sáng xuống chiếc bát nhé.", None),
 ], fb="Một đường dọc nối trời, nước và người.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Gioan có thân hình gầy, gân guốc, gương mặt nghiêng nghiêm khắc. Bạn thấy ông khác Chúa Giêsu thế nào?", [
   ("Cứng rắn hơn", "Bạn thấy Gioan cứng rắn, Chúa mềm mại.", None),
   ("Già dặn hơn", "Bạn thấy Gioan như người từng trải.", None),
   ("Như một bức tượng", "Bạn thấy Gioan được vẽ như tượng điêu khắc.", None),
 ], fb="Verrocchio vốn là nhà điêu khắc, và Gioan mang dáng tượng đồng.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi Verrocchio là ai", "C9")),
 "Q2C.3_C": Q("Gioan đứng chân trần trong nước, mặc áo choàng hồng và xanh. Nếu ông đứng trên bờ, bạn nghĩ cảnh sẽ khác đi ra sao?", [
   ("Xa cách hơn", "Bạn thấy ông sẽ xa Chúa hơn.", None),
   ("Mất cảm giác cùng chung", "Bạn thấy sẽ mất cảm giác hai người cùng đứng trong dòng nước.", None),
   ("Không khác mấy", "Bạn thấy cử chỉ rót nước vẫn đủ rõ.", None),
 ], fb="Tưởng tượng đổi vị trí là cách thấy họa sĩ đã chọn kỹ thế nào.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên bầu trời nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi bàn tay trên trời", "Bạn để ý đôi bàn tay mở ra từ đỉnh tranh.", q("Q2D.2_A")),
   ("Chim bồ câu", "Bạn để ý chim bồ câu trắng sải cánh.", q("Q2D.2_A")),
   ("Con chim săn mồi", "Bạn để ý một con chim sẫm màu bay về phía hàng cây.", q("Q2D.2_B")),
   ("Cây cọ", "Bạn để ý cây cọ cao bên trái.", q("Q2D.2_C")),
 ], fb="Bầu trời là nơi bức tranh nói về điều thiêng liêng."),
 "Q2D.2_A": Q("Mình đã phóng to phần trên của tranh trên màn hình rồi đó: đôi bàn tay mở ra từ trời, chim bồ câu trắng và những tia sáng vàng. Bạn thấy hình ảnh ấy gợi gì?", [
   ("Một lời chúc phúc", "Bạn thấy trời cao như đang chúc phúc.", None),
   ("Một sự hiện diện", "Bạn thấy có ai đó đang hiện diện từ trên cao.", None),
   ("Ánh sáng ấm áp", "Bạn thấy ánh sáng vàng ấm áp.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình kể thêm ở câu sau nhé.", None),
 ], fb="Đôi tay, bồ câu và tia sáng là ba dấu hiệu từ trời.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Chim bồ câu và tia sáng tượng trưng cho Chúa Thánh Thần, cho thấy Chúa Giêsu là thần linh. Biết vậy, bạn thấy phần trên và phần dưới tranh liên hệ thế nào?", [
   ("Trời chạm đất", "Bạn thấy trời đang chạm xuống dòng sông.", None),
   ("Một lời xác nhận", "Bạn thấy trời như xác nhận điều đang xảy ra bên dưới.", None),
   ("Mình thấy chúng tách rời", "Bạn thấy phần trời hơi tách khỏi cảnh bên dưới.", None),
 ], fb="Bầu trời mở ra là khoảnh khắc đặc biệt của cảnh rửa tội.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi về chim bồ câu, tia sáng", "C8")),
 "Q2D.4_A": Q("Những tia sáng vàng được vẽ thành những đường thẳng sắc. Bạn thấy chúng khác ánh sáng tự nhiên trong phong cảnh thế nào?", [
   ("Như trang trí", "Bạn thấy chúng như hoa văn trang trí bằng vàng.", None),
   ("Thiêng liêng hơn", "Bạn thấy chúng mang vẻ thiêng liêng hơn ánh sáng thường.", None),
   ("Hơi cứng", "Bạn thấy chúng cứng so với phong cảnh mềm.", None),
 ], fb="Ánh sáng thiêng và ánh sáng tự nhiên cùng có trong một bức tranh.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Một con chim săn mồi mắt sáng sà xuống trên đầu Gioan, bay vào hàng cây. Bạn nghĩ nó thêm gì cho bức tranh?", [
   ("Sự sống động", "Bạn thấy nó làm bầu trời sống động.", None),
   ("Một chút bất an", "Bạn thấy nó gợi một chút bất an.", None),
   ("Không gì đặc biệt", "Bạn thấy nó chỉ là một con chim.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn bầu trời phía trên đầu Gioan nhé.", None),
 ], fb="Một con chim nhỏ có thể làm bầu trời bớt tĩnh.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Chim bồ câu trắng ở giữa, chim săn mồi sẫm màu ở bên phải. Bạn thấy hai con chim ấy đặt cạnh nhau thế nào?", [
   ("Đối lập", "Bạn thấy chúng đối lập: hiền và dữ, sáng và tối.", None),
   ("Không liên quan", "Bạn thấy chúng không liên quan gì.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử so hai con chim nhé.", None),
 ], fb="Đặt hai con chim cạnh nhau là một cách đọc, không phải ý nghĩa chắc chắn.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Cây cọ cao bên trái, sau hai thiên thần, với những tàu lá cong. Bạn thấy nó thế nào?", [
   ("Như một khung", "Bạn thấy cây cọ như khung bên trái của tranh.", None),
   ("Lạ, như hình vẽ", "Bạn thấy cây cọ hơi cứng, như hình trang trí.", None),
   ("Gợi xứ xa", "Bạn thấy cây cọ gợi vùng đất xa, nơi có sông Giođan.", None),
 ], fb="Cây cọ là biểu tượng của sự cứu rỗi và sự sống.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về cây cọ", "C3")),
 "Q2D.3_C": Q("Bên trái là cây cọ, bên phải là hàng cây thông sẫm và vách đá. Bạn thấy hai bên tranh cân với nhau thế nào?", [
   ("Cân bằng", "Bạn thấy hai bên như hai cột đỡ khung tranh.", None),
   ("Bên phải nặng hơn", "Bạn thấy bên phải nặng hơn với Gioan và vách đá.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn hai mép tranh nhé.", None),
 ], fb="Hai bên tranh đóng khung cho cảnh ở giữa.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hình gì nổi rõ nhất?", [
   ("Một đường dọc ở giữa", "Bạn thấy đường dọc từ bồ câu xuống Chúa Giêsu.", None),
   ("Một tam giác", "Bạn thấy Gioan, Chúa và hai thiên thần tạo thành tam giác.", None),
   ("Hai bên đóng khung", "Bạn thấy cây cọ và vách đá đóng khung hai bên.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn từ chim bồ câu xuống chân Chúa nhé.", None),
 ], fb="Bố cục cân đối là nét quen thuộc của tranh Florence thời ấy.", d=q("Q2E.2")),
 "Q2E.2": Q("Phong cảnh phía sau mềm, mờ, như có hơi nước; phần nhân vật thì rõ nét hơn. Bạn thấy hai cách vẽ ấy khác nhau thế nào?", [
   ("Như hai người vẽ", "Bạn thấy như do hai người khác nhau vẽ.", None),
   ("Như gần và xa", "Bạn thấy đó là cách vẽ gần rõ, xa mờ.", None),
   ("Mình không thấy khác", "Bạn không thấy khác nhiều.", None),
 ], fb="Phong cảnh được vẽ bằng sơn dầu, phần còn lại bằng tempera.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về sơn dầu và tempera", "C4")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che hai thiên thần đi. Khi không có họ, bạn thấy góc trái và cả bức tranh thế nào?", [
   ("Trống và lạnh", "Bạn thấy góc trái trống, tranh lạnh hơn.", None),
   ("Mất sự dịu dàng", "Bạn thấy bức tranh mất phần dịu dàng nhất.", None),
   ("Phong cảnh hiện rõ hơn", "Bạn thấy phong cảnh phía sau hiện rõ hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Che một phần là cách thấy phần ấy quan trọng thế nào.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Thân hình Chúa Giêsu", "Bạn thấy thân hình Chúa sáng nhất giữa tranh.", q("Q2E.3_A")),
   ("Bầu trời", "Bạn thấy bầu trời sáng nhạt phía sau.", q("Q2E.3_C")),
   ("Hào quang vàng", "Bạn thấy những vầng hào quang vàng lấp lánh.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng sáng tối nhé.", q("Q2E.3_C")),
 ], fb="Ánh sáng đặt Chúa Giêsu ở trung tâm.", _light_entry=True),
 "Q2E.3_A": Q("Thân hình Chúa Giêsu sáng lên giữa Gioan áo sẫm và phong cảnh nâu. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Thiêng liêng", "Bạn thấy ánh sáng làm Chúa nổi lên như thiêng liêng.", None),
   ("Mong manh", "Bạn thấy thân hình sáng mà mong manh.", None),
   ("Rõ ràng", "Bạn thấy mắt biết ngay nhìn vào đâu.", None),
 ], fb="Sáng ở giữa, tối hai bên là cách giữ mắt người xem.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Những vầng hào quang vàng như những chiếc đĩa mỏng trên đầu. Bạn thấy chúng thế nào?", [
   ("Như đồ kim hoàn", "Bạn thấy chúng như đồ kim hoàn tinh xảo.", None),
   ("Như ánh sáng thật", "Bạn thấy chúng như ánh sáng tỏa ra.", None),
   ("Hơi cứng", "Bạn thấy chúng hơi cứng so với gương mặt.", None),
 ], fb="Verrocchio cũng là thợ kim hoàn.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về Verrocchio", "C9")),
 "Q2E.3_C": Q("Bầu trời nhạt dần xuống chân trời, phong cảnh mờ đi trong hơi xanh. Bạn thấy điều đó tạo cảm giác gì?", [
   ("Xa xăm", "Bạn thấy không gian xa xăm, sâu thẳm.", None),
   ("Như sương sớm", "Bạn thấy như một buổi sáng có sương.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn đường chân trời nhé.", None),
 ], fb="Xa thì nhạt và xanh dần: một cách tạo chiều sâu mà Leonardo rất giỏi.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to phong cảnh phía sau trên màn hình rồi đó: thung lũng, dòng sông và núi đá mờ dần trong làn hơi xanh. Bạn nghĩ phong cảnh ấy thêm gì cho bức tranh?", [
   ("Chiều sâu", "Bạn thấy phong cảnh mở chiều sâu phía sau.", None),
   ("Không khí mơ màng", "Bạn thấy phong cảnh làm cả cảnh mơ màng.", None),
   ("Dấu tay Leonardo", "Bạn thấy phong cảnh mang dáng vẻ những bức tranh sau này của Leonardo.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn sau lưng Chúa Giêsu, bên trái nhé.", None),
 ], fb="Phong cảnh này có lẽ phần lớn do Leonardo vẽ.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Thiên thần ngước nhìn lên, Chúa Giêsu cúi xuống. Bạn thấy hai ánh mắt ấy nối với nhau thế nào?",
   "Nếu thiên thần nhìn ra người xem, bạn nghĩ góc trái sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Thiên thần bên trái mềm mại, Gioan gân guốc như tượng. Bạn thấy hai cách vẽ ấy cạnh nhau thế nào?",
   "Nếu cả bức tranh đều mềm như thiên thần, bạn nghĩ nó còn trang nghiêm không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Bồ câu, chiếc bát và đầu Chúa gần như thẳng hàng. Bạn thấy đường dọc ấy nói gì?",
   "Nếu chim bồ câu bay lệch sang một bên, bạn nghĩ tâm điểm còn rõ không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Cuộn giấy nói 'Đây là Chiên Thiên Chúa', bầu trời mở ra phía trên. Bạn thấy lời và hình cùng nói gì?",
   "Nếu không có cuộn giấy, bạn có hiểu Gioan đang nói gì không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Thiên thần và phong cảnh đều được cho là của Leonardo. Bạn thấy chúng có điểm gì chung?",
   "Nếu phong cảnh rõ nét như phần nhân vật, bạn nghĩ thiên thần còn nổi bật không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Chúa Giêsu sáng nhất, đứng giữa dòng sông chảy từ xa về. Bạn thấy ánh sáng và dòng sông cùng làm gì?",
   "Nếu Chúa đứng lệch sang một bên, bạn nghĩ bức tranh còn cân đối không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Thành kính", "Bạn thấy sự thành kính của một nghi lễ.", q("Q3A.2_A")),
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng bên dòng sông.", q("Q3A.2_B")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng, nhất là ở hai thiên thần.", q("Q3A.2_C")),
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm của bố cục cân đối.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: nghiêm ở Gioan, dịu ở thiên thần, lặng ở phong cảnh.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự thành kính hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở đôi tay chắp", "Bạn thấy nó ở đôi tay chắp của Chúa.", None),
   ("Ở thiên thần quỳ", "Bạn thấy nó ở hai thiên thần quỳ.", None),
   ("Ở bầu trời mở ra", "Bạn thấy nó ở bầu trời và tia sáng.", None),
 ], fb="Sự thành kính được kể bằng tư thế hơn là lời.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tĩnh lặng ấy làm bạn cảm thấy thế nào?", [
   ("Bình an", "Bạn thấy bình an.", None),
   ("Muốn nhìn lâu", "Bạn muốn đứng nhìn lâu hơn.", None),
   ("Hơi xa cách", "Bạn thấy hơi xa cách, như một nghi lễ không phải của mình.", None),
 ], fb="Sự tĩnh lặng là không khí chung của cảnh.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự tĩnh lặng rõ hơn. Đó là chi tiết nào?", [
   ("Mặt nước phẳng", "Bạn chọn mặt nước phẳng dưới chân.", q("Q3A.4")),
   ("Phong cảnh xa mờ", "Bạn chọn phong cảnh mờ xa.", q("Q3A.4")),
   ("Thiên thần quỳ", "Bạn chọn hai thiên thần quỳ; mình cùng nghĩ thêm về chỗ đứng của người xem nhé.", b("BRANCH_3B")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự dịu dàng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở thiên thần bên trái", "Bạn thấy nó ở thiên thần quay nghiêng.", None),
   ("Ở gương mặt Chúa", "Bạn thấy nó ở gương mặt cúi xuống.", None),
   ("Ở phong cảnh", "Bạn thấy nó ở phong cảnh mềm như sương.", None),
 ], fb="Sự dịu dàng có thể là dấu tay của người học trò trẻ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự trang nghiêm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở Gioan", "Bạn thấy nó ở Gioan nghiêm khắc.", None),
   ("Ở bố cục cân đối", "Bạn thấy nó ở cách sắp xếp cân đối.", None),
   ("Ở cây gậy thánh giá", "Bạn thấy nó ở cây gậy có thánh giá vàng.", None),
 ], fb="Sự trang nghiêm đến từ cả người lẫn bố cục.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc trái sang góc phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ dịu dàng sang nghiêm khắc", "Bạn thấy từ thiên thần dịu dàng sang Gioan nghiêm khắc.", None),
   ("Từ mềm sang cứng", "Bạn thấy cách vẽ đi từ mềm sang cứng.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ thiên thần sang Gioan một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc từ trái sang phải cũng là đọc những bàn tay vẽ khác nhau.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại hai thiên thần", "Bạn muốn nhìn lại hai thiên thần, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đang đứng bên bờ sông.", b("BRANCH_3B")),
   ("Thầy và trò", "Bạn chọn nghĩ về những bàn tay cùng vẽ bức tranh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc thiêng, cũng có thể giữ lại dấu vết của những người làm ra nó. Theo bạn, bức tranh này giữ lại điều gì?", [
   ("Một khoảnh khắc thiêng", "Bạn thấy bức tranh giữ lại khoảnh khắc rửa tội.", None),
   ("Dấu vết thầy và trò", "Bạn thấy bức tranh giữ lại dấu vết thầy và trò cùng làm việc.", None),
   ("Cả hai", "Bạn thấy bức tranh giữ lại cả hai điều.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Bức tranh vừa là một cảnh thiêng, vừa là một trang lịch sử hội họa.", d=q("Q3A.6"),
    **trig("Người dùng hỏi ai vẽ bức tranh", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy sự thành kính ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ người biết chuyện Leonardo sẽ nhìn khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý thiên thần, người để ý phong cảnh, người để ý bầu trời.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Hai thiên thần quỳ bên bờ, gần người xem nhất, cùng nhìn về phía Chúa. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một thiên thần thứ ba", "Bạn thấy mình như người quỳ cạnh hai thiên thần.", q("Q3B.2_A")),
   ("Như người đứng bên bờ sông", "Bạn thấy mình như người dân đứng xem bên bờ.", q("Q3B.2_B")),
   ("Như người trong xưởng vẽ", "Bạn thấy mình như người trong xưởng, nhìn bức tranh đang vẽ dở.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là thiên thần thứ ba, bạn muốn cầm gì giúp?", [
   ("Cầm áo", "Bạn muốn cầm áo giúp như thiên thần bên trái.", None),
   ("Chỉ chắp tay", "Bạn muốn chắp tay cầu nguyện.", None),
   ("Rót thêm nước", "Bạn muốn đến giúp Gioan.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng bên bờ sông, bạn nghe thấy gì?", [
   ("Tiếng nước chảy", "Bạn nghe tiếng nước chảy nhẹ.", None),
   ("Im lặng", "Bạn chỉ nghe sự im lặng.", None),
   ("Tiếng chim", "Bạn nghe tiếng chim trên trời.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Trong xưởng Verrocchio, thầy để lại những vùng cho học trò vẽ. Nếu bạn là học trò, bạn muốn được vẽ phần nào?", [
   ("Một thiên thần", "Bạn muốn vẽ một thiên thần như Leonardo.", None),
   ("Phong cảnh", "Bạn muốn vẽ phong cảnh phía sau.", None),
   ("Bầu trời", "Bạn muốn vẽ bầu trời và tia sáng.", None),
 ], fb="Verrocchio thường dành những vùng cho học trò vẽ.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về xưởng Verrocchio", "C9")),
 "Q3B.2_D": Q("Mình thử tưởng tượng thiên thần bên trái quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kìa", "Bạn nghe thiên thần nói \"hãy nhìn kìa\".", None),
   ("Lại gần đây", "Bạn nghe thiên thần mời lại gần.", None),
   ("Mình không đoán được", "Một gương mặt quay nghiêng thì khó đoán lời, có lẽ thiên thần để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh vẽ từ phía sau lưng Gioan, nhìn sang thiên thần. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Thiên thần thành trung tâm", "Bạn thấy hai thiên thần sẽ thành trung tâm.", None),
   ("Mất sự cân đối", "Bạn thấy bố cục sẽ mất cân đối.", None),
   ("Mình sẽ thấy như Gioan thấy", "Bạn thấy mình sẽ nhìn như Gioan nhìn.", None),
 ], fb="Tưởng tượng một chỗ đứng khác giúp thấy chỗ đứng hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh do thầy Verrocchio bắt đầu, học trò Leonardo và có thể vài người khác vẽ thêm. Bạn thấy một bức tranh nhiều bàn tay như vậy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị khi tìm dấu tay từng người.", q("Q3C.2_A")),
   ("Hơi không đều", "Bạn thấy các phần hơi không đều nhau.", q("Q3C.2_B")),
   ("Như một tác phẩm chung", "Bạn thấy nó như một tác phẩm của cả xưởng.", q("Q3C.2_C")),
 ], fb="Thời ấy, nhiều bức tranh là công việc chung của cả xưởng.",
    **trig("Người dùng hỏi ai vẽ bức tranh", "C1")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn làm việc chung với người giỏi hơn mình, như một bài tập nhóm. Phần của bạn khi ấy có nổi bật không?", [
   ("Có, mình rất tự hào", "Bạn nhớ cảm giác tự hào khi phần mình được khen.", None),
   ("Không, mình học hỏi nhiều hơn", "Bạn nhớ mình học được nhiều từ người giỏi hơn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Có người thấy thiên thần của Leonardo mềm mại hơn hẳn phần còn lại. Bạn thấy sự khác biệt ấy làm bức tranh đẹp hơn hay kém đi?", [
   ("Đẹp hơn", "Bạn thấy thiên thần làm bức tranh có điểm sáng.", None),
   ("Kém đi", "Bạn thấy bức tranh không còn thống nhất.", None),
   ("Mình không chắc", "Không chắc cũng không sao, đó là câu hỏi nhiều người vẫn bàn.", None),
 ], fb="Danh tiếng của thiên thần đôi khi làm người ta quên giá trị cả bức tranh.", d=q("Q3C.3"),
    **trig("Người dùng hỏi thiên thần của Leonardo", "C4")),
 "Q3C.2_C": Q("Verrocchio dạy học trò cả giải phẫu, điêu khắc, nếp áo, sáng tối, thơ ca. Bạn thấy một xưởng như vậy giống gì ngày nay?", [
   ("Một trường học", "Bạn thấy xưởng giống một trường học nghệ thuật.", None),
   ("Một công ty", "Bạn thấy xưởng giống một công ty sáng tạo.", None),
   ("Một gia đình", "Bạn thấy xưởng như một gia đình nghề.", None),
 ], fb="Xưởng Verrocchio đã đào tạo Botticelli, Perugino và Leonardo.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về xưởng Verrocchio", "C9")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh và đoán xem chỗ nào của thầy, chỗ nào của trò. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nhìn bức tranh như công việc chung của thầy và trò. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi biết những bàn tay, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó thú vị hơn", "Bạn thấy bức tranh như một câu đố tìm dấu tay.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai thiên thần", "Bạn muốn nhìn lại hai thiên thần, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
 ], fb="Biết lịch sử một bức tranh thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
   ("Bức tranh vẽ cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Leonardo vẽ phần nào?", "", q("Q3D.2_C"), {"context": ["C4", "C6"]}),
   ("Verrocchio có bỏ vẽ thật?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Chữ trên cuộn giấy?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Những gì trên trời?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Xưởng Verrocchio thế nào?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Verrocchio bắt đầu khoảng năm 1468 cho một tu viện, để đó vài năm, rồi Leonardo vẽ lại một số phần. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, như một bức tranh nhiều lớp", "Bạn thấy bức tranh như được vẽ qua nhiều năm, nhiều lớp.", S4),
   ("Mình tò mò phần nào vẽ trước", "Bạn tò mò phần nào vẽ trước, phần nào vẽ sau.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững như một tổng thể.", S4),
 ], fb="Thời gian cũng là một phần trong câu chuyện của bức tranh."),
 "Q3D.2_B": Q("Cảnh rửa tội bên sông Giođan được kể trong ba sách Phúc Âm. Bạn thấy họa sĩ kể lại cảnh ấy thế nào?", [
   ("Trang nghiêm", "Bạn thấy cảnh được kể trang nghiêm.", S4),
   ("Gần gũi", "Bạn thấy cảnh gần gũi với thiên nhiên.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một câu chuyện quen thuộc được kể lại theo cách riêng."),
 "Q3D.2_C": Q("Leonardo vẽ thiên thần bên trái và có lẽ phần lớn phong cảnh, bằng sơn dầu. Bạn có muốn nhìn lại hai thiên thần không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc trái nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Vasari kể Verrocchio bỏ vẽ sau khi thấy thiên thần của Leonardo, nhưng Vasari không quen biết Leonardo. Bạn tin câu chuyện ấy không?", [
   ("Tin", "Bạn tin, vì câu chuyện rất hợp lý.", S4),
   ("Không tin lắm", "Bạn nghĩ đó là chuyện kể cho thêm phần hấp dẫn.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Chuyện kể về các họa sĩ đôi khi hay hơn sự thật."),
 "Q3D.2_E": Q("'ECCE AGNIUS' nhắc câu 'Đây là Chiên Thiên Chúa'. Bạn có muốn nhìn lại thánh Gioan không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về thánh Gioan nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Chữ viết trong tranh là lời nhân vật nói với người xem."),
 "Q3D.2_F": Q("Đôi bàn tay Thiên Chúa, chim bồ câu, tia sáng và một con chim săn mồi cùng ở trên trời. Bạn thấy chi tiết nào lạ nhất?", [
   ("Đôi bàn tay", "Bạn thấy đôi bàn tay lạ nhất.", None),
   ("Con chim săn mồi", "Bạn thấy con chim săn mồi lạ nhất.", None),
   ("Tia sáng vàng", "Bạn thấy những tia sáng vàng lạ nhất.", None),
 ], fb="Bầu trời của bức tranh chứa nhiều chi tiết dễ bị bỏ qua.", d=S4),
 "Q3D.2_G": Q("Xưởng Verrocchio đào tạo Botticelli, Perugino, Leonardo. Theo bạn, điều gì làm một người thầy giỏi?", [
   ("Dạy nhiều thứ", "Bạn thấy thầy giỏi dạy cả những điều ngoài nghề.", S4),
   ("Để học trò thử", "Bạn thấy thầy giỏi để học trò được tự vẽ.", S4),
   ("Biết nhận ra tài năng", "Bạn thấy thầy giỏi biết nhận ra học trò giỏi hơn mình.", S4),
 ], fb="Một xưởng tốt là nơi học trò có thể vượt thầy."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt Verrocchio", "Bạn nhìn từ người thầy: bức tranh của mình, với một thiên thần đẹp hơn mình vẽ.", None),
   ("Qua mắt Leonardo trẻ", "Bạn nhìn từ người học trò: cơ hội đầu tiên để thử sức.", None),
   ("Qua mắt thánh Gioan", "Bạn nhìn từ Gioan: người mình rửa tội là ai.", None),
   ("Qua mắt một tu sĩ ở San Salvi", "Bạn nhìn từ người cầu nguyện trước bức tranh mỗi ngày.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước hai thiên thần ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã so hai thiên thần ở góc trái, và tìm ra thiên thần của Leonardo trẻ.",
  "Bạn đã nhìn Chúa Giêsu cúi đầu, chắp tay, đứng chân trần dưới dòng sông.",
  "Bạn nhớ thánh Gioan giơ bát rót nước, cuộn giấy 'ECCE AGNIUS' bên cây gậy.",
  "Bạn đã ngước lên bầu trời mở ra: đôi bàn tay, chim bồ câu và tia sáng vàng.",
  "Bạn nhớ phong cảnh mờ xa phía sau và bố cục cân đối của cả bức tranh.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
