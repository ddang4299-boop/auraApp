"""Kịch bản Socratic: Chân dung Baldassare Castiglione (Raphael). Chạy: python content/paintings/baldassare-castiglione/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Portrait of Baldassare Castiglione"
BRIEF = {
 "title_vi": "Chân dung Baldassare Castiglione", "artist_vi": "Raphael", "painting_type": "portrait",
 "figure_terms": "ông Castiglione",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Gương mặt và đôi mắt", "short": "Gương mặt",
   "keywords": ["gương mặt", "đôi mắt", "mắt xanh", "ánh nhìn", "bộ râu", "nụ cười"]},
  {"id": "BRANCH_2B", "title": "Khăn xếp và mũ nồi", "short": "Chiếc mũ",
   "keywords": ["khăn xếp", "mũ nồi", "chiếc mũ", "huy hiệu", "trên đầu"]},
  {"id": "BRANCH_2C", "title": "Tay áo lông sóc", "short": "Tay áo",
   "keywords": ["tay áo", "lông sóc", "áo lông", "màu xám", "chất vải", "nhung"]},
  {"id": "BRANCH_2D", "title": "Đôi bàn tay", "short": "Đôi tay",
   "keywords": ["bàn tay", "đôi tay", "đan tay", "bị cắt", "mép dưới"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự điềm đạm, ấm áp và chút mong manh của một người bạn"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem ngồi đối diện ông như một người bạn"},
                 "BRANCH_3C": {"title": "Chân dung một quý ông", "focus": "vẻ thanh lịch giản dị, tài hoa mà như không cố gắng"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, vẽ ai, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "castiglione là ai", "louvre", "louis xiv"],
   "trigger_condition": "Hỏi ai vẽ, vẽ ai, vẽ khi nào, bức tranh ở đâu",
   "content": "Raphael vẽ bức chân dung sơn dầu này khoảng năm 1514–1515. Người mẫu là bạn ông, nhà ngoại giao và học giả nhân văn Baldassare Castiglione, được coi là hình mẫu tiêu biểu của quý ông thời Phục Hưng. Bức tranh được xem là một trong những chân dung vĩ đại nhất thời Phục Hưng. Năm 1661, vua Louis XIV mua tranh từ những người thừa kế Hồng y Mazarin; nay tranh ở Louvre."},
  {"code": "C2", "topic": "Tình bạn từ Urbino", "source": W, "certainty": "contested", "keywords": ["tình bạn", "urbino", "trường athens", "zoroaster", "triều đình"],
   "trigger_condition": "Hỏi Raphael và Castiglione quen nhau thế nào",
   "content": "Hai người đã thân nhau từ năm 1504 ở triều đình Urbino, khi Raphael bắt đầu được giới nhân văn ở đó biết đến; con đường thăng tiến trong triều của họ đi song song. Có thể Castiglione từng làm 'cố vấn học thuật' cho bức bích họa 'Trường học Athens' của Raphael, và nhân vật Zoroaster trong đó có thể là chân dung ông."},
  {"code": "C3", "topic": "Một bức tranh cho gia đình", "source": W, "keywords": ["vợ con", "bài thơ", "gia đình", "xa nhà", "an ủi"],
   "trigger_condition": "Hỏi bức tranh vẽ để làm gì",
   "content": "Bức chân dung có thể có một mục đích gần gũi: Castiglione để gia đình ở lại khi đến Rome, và ông viết một bài thơ tưởng tượng vợ và con trai tự an ủi bằng cách ngắm bức tranh trong lúc ông vắng nhà."},
  {"code": "C4", "topic": "Bố cục và đôi tay", "source": W, "keywords": ["bố cục", "kim tự tháp", "vải", "bị cắt", "bản sao"],
   "trigger_condition": "Hỏi về bố cục, vì sao tay bị cắt",
   "content": "Bố cục có hình kim tự tháp. Đây là một trong hai bức tranh duy nhất của Raphael vẽ trên vải. Các bản sao thế kỷ 17 cho thấy đủ đôi tay, khiến người ta từng nghĩ tranh bị cắt bớt ở mép dưới; về sau các nhà nghiên cứu xác định tranh không hề bị cắt."},
  {"code": "C5", "topic": "Trang phục mùa đông", "source": W, "keywords": ["trang phục", "lông sóc", "khăn xếp", "mũ nồi", "mùa đông", "lêô x"],
   "trigger_condition": "Hỏi về trang phục, tranh vẽ vào mùa nào",
   "content": "Castiglione mặc áo chẽn sẫm viền lông sóc và ruy băng đen, đầu đội khăn xếp với mũ nồi có khía ở trên. Trang phục cho thấy tranh vẽ vào mùa đông, có lẽ đông 1514–1515, khi ông ở Rome làm sứ giả của công tước Urbino bên Giáo hoàng Lêô X. Trong sách của mình, ông khuyên quý ông nên ăn mặc trang nhã, kín đáo."},
  {"code": "C6", "topic": "Ánh sáng và lông thú", "source": W, "keywords": ["chỗ sáng", "ánh sáng", "lông thú", "gowing", "nhung xám"],
   "trigger_condition": "Hỏi về ánh sáng, cách vẽ lông thú",
   "content": "Những chỗ sáng nhất là gương mặt gần như nhìn thẳng, khoảng áo sơ mi trắng ở ngực và đôi bàn tay đan nhau. Nhà sử học Lawrence Gowing để ý cách vẽ lớp lông xám ngược với lối thông thường: những mảng lớn chìm trong bóng tối, còn lông lại sáng nhất ở chỗ quay khỏi ánh sáng. Theo ông, bức tranh 'có sự tinh tế của quan sát Baroque nhưng lại có sự tĩnh lặng và đường nét cao quý của hội họa cổ điển ở đỉnh cao'."},
  {"code": "C7", "topic": "Sprezzatura", "source": W, "keywords": ["sprezzatura", "sách người cận thần", "quý ông", "cư xử", "shakespeare"],
   "trigger_condition": "Hỏi sprezzatura là gì, sách của Castiglione",
   "content": "Trong 'Sách về người cận thần', Castiglione bàn về cách cư xử và ăn mặc đẹp. Ông phổ biến từ sprezzatura, tạm dịch là 'tài hoa mà như không cố gắng', lý tưởng về một vẻ duyên dáng nhẹ nhàng hợp với người có văn hóa. Khái niệm này về sau đi vào văn học Anh, trong kịch của Ben Jonson và Shakespeare. Sự thanh lịch trong cách vẽ hợp với chính tính cách người mẫu."},
  {"code": "C8", "topic": "Tưởng nhớ Mona Lisa", "source": W, "certainty": "contested", "keywords": ["mona lisa", "leonardo", "james beck", "hình mẫu chân dung"],
   "trigger_condition": "Hỏi bức tranh có giống Mona Lisa không",
   "content": "Bố cục và bầu không khí của bức tranh gợi ý một sự tưởng nhớ bức Mona Lisa, mà Raphael có thể đã thấy ở Rome. Nhưng nhà sử học James Beck viết rằng bức chân dung này 'là lời giải cuối cùng cho chân dung một người đàn ông theo phong cách Phục Hưng'."},
  {"code": "C9", "topic": "Ảnh hưởng tới các họa sĩ", "source": W, "keywords": ["ảnh hưởng", "rembrandt", "rubens", "titian", "matisse", "cézanne"],
   "trigger_condition": "Hỏi bức tranh ảnh hưởng tới ai",
   "content": "Titian chịu ảnh hưởng mạnh, có lẽ đã thấy tranh ở nhà Castiglione tại Mantua. Năm 1639, Rembrandt vẽ phác bức tranh khi nó được đấu giá ở Amsterdam, rồi nhắc lại bố cục trong vài bức tự họa. Rubens vẽ một bản sao. Đầu thế kỷ 20, Matisse chép lại bức tranh, và Cézanne thốt lên: 'Vầng trán mới tròn trịa làm sao, với từng mặt phẳng rõ rệt'."},
  {"code": "C10", "topic": "Một người dễ tổn thương", "source": W, "keywords": ["tính cách", "dịu dàng", "mong manh", "nhân hậu", "đường nét mềm"],
   "trigger_condition": "Hỏi về tính cách người trong tranh",
   "content": "Castiglione hiện ra như một người dễ tổn thương, mang sự nhạy cảm nhân hậu đặc trưng cho những bức chân dung cuối đời của Raphael. Đường viền mềm của trang phục và bộ râu tròn trịa thể hiện sự tinh tế trong tính cách người mẫu."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Castiglione là ai?",
                     "Sprezzatura là gì?", "Bức tranh ảnh hưởng tới ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức chân dung một lượt: người đàn ông râu rậm, đội khăn xếp đen, mặc áo lông xám, ngồi trên nền xám nâu và nhìn thẳng ra. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Điềm đạm", "Bạn cảm được sự điềm đạm, bình thản.", q("Q1.1_A")),
   ("Ấm áp", "Bạn thấy ông ấm áp, dễ gần.", q("Q1.1_B")),
   ("Thanh lịch", "Bạn thấy vẻ thanh lịch, nhã nhặn.", q("Q1.1_C")),
   ("Trầm tư", "Bạn thấy ông như đang suy nghĩ.", q("Q1.1_D")),
   ("Giản dị", "Bạn thấy bức tranh giản dị, ít màu.", q("Q1.1_E")),
   ("Hơi buồn", "Bạn thấy trong ánh mắt có chút buồn.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự điềm đạm ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ánh nhìn thẳng", "Bạn thấy nó ở ánh nhìn thẳng, không vội.", b("BRANCH_2A")),
   ("Hai tay đan nhau", "Bạn thấy nó ở đôi tay đan nhau thư thái.", b("BRANCH_2D")),
   ("Dáng ngồi", "Bạn thấy nó ở dáng ngồi vững như kim tự tháp.", b("BRANCH_2E")),
   ("Nền xám trơn", "Bạn thấy nó ở nền tranh trơn, yên tĩnh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự điềm đạm ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự ấm áp ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Đôi mắt xanh", "Bạn thấy nó ở đôi mắt xanh.", b("BRANCH_2A")),
   ("Môi khép", "Bạn thấy nó ở đôi môi như sắp cười.", b("BRANCH_2A")),
   ("Lông sóc mềm", "Bạn thấy nó ở lớp lông mềm như muốn chạm vào.", b("BRANCH_2C")),
   ("Hai tay đan nhau", "Bạn thấy nó ở đôi tay thư thái.", b("BRANCH_2D")),
 ], fb="Mình cùng xem sự ấm áp ấy đến từ đâu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Vẻ thanh lịch ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Mũ nồi có khía", "Bạn thấy nó ở chiếc mũ nồi trên khăn xếp.", b("BRANCH_2B")),
   ("Lông sóc mềm", "Bạn thấy nó ở tay áo viền lông.", b("BRANCH_2C")),
   ("Huy hiệu nhỏ", "Bạn thấy nó ở chiếc huy hiệu ánh vàng trên mũ.", b("BRANCH_2B")),
   ("Đen, xám và trắng", "Bạn thấy nó ở bảng màu trầm, kín đáo.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần vẻ thanh lịch ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Vẻ trầm tư ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ánh nhìn thẳng", "Bạn thấy nó ở ánh mắt như đang nghĩ.", b("BRANCH_2A")),
   ("Hai tay đan nhau", "Bạn thấy nó ở đôi tay đan lại.", b("BRANCH_2D")),
   ("Khăn xếp đen", "Bạn thấy nó ở khối khăn tối trên đầu.", b("BRANCH_2B")),
   ("Nền xám trơn", "Bạn thấy nó ở nền trơn không có gì.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem vẻ trầm tư ấy được vẽ nên thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự giản dị ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Đen, xám và trắng", "Bạn thấy nó ở những màu trầm.", b("BRANCH_2E"), CL),
   ("Nền xám trơn", "Bạn thấy nó ở nền không trang trí.", b("BRANCH_2E"), CL),
   ("Khăn xếp đen", "Bạn thấy nó ở chiếc mũ đen đơn giản.", b("BRANCH_2B")),
   ("Lông sóc mềm", "Bạn thấy chất liệu quý mà vẫn kín đáo.", b("BRANCH_2C")),
 ], fb="Mình cùng xem sự giản dị ấy có chủ ý thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Chút buồn ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Đôi mắt xanh", "Bạn thấy nó ở đôi mắt xanh.", b("BRANCH_2A")),
   ("Hai tay đan nhau", "Bạn thấy nó ở đôi tay đan nhau như chờ đợi.", b("BRANCH_2D")),
   ("Bộ râu rậm", "Bạn thấy nó ở gương mặt sau bộ râu.", b("BRANCH_2A")),
   ("Nền xám trơn", "Bạn thấy nó ở nền xám lặng lẽ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn kỹ nỗi buồn nhẹ ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Gương mặt", "Bạn chọn gương mặt và đôi mắt, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Chiếc mũ", "Bạn chọn khăn xếp và mũ nồi, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Tay áo", "Bạn chọn tay áo lông sóc, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Đôi tay", "Bạn chọn đôi bàn tay, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn dáng ngồi và những màu trầm nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gương mặt ông nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi mắt xanh", "Bạn để ý đôi mắt xanh trong.", q("Q2A.2_A")),
   ("Ánh nhìn thẳng", "Bạn để ý ông nhìn thẳng vào bạn.", q("Q2A.2_A")),
   ("Bộ râu rậm", "Bạn để ý bộ râu nâu rậm, tròn trịa.", q("Q2A.2_B")),
   ("Môi khép", "Bạn để ý đôi môi khép như sắp cười.", q("Q2A.2_C")),
 ], fb="Gương mặt là chỗ sáng nhất của bức tranh."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt ông rồi đó: đôi mắt xanh trong nhìn thẳng ra, trán sáng, râu nâu rậm, môi khép như sắp mỉm cười. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Thân thiện", "Bạn thấy ông thân thiện.", None),
   ("Dò xét", "Bạn thấy ông như đang dò xét mình.", None),
   ("Dịu dàng", "Bạn thấy ánh mắt dịu dàng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn lâu vào mắt ông một chút nhé.", None),
 ], fb="Đôi mắt xanh là điểm màu mạnh nhất giữa bảng màu xám nâu.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Người ta tả ông trong tranh như một người dễ tổn thương, giàu lòng nhân hậu. Bạn có thấy điều đó trong gương mặt không?", [
   ("Có, rõ lắm", "Bạn thấy rõ sự nhân hậu.", None),
   ("Có, một chút", "Bạn thấy thấp thoáng sự mong manh.", None),
   ("Không, mình thấy ông vững vàng", "Bạn thấy ông vững vàng hơn.", None),
 ], fb="Sự nhạy cảm nhân hậu là nét đặc trưng của chân dung cuối đời Raphael.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi về tính cách người trong tranh", "C10")),
 "Q2A.4_A": Q("Nếu ông có thể nói với bạn một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Chào bạn", "Bạn nghe ông chào hỏi nhẹ nhàng.", None),
   ("Ngồi xuống đi", "Bạn nghe ông mời ngồi xuống trò chuyện.", None),
   ("Gửi lời thăm nhà tôi", "Bạn nghe ông nhắn gửi gia đình.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bộ râu nâu rậm, tròn trịa, mềm mại viền quanh gương mặt. Bạn thấy bộ râu nói gì về ông?", [
   ("Chững chạc", "Bạn thấy ông chững chạc.", None),
   ("Hiền hậu", "Bạn thấy ông hiền hậu.", None),
   ("Uyên bác", "Bạn thấy ông như một học giả.", None),
 ], fb="Đường nét mềm của râu và áo thể hiện sự tinh tế của tính cách.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Không có đường viền cứng nào quanh gương mặt, mọi thứ chuyển mềm vào bóng. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Như người thật", "Bạn thấy ông như đang ngồi thật trước mặt.", None),
   ("Như trong sương", "Bạn thấy hơi mờ ảo.", None),
   ("Dịu dàng", "Bạn thấy mọi thứ dịu dàng.", None),
 ], fb="Cách chuyển mềm ấy gợi nhớ Mona Lisa.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh có giống Mona Lisa không", "C8")),
 "Q2A.2_C": Q("Đôi môi ông khép lại, không cười hẳn, cũng không nghiêm. Bạn đoán ông đang nghĩ gì?", [
   ("Một điều vui", "Bạn đoán ông đang nghĩ một điều vui.", None),
   ("Về gia đình", "Bạn đoán ông đang nhớ gia đình.", None),
   ("Về người vẽ mình", "Bạn đoán ông đang nhìn người bạn họa sĩ.", None),
 ], fb="Người ngồi đối diện ông lúc ấy chính là Raphael, bạn thân của ông.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi Raphael và Castiglione quen nhau thế nào", "C2")),
 "Q2A.3_C": Q("Một người được bạn thân vẽ sẽ ngồi khác với khi được một người lạ vẽ. Bạn thấy điều đó có hiện ra trong tranh không?", [
   ("Có, ông rất thoải mái", "Bạn thấy ông thoải mái như trước bạn bè.", None),
   ("Có, ánh mắt thân tình", "Bạn thấy ánh mắt thân tình.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn lại dáng ngồi nhé.", None),
 ], fb="Bức tranh ra đời từ một tình bạn.", d=b("BRANCH_3B")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn chiếc mũ trên đầu ông nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Khăn xếp đen", "Bạn để ý khối khăn đen quấn quanh đầu.", q("Q2B.2_A")),
   ("Mũ nồi có khía", "Bạn để ý chiếc mũ nồi có khía ở trên.", q("Q2B.2_A")),
   ("Huy hiệu nhỏ", "Bạn để ý chiếc huy hiệu ánh vàng bên trái.", q("Q2B.2_B")),
   ("Khối đen trên nền xám", "Bạn để ý chiếc mũ tạo một khối đen lớn.", q("Q2B.2_C")),
 ], fb="Chiếc mũ là khối tối lớn nhất phía trên bức tranh."),
 "Q2B.2_A": Q("Mình đã phóng to chiếc mũ rồi đó: khăn xếp đen quấn quanh đầu, trên là mũ nồi có khía; bên trái có một chiếc huy hiệu nhỏ ánh vàng. Bạn thấy chiếc mũ thế nào?", [
   ("Sang trọng", "Bạn thấy chiếc mũ sang trọng.", None),
   ("Lạ", "Bạn thấy kiểu mũ lạ mắt.", None),
   ("Ấm áp", "Bạn thấy chiếc mũ như để giữ ấm.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đếm xem có mấy lớp mũ nhé.", None),
 ], fb="Đó là một chiếc khăn xếp với mũ nồi có khía đội phía trên.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Khăn xếp, lông sóc, áo dày: trang phục cho thấy tranh được vẽ vào mùa đông. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy ấm hơn", "Bạn thấy bức tranh ấm áp hơn.", None),
   ("Có, thấy ông như đi xa nhà", "Bạn thấy ông như đang ở một nơi xa, mùa lạnh.", None),
   ("Không khác lắm", "Bạn thấy mùa nào cũng vậy.", None),
 ], fb="Có lẽ đó là mùa đông 1514–1515, khi ông ở Rome.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi tranh vẽ vào mùa nào", "C5")),
 "Q2B.4_A": Q("Nếu phải đặt tên cho phong cách ăn mặc của ông, bạn chọn tên nào?", [
   ("Kín đáo", "Bạn chọn \"kín đáo\".", None),
   ("Quý phái", "Bạn chọn \"quý phái\".", None),
   ("Trầm mà sang", "Bạn chọn \"trầm mà sang\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Castiglione khuyên quý ông nên ăn mặc trang nhã, kín đáo.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bên trái khăn xếp có một chiếc huy hiệu nhỏ ánh vàng. Bạn nghĩ nó làm gì giữa khối đen?", [
   ("Điểm sáng nhỏ", "Bạn thấy nó là một điểm sáng nhỏ.", None),
   ("Dấu hiệu địa vị", "Bạn đoán nó cho biết địa vị.", None),
   ("Mình không nhìn thấy", "Không sao, nó khá nhỏ; bạn thử nhìn mép trái chiếc khăn xếp nhé.", None),
 ], fb="Một chi tiết nhỏ ánh vàng làm khối đen bớt nặng.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Cả bức tranh gần như chỉ có đen, xám, trắng, chỉ có vài điểm màu nhỏ. Bạn thấy sự tiết chế ấy thế nào?", [
   ("Tinh tế", "Bạn thấy rất tinh tế.", None),
   ("Hơi đơn điệu", "Bạn thấy hơi đơn điệu.", None),
   ("Làm đôi mắt nổi bật", "Bạn thấy nó làm đôi mắt xanh nổi bật.", None),
 ], fb="Sự tiết chế hợp với lời khuyên ăn mặc của chính Castiglione.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Khối mũ đen lớn nằm trên đầu như đỉnh của một hình tam giác. Bạn thấy nó làm gì cho dáng người?", [
   ("Làm ông cao hơn", "Bạn thấy ông cao hơn.", None),
   ("Tạo đỉnh tam giác", "Bạn thấy nó là đỉnh của một hình tam giác.", None),
   ("Đóng khung gương mặt", "Bạn thấy nó đóng khung gương mặt.", None),
 ], fb="Bố cục bức tranh có hình kim tự tháp.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q2B.3_C": Q("Nếu ông không đội mũ, bạn nghĩ bức chân dung sẽ khác đi thế nào?", [
   ("Mất vẻ trang trọng", "Bạn thấy sẽ mất vẻ trang trọng.", None),
   ("Gần gũi hơn", "Bạn thấy ông sẽ gần gũi hơn.", None),
   ("Mất cân đối", "Bạn thấy hình tam giác sẽ mất đỉnh.", None),
 ], fb="Thử bỏ một chi tiết là cách thấy vai trò của nó.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn tay áo ông nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Lông sóc mềm", "Bạn để ý lớp lông sóc xám mềm mại.", q("Q2C.2_A")),
   ("Tay áo bồng", "Bạn để ý tay áo bồng to.", q("Q2C.2_A")),
   ("Áo chẽn sẫm", "Bạn để ý chiếc áo chẽn màu sẫm bên trong.", q("Q2C.2_B")),
   ("Những nếp sáng", "Bạn để ý những nếp lông sáng lên.", q("Q2C.2_C")),
 ], fb="Tay áo chiếm gần nửa dưới bức tranh."),
 "Q2C.2_A": Q("Mình đã phóng to tay áo rồi đó: tay áo bồng lên, viền lông sóc xám mềm, những nếp sáng nhất lại nằm ở chỗ quay khỏi ánh sáng. Bạn thấy chất liệu ấy thế nào?", [
   ("Mềm như muốn chạm vào", "Bạn thấy mềm như có thể chạm vào.", None),
   ("Ấm áp", "Bạn thấy ấm áp.", None),
   ("Sang trọng", "Bạn thấy sang trọng mà kín đáo.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn mép tay áo bên phải nhé.", None),
 ], fb="Đó là lông sóc, viền trên áo chẽn sẫm.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Thông thường vật quay về phía ánh sáng sẽ sáng nhất. Ở đây lông lại sáng nhất ở chỗ quay đi. Bạn thấy điều đó thế nào?", [
   ("Lạ mà thật", "Bạn thấy lạ mà vẫn thật.", None),
   ("Như lông bắt ánh", "Bạn thấy đúng là lông thú bắt ánh như vậy.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử so mép lông với chỗ tối nhé.", None),
 ], fb="Nhà sử học Lawrence Gowing đã để ý đúng điều này.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi về cách vẽ lông thú", "C6")),
 "Q2C.4_A": Q("Nếu bạn được chạm vào tay áo ấy, bạn nghĩ cảm giác sẽ thế nào?", [
   ("Mềm mượt", "Bạn nghĩ sẽ mềm mượt.", None),
   ("Ấm", "Bạn nghĩ sẽ ấm.", None),
   ("Nặng", "Bạn nghĩ sẽ nặng.", None),
   ("Mình chưa hình dung ra", "Chưa hình dung ra cũng không sao, chỉ cần nhìn kỹ là đủ.", None),
 ], fb="Tưởng tượng xúc giác làm bức tranh gần hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bên trong tay áo lông là áo chẽn sẫm với ruy băng đen. Bạn thấy áo trong và áo ngoài hợp nhau thế nào?", [
   ("Tương phản", "Bạn thấy đen và xám tương phản.", None),
   ("Hài hòa", "Bạn thấy chúng hài hòa.", None),
   ("Như nhiều lớp", "Bạn thấy như nhiều lớp áo giữ ấm.", None),
 ], fb="Trang phục nhiều lớp cho thấy mùa đông.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bộ áo quý mà không phô trương. Bạn nghĩ người mặc muốn người khác nghĩ gì về mình?", [
   ("Có học thức", "Bạn nghĩ ông muốn được thấy là người có học.", None),
   ("Khiêm tốn", "Bạn nghĩ ông muốn tỏ ra khiêm tốn.", None),
   ("Tự tin", "Bạn nghĩ ông tự tin, không cần phô.", None),
 ], fb="Castiglione viết hẳn một cuốn sách về cách cư xử và ăn mặc của quý ông.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi sách của Castiglione", "C7")),
 "Q2C.2_C": Q("Những nếp lông sáng lên trên nền tối của áo. Bạn thấy chúng dẫn mắt đi đâu?", [
   ("Lên gương mặt", "Bạn thấy chúng dẫn mắt lên gương mặt.", None),
   ("Xuống đôi tay", "Bạn thấy chúng dẫn mắt xuống đôi tay.", None),
   ("Vòng quanh người", "Bạn thấy chúng vòng quanh thân người.", None),
 ], fb="Các mảng sáng nối gương mặt, ngực áo và đôi tay.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Gương mặt, áo sơ mi trắng và đôi tay là ba chỗ sáng nhất. Bạn thấy ba điểm ấy tạo thành hình gì?", [
   ("Một tam giác", "Bạn thấy chúng tạo thành tam giác.", None),
   ("Một đường cong", "Bạn thấy một đường cong.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nối ba chỗ sáng nhé.", None),
 ], fb="Ba chỗ sáng nằm trong bố cục hình kim tự tháp.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn đôi bàn tay ở mép dưới nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hai tay đan nhau", "Bạn để ý hai bàn tay đan vào nhau.", q("Q2D.2_A")),
   ("Bị mép tranh cắt", "Bạn để ý đôi tay gần như bị mép tranh cắt mất.", q("Q2D.2_A")),
   ("Màu da sáng", "Bạn để ý màu da sáng trên nền áo đen.", q("Q2D.2_B")),
   ("Khuy áo vàng", "Bạn để ý chiếc khuy áo ánh vàng gần tay.", q("Q2D.2_C")),
 ], fb="Đôi tay là một trong ba chỗ sáng nhất của bức tranh."),
 "Q2D.2_A": Q("Mình đã phóng to đôi tay rồi đó: hai bàn tay đan nhau thư thái, chỉ lộ một phần trước khi bị mép tranh cắt. Bạn thấy đôi tay ấy nói gì?", [
   ("Bình thản", "Bạn thấy ông bình thản.", None),
   ("Đang chờ", "Bạn thấy ông như đang chờ.", None),
   ("Kiềm chế", "Bạn thấy ông đang kiềm chế cảm xúc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn các ngón tay đan nhau nhé.", None),
 ], fb="Đôi tay đan nhau góp phần tạo vẻ điềm đạm.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Những bản chép lại về sau vẽ đủ đôi tay, nên người ta từng nghĩ tranh bị cắt bớt; về sau mới biết tranh không hề bị cắt. Bạn nghĩ vì sao Raphael để đôi tay sát mép?", [
   ("Để ta nhìn mặt", "Bạn nghĩ để mắt ta dồn lên gương mặt.", None),
   ("Để ông gần hơn", "Bạn nghĩ để ông như ngồi sát ngay trước ta.", None),
   ("Mình không chắc", "Không chắc cũng không sao, đó là một lựa chọn để mở.", None),
 ], fb="Cắt đôi tay sát mép làm người mẫu như ngồi rất gần người xem.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi vì sao tay bị cắt", "C4")),
 "Q2D.4_A": Q("Nếu đôi tay được vẽ đầy đủ, đang cầm một cuốn sách, bạn nghĩ bức tranh sẽ thế nào?", [
   ("Như một học giả", "Bạn thấy ông sẽ như một học giả.", None),
   ("Mất sự bình thản", "Bạn thấy sẽ mất vẻ thư thái.", None),
   ("Nhiều chuyện hơn", "Bạn thấy tranh sẽ kể nhiều hơn.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Thử thêm một chi tiết là cách thấy vì sao nó bị bỏ đi.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Màu da đôi tay sáng lên trên nền áo đen. Bạn thấy nó cân với gương mặt phía trên thế nào?", [
   ("Như hai điểm sáng", "Bạn thấy gương mặt và đôi tay là hai điểm sáng.", None),
   ("Dẫn mắt từ dưới lên", "Bạn thấy mắt đi từ tay lên mặt.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn qua lại giữa tay và mặt nhé.", None),
 ], fb="Gương mặt, ngực áo trắng và đôi tay là ba chỗ sáng nhất.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về ánh sáng", "C6")),
 "Q2D.3_B": Q("Có người kể Castiglione tưởng tượng vợ con ngắm bức tranh khi ông vắng nhà. Biết vậy, bạn thấy đôi tay đan nhau thế nào?", [
   ("Như đang chờ về", "Bạn thấy như ông đang chờ ngày về.", None),
   ("Như ôm lấy ai", "Bạn thấy như đang muốn ôm ai đó.", None),
   ("Vẫn chỉ là đôi tay", "Bạn thấy đó vẫn chỉ là đôi tay.", None),
 ], fb="Bức tranh có thể là một kỷ vật cho gia đình.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi bức tranh vẽ để làm gì", "C3")),
 "Q2D.2_C": Q("Gần đôi tay có một chiếc khuy áo ánh vàng. Bạn thấy chi tiết ấy thêm gì?", [
   ("Một điểm sáng nhỏ", "Bạn thấy một điểm sáng nhỏ.", None),
   ("Sự tinh tế", "Bạn thấy sự tinh tế trong trang phục.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn ngay trên đôi tay, giữa thân áo nhé.", None),
 ], fb="Những điểm sáng nhỏ làm bộ áo sẫm sống động hơn.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Từ khuy áo, mắt có thể đi lên hàng khuy đen và áo sơ mi trắng. Bạn thấy giữa thân áo có một đường dẫn nào không?", [
   ("Có, một đường thẳng lên mặt", "Bạn thấy một đường dẫn thẳng lên mặt.", None),
   ("Có, như trục giữa", "Bạn thấy như trục giữa của hình tam giác.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử đi từ khuy áo lên nhé.", None),
 ], fb="Các chi tiết nhỏ dẫn mắt về gương mặt.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy dáng người tạo thành hình gì?", [
   ("Một tam giác", "Bạn thấy dáng người như một tam giác.", None),
   ("Một khối tròn", "Bạn thấy dáng người tròn đầy.", None),
   ("Một hình chữ nhật", "Bạn thấy dáng người vuông vức.", None),
   ("Mình không chắc", "Không sao, bạn thử kẻ đường từ chiếc mũ xuống hai khuỷu tay nhé.", None),
 ], fb="Bố cục có hình kim tự tháp.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q2E.2": Q("Ông hơi xoay người nhưng gương mặt gần như nhìn thẳng. Bạn thấy sự xoay ấy tạo ra gì?", [
   ("Sự sống động", "Bạn thấy nó làm ông sống động hơn.", None),
   ("Sự gần gũi", "Bạn thấy như ông vừa quay sang ta.", None),
   ("Sự vững vàng", "Bạn thấy ông vẫn vững vàng.", None),
 ], fb="Dáng xoay nhẹ với gương mặt nhìn thẳng gợi nhớ Mona Lisa.", d=q("Q2E.5"),
    **trig("Người dùng hỏi bức tranh có giống Mona Lisa không", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che phần thân, chỉ nhìn gương mặt và chiếc mũ. Bạn thấy bức tranh giống gì?", [
   ("Một bức chân dung khác", "Bạn thấy như một bức chân dung khác hẳn.", None),
   ("Nghiêm hơn", "Bạn thấy ông nghiêm hơn.", None),
   ("Thiếu sự ấm áp", "Bạn thấy thiếu sự ấm áp của áo lông và đôi tay.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Thân áo và đôi tay góp phần làm nên tính cách người mẫu.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt", "Bạn thấy gương mặt sáng nhất.", q("Q2E.3_A")),
   ("Áo sơ mi trắng", "Bạn thấy áo sơ mi trắng sáng nhất.", q("Q2E.3_A")),
   ("Nền tranh", "Bạn thấy nền sáng hơn ở một bên.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng tập trung vào gương mặt, ngực áo và đôi tay.", _light_entry=True),
 "Q2E.3_A": Q("Gương mặt và áo sơ mi trắng sáng trên nền áo sẫm. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Ông như hiện ra từ bóng tối", "Bạn thấy ông như bước ra từ bóng tối.", None),
   ("Tập trung", "Bạn thấy mắt dồn vào ông.", None),
   ("Mềm mại", "Bạn thấy ánh sáng mềm, không gắt.", None),
 ], fb="Ánh sáng chọn những gì quan trọng nhất.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Đen, xám, nâu, trắng và một chút xanh ở đôi mắt. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Trầm mà sang", "Bạn thấy trầm mà sang.", None),
   ("Mắt xanh nổi bật", "Bạn thấy đôi mắt xanh nổi bật nhất.", None),
   ("Hơi u buồn", "Bạn thấy hơi u buồn.", None),
 ], fb="Bảng màu tiết chế hợp với vẻ thanh lịch kín đáo.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nền xám nâu sau lưng ông trơn, không trang trí, sáng nhẹ ở một bên. Bạn thấy nền trơn ấy làm gì?", [
   ("Làm ông nổi bật", "Bạn thấy nó làm ông nổi bật.", None),
   ("Tạo không khí", "Bạn thấy nó như không khí bao quanh ông.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so độ sáng nền hai bên nhé.", None),
 ], fb="Nền trơn không làm mắt người xem phân tán.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to ngực áo rồi đó: khoảng áo sơ mi trắng phồng lên giữa áo chẽn sẫm, dưới là hàng khuy đen tròn. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một điểm sáng giữa thân", "Bạn thấy nó là điểm sáng giữa thân người.", None),
   ("Sự mềm mại", "Bạn thấy lớp vải trắng làm bức tranh mềm hơn.", None),
   ("Nối mặt với tay", "Bạn thấy nó nối gương mặt với đôi tay.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn ngay dưới bộ râu nhé.", None),
 ], fb="Áo sơ mi trắng là một trong ba chỗ sáng nhất của bức tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về ánh sáng", "C6")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Gương mặt và đôi tay là hai chỗ sáng ở hai đầu bức tranh. Bạn thấy chúng nói cùng một điều không?",
   "Nếu đôi tay nắm chặt lại, bạn nghĩ gương mặt có còn bình thản như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Khối mũ đen nặng nằm ngay trên gương mặt sáng. Bạn thấy hai thứ ấy làm nổi nhau thế nào?",
   "Nếu chiếc mũ màu sáng, bạn nghĩ đôi mắt còn nổi bật như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Mũ đen và áo lông xám đều là trang phục mùa đông. Bạn thấy chúng kể gì về hoàn cảnh của ông?",
   "Nếu ông mặc áo mùa hè mỏng, bạn nghĩ bức tranh còn ấm áp không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Tay áo bồng tạo thành hai cạnh đáy của hình tam giác. Bạn thấy chúng làm dáng ngồi vững thế nào?",
   "Nếu tay áo ôm sát người, bạn nghĩ hình tam giác còn rõ không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Đôi tay sát mép dưới làm ông như ngồi rất gần ta. Bạn thấy khoảng cách ấy thế nào?",
   "Nếu tranh vẽ cả người từ xa, bạn nghĩ ông còn thân tình vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Đường nét mềm của bộ râu giống đường nét mềm của lớp lông. Bạn thấy sự mềm ấy nói gì về con người ông?",
   "Nếu mọi đường nét đều sắc cứng, bạn nghĩ ông sẽ trông thế nào?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Điềm đạm", "Bạn thấy sự điềm đạm.", q("Q3A.2_A")),
   ("Thân tình", "Bạn thấy sự thân tình như với một người bạn.", q("Q3A.2_B")),
   ("Mong manh", "Bạn thấy chút mong manh, dễ tổn thương.", q("Q3A.2_C")),
   ("Thanh lịch", "Bạn thấy vẻ thanh lịch.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy điềm đạm, ấm áp và chút buồn cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự điềm đạm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở dáng ngồi", "Bạn thấy nó ở dáng ngồi vững.", None),
   ("Ở đôi tay", "Bạn thấy nó ở đôi tay đan nhau.", None),
   ("Ở bảng màu", "Bạn thấy nó ở những màu trầm.", None),
 ], fb="Sự điềm đạm đến từ cả dáng người lẫn màu sắc.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự thân tình ấy làm bạn cảm thấy thế nào?", [
   ("Muốn trò chuyện", "Bạn muốn trò chuyện với ông.", None),
   ("Được tin cậy", "Bạn thấy như được ông tin cậy.", None),
   ("Nhẹ nhõm", "Bạn thấy nhẹ nhõm.", None),
 ], fb="Bức tranh ra đời từ tình bạn giữa họa sĩ và người mẫu.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự thân tình rõ hơn. Đó là chi tiết nào?", [
   ("Đôi mắt", "Bạn chọn đôi mắt xanh.", q("Q3A.4")),
   ("Khoảng cách gần", "Bạn chọn khoảng cách gần, đôi tay sát mép.", q("Q3A.4")),
   ("Vẻ quý ông giản dị", "Bạn chọn vẻ quý ông giản dị; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự mong manh hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ánh mắt", "Bạn thấy nó ở ánh mắt.", None),
   ("Ở đường nét mềm", "Bạn thấy nó ở những đường nét mềm.", None),
   ("Ở đôi tay", "Bạn thấy nó ở đôi tay đan nhau.", None),
 ], fb="Raphael vẽ ông với sự nhạy cảm nhân hậu.", d=q("Q3A.4"),
    **trig("Người dùng hỏi về tính cách", "C10")),
 "Q3A.2_D": Q("Vẻ thanh lịch đến từ đâu, theo bạn?", [
   ("Từ trang phục", "Bạn thấy nó từ trang phục kín đáo.", None),
   ("Từ dáng ngồi", "Bạn thấy nó từ dáng ngồi thư thái.", None),
   ("Từ cách vẽ", "Bạn thấy nó từ chính cách vẽ nhẹ nhàng.", None),
 ], fb="Sự thanh lịch trong cách vẽ hợp với chính người mẫu.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ chiếc mũ xuống đôi tay, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ trang trọng đến thư thái", "Bạn thấy từ trang trọng đến thư thái.", None),
   ("Từ tối đến sáng", "Bạn thấy ánh sáng chuyển dần.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trên xuống một lần nữa nhé.", None),
 ], fb="Đọc tranh từ trên xuống cũng là một cách hiểu người mẫu.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại đôi mắt", "Bạn muốn nhìn lại gương mặt, mình cùng quay về đó nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Chân dung một quý ông", "Bạn chọn nghĩ về hình mẫu quý ông.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể ghi lại địa vị, cũng có thể ghi lại một người bạn. Theo bạn, bức tranh này làm gì?", [
   ("Ghi lại địa vị", "Bạn thấy bức tranh ghi lại một quý ông quyền thế.", None),
   ("Ghi lại một người bạn", "Bạn thấy bức tranh ghi lại một người bạn thân.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Bức tranh có thể là kỷ vật cho gia đình ông khi ông đi xa.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ để làm gì", "C3")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy vẻ điềm đạm.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác có thể thấy ông nghiêm khắc.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý đôi mắt, người để ý chiếc mũ, người để ý lớp lông.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Ông ngồi rất gần, đôi tay sát mép tranh, mắt nhìn thẳng vào bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như bạn thân của ông", "Bạn thấy mình như bạn thân ngồi đối diện ông.", q("Q3B.2_A")),
   ("Như người vẽ", "Bạn thấy mình ngồi đúng chỗ của Raphael.", q("Q3B.2_B")),
   ("Như người nhà ông", "Bạn thấy mình như vợ con ông đang ngắm bức tranh.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là bạn của ông, bạn muốn hỏi ông điều gì?", [
   ("Ông có khỏe không", "Bạn muốn hỏi thăm sức khỏe.", None),
   ("Ông đang viết gì", "Bạn muốn hỏi về cuốn sách ông viết.", None),
   ("Khi nào ông về nhà", "Bạn muốn hỏi bao giờ ông về.", None),
 ], fb="Đặt mình làm bạn là cách bước vào bức tranh.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bạn đang ngồi đúng chỗ Raphael ngồi khi vẽ bạn mình. Bạn thấy điều đó thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Xúc động", "Bạn thấy xúc động khi nhìn bằng mắt một người bạn.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ.", None),
 ], fb="Hai người thân nhau từ triều đình Urbino.", d=q("Q3B.5"),
    **trig("Người dùng hỏi Raphael và Castiglione quen nhau thế nào", "C2")),
 "Q3B.2_C": Q("Castiglione từng viết bài thơ tưởng tượng vợ con ngắm bức tranh này khi ông vắng nhà. Nếu bạn là con ông, bạn sẽ cảm thấy gì?", [
   ("Nhớ cha", "Bạn sẽ nhớ cha.", None),
   ("Được an ủi", "Bạn sẽ thấy được an ủi.", None),
   ("Muốn cha về", "Bạn sẽ mong cha sớm về.", None),
 ], fb="Bức tranh có thể là một kỷ vật gia đình.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh vẽ để làm gì", "C3")),
 "Q3B.2_D": Q("Mình thử tưởng tượng ông khẽ nói một câu khi bạn đi ngang qua. Bạn nghĩ đó sẽ là câu gì?", [
   ("Dừng lại chút đã", "Bạn nghe ông mời dừng lại.", None),
   ("Bạn từ đâu tới", "Bạn nghe ông hỏi bạn từ đâu tới.", None),
   ("Mình không đoán được", "Một quý ông kín đáo thì khó đoán lời, có lẽ ông để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng ông nhìn sang bên, không nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Xa cách hơn", "Bạn thấy sẽ xa cách hơn.", None),
   ("Như đang nghĩ", "Bạn thấy ông như đang suy tư.", None),
   ("Mất sự thân tình", "Bạn thấy sẽ mất cảm giác được trò chuyện.", None),
 ], fb="Ánh nhìn thẳng là điều tạo nên sự thân tình của bức tranh.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Castiglione được coi là hình mẫu quý ông thời Phục Hưng. Bạn thấy bức tranh cho thấy một quý ông như thế nào?", [
   ("Giản dị mà sang", "Bạn thấy quý ông giản dị mà sang.", q("Q3C.2_A")),
   ("Thông minh, điềm đạm", "Bạn thấy quý ông thông minh, điềm đạm.", q("Q3C.2_B")),
   ("Nhẹ nhàng, không gồng", "Bạn thấy quý ông tự nhiên, không gồng mình.", q("Q3C.2_C")),
 ], fb="Castiglione viết hẳn một cuốn sách về người quý ông lý tưởng.",
    **trig("Người dùng hỏi Castiglione là ai", "C1")),
 "Q3C.2_A": Q("Nhớ lại một người bạn biết, ăn mặc giản dị mà ai cũng thấy lịch sự. Người ấy có giống ông trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra vẻ thanh lịch thường đến từ sự giản dị.", None),
   ("Không, khác lắm", "Bạn thấy người ấy khác hẳn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bức tranh ảnh hưởng tới Titian, Rembrandt, Rubens, Matisse và nhiều người khác. Bạn nghĩ vì sao các họa sĩ thích nó?", [
   ("Vì sự giản dị", "Bạn nghĩ vì sự giản dị tinh tế.", None),
   ("Vì cách vẽ ánh sáng", "Bạn nghĩ vì cách vẽ ánh sáng và chất liệu.", None),
   ("Vì người mẫu sống động", "Bạn nghĩ vì người mẫu như đang sống.", None),
 ], fb="Bức tranh được các họa sĩ ngưỡng mộ qua nhiều thế kỷ.", d=q("Q3C.3"),
    **trig("Người dùng hỏi bức tranh ảnh hưởng tới ai", "C9")),
 "Q3C.2_C": Q("Castiglione phổ biến từ sprezzatura: tài hoa mà như không cố gắng. Bạn thấy bức tranh có sprezzatura không?", [
   ("Có, ở dáng ngồi", "Bạn thấy nó ở dáng ngồi thư thái.", None),
   ("Có, ở cách vẽ", "Bạn thấy cách vẽ nhẹ nhàng mà điêu luyện.", None),
   ("Mình không chắc", "Không chắc cũng không sao, khái niệm này vốn khó nắm bắt.", None),
 ], fb="Sự thanh lịch trong cách vẽ hợp với chính lời khuyên của người mẫu.", d=q("Q3C.6"),
    **trig("Người dùng hỏi sprezzatura là gì", "C7")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như chân dung một quý ông. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như hình mẫu một quý ông. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy ông gần gũi hơn", "Bạn thấy ông gần gũi hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại lớp lông sóc", "Bạn muốn nhìn lại tay áo, mình cùng quay về đó nhé.", q("Q2C.2_A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Vẽ để làm gì?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Bố cục và đôi tay?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Trang phục?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Ánh sáng và lông thú?", "", q("Q3D.2_E"), {"context": ["C6", "C8"]}),
   ("Sprezzatura là gì?", "", q("Q3D.2_F"), {"context": ["C7"]}),
   ("Ảnh hưởng tới ai?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Raphael vẽ người bạn thân từ triều đình Urbino, một nhà ngoại giao và học giả. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy thân tình hơn", "Bạn thấy bức tranh thân tình hơn.", S4),
   ("Có, thấy ông uyên bác hơn", "Bạn thấy ông uyên bác hơn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết người mẫu là ai giúp mình hiểu ánh nhìn của họ."),
 "Q3D.2_B": Q("Castiglione tưởng tượng vợ con ngắm bức tranh để vơi nỗi nhớ khi ông vắng nhà. Bạn có muốn nhìn lại đôi tay không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đôi tay nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Bố cục hình kim tự tháp; người ta từng nghĩ tranh bị cắt mất đôi tay, nhưng thật ra không. Bạn có muốn nhìn lại cách sắp xếp không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng lùi ra nhìn bố cục nhé.", b("BRANCH_2E")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một lựa chọn bố cục có thể bị hiểu nhầm hàng thế kỷ."),
 "Q3D.2_D": Q("Khăn xếp, mũ nồi, áo viền lông sóc: trang phục mùa đông, có lẽ đông 1514–1515 ở Rome. Bạn có muốn nhìn lại chiếc mũ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về chiếc mũ nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Trang phục cũng kể chuyện thời gian."),
 "Q3D.2_E": Q("Lông thú sáng nhất ở chỗ quay khỏi ánh sáng; bố cục và không khí gợi nhớ Mona Lisa. Bạn thấy điều nào thú vị hơn?", [
   ("Cách vẽ lông", "Bạn thấy cách vẽ lông thú vị hơn.", None),
   ("Mona Lisa", "Bạn thấy mối liên hệ với Mona Lisa thú vị hơn.", None),
   ("Cả hai", "Bạn thấy cả hai cùng cho thấy tài của Raphael.", None),
 ], fb="Những chi tiết kỹ thuật cũng có câu chuyện riêng.", d=S4),
 "Q3D.2_F": Q("Sprezzatura là tài hoa mà như không cố gắng; khái niệm này đi vào cả kịch Shakespeare. Bạn thấy điều đó còn đúng ngày nay không?", [
   ("Còn đúng", "Bạn thấy ngày nay vẫn đúng.", S4),
   ("Không hẳn", "Bạn thấy ngày nay người ta thích thể hiện hơn.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là câu hỏi đáng để nghĩ.", S4),
 ], fb="Một ý tưởng năm trăm năm trước vẫn còn được bàn đến."),
 "Q3D.2_G": Q("Rembrandt vẽ phác tranh ở Amsterdam, Rubens chép lại, Matisse cũng chép, Cézanne khen vầng trán. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Rembrandt", "Bạn nhớ chuyện Rembrandt vẽ phác ở buổi đấu giá.", S4),
   ("Cézanne", "Bạn nhớ lời khen của Cézanne.", S4),
   ("Nhiều thế hệ cùng học", "Bạn nhớ việc nhiều thế hệ họa sĩ cùng học từ một bức tranh.", S4),
 ], fb="Một bức chân dung có thể dạy nhiều thế hệ họa sĩ."),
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
   ("Qua mắt Raphael", "Bạn nhìn từ Raphael: đang vẽ người bạn thân của mình.", None),
   ("Qua mắt vợ ông", "Bạn nhìn từ vợ ông: ngắm chồng khi anh đi xa.", None),
   ("Qua mắt Rembrandt", "Bạn nhìn từ Rembrandt: phác vội bức tranh ở buổi đấu giá.", None),
   ("Qua mắt chính Castiglione", "Bạn nhìn từ Castiglione: ngồi yên cho bạn mình vẽ.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước ánh nhìn ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn vào đôi mắt xanh trong, nhìn thẳng ra từ giữa bộ râu nâu rậm.",
  "Bạn đã để ý chiếc khăn xếp đen với mũ nồi có khía, đỉnh của hình tam giác.",
  "Bạn nhớ tay áo viền lông sóc xám, sáng nhất ở chỗ quay khỏi ánh sáng.",
  "Bạn đã thấy đôi bàn tay đan nhau thư thái, sát ngay mép dưới bức tranh.",
  "Bạn nhớ vẻ quý ông giản dị, tài hoa mà như không cố gắng.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
